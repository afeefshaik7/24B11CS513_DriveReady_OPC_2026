# Day 4 – LangChain Agents, Tool Integration and Customer Enquiry Management

## Project: CoolCare – AI-Powered AC Sales and Service Assistant

### Overview

CoolCare is an AI-powered assistant designed to help customers with air conditioner sales and service-related queries. It uses Large Language Models (LLMs) through the Groq API and the LangChain framework to understand customer requirements and provide relevant assistance.

Day 4 focuses on developing an AI agent capable of interacting with external tools and managing customer enquiries. Google Sheets is integrated to store AC product details, service area information, and customer enquiries. Pydantic is used for structured data validation, while LangChain tools allow the agent to search the AC catalogue, check service availability, and save customer enquiries.

### Day 4 Learning Objectives

- Understanding AI agents and their working principles.
- Integrating LangChain Agents with the Groq API.
- Creating custom tools using the LangChain `@tool` decorator.
- Connecting Python applications with Google Sheets.
- Managing AC product catalogue information.
- Checking service availability using customer PIN codes.
- Understanding structured data extraction using Pydantic.
- Implementing data validation using Pydantic models.
- Collecting and managing customer enquiry details.
- Generating unique enquiry IDs.
- Storing customer enquiries with timestamps.
- Implementing customer confirmation before saving enquiries.
- Maintaining conversational history using AI agents.

### Technologies Used

- Python
- LangChain
- LangChain-Groq
- Groq API
- GPT-OSS-20B
- Google Sheets API
- Google Colab
- Gspread
- Pydantic
- LangChain Agents
- Google Authentication
- JSON

### CoolCare Business Information

CoolCare provides AC sales, installation enquiries, maintenance, and repair assistance.

The system manages the following business information:

| Google Sheets Worksheet | Purpose |
|---|---|
| AC_Catalogue | Stores AC brands, models, types, capacities, prices, stock, and features. |
| Service_Areas | Stores PIN codes and service availability information. |
| Customer_Enquiries | Stores customer details and their sales, service, and installation requests. |

### Key Concepts Implemented

**1. LangChain and Groq API Integration**

Integrated the LangChain framework with the Groq API using the `ChatGroq` class. Configured the GPT-OSS-20B model with a temperature value of 0.2 and a maximum of three retries to generate customer responses.

**2. Google Sheets Integration**

Connected the Python application with Google Sheets using the Gspread library and Google authentication.

Created and managed a Google Spreadsheet named `CoolCare Operations` with three worksheets:

- AC_Catalogue
- Service_Areas
- Customer_Enquiries

Configured worksheet headers to organize product, service coverage, and customer enquiry information.

**3. Pydantic Data Validation**

Implemented Pydantic models to validate customer information before storing enquiries.

The `CustomerEnquiry` model validates:
- Customer Name
- Phone Number
- Six-digit PIN Code
- Enquiry Type
- AC Type
- Customer Requirement
- Brand and Model
- Preferred Date

Used validation rules such as minimum text length, regular expressions, and predefined allowed values to ensure that customer details follow the expected format.

**4. AC Catalogue Search Tool**

Implemented the `search_ac_catalogue()` function using the LangChain `@tool` decorator.

This tool searches the Google Sheets AC catalogue based on:
- AC Type
- Maximum Budget

It retrieves matching AC product details, including brand, model, capacity, price, stock availability, and features.

The tool helps customers find suitable AC models based on their requirements and budget.

**5. Service Area Checking Tool**

Implemented the `check_service_area()` function to verify whether CoolCare provides service in a customer's PIN code.

The tool:
- Validates the six-digit PIN code.
- Searches the Service_Areas worksheet.
- Checks the recorded service availability.
- Returns the available, unavailable, or unconfirmed service coverage status.

**6. Customer Enquiry Management Tool**

Implemented the `log_customer_enquiry()` function to store customer sales, service, and installation enquiries in Google Sheets.

