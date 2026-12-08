

\# Day 04 — Intelligent Agent System



\## Project Overview



Day 04 of the AEGIS 60-Day Agentic AI \& Security Challenge.



This project builds a modular intelligent agent that can understand a user goal, create a plan, select an appropriate tool, execute tasks, observe results, and request human approval before sensitive actions.



\## Architecture



The system contains the following components:



1\. \*\*AgentReasoning\*\* — Processes and interprets the user's goal.

2\. \*\*AgentPlanner\*\* — Breaks goals into structured tasks.

3\. \*\*ToolSelector\*\* — Selects a tool based on task keywords.

4\. \*\*AgentExecutor\*\* — Executes supported tools and enforces execution controls.

5\. \*\*ApprovalManager\*\* — Manages approval requests for sensitive actions.

6\. \*\*ObservationEngine\*\* — Evaluates execution outcomes and determines the next action.

7\. \*\*AEGISAgent\*\* — Coordinates the complete workflow through `main.py`.



\## Agent Workflow



User Goal → Reasoning → Planning → Tool Selection → Execution → Observation → Result



Sensitive actions follow an additional approval workflow:



Sensitive Action → Approval Request → User Decision → Authorization Check → Execution or Block



\## Security Features



\- Sensitive actions require explicit approval.

\- Approval requests expire after a configured period.

\- Approval is checked against the requested action and task.

\- Approval tokens are designed for one-time consumption.

\- Rejected actions are blocked.

\- Unauthorized tools are rejected.

\- Execution limits are enforced.

\- The delete-file tool is a safe demonstration and does not delete actual files.



\## Tools



The current executor includes:



\- Calculator

\- Data analyzer placeholder

\- Research tool placeholder

\- Weather tool placeholder

\- Safe delete-file demonstration



Some tools are placeholders and are not yet connected to real external services.



\## Project Structure



```text

Day-04-Intelligent-Agent-System/

│

├── agent\_reasoning.py

├── agent\_planner.py

├── tool\_selector.py

├── agent\_executor.py

├── observation\_engine.py

├── approval\_manager.py

├── main.py

├── test\_approval\_manager.py

├── test\_executor\_security.py

└── README.md

```



\## How to Run



Open a terminal in this project directory and run:



```bash

python main.py

```



\## Run Tests



Run approval manager tests:



```bash

python -m unittest test\_approval\_manager -v

```



Run executor security tests:



```bash

python -m unittest test\_executor\_security -v

```



Run the complete test suite:



```bash

python -m unittest discover -v

```



\## Test Results



The complete test suite passed:



\*\*18 tests passed — 0 failures.\*\*



Tests cover approval validation, expiration, rejection, replay prevention, task tampering, unauthorized tools, and execution limits.



\## Current Limitations



This is an educational prototype, not a production-ready autonomous system.



\- Approval identity is currently simulated with a local user label.

\- Approval records are stored in memory.

\- Persistent audit logging is not implemented.

\- Concurrency protection is not implemented.

\- Some tools are placeholders.

\- Tool selection currently uses keyword-based rules.



Production deployment will require stronger authentication, persistent storage, durable audit logs, robust authorization policies, and additional security testing.



\## Learning Outcomes



\- Understanding agentic AI architecture.

\- Building modular agent components.

\- Implementing task planning and tool selection.

\- Integrating human-in-the-loop approval.

\- Testing security controls.

\- Orchestrating a multi-component agent system.



\---



\*\*Project:\*\* AEGIS — Intelligent Agent System  

\*\*Challenge:\*\* 60-Day Agentic AI \& Security Challenge  

\*\*Day:\*\* 04



