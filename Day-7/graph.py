from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from tools import llm, MENU, save_order


class Order(BaseModel):
    """An AC sale or service request taken from a customer's message."""
    name: str = Field(description="Customer's first name")
    phone: str = Field(description="10-digit Indian mobile number", pattern=r"^[6-9]\d{9}$")
    area: str = Field(description="Area or locality for delivery or the technician visit")
    kind: Literal["sale", "service"] = Field(
        description="'sale' to buy an AC; 'service' for service, gas, installation or repair")
    item: Literal["1 ton split ac", "1.5 ton split ac", "2 ton split ac",
                  "general service", "gas refill", "installation", "repair visit"] = Field(
        description="AC model to buy, or the service needed")
    qty: int = Field(description="How many units or visits", ge=1)
    date: str = Field(description="Delivery or visit date as the customer said it")


class CoolCareState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(Order)


def sales(state: CoolCareState) -> dict:
    order = extractor.invoke(state["message"])
    return {"order": {**order.model_dump(), "total": MENU[order.item] * order.qty}}


def owner_approval(state: CoolCareState) -> dict:
    decision = interrupt({"question": "Approve this order?", "order": state["order"]})
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def operations(state: CoolCareState) -> dict:
    o = state["order"]
    save_order(o)
    if o["kind"] == "sale":
        reply = (f"Confirmed, {o['name']}! {o['qty']} x {o['item']} for delivery on "
                 f"{o['date']} in {o['area']}. Total Rs {o['total']}. "
                 f"We will call {o['phone']} to arrange installation.")
    else:
        reply = (f"Confirmed, {o['name']}! {o['qty']} x {o['item']} on {o['date']} in "
                 f"{o['area']}. Charge Rs {o['total']}. "
                 f"Our technician will call {o['phone']} before arriving.")
    return {"reply": reply}


def decline(state: CoolCareState) -> dict:
    return {"reply": "Sorry, we can't confirm this request right now. "
                     "The CoolCare owner will contact you shortly."}


def after_approval(state: CoolCareState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(CoolCareState)
builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)
builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")
builder.add_conditional_edges("owner_approval", after_approval,
                              {"operations": "operations", "decline": "decline"})
builder.add_edge("operations", END)
builder.add_edge("decline", END)
graph = builder.compile(checkpointer=InMemorySaver())