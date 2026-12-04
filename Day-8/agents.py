"""agents.py - the three roles (Marketing, Sales & Support, Operations) and the approval step.
Imports only from tools.py."""
import logging
import re
from typing import Literal, Optional

from langchain.agents import create_agent
from langgraph.types import interrupt
from pydantic import BaseModel, Field, ValidationError, field_validator

from tools import (llm, MENU, get_price, search_ac_catalogue, search_coolcare_knowledge,
                   check_service_area, save_order)

log = logging.getLogger("team")


def mask(order: dict | None) -> dict | None:
    """Never log full phone numbers."""
    if not order:
        return order
    return {**order, "phone": "******" + str(order.get("phone", ""))[-4:]}


# ---------------- The hand-off: a checked, fixed shape ----------------
class Order(BaseModel):
    name: str = Field(description="Customer's first name")
    phone: str = Field(description="10-digit Indian mobile number")
    area: str = Field(description="Area or locality for delivery or the technician visit")
    kind: Literal["sale", "service"] = Field(
        description="'sale' to buy an AC; 'service' for service, gas refill, installation or repair")
    item: Literal["1 ton split ac", "1.5 ton split ac", "2 ton split ac",
                  "general service", "gas refill", "installation", "repair visit"] = Field(
        description="AC model to buy, or the service needed")
    qty: int = Field(description="How many units or visits", ge=1)
    date: str = Field(description="Delivery or visit date as the customer said it")

    @field_validator("phone")
    @classmethod
    def valid_phone(cls, v):
        if not re.fullmatch(r"[6-9]\d{9}", v):
            raise ValueError("phone must be a 10-digit Indian mobile number starting with 6, 7, 8 or 9")
        return v


class OrderCheck(BaseModel):
    complete: bool = Field(
        description="True only if name, phone, area, item, quantity and date are ALL given")
    order: Optional[Order] = Field(default=None, description="Fill only when complete is true")


# ---------------- Sales & Support ----------------
SALES_PROMPT = """You are Sales & Support for CoolCare, an AC sales and service business.
Use search_coolcare_knowledge, search_ac_catalogue, get_price and check_service_area; never guess
prices, specifications or coverage. Help customers choose an AC by room size, sunlight, occupants
and budget. If the customer wants to buy or book a service, make sure you have: name, 10-digit
phone, area, what they need (AC model or service), quantity and preferred date; ask for anything
missing. When the request is complete, tell them the total and that the owner will confirm it.
Never promise delivery times, discounts or confirm an order yourself. Under 60 words."""

sales_agent = create_agent(
    model=llm,
    tools=[search_coolcare_knowledge, search_ac_catalogue, get_price, check_service_area],
    system_prompt=SALES_PROMPT,
)
checker = llm.with_structured_output(OrderCheck)


def sales(state: dict) -> dict:
    result = sales_agent.invoke({"messages": [{"role": "user", "content": state["message"]}]})
    update = {"reply": result["messages"][-1].content, "done": state.get("done", []) + ["sales"]}
    try:
        check = checker.invoke(state["message"])
    except Exception as e:           # e.g. invalid phone number -> treat as incomplete
        log.info("sales: order check failed (%s)", type(e).__name__)
        check = None
    if check and check.complete and check.order:
        o = check.order.model_dump()
        o["total"] = MENU[o["item"]] * o["qty"]
        update["order"] = o
    log.info("sales: order=%s", mask(update.get("order")))
    return update


# ---------------- Marketing ----------------
def marketing(state: dict) -> dict:
    post = llm.invoke([
        ("system", "You write short, warm Instagram/WhatsApp posts for CoolCare, an AC sales and "
                   "service business. Under 40 words. Never invent prices, discounts or offers "
                   "the owner didn't give."),
        ("human", state["message"])]).content
    log.info("marketing: draft post written")
    return {"post": post, "reply": "Draft post for you to review:\n" + post,
            "done": state.get("done", []) + ["marketing"]}


# ---------------- Owner approval (nothing saved in this node) ----------------
def owner_approval(state: dict) -> dict:
    decision = interrupt({"question": "Approve this order?", "order": state["order"]})
    approved = str(decision).strip().lower() in ("yes", "y")
    log.info("owner_approval: approved=%s", approved)
    return {"approved": approved}


# ---------------- Operations ----------------
def operations(state: dict) -> dict:
    o = state["order"]
    save_order(o)
    invoice = (f"INVOICE · CoolCare AC Sales & Service\n"
               f"{o['name']} · {o['qty']} x {o['item']} · {o['area']} · on {o['date']}\n"
               f"Total: Rs {o['total']}")
    log.info("operations: saved and invoiced Rs %s", o["total"])
    return {"invoice": invoice, "reply": f"Confirmed, {o['name']}!\n{invoice}",
            "done": state.get("done", []) + ["operations"]}


def decline(state: dict) -> dict:
    log.info("decline: owner said no")
    return {"reply": "Sorry, we can't confirm this request right now. "
                     "The CoolCare owner will contact you shortly."}