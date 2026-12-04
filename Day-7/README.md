Day 7: VS Code, hand-offs and owner approval

CoolCare – AI-Powered AC Sales and Service Assistant

CoolCare is an AI assistant for an AC sales and service business. A customer sends a message (buy an AC, book a service, gas refill, installation or repair). The system prepares a draft order, asks the owner to approve it, and only then saves and confirms it.

Business rule: Nothing is saved or confirmed until the owner says yes.

What I built on Day 7
Moved the project from Colab to VS Code: a real folder with its own virtual environment (coolcare_env), a .env file for secrets and a .gitignore.
Split the work into two roles
Sales & Support: talks to the customer and prepares a checked draft order.
Operations: saves approved orders and sends the confirmation.
Added the owner's approval between them using LangGraph interrupt() and Command(resume=...).
Used checkpoints (InMemorySaver + thread_id) so the graph can pause, wait for the owner, and continue.
The approval graph
START → sales → owner_approval ──yes──→ operations → END
                      │
                      └────no────→ decline → END

The only path to operations goes through owner_approval, so the safety rule is part of the graph's shape and not just a prompt instruction.

Hand-off through the state

Agents do not talk directly. They pass data through a shared state:

Key	Written by	Meaning
message	customer	The original request
order	Sales & Support	Checked draft: name, phone, area, kind, item, qty, date, total
approved	owner approval	True / False
reply	Operations or decline	Final message to the customer

The order is validated with Pydantic (valid 10-digit phone, sale or service, item must be on the price list, qty ≥ 1), so a bad request like "3 heaters for Friday" is stopped before the owner is ever asked.

Project structure
TASKS/
├── .vscode/
├── coolcare_env/        # virtual environment (not uploaded to Git)
├── data/                # orders.csv is created here
├── tests/
│   └── tests.csv        # test messages
├── .env                 # GROQ_API_KEY=...  (secret, never uploaded)
├── .gitignore
├── app.py               # run this: python app.py
├── graph.py             # Order model, state, nodes, approval graph
├── tools.py             # llm, MENU (prices), save_order
└── requirements.txt
Setup
powershell
# 1. Create and activate the virtual environment (once)
python -m venv coolcare_env
coolcare_env\Scripts\activate          # Windows
# source coolcare_env/bin/activate     # Mac / Linux

# 2. Install libraries
pip install -r requirements.txt

# 3. Add your key to .env (one line, no quotes)
GROQ_API_KEY=your_real_key_here

# 4. Run
python app.py

.gitignore must contain:

.env
coolcare_env/
.vscode/
__pycache__/
data/chroma/
credentials.json
How to test it (like the owner)
#	Customer message	Owner answer	Expected result
1	I'm Ravi, 9876543210, Gandepalle. Book a general service on 24 Dec	yes	Confirmation, new row in data/orders.csv (Rs 600)
2	Suresh 9123456780 Kakinada, 2 x 1.5 ton split AC delivered 30 Dec	no	Polite decline, file unchanged
3	3 heaters for Friday	not asked	Error message: Pydantic stops it before the owner
4	Ravi, phone 12345, service on Monday	not asked	Error message: invalid phone
Break it on purpose (Day 7 exercise)

Move save_order(o) above interrupt() in owner_approval, approve one order, and count the rows in data/orders.csv.

What happens: on resume, a node runs again from its first line, so the order is saved before approval and then saved again, giving duplicate rows. This is why saving lives in its own node (operations) after the interrupt.

Key ideas
Idea	One line
Colab → VS Code	A real folder, a terminal, a .env file
Virtual environment	Each project gets its own libraries
Splitting agents	Split for different tools, rules, permissions or a human in between
Hand-off	One node writes a checked key, the next reads it
Checkpoint	State saved after every step, found by thread_id
Human in the loop	Approve money, customer messages and anything hard to undo
interrupt() / resume	Pause with a question, continue with Command(resume=...)
Approval graph	No path to saving except through approval
