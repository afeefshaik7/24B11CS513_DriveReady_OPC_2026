# Day 2 – Prompt Engineering, JSON Extraction and Building the Chatbot

## Project: CoolCare – AI-Powered AC Sales and Service Assistant

### Overview

CoolCare is an AI-powered assistant designed to help customers with air conditioner sales and service-related queries. It uses Large Language Models (LLMs) through the Groq API to understand customer messages and provide relevant responses based on predefined business information.

Day 2 focuses on implementing advanced prompt engineering techniques, customer message classification, structured information extraction, conversation history management, and building an interactive AC sales and service chatbot using Python.

### Day 2 Learning Objectives

- Understanding and implementing few-shot prompting.
- Classifying customer messages into different categories.
- Extracting customer and service details using JSON.
- Understanding conversation history and memory management.
- Learning Python dictionaries and JSON operations.
- Implementing functions with type hints.
- Understanding and implementing decorators.
- Learning exception handling using try-except blocks.
- Calculating product and service prices using predefined catalogue information.
- Developing an interactive AI-powered chatbot.

### Technologies Used

- Python
- Groq API
- OpenAI Python SDK
- GPT-OSS-20B
- JSON
- Python Dictionaries
- Google Colab

### CoolCare Business Information

| Service / Product | Price |
|---|---:|
| 1-Ton Inverter Split AC | ₹28,000 |
| 1.5-Ton Inverter Split AC | ₹34,000 |
| Basic AC Inspection | ₹299 |
| AC Filter Cleaning | ₹499 |
| General AC Servicing | ₹899 |

CoolCare provides AC product sales and services. Customers can enquire about AC products, request maintenance services, and report AC-related problems. Service visits require appointments.

### Key Concepts Implemented

**1. Few-Shot Prompting and Message Classification**

Implemented a message classification function using few-shot prompting. Provided example customer messages and their corresponding categories to classify new messages into three categories: Sales, Service, and Complaint.

**2. JSON Extraction**

Implemented a function to extract customer information from natural-language messages and convert it into a structured JSON object.

The extracted details include:
- Customer Name
- Request Type
- AC Type
- Preferred Date
- Issue Description

**3. Conversation Memory and History Management**

Implemented conversation history using Python lists and dictionaries. Maintained recent customer and assistant messages to provide context during chatbot interactions.

Used history trimming to retain only the latest four conversation turns along with the system prompt.

**4. Dictionaries and JSON Handling**

Used Python dictionaries to store customer order details, product information, and quantities. Implemented operations to access dictionary values, retrieve prices using `get()`, convert dictionaries into JSON strings using `json.dumps()`, and convert JSON strings back into Python dictionaries using `json.loads()`.

**5. Functions and Type Hints**

Created reusable functions to calculate product and service prices based on item names and quantities. Used type hints and optional return types to improve code readability and handling of invalid inputs.

**6. Decorators**

Implemented a custom decorator using `functools.wraps` to display function names and their execution results. Applied the decorator to the price calculation function to demonstrate how decorators can extend existing function behaviour.

**7. Exception Handling**

Implemented try-except blocks to handle API-related errors, including:
- Rate Limit Errors
- Authentication Errors
- API Connection Errors
- General OpenAI API Errors

Provided appropriate error messages to prevent the chatbot from terminating unexpectedly.

**8. System Prompt Engineering**

Created a detailed system prompt defining the CoolCare assistant's role, available products and services, demonstration prices, response rules, and output format.

The chatbot is instructed to:
- Use only predefined business information.
- Never invent product or service prices.
- Never guarantee technician availability.
- Avoid confirming appointments without staff approval.
- Recommend qualified technicians for electrical problems.
- Keep responses under 50 words.
- Respond in the customer's language.

**9. Final Interactive Chatbot**

Developed the final CoolCare AI Sales and Service Assistant by integrating the Groq API, system prompt, and conversation history.

The chatbot continuously accepts customer messages, generates AI-powered responses, maintains recent conversation context, and allows customers to exit the conversation using commands such as `exit`, `bye`, or `quit`.

### Project Outcome

Successfully developed an interactive AI-powered AC sales and service chatbot using Python and the Groq API. The implementation demonstrates few-shot message classification, structured JSON extraction, conversation history management, price calculation, decorators, and exception handling.

The chatbot can respond to customer enquiries using predefined CoolCare business information and maintain recent conversation context throughout the interaction.

### Execution

The code was developed and executed using Google Colab with the Groq API key securely stored in Colab Secrets.

1. Installed the required OpenAI Python package.
2. Configured the Groq API using the OpenAI-compatible client.
3. Retrieved the API key from Google Colab Secrets.
4. Configured the GPT-OSS-20B model.
5. Executed the classification, JSON extraction, price calculation, and decorator demonstrations.
6. Executed the final interactive CoolCare chatbot.
7. Tested customer enquiries and service-related conversations.
