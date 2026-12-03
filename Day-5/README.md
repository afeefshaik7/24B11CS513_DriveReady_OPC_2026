# Day 5 – Retrieval-Augmented Generation (RAG), ChromaDB and Conversation Memory

## Project: CoolCare – AI-Powered AC Sales and Service Assistant

### Overview

CoolCare is an AI-powered assistant designed to help customers with air conditioner sales and service-related queries. It uses Large Language Models (LLMs) through the Groq API and the LangChain framework to understand customer requirements and provide relevant assistance.

Day 5 focuses on implementing Retrieval-Augmented Generation (RAG) using ChromaDB to store and retrieve AC-related knowledge. It also introduces LangGraph's InMemorySaver for managing conversation memory using unique customer thread IDs.

The system integrates the knowledge retrieval tool with the existing CoolCare AI agent, allowing it to answer questions about AC selection, energy efficiency, installation, maintenance, troubleshooting, warranty information, and service policies.

### Day 5 Learning Objectives

- Understanding Retrieval-Augmented Generation (RAG).
- Understanding vector databases and their applications.
- Integrating ChromaDB with Python.
- Creating and managing knowledge collections.
- Storing AC-related information as knowledge chunks.
- Understanding semantic search and similarity-based retrieval.
- Retrieving relevant information using ChromaDB queries.
- Creating custom knowledge retrieval tools using LangChain.
- Integrating RAG with LangChain AI agents.
- Understanding LangGraph conversation memory.
- Implementing conversation checkpoints using InMemorySaver.
- Managing separate customer conversations using unique thread IDs.
- Testing chatbot memory and knowledge retrieval.
- Handling questions for which the knowledge base does not contain relevant information.

### Technologies Used

- Python
- Groq API
- GPT-OSS-20B
- LangChain
- LangChain-Groq
- LangGraph
- ChromaDB
- Vector Database
- Retrieval-Augmented Generation (RAG)
- InMemorySaver
- Google Colab
- OpenTelemetry (imported as part of the learning environment)

### CoolCare Knowledge Base

Created a predefined knowledge base containing AC-related information.

| Knowledge Category | Description |
|---|---|
| AC Types | Information about Split ACs and Window ACs. |
| AC Selection | Factors to consider when choosing an AC based on room requirements. |
| Inverter AC | Information about inverter technology and electricity consumption. |
| Star Rating | Information about BEE star ratings and energy efficiency. |
| Split AC | Features and installation requirements of Split ACs. |
| Window AC | Features and installation requirements of Window ACs. |
| Installation | Important considerations during AC installation. |
| Installation Cost | Information about confirming installation charges. |
| Service Booking | Information about requesting AC installation and service. |
| Service Area | PIN-code-based service availability. |
| AC Troubleshooting | Guidance for cooling problems, water leakage, and unusual noise. |
| Gas Refilling | Information about refrigerant inspection and refilling. |
| Maintenance | Regular AC maintenance and cleaning information. |
| Warranty | Information about checking manufacturer warranty terms. |
| Pricing | Instructions for retrieving actual product prices. |
| Enquiry Management | Customer information collection and enquiry confirmation. |

### Key Concepts Implemented

**1. ChromaDB Integration**

Integrated ChromaDB as a vector database to store and retrieve CoolCare's AC-related knowledge.

Created a collection named `coolcare_knowledge` to manage the knowledge base.

Used the ChromaDB client to create or retrieve the existing collection and store knowledge using the `upsert()` operation.

**2. Knowledge Chunking**

Organized CoolCare business information into individual knowledge chunks.

Each knowledge category is assigned a unique identifier, and its corresponding information is stored as a document.

This makes the information easier to organize and retrieve based on customer questions.

**3. Vector Search and Semantic Retrieval**

Implemented semantic search using ChromaDB's `query()` function.

The system compares the customer's question with the stored knowledge and retrieves the three most relevant information chunks.

For example:

Customer Question: How can I reduce AC electricity consumption?

The system searches the knowledge base and retrieves relevant information about inverter AC technology and energy efficiency.

**4. Custom Knowledge Retrieval Tool**

Implemented a custom LangChain tool named `search_coolcare_knowledge()` using the `@tool` decorator.

The tool accepts a customer question, searches the ChromaDB knowledge collection, and returns the three most relevant information documents along with their distance scores.

If no documents are returned, the tool provides a message asking the customer to check with CoolCare.

**5. Retrieval-Augmented Generation (RAG)**

Implemented the RAG approach by combining the stored knowledge base with the language model.

The process includes:

