"""tools.py - the lowest layer: model, price list, knowledge base, tools, saving orders.
Imports nothing from agents.py or team.py (dependency order: tools <- agents <- team <- app)."""
import csv
import os

import chromadb
from dotenv import load_dotenv
from langchain.tools import tool
from langchain_groq import ChatGroq

load_dotenv()  # reads GROQ_API_KEY from .env
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, max_retries=3)

# ---------------- Price list (Rs). Replace with CoolCare's real prices ----------------
MENU = {
    "1 ton split ac": 32000,
    "1.5 ton split ac": 38000,
    "2 ton split ac": 52000,
    "general service": 600,
    "gas refill": 2500,
    "installation": 1800,
    "repair visit": 400,
}

# ---------------- AC catalogue (what each model suits) ----------------
CATALOGUE = {
    "1 ton split ac": "Small bedroom up to about 120 sq ft, 1-2 people.",
    "1.5 ton split ac": "Bedroom or small hall, about 120-180 sq ft, 2-4 people.",
    "2 ton split ac": "Large hall or room with heavy sunlight, about 180-250 sq ft.",
}

# ---------------- Service coverage by PIN code. Replace with your real areas ----------------
SERVICE_AREAS = {
    "533001": "Kakinada",
    "533101": "Rajahmundry",
    "533294": "Gandepalle",
}

# ---------------- Knowledge base (sample facts - edit to match CoolCare) ----------------
FAQS = {
    "inverter": "An inverter AC changes compressor speed to match the room's need, so it uses less electricity than a fixed-speed AC.",
    "tonnage": "Rule of thumb: 1 ton for up to 120 sq ft, 1.5 ton for 120-180 sq ft, 2 ton for 180-250 sq ft. Heavy sunlight or more people needs the next size up.",
    "service_gap": "Clean the AC filters every month in heavy use and get a full service about every 6 months.",
    "gas": "Weak cooling with long running time can mean low refrigerant gas. A technician must check for leaks before refilling.",
    "leakage": "Water dripping from the indoor unit is usually a choked drain pipe or a dirty filter. A technician visit can clear it.",
    "installation": "Installation includes mounting the indoor and outdoor units, piping and a test run. Copper piping beyond the standard length costs extra.",
    "warranty": "Warranty terms depend on the brand and model. Share the model name and a technician will confirm the exact terms.",
    "power": "Set the AC to 24-26 C for comfort and lower electricity use. Each degree lower raises consumption.",
    "noise": "Rattling noise is often loose panels or a dirty outdoor fan. Switch off and book an inspection if it continues.",
    "smell": "A musty smell usually means a dirty filter or coil. Regular servicing removes it.",
    "hours": "CoolCare is open Monday to Saturday, 9:00 AM to 7:00 PM, and Sunday 10:00 AM to 2:00 PM.",
    "payment": "Payment is taken only after the owner confirms the order. Online payments are not set up yet.",
}

# Saved on disk this time (data/chroma is git-ignored)
client = chromadb.PersistentClient(path="data/chroma")
faq = client.get_or_create_collection(name="coolcare_faq")
faq.upsert(ids=list(FAQS.keys()), documents=list(FAQS.values()))


@tool
def search_coolcare_knowledge(question: str) -> str:
    """Search CoolCare's knowledge base: inverter, tonnage, servicing, gas, leakage,
    installation, warranty, electricity use, opening hours."""
    result = faq.query(query_texts=[question], n_results=2)
    docs = result["documents"][0]
    return "\n".join(docs) if docs else "No matching information found."


@tool
def search_ac_catalogue(query: str) -> str:
    """List the AC models CoolCare sells with room-size suitability and price in Rs."""
    return "\n".join(f"{m}: {d} Price Rs {MENU[m]}." for m, d in CATALOGUE.items())


@tool
def get_price(item: str) -> str:
    """Get the exact price in Rs of an AC model or a service (e.g. 'gas refill', '1.5 ton split ac')."""
    key = item.strip().lower()
    if key in MENU:
        return f"{key}: Rs {MENU[key]}"
    return f"'{item}' is not on the CoolCare price list. Available: {', '.join(MENU)}."


@tool
def check_service_area(pin_code: str) -> str:
    """Check whether CoolCare delivers, installs or services at a 6-digit PIN code."""
    area = SERVICE_AREAS.get(pin_code.strip())
    return f"Yes, CoolCare serves {area} ({pin_code})." if area else f"Sorry, {pin_code} is outside our service area."


FIELDS = ["name", "phone", "area", "kind", "item", "qty", "date", "total"]


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Append one OWNER-APPROVED order (AC sale or service booking) to the orders file."""
    os.makedirs("data", exist_ok=True)
    is_new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow({k: order[k] for k in FIELDS})