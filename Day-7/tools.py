import csv, os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, max_retries=3)

MENU = {"1 ton split ac": 32000, "1.5 ton split ac": 38000, "2 ton split ac": 52000,
        "general service": 600, "gas refill": 2500, "installation": 1800, "repair visit": 400}

FIELDS = ["name", "phone", "area", "kind", "item", "qty", "date", "total"]

def save_order(order: dict, path: str = "data/orders.csv") -> None:
    os.makedirs("data", exist_ok=True)
    is_new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow({k: order[k] for k in FIELDS})