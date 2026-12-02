# Day 3 – LangChain, Conversational Memory, Chatbot Testing and AI Agents

## Project: CoolCare – AI-Powered AC Sales and Service Assistant

### Overview

CoolCare is an AI-powered assistant designed to help customers with air conditioner sales and service-related queries. It uses Large Language Models (LLMs) through the Groq API to understand customer questions and provide appropriate responses.

Day 3 focuses on integrating LangChain with the Groq API to build a conversational AI assistant. It introduces prompt templates, conversation history, output parsing, automated chatbot testing, temperature experimentation, and the introduction of AI agents.

### Day 3 Learning Objectives

- Understanding the LangChain framework and its applications.
- Connecting LangChain with the Groq API.
- Initializing the ChatGroq language model.
- Creating structured prompts using ChatPromptTemplate.
- Managing conversation history using MessagesPlaceholder.
- Building LLM chains using the LangChain Expression Language (LCEL).
- Converting model responses into text using StrOutputParser.
- Implementing conversational memory.
- Creating automated chatbot test cases using CSV files.
- Testing chatbot responses using expected keywords.
- Experimenting with different temperature settings.
- Understanding and implementing AI agents using LangChain.

### Technologies Used

- Python
- LangChain
- LangChain-Groq
- Groq API
- GPT-OSS-20B
- ChatGroq
- ChatPromptTemplate
- MessagesPlaceholder
- StrOutputParser
- CSV
- Google Colab

### CoolCare Business Context

CoolCare provides air conditioner sales and servicing assistance, including:

- Split AC and Window AC product enquiries.
- AC installation enquiries.
- AC maintenance and repair requests.
- Technician inspection guidance.
- Customer service assistance.

The assistant follows predefined business rules and avoids providing unsupported prices, warranty details, product availability, or appointment confirmations.

### Key Concepts Implemented

**1. LangChain and Groq API Integration**

Integrated LangChain with the Groq API using the `ChatGroq` class. Configured the GPT-OSS-20B model with a temperature value of 0.3 to generate responses for CoolCare customer enquiries.

**2. System Prompt Engineering**

Created a detailed system prompt defining the CoolCare assistant's role, purpose, and rules.

The assistant is instructed to:
- Avoid inventing product prices, brands, models, and stock availability.
- Avoid inventing installation charges and warranty policies.
- Ask customers about room size and budget when recommending AC products.
- Collect AC type, problem description, and PIN code for service requests.
- Recommend technician inspection when necessary.
- Never claim that an appointment is booked or a technician is dispatched.
- Avoid providing instructions involving electrical wiring.
- Ask questions one at a time.
- Respond politely and professionally in the customer's language.

**3. ChatPromptTemplate**

Used `ChatPromptTemplate` to create a structured conversation template containing three components:

- System message: Defines the assistant's role and rules.
- MessagesPlaceholder: Provides space for previous conversation messages.
- Human message: Accepts the customer's current question.

This helps organize the chatbot's interactions.

**4. LangChain Expression Language (LCEL)**

Created an LLM processing chain using the pipeline operator (`|`).

The chain combines:
- Prompt template
- Language model
- Output parser

This allows customer questions to be processed through a structured sequence to generate responses.

**5. Conversational Memory**

Implemented conversational memory using a Python list named `history`.

The system stores previous human and AI messages and passes them to the prompt template through `MessagesPlaceholder`.

This allows the chatbot to remember previous conversation details during the interaction.

For example:

Customer: My name is Sam. I need an AC for my bedroom.

Customer: What is my name?

The chatbot can use the previous conversation history to answer the second question.

**6. StrOutputParser**

Implemented `StrOutputParser` to convert the language model's response into a simple string format.

This makes it easier to display chatbot responses to customers.

**7. Automated Chatbot Testing**

Implemented a `run_tests()` function to evaluate chatbot responses using predefined questions and expected keywords stored in a CSV file.

The test cases cover:
- Split AC enquiries.
- Window AC inspection.
- AC cooling problems.
- Installation cost enquiries.
- Product brands and models.
- Service area enquiries.
- AC recommendations.
- Technician appointment requests.
- Warranty enquiries.
- AC noise problems.

The function checks whether the expected keyword appears in the chatbot's response and displays PASS or FAIL results along with the overall pass rate.

**8. Temperature Experimentation**

Created a second ChatGroq model with a temperature value of 1.0.

Compared chatbot responses using two temperature settings:

- Temperature 0.3: Lower response variation and more controlled output.
- Temperature 1.0: Greater response variation and creativity.

Executed the chatbot test cases using the higher-temperature model to observe differences in responses and testing results.

**9. AI Agents Using LangChain**

Introduced the LangChain `create_agent()` function to create a CoolCare AI agent.

Configured the agent with:
- GPT-OSS-20B language model.
- CoolCare system prompt.
- Empty tools list.

Invoked the agent with a customer service question about an AC cooling problem to generate an AI-powered response.

### Project Outcome

Successfully developed a conversational CoolCare AI assistant using LangChain and the Groq API.

The implementation demonstrates structured prompt engineering, conversational memory, LLM chaining, output parsing, automated chatbot testing, temperature experimentation, and the introduction of AI agents.

The system can maintain conversation context, respond to customer enquiries, and evaluate chatbot responses against predefined expected keywords.

### Execution

The code was developed using Python and Google Colab.

1. Installed the required LangChain and LangChain-Groq packages.
2. Retrieved the Groq API key from Google Colab Secrets.
3. Initialized the ChatGroq language model using GPT-OSS-20B.
4. Created a structured prompt using ChatPromptTemplate.
5. Integrated conversation history using MessagesPlaceholder.
6. Created the processing chain using the LCEL pipeline.
7. Implemented the `ask_coolcare()` function for customer interaction.
8. Executed conversation memory demonstrations.
9. Created automated chatbot testing using CSV test cases.
10. Experimented with different temperature settings.
11. Created and invoked a LangChain AI agent.

### Limitations

- The chatbot does not have access to a real-time product database.
- Actual technician availability is not integrated.
- Appointment booking is not implemented.
- No external tools are connected to the AI agent.
- Conversation history is stored temporarily in program memory.
- Automated testing checks expected keywords rather than the overall correctness of responses.
