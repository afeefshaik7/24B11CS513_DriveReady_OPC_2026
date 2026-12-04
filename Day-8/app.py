"""app.py - runs the CoolCare team; handles owner approval in the terminal."""
import logging
import uuid

from langgraph.errors import GraphRecursionError
from langgraph.types import Command

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s",
                    handlers=[logging.FileHandler("team.log"), logging.StreamHandler()])

from team import graph  # noqa: E402  (import after logging is configured)

print("CoolCare - AI-Powered AC Sales and Service Assistant")
print("Type a customer message, or start with 'Owner:' for owner requests. 'quit' to stop.")

while True:
    msg = input("\n> ").strip()
    if msg.lower() == "quit":
        break
    if not msg:
        continue
    config = {"configurable": {"thread_id": str(uuid.uuid4())}, "recursion_limit": 15}
    try:
        result = graph.invoke({"message": msg, "done": []}, config)
        if "__interrupt__" in result:
            o = result["__interrupt__"][0].value["order"]
            print(f"OWNER, approve? {o['name']} ({o['phone']}) · {o['kind']} · {o['qty']} x {o['item']} · "
                  f"{o['date']} · {o['area']} · Rs {o['total']}")
            result = graph.invoke(Command(resume=input("yes / no: ")), config)
        print("Bot:", result.get("reply") or "Hello! Welcome to CoolCare. How can I help with AC sales or service today?")
    except GraphRecursionError:
        print("Bot: Sorry, that took longer than expected. The owner will reply personally.")
    except Exception:
        logging.getLogger("team").exception("error")
        print("Bot: Sorry, something went wrong. Please try again.")