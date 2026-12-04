import uuid
from langgraph.types import Command
from graph import graph

print("CoolCare - AI-Powered AC Sales and Service Assistant")
print("Example: I'm Ravi, 9876543210, Gandepalle. Book a gas refill on 24 Dec.")

while True:
    msg = input("\nCustomer (or 'quit'): ").strip()
    if msg.lower() == "quit":
        break
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    try:
        result = graph.invoke({"message": msg}, config)
        if "__interrupt__" in result:
            o = result["__interrupt__"][0].value["order"]
            print(f"OWNER, approve? {o['name']} ({o['phone']}) · {o['kind']} · "
                  f"{o['qty']} x {o['item']} · {o['date']} · {o['area']} · Rs {o['total']}")
            answer = input("yes / no: ")
            result = graph.invoke(Command(resume=answer), config)
        print("Bot:", result["reply"])
    except Exception as e:
        print("Bot: Sorry, I couldn't read that. Please send your name, 10-digit phone, "
              "area, the AC model or service you need, and the date.")
        print("   (error:", e, ")")