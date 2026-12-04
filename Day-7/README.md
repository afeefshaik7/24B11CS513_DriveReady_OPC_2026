Day 7 – VS Code Project Setup, Agent Hand-offs and Owner Approval
Project: CoolCare – AI-Powered AC Sales and Service Assistant

Overview
CoolCare is an AI-powered assistant designed to help customers with air conditioner sales and service-related requests. It uses Large Language Models (LLMs) through the Groq API and the LangChain framework to understand customer messages and prepare orders.

Day 7 focuses on moving the project from Google Colab to a real VS Code project and building the first two-part system with a human approval step. The work is divided into two roles, Sales & Support and Operations, and the owner's approval is placed between them. The graph stops, waits for the owner to say yes or no, and then continues.

The business rule implemented is: nothing is saved or confirmed until the owner says yes.

Day 7 Learning Objectives
Understanding why a real project folder is needed instead of a Colab notebook.
Setting up a VS Code project with a virtual environment, .env file and .gitignore.
Protecting API keys so they are never uploaded to GitHub.
Understanding when one agent should be split into two roles.
Understanding agent hand-off through the shared state.
Using Pydantic to make the hand-off a checked, fixed shape.
Understanding checkpoints, thread_id and InMemorySaver.
Understanding what a human owner must approve.
Pausing a graph using interrupt().
Resuming a paused graph using Command(resume=...).
Building an approval graph with conditional edges.
Placing safety rules in the graph structure instead of only in prompts.
Testing both the approve and reject paths.

Technologies Used
Python
VS Code
Virtual Environment (coolcare_env)
python-dotenv
Groq API
GPT-OSS-20B
LangChain
LangChain-Groq
LangGraph
StateGraph
InMemorySaver (Checkpointer)
interrupt() and Command(resume=...)
Pydantic
TypedDict
CSV storage

CoolCare Roles
The work is split into two roles with the owner between them.

Role	Purpose	Example
Sales & Support	Reads the customer's message and prepares a checked draft order with the total.	I'm Ravi, 9876543210, Gandepalle. Book a gas refill on 24 Dec.
Owner Approval	Pauses the graph and asks the owner to approve or reject the draft.	Approve? Ravi · service · 1 x gas refill · 24 Dec · Rs 2500
Operations	Saves the approved order and sends the confirmation to the customer.	Confirmed, Ravi! Our technician will call before arriving.

Key Concepts Implemented

1. Moving from Google Colab to VS Code
Created a project folder with separate files for tools, graph and the application instead of notebook cells.
Colab Secrets were replaced by a .env file read with load_dotenv(), and !pip install was replaced by a virtual environment and requirements.txt.
The project is run from the terminal using python app.py.

2. Project, Virtual Environment and Secrets
Created a virtual environment named coolcare_env so the project has its own private set of libraries.
Stored the GROQ_API_KEY in the .env file.
Created a .gitignore file so that .env, the virtual environment and credentials are never uploaded to GitHub.

3. Splitting One Agent into Two Roles
Separated Sales & Support from Operations because talking to customers and writing records need different rules and permissions, and because the owner must check in between.

4. Structured Hand-off Using Pydantic
Implemented a Pydantic model named Order to check the draft before it is handed off.
The model contains:
name: Customer's first name.
phone: 10-digit Indian mobile number, checked with a pattern.
area: Area for delivery or technician visit.
kind: sale or service.
item: One of the allowed AC models or services.
qty: Quantity, at least 1.
date: Delivery or visit date.
Invalid requests, such as items that are not in the price list, are stopped before the owner is asked.

5. CoolCare State Management Using TypedDict
Created a CoolCareState class using TypedDict with total=False so keys can be filled in later.
The state contains four fields:
message: Stores the customer's original message.
order: Stores the draft order written by Sales & Support.
approved: Stores the owner's decision.
reply: Stores the final response written by Operations or the decline step.
The hand-off between agents happens through the order key in the shared state.

6. Price List and Order Saving
Created a MENU dictionary containing AC model and service prices.
Implemented save_order() to append approved orders to data/orders.csv, creating the file and header automatically if they do not exist.
The total is calculated by Python from MENU and qty, not by the language model.

7. Checkpoints and Thread ID
Compiled the graph with InMemorySaver so the state is saved after every step.
Each customer request uses its own thread_id, which lets the graph pause and resume the same run.

8. Human in the Loop Using interrupt()
Implemented owner_approval() which calls interrupt() with the question and the draft order.
The graph pauses and returns an __interrupt__ result, which app.py shows to the owner as a one-line summary with a yes or no choice.

9. Resuming with Command(resume=...)
The owner's answer is passed back using graph.invoke(Command(resume=answer), config) with the same config, so the paused run continues.
The answer yes or y sets approved to True. Any other answer sets it to False.

10. Approval Graph Nodes and Conditional Routing
Configured four nodes:
sales: Prepares the draft order and total.
owner_approval: Pauses and records the owner's decision.
operations: Saves the order and writes the confirmation.
decline: Writes a polite reply when the owner says no.
Implemented after_approval() and add_conditional_edges() to route yes to operations and no to decline.
The graph flow is START → sales → owner_approval → operations or decline → END.

11. Safety Rule Built into the Graph
The only path to operations goes through owner_approval, so the rule "no save without approval" is enforced by the graph structure and cannot be skipped by the model.
Saving is done in its own node after the interrupt because code before interrupt() runs again when the graph resumes.

12. Testing and Validation
Tested the approval graph with different customer requests:
An approved service booking, which was saved to data/orders.csv.
A rejected order, where the file did not change.
An AC sale of 2 units, with the total calculated correctly.
An invalid request such as "3 heaters for Friday", which was stopped by the Pydantic check.
An invalid phone number, which was stopped before the owner was asked.
Break it on purpose: moving save_order() above interrupt() causes the order to be saved before approval and saved again on resume, which creates duplicate rows.

Project Outcome
Successfully moved the CoolCare project from Google Colab to a VS Code project with a virtual environment, .env file and .gitignore.

Developed a two-part system in which Sales & Support prepares a checked draft order, the owner approves or rejects it, and Operations saves it only after approval.

The implementation demonstrates hand-off through the shared state, checkpoints, interrupt() and Command(resume=...), and how safety rules can be built into the shape of a graph.

Execution
The code was developed and executed using Python in VS Code.

Created the project folder and the files app.py, graph.py, tools.py, requirements.txt, .env and .gitignore.
Created and activated the virtual environment coolcare_env.
Installed the libraries using pip install -r requirements.txt.
Stored the Groq API key in the .env file.
Defined the MENU price list and save_order() in tools.py.
Defined the Order Pydantic model and CoolCareState in graph.py.
Created the sales, owner_approval, operations and decline nodes.
Configured the conditional edge after owner approval.
Compiled the graph with InMemorySaver.
Ran the application using python app.py.
Tested the approve, reject and invalid-input paths.

Limitations
Sales & Support is a simple extraction step. If details such as phone number or date are missing, the request goes to the error message instead of asking the customer for them.
The Day 6 intent routing, tools and knowledge base are not yet connected to this graph.
InMemorySaver loses saved state when the program stops. A database-backed checkpointer is needed for real deployment.
Approved orders are saved to a local CSV file, not to Google Sheets.
The owner approves through the terminal. Real owner notification, such as Telegram, is not implemented.
Payments and technician scheduling are not implemented.
Marketing is not yet part of the system. A Marketing agent and a supervisor are planned for Day 8.
