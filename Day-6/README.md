# Day 6 – Workflows, Planning and LangGraph

## Project Overview

Sweet Crumbs Router is an AI-powered bakery customer assistant built using LangChain, Groq and LangGraph.

It classifies customer messages into three categories: Order, FAQ and Other. Based on the detected intent, it routes the message to the appropriate agent or response node.

## Learning Objectives

- Understand the difference between AI workflows and agents.
- Learn basic agent planning techniques: Chain-of-Thought, ReAct and Plan-and-Execute.
- Build a message router using Python conditional statements.
- Understand LangGraph state, nodes and edges.
- Implement conditional edges to route messages based on detected intent.
- Visualize a LangGraph workflow.
- Use streaming to observe graph execution step by step.
- Integrate AI agents into a structured workflow.

## Technologies Used

- Python
- LangChain
- LangGraph
- Groq LLM
- Pydantic
- Google Colab

## System Workflow

1. Receive a customer message.
2. Classify the message using an LLM.
3. Identify the customer intent.
4. Route the message using conditional edges.
5. Generate a response through the appropriate agent.

```mermaid
flowchart TD
    A([Start]) --> B[Customer Message]
    B --> C[Intent Classifier]
    C --> D{Detected Intent}
    D -->|FAQ| E[FAQ Agent]
    D -->|Order| F[Order Agent]
    D -->|Other| G[Other Response]
    E --> H([End])
    F --> H
    G --> H
```

## Intent Categories

| Intent | Description |
| ------ | --------------------------------------------------- |
| Order  | Customers who want to purchase or book cakes        |
| FAQ    | Questions about prices, timings and bakery policies |
| Other  | Greetings and unrelated messages                    |

## AI Agents

### FAQ Agent

Handles bakery-related questions using the following tools:

- `search_faq`
- `get_price`
- `is_open`

### Order Agent

Handles cake booking requests using:

- `get_price`
- `log_order`

The Order Agent collects the customer's name, cake item, quantity and pickup date before processing an order.

## State Management

The workflow uses a `TypedDict` named `BakeryState` containing:

- `message` – Customer input.
- `intent` – Classified customer intent.
- `reply` – Generated response.

The intent classifier uses Python's `Literal` type with three possible values: `order`, `faq` and `other`.

## Testing

The workflow is tested using different customer messages to verify all three routing paths:

| Customer Message | Expected Route |
|---|---|
| Do you deliver to my area? | FAQ |
| I'm Ravi, book 2 eggless plum cakes for 24 Dec | Order |
| Good morning! | Other |
| Is the plum cake nut-free? | FAQ |

The graph uses `stream_mode="updates"` to display execution steps and monitor message routing.

## Key Features

- Structured intent classification.
- Multiple focused AI agents.
- Conditional routing using LangGraph.
- State management using TypedDict.
- Workflow visualization.
- Streaming execution updates.

## Installation

Install the required dependencies:

```bash
pip install langchain langchain-groq langgraph
```

Configure your Groq API key using Google Colab Secrets.

Run the notebook cells in order to initialize the LLM, create agents, compile the graph, visualize the workflow and test customer messages.

## Future Improvements

- Integrate a ChromaDB-based FAQ knowledge base.
- Add conversation memory using a LangGraph checkpointer.
- Implement owner approval before confirming orders.
- Integrate a database for order management.
- Develop a customer-facing web interface.
