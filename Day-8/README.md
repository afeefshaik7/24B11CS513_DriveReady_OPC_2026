# Day 8 – Multi-Agent Team with Supervisor and Logging

**Project:** CoolCare – AI-Powered AC Sales and Service Assistant

## Overview
CoolCare is an AI-powered assistant that handles air conditioner sales and service-related requests. It uses the Groq API, LangChain and LangGraph to coordinate multiple AI agents.

Day 8 focuses on building a multi-agent team consisting of Marketing, Sales & Support, and Operations, managed by a Supervisor.

**Main business rule:** No order is saved or confirmed until the owner approves it.

## Key Features
- **Marketing Agent:** Creates promotional posts for the owner to review.
- **Sales & Support Agent:** Answers customer questions, recommends AC models and collects order details.
- **Operations Agent:** Saves approved orders and generates invoices.
- **Supervisor:** Decides which agent should work next.
- **Owner Approval:** Pauses the workflow until the owner approves or rejects an order.
- **Shared State:** Allows agents to exchange information through a common state.
- **Logging:** Records agent decisions and actions while masking phone numbers and protecting API keys.

## Technologies Used
- Python
- VS Code
- Groq API (GPT-OSS-20B)
- LangChain and LangGraph
- Pydantic
- ChromaDB
- TypedDict
- Python Logging
- CSV Storage
- python-dotenv

## Project Structure
```text
CoolCare/
│
├── app.py
├── team.py
├── agents.py
├── tools.py
├── requirements.txt
├── .env
├── .gitignore
├── team.log
│
├── data/
│   ├── orders.csv
│   └── chroma/
│
└── tests/
    └── tests.csv
```

## Workflow
1. The customer sends a message.
2. The Supervisor selects the appropriate agent.
3. Sales & Support collects the required order details.
4. The Owner receives the order for approval.
5. If approved, Operations saves the order and generates an invoice.
6. If rejected, the order is not saved.

## Important Concepts Implemented
- Multi-agent architecture
- Agent role cards
- Shared-state management
- Supervisor pattern
- Structured output using Pydantic and Literal
- Conditional routing with LangGraph
- Owner approval using `interrupt()` and `Command(resume=...)`
- Recursion limit and error handling
- Logging and phone-number masking

## How to Run

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Add your Groq API key to the `.env` file:

```env
GROQ_API_KEY=your_api_key
```

Run the application:

```bash
python app.py
```

## Testing
Tested the application with:
- Customer greetings and general questions.
- AC sales and service enquiries.
- Complete service booking requests.
- Owner approval and rejection.
- Marketing post requests.
- Logging and recursion-limit handling.

## Limitations
- Customers must provide all required order details.
- Conversation history is not maintained between separate messages.
- Product prices, PIN codes and FAQ data are sample data.
- Approved orders are stored locally in a CSV file.
- Owner approval is handled through the terminal.
- Payment processing and technician scheduling are not implemented.

## Project Outcome
Successfully developed a multi-agent AI workforce for CoolCare. The system coordinates Marketing, Sales & Support, and Operations through a Supervisor, while ensuring that **orders are saved only after owner approval**.
