# Day 1 – Introduction to LLMs and First API Call

## Project: CoolCare – AI-Powered AC Sales and Service Assistant

### Overview
CoolCare is an AI-powered assistant designed to help customers with air conditioner sales and service-related queries. It uses Large Language Models (LLMs) through the Groq API to provide customer support based on predefined business information.

### Day 1 Learning Objectives
- Understanding how Large Language Models (LLMs) work.
- Connecting to an LLM using an API.
- Initializing OpenAI-compatible and Groq clients.
- Understanding system prompts and user prompts.
- Experimenting with temperature settings.
- Understanding the limitations of LLM memory.
- Identifying and preventing hallucinations.
- Introduction to Prompt Guard for prompt security.

### Technologies Used
- Python
- Groq API
- OpenAI Python SDK
- Groq Python SDK
- GPT-OSS-20B
- Llama Prompt Guard 2

### CoolCare Business Information

| Service / Product | Price |
|---|---:|
| 1-Ton Inverter Split AC | ₹28,000 |
| 1.5-Ton Inverter Split AC | ₹34,000 |
| Basic AC Inspection | ₹299 |
| AC Filter Cleaning | ₹499 |
| General AC Servicing | ₹899 |

CoolCare provides Split AC and Window AC sales. Service visits require appointments.

### Key Concepts Implemented

**1. First API Call**

Connected to the Groq API using the OpenAI-compatible client and generated responses using the GPT-OSS-20B model.

**2. System Prompt**

Defined CoolCare's business information, assistant behavior, response rules, and output format.

**3. Temperature Experiment**

Tested different temperature values to observe how they influence the creativity and variation of LLM responses.

**4. No-Memory Demonstration**

Tested whether the assistant could remember a customer's name across separate API calls without conversation history.

**5. Hallucination Testing**

Checked whether the assistant would generate unsupported information, such as free installation and a 10-year warranty.

**6. Prompt Guard**

Introduced Llama Prompt Guard to examine a prompt containing instructions that attempt to override the original assistant instructions.

### Project Outcome
Successfully created a basic AI-powered AC sales and service assistant that responds to customer queries using predefined business information and demonstrates essential LLM concepts, API integration, hallucination testing, memory limitations, and prompt security.

### Execution
The code was developed and executed using Google Colab with the Groq API key securely stored in Colab Secrets.