The function collects customer information and verifies that the customer has explicitly confirmed the enquiry details before saving.

It also:
- Validates customer information using Pydantic.
- Generates a unique enquiry ID.
- Records the current date and time using the Asia/Kolkata timezone.
- Stores enquiry details in the Customer_Enquiries worksheet.
- Assigns the status as Pending CoolCare staff confirmation.

The system does not treat a saved enquiry as a confirmed appointment.

**7. Structured Output Using Pydantic**

Implemented the `EnquiryDraft` model to extract customer information in a structured format using the LLM's `with_structured_output()` method.

The extracted information includes:
- Customer Name
- Phone Number
- PIN Code
- Enquiry Type
- AC Type
- Brand and Model
- Customer Requirement
- Preferred Date

The system also identifies missing mandatory information using a list of required fields.

**8. AI Agent Development**

Implemented an AI agent using LangChain's `create_agent()` function.

Integrated three custom tools into the agent:

- `search_ac_catalogue`
- `check_service_area`
- `log_customer_enquiry`

The agent uses the system prompt to understand customer requirements, decide when to use the available tools, collect missing information, and provide appropriate responses.

**9. System Prompt Engineering**

Created a detailed system prompt defining the CoolCare AI assistant's responsibilities and business rules.

The assistant is instructed to:

- Use the AC catalogue tool for actual product details and prices.
- Never invent product brands, prices, stock, or specifications.
- Ask customers about room size and budget when recommending ACs.
- Check service coverage using the customer's PIN code.
- Collect the required customer details for sales and service enquiries.
- Ask for missing information one question at a time.
- Summarize enquiry details and obtain customer confirmation before saving.
- Never claim an appointment is booked or a technician is dispatched.
- Inform customers that saved enquiries are pending staff confirmation.
- Avoid inventing installation and repair charges.
- Avoid giving instructions involving electrical wiring.

**10. Conversational History and Interactive Chatbot**

Implemented a `chat()` function to manage customer conversations with the AI agent.

Maintained conversation history using a Python list and passed previous messages to the agent for context.

The chatbot accepts customer questions continuously, processes requests through the AI agent and its available tools, and displays responses until the customer enters `exit` or `quit`.

### Project Outcome

Successfully developed an advanced AI-powered AC sales and service assistant using LangChain Agents, the Groq API, Google Sheets, and Pydantic.

The implementation demonstrates how an AI agent can interact with external tools to search AC products, check service coverage, validate customer information, and store customer enquiries.

The system also supports structured information extraction, customer confirmation before saving enquiries, unique enquiry identification, and conversational history management.

### Execution

The code was developed and executed using Google Colab.

1. Installed the required LangChain, LangChain-Groq, Gspread, and Pydantic packages.
2. Retrieved the Groq API key securely from Google Colab Secrets.
3. Initialized the ChatGroq model using GPT-OSS-20B.
4. Authenticated the Google account to access Google Sheets.
5. Connected to or created the CoolCare Operations spreadsheet.
6. Created the AC_Catalogue, Service_Areas, and Customer_Enquiries worksheets.
7. Implemented Pydantic models for customer data validation.
8. Developed tools for catalogue searching and service area checking.
9. Implemented customer enquiry logging with explicit confirmation.
10. Created structured customer information extraction using Pydantic.
11. Integrated the tools with a LangChain AI agent.
12. Implemented conversational history and the interactive chatbot.
13. Tested AC product searches and service-related customer requests.

### Limitations

- AC catalogue information must be entered into Google Sheets before product searches can return matching models.
- Service area information must be maintained in the Service_Areas worksheet.
- Customer enquiries are stored with a pending staff confirmation status.
- Actual appointment booking and technician dispatch are not implemented.
- Online payments are not integrated.
- Product stock and service coverage depend on the accuracy of the information stored in Google Sheets.
- Conversation history is maintained in program memory and is not permanently stored as chat history.