- Storing AC-related information in ChromaDB.
- Receiving a customer question.
- Searching for relevant knowledge.
- Retrieving the most relevant information chunks.
- Providing retrieved information to the AI agent through a custom tool.
- Generating a response using the language model.

This helps the assistant provide answers based on the available CoolCare knowledge rather than depending only on the model's general knowledge.

**6. LangGraph Conversation Memory**

Integrated LangGraph's `InMemorySaver` to manage conversation checkpoints.

Used the memory object while creating the CoolCare agent to maintain conversation state across multiple interactions.

**7. Customer-Specific Conversation Management**

Implemented separate conversation memory using unique thread IDs.

Each customer receives a different thread ID, allowing the system to maintain separate conversation contexts.

For example:

- Customer 1: `customer_001`
- Customer 2: `customer_002`
- Customer 3: `customer_003`

This prevents different customer conversations from sharing the same conversation thread.

**8. AI Agent Integration**

Integrated the new knowledge retrieval tool with the existing CoolCare AI agent.

The agent uses four tools:

- `search_ac_catalogue`: Searches actual AC product details and prices.
- `check_service_area`: Checks service availability using PIN codes.
- `log_customer_enquiry`: Saves customer enquiries after confirmation.
- `search_coolcare_knowledge`: Retrieves relevant AC-related information from ChromaDB.

The agent selects the appropriate tool depending on the customer's question.

**9. System Prompt Engineering**

Created a dedicated system prompt defining the CoolCare assistant's responsibilities and tool usage rules.

The assistant is instructed to:

- Use the AC catalogue tool for actual product information and prices.
- Check service availability using customer PIN codes.
- Retrieve AC-related knowledge using the knowledge search tool.
- Save customer enquiries only after confirmation.
- Never invent prices, warranty terms, or service availability.
- Ask for missing customer details before saving enquiries.
- Provide appropriate responses when information is unavailable.
- Respond clearly and professionally.

**10. Customer Conversation Testing**

Tested the chatbot using different customer interactions.

The demonstrations include:

- Asking for an energy-efficient Split AC.
- Asking follow-up questions about AC selection.
- Reporting water leakage problems.
- Checking whether the chatbot remembers a customer's previous AC preference.
- Asking an unrelated refrigerator repair question to test the assistant's response when the requested information is outside the CoolCare knowledge base.

**11. Knowledge Retrieval Testing**

Tested the `search_coolcare_knowledge()` tool using predefined questions related to:

- AC selection.
- Electricity consumption.
- Water leakage.
- AC installation.
- Warranty conditions.

The system retrieves relevant knowledge documents for each question.

### Project Outcome

Successfully enhanced the CoolCare AI-powered sales and service assistant by implementing Retrieval-Augmented Generation (RAG) using ChromaDB and conversation memory using LangGraph's InMemorySaver.

The system stores AC-related business knowledge in a vector database and retrieves relevant information based on customer questions.

The integration of the knowledge retrieval tool with the existing LangChain AI agent allows CoolCare to answer questions about AC selection, energy efficiency, troubleshooting, installation, maintenance, and warranty information.

The system also maintains separate conversation contexts for different customers using unique thread IDs.

### Execution

The code was developed and executed using Python and Google Colab.

1. Imported ChromaDB, LangGraph memory, and other required libraries.
2. Created the CoolCare knowledge base using Python dictionaries.
3. Organized the knowledge into individual chunks with unique identifiers.
4. Created the ChromaDB collection named `coolcare_knowledge`.
5. Stored the knowledge documents using the `upsert()` operation.
6. Tested semantic knowledge retrieval using customer questions.
7. Implemented the `search_coolcare_knowledge()` tool.
8. Created the CoolCare system prompt with knowledge retrieval instructions.
9. Initialized LangGraph's InMemorySaver for conversation memory.
10. Integrated the knowledge retrieval tool with the existing CoolCare AI agent.
11. Implemented customer-specific conversation management using unique thread IDs.
12. Tested separate customer interactions and follow-up questions.
13. Tested knowledge retrieval using predefined AC-related questions.

### Limitations

- The knowledge base contains predefined AC-related information and must be updated when business information changes.
- ChromaDB uses the default client configuration, so the stored knowledge is not configured for permanent disk persistence.
- LangGraph's InMemorySaver maintains conversation checkpoints in memory and does not provide permanent storage after the program environment is restarted.
- Conversation memory is maintained separately for each thread ID.
- The knowledge retrieval function returns the three closest results without applying a relevance-distance threshold.
- The system depends on the accuracy and completeness of the stored knowledge.
- Actual technician availability and appointment booking are not integrated.
- OpenTelemetry is imported but not configured for active monitoring or tracing in this implementation.
