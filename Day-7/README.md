# Day 7 – VS Code Project Setup, Agent Hand-offs and Owner Approval

## Project: CoolCare – AI-Powered AC Sales and Service Assistant

### Overview
CoolCare is an AI-powered assistant designed to help customers with air conditioner sales and service-related requests. It uses Large Language Models (LLMs) through the Groq API and the LangChain framework.

Day 7 focuses on moving the project from Google Colab to a proper VS Code project and implementing a human-in-the-loop approval system.

The system is divided into two main roles:

- **Sales & Support:** Understands customer requests and prepares a validated draft order.
- **Operations:** Saves approved orders and generates customer confirmations.
- **Owner Approval:** Checks the draft and approves or rejects it before any order is saved.

**Main Business Rule:** No order is saved or confirmed until the owner approves it.

---

### Learning Objectives
- Move a project from Google Colab to VS Code.
- Create and manage a Python virtual environment.
- Store API keys securely using a `.env` file.
- Protect credentials using `.gitignore`.
- Understand agent hand-offs and shared state.
- Use Pydantic for structured data validation.
- Understand TypedDict and state management.
- Implement checkpoints using InMemorySaver.
- Understand thread_id and graph resumption.
- Use `interrupt()` and `Command(resume=...)`.
- Implement human approval using conditional edges.
- Test both approval and rejection paths.

---

### Technologies Used
- Python
- VS Code
- Groq API
- GPT-OSS-20B
- LangChain
- LangChain-Groq
- LangGraph
- Pydantic
- TypedDict
- python-dotenv
- InMemorySaver
- CSV Storage

---

### Project Structure

```text
CoolCare/
│
├── coolcare_env/
│
├── data/
│   └── orders.csv
│
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .env
└── .gitignore
```

---

### Key Concepts Implemented

**1. VS Code Project Setup**

Moved the CoolCare project from Google Colab into a structured VS Code project with separate Python files.

**2. Environment and API Security**

- Created a virtual environment named `coolcare_env`.
- Stored the Groq API key in `.env`.
- Used `python-dotenv` and `load_dotenv()` to load credentials.
- Added `.env` and the virtual environment to `.gitignore`.

**3. Agent Hand-off**

Separated the workflow into Sales & Support and Operations to maintain different responsibilities and permissions.

**4. Pydantic Validation**

Created an `Order` model to validate customer information before approval.

Fields include:
- Customer name
- 10-digit mobile number
- Area
- Order type (sale or service)
- AC model or service item
- Quantity
- Date

Invalid requests are rejected before reaching the owner.

**5. Shared State Management**

Implemented `CoolCareState` using `TypedDict`.

The state contains:
- `message`
- `order`
- `approved`
- `reply`

The agents communicate through this shared state.

**6. Price Calculation and CSV Storage**

- Created a `MENU` dictionary containing AC models and service prices.
- Implemented `save_order()` to store approved orders in `data/orders.csv`.
- Calculated order totals using Python instead of relying on the LLM.

**7. Checkpoints and Thread ID**

Used `InMemorySaver` to save graph state during execution.

Each customer request gets a unique `thread_id`, allowing the same workflow to resume after owner approval.

**8. Human-in-the-Loop Approval**

Used `interrupt()` to pause the graph and request owner approval.

The owner can approve or reject the draft order through the terminal.

**9. Graph Resumption**

Used `Command(resume=...)` to continue the paused graph with the owner's decision.

- Yes / Y → Approved
- No / Other response → Rejected

**10. Conditional Graph Routing**

Implemented four graph nodes:

- `sales` – Prepares and validates the order.
- `owner_approval` – Requests owner approval.
- `operations` – Saves the approved order and generates confirmation.
- `decline` – Generates a rejection response.

Graph workflow:

```text
START
  |
 SALES
  |
OWNER APPROVAL
  |
  ├── YES → OPERATIONS → END
  |
  └── NO  → DECLINE → END
```

**11. Safety Rule**

The graph ensures that the Operations node can only execute after owner approval.

Therefore, orders cannot be saved without the owner's permission.

**12. Testing and Validation**

Tested the following scenarios:

- Approved service booking.
- Rejected customer order.
- AC sale with multiple quantities.
- Invalid product request.
- Invalid mobile number.
- Correct price calculation.
- CSV storage after approval.

---

### Execution Steps

1. Create the CoolCare project folder in VS Code.
2. Create and activate the virtual environment.
3. Install the required dependencies.

```bash
pip install -r requirements.txt
```

4. Add the Groq API key to the `.env` file.
5. Create `app.py`, `graph.py`, and `tools.py`.
6. Implement the Pydantic Order model and shared state.
7. Create the sales, owner approval, operations, and decline nodes.
8. Configure conditional graph routing.
9. Compile the graph using `InMemorySaver`.
10. Run the application.

```bash
python app.py
```

---

### Project Outcome

Successfully migrated CoolCare from Google Colab to a structured VS Code project.

Implemented a human-in-the-loop approval workflow where:

- Sales & Support prepares a validated customer order.
- The owner reviews and approves or rejects it.
- Operations saves only approved orders.
- Customers receive confirmation after successful approval.

This implementation demonstrates agent hand-offs, structured validation, checkpoints, graph interruption, graph resumption, and workflow-level safety.

---

### Limitations

- Missing customer details are not automatically collected through follow-up questions.
- Day 6 intent routing, tools, and knowledge base are not yet integrated.
- InMemorySaver does not retain state after the application stops.
- Orders are stored in a local CSV file instead of Google Sheets.
- Owner approval currently happens through the terminal.
- Online payments and technician scheduling are not implemented.
