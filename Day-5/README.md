# Day 5 – Memory and RAG | Sweet Crumbs AI Bakery Assistant

## Overview
An AI-powered bakery assistant built using LangChain that remembers customer conversations and retrieves bakery policies using Retrieval-Augmented Generation (RAG).

## Features
- **ChromaDB:** Stores 18 bakery FAQ facts, one fact per document.
- **RAG Search:** Retrieves relevant bakery policies using `search_faq`.
- **Conversation Memory:** Uses LangGraph `InMemorySaver` and separate `thread_id` values for customers.
- **Order Management:** Validates and saves customer orders to Google Sheets.
- **Tools:** Checks cake prices, opening hours and records orders.
- **Fallback Handling:** Avoids making up information and directs unsupported questions to the bakery owner.
- **Testing:** Includes automated response testing with a pass-rate calculation.

## Tech Stack
- Python
- LangChain
- LangGraph
- Groq LLM
- ChromaDB
- Google Sheets API (gspread)
- Pydantic
- Google Colab

## Execution
1. Open the notebook in Google Colab.
2. Add your `GROQ_API_KEY` to Colab Secrets.
3. Run the cells in order.
4. Authorize Google Sheets access when prompted.
5. Test conversation memory, FAQ retrieval and unsupported questions.
6. Run the test suite and record the pass rate.

**Note:** `run_tests()` requires a `tests.csv` file containing test questions and expected keywords.

## Learning Outcomes
- Implemented conversation memory using checkpointers.
- Built a knowledge base using ChromaDB.
- Implemented RAG-based information retrieval.
- Integrated tools, memory and knowledge into a single AI agent.
- Tested fallback behavior for unsupported questions.
