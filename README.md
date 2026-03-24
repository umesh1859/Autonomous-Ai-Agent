Autonomous Multi-Step AI Agent

An AI agent that accepts a natural language task, breaks it into steps,
executes each step using the right tool, and handles failures automatically.

---

## Problem Statement 3

**Task:** Design an agent capable of executing multi-step tasks with reasoning and tool usage.
**Use Case:** "Book meeting and notify team"
**APIs:** Calendar (mock), Notification System

---

## Project Structure

autonomous-agent/
├── tools/
│ ├── __init__.py
│ ├── calendar_api.py
│ ├── notifier.py
│ └── directory.py
├── agent.py
├── main.py
├── state_manager.py
├── requirements.txt
└── README.md

---

## Setup & Run

### 1. Clone the repository
git clone https://github.com/YOUR-USERNAME/autonomous-ai-agent.git
cd autonomous-ai-agent

### 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate # Windows
source venv/bin/activate # Mac/Linux

### 3. Install dependencies
pip install -r requirements.txt

### 4. Run
python main.py

---

## How It Works

1. User gives a natural language task
2. Agent decomposes it into ordered steps
3. Each step calls the right tool/API
4. Failed steps retry automatically (exponential backoff)
5. Final report is returned with all outputs

---

## Sample Output

TASK: Book a meeting with the team for tomorrow at 2pm and notify everyone

[STEP 1] Check Availability... ✔
[STEP 2] Create Meeting... ✔
[STEP 3] Get Team Contacts... ✔
[STEP 4] Send Notifications... ✔

STATUS: completed | 4/4 steps succeeded

---

## Tech Stack

- Python 3.11
- FastAPI
- Mock REST APIs (Calendar, Notifier, Directory)