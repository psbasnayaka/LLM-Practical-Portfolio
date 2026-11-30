# Lab Sheet 6 – Building a Tool-Using AI Agent with Ollama & n8n

**Laboratory Session:** Lab 06 – AI Agents (Building a Tool-Using AI Agent with Ollama)  
**Module:** PUSL3205 – Large Language Models and Generative AI  
**Summary:** Built local tool-calling AI agents using Ollama (`llama3.2:3b`), LangChain, PyAutoGUI desktop automation, SQLite long-term memory, ChromaDB RAG, Google Workspace APIs, and Dockerized n8n workflow automation.

---

## 1. Objective

The purpose of this practical activity is to transform a local Large Language Model (`llama3.2:3b` via Ollama) from a passive text generator into an autonomous, tool-using AI agent. We progressively equip the agent with desktop GUI automation (`pyautogui`), multi-tool system utilities, persistent short-term and long-term memory (`SQLite`), domain knowledge retrieval (`ChromaDB` RAG with `qwen3-embedding:0.6b`), external API integration (`Google Calendar`), and low-code visual workflow orchestration (`n8n` in Docker), culminating in a 7-tool **Intelligent University Assistant**.

| Lab Sheet Requirement | File in This Folder |
| :--- | :--- |
| **Lab Instructions & Reference Diagrams** | [`Lab sheet 6.pdf`](./Lab%20sheet%206.pdf), [`screenshots/`](./screenshots/) |
| **Part A – Building a Calculator Agent:** Open Windows Calculator via `pyautogui` and calculate math expressions (`7*4`) | [`agent_calc.py`](./agent_calc.py) |
| **Exercise – Expand with Multiple Tools:** Bind and test 6 desktop tools (Calculator, Date & Time, Notepad, File Search, File Creation, System Specs) | [`agent_multi_tools.py`](./agent_multi_tools.py) |
| **Part B – Give your AI Agent Memory:** Short-term conversation context + long-term SQLite memory (`student_memory.db`) | [`agent_memory_rag.py`](./agent_memory_rag.py) |
| **Part C – RAG Powered AI Agent:** Combine Calculator, SQLite Memory Search, and University Knowledge Base RAG search (`ChromaDB`) | [`agent_memory_rag.py`](./agent_memory_rag.py) |
| **Part D – Build with More Tools (Google Calendar):** OAuth 2.0 / local fallback to check today's schedule and create calendar events | [`agent_google_calendar.py`](./agent_google_calendar.py) |
| **Part E – n8n Local Workflow Automation:** Run n8n in Docker (`http://localhost:5678/`) connected to Ollama (`host.docker.internal:11434`), Simple Memory, and Google Calendar | [`start_n8n.ps1`](./start_n8n.ps1), [`part_e_n8n_calendar_workflow.json`](./part_e_n8n_calendar_workflow.json) |
| **Final Exercise – Intelligent University Assistant:** End-to-end assistant supporting RAG lookup, Google Calendar availability & booking, Google Sheets student records, Google Docs generation, and Gmail notifications | [`agent_university_assistant.py`](./agent_university_assistant.py), [`exercise_university_assistant_n8n_workflow.json`](./exercise_university_assistant_n8n_workflow.json) |

---

## 2. Tasks and Implementation

### Step 1: Built a Desktop Calculator Agent (Part A – [`agent_calc.py`](./agent_calc.py))
- Initialized `ChatOllama(model="llama3.2:3b", temperature=0)` and bound a custom `@tool` (`open_calculator`) that launches `calc.exe` via `subprocess.Popen`, types the math expression using `pyautogui.write(..., interval=0.1)`, presses `enter`, and returns the verified result.

### Step 2: Expanded the Agent with 6 Desktop & System Tools (Exercise – [`agent_multi_tools.py`](./agent_multi_tools.py))
- Created and bound six structured tools (`calculate_math`, `get_current_datetime`, `open_notepad_and_write`, `search_files`, `create_text_file`, `get_system_specs`) to `ChatOllama(model="llama3.2:3b", temperature=0)` and executed all 6 required test queries from Page 2 of the lab brief.

### Step 3: Added SQLite Long-Term Memory and University RAG Search (Parts B & C – [`agent_memory_rag.py`](./agent_memory_rag.py))
- Built a stateful student assistant combining short-term conversation history (`chat_history`), long-term SQLite persistence (`student_memory.db` with `save_student_memory` and `search_student_memory`), a RAG knowledge base tool (`search_university_knowledge` using `OllamaEmbeddings(model="qwen3-embedding:0.6b")` and ChromaDB), and `calculate_math`.

### Step 4: Integrated Google Calendar Schedule Check & Event Creation (Part D – [`agent_google_calendar.py`](./agent_google_calendar.py))
- Configured Google Calendar OAuth 2.0 (`SCOPES = ["https://www.googleapis.com/auth/calendar"]`) with an automatic local JSON fallback (`local_calendar_events.json`) so the agent runs both online with Google Cloud credentials and offline out-of-the-box. Bound `check_today_schedule` and `create_calendar_event` (`Asia/Colombo` `+05:30` timezone).

### Step 5: Automated the Local LLM & Google Calendar Agent in n8n (Part E – [`start_n8n.ps1`](./start_n8n.ps1) & [`part_e_n8n_calendar_workflow.json`](./part_e_n8n_calendar_workflow.json))
- Created a PowerShell launcher ([`start_n8n.ps1`](./start_n8n.ps1)) that provisions the `n8n_data` Docker volume and runs `docker.n8n.io/n8nio/n8n` on port `5678`. Exported [`part_e_n8n_calendar_workflow.json`](./part_e_n8n_calendar_workflow.json) connecting a Chat Trigger, AI Agent node, Ollama Chat Model (`http://host.docker.internal:11434`), Simple Memory (`contextWindowLength: 10`), and Google Calendar tools (`$fromAI(...)`).

### Step 6: Built the Intelligent University Assistant (Final Exercise – [`agent_university_assistant.py`](./agent_university_assistant.py) & [`exercise_university_assistant_n8n_workflow.json`](./exercise_university_assistant_n8n_workflow.json))
- Implemented all 8 requirements from Page 11 in both a runnable Python agent and an importable n8n workflow with 7 specialized tools (`retrieve_university_info_rag`, `check_calendar_availability`, `create_approved_calendar_event`, `read_student_record_sheets`, `update_student_record_sheets`, `generate_google_doc`, `send_gmail_notification`).

---

## 3. Results and Evidence

- **Visual Reference & Workflow Diagrams:** Stored in [`screenshots/`](./screenshots/) (25 workflow and execution diagrams).
- **Summary of Verified Agent Outputs Across All Lab Parts:**

| Agent Script / Part | Test Prompt Executed | Tool Selected by `llama3.2:3b` | Verified Execution Output |
| :--- | :--- | :--- | :--- |
| **Part A (`agent_calc.py`)** | `"perform 7*4"` | `open_calculator({'expression': '7*4'})` | Launched Windows Calculator, typed `7*4`, returned: `Successfully calculated 7*4 = 28 via Windows Calculator.` |
| **Part A Ex (`agent_multi_tools.py`)** | 1. `"Calculate 25 * 4"`<br>2. `"What is the date today?"`<br>3. `"Open Notepad and write Hello Students"`<br>4. `"Find all PDF files in ."`<br>5. `"Create a file called test.txt in . with Hello World"`<br>6. `"Show my computer specifications"` | 1. `calculate_math`<br>2. `get_current_datetime`<br>3. `open_notepad_and_write`<br>4. `search_files`<br>5. `create_text_file`<br>6. `get_system_specs` | 1. `Calculation result: 100`<br>2. Returned current system date & day<br>3. Opened `notepad.exe` & typed `'Hello Students'`<br>4. Found `.\Lab sheet 6.pdf`<br>5. Created `./test.txt` with `'Hello World'`<br>6. Logged Windows OS, CPU cores, and RAM |
| **Parts B & C (`agent_memory_rag.py`)** | 1. `"My name is Alex and I study Computer Science."`<br>2. `"What is my name?"`<br>3. `"What are the main subjects in the Computer Science degree program?"` | 1. `save_student_memory`<br>2. `search_student_memory`<br>3. `search_university_knowledge` | 1. `[SAVED TO SQLITE] student_name = Alex`<br>2. Recalled `Alex` from `student_memory.db`<br>3. Retrieved `MA301.3 Advanced Mathematics` & `CS303.3 Computational Theory` from ChromaDB |
| **Part D (`agent_google_calendar.py`)** | `"Create a new calendar event called 'AI Lab Review' today from 16:00 to 17:00."` | `create_calendar_event` | `Successfully created calendar event 'AI Lab Review' from <YYYY-MM-DD>T16:00:00+05:30 to <YYYY-MM-DD>T17:00:00+05:30 (TimeZone: Asia/Colombo).` |
| **Final Exercise (`agent_university_assistant.py`)** | 7-step academic advising workflow for Student `S1001` (*Thilini Bakmeedeniya*) | All 7 tools invoked sequentially | Checked handbook (`80%` attendance policy), verified free slot (`11:00–12:00`), booked advising event, updated Google Sheets status to `'Advised - Semester 6'`, generated confirmation Doc, and sent Gmail notification. |

---

## 4. Observations

1. **Importance of Explicit Docstrings & Type Hints for Tool Calling:** With a compact 3B-parameter local model (`llama3.2:3b`), tool-selection accuracy depends heavily on clear Python function signatures, Pydantic/type annotations (`str`, `int`), and concise `@tool` docstrings explaining *when* to invoke each tool. Setting `temperature = 0` ensured deterministic JSON argument generation.
2. **Short-Term Context vs. Long-Term SQLite Memory:** In Part B, keeping recent messages in an in-memory list (`chat_history`) handled immediate follow-up pronouns, while persisting structured key-value facts in `student_memory.db` (`SQLite`) allowed the agent to recall student identities across separate script runs without overflowing the LLM's context window.
3. **Docker-to-Host Networking in n8n:** When running `n8n` inside a Docker container (Part E), pointing the Ollama node to `localhost:11434` fails because `localhost` resolves to the container itself. Using `http://host.docker.internal:11434` bridged the containerized n8n agent to the Windows host Ollama server seamlessly.

---

## 5. Learning Outcomes

- **Autonomous Tool & Function Calling:** Mastered defining and binding custom `@tool` functions to local LLMs (`ChatOllama.bind_tools`) and executing multi-step tool-call feedback loops.
- **Stateful Agent Memory & Agentic RAG:** Learned how to combine conversational buffer memory, persistent relational storage (`SQLite`), and vector similarity search (`ChromaDB`) inside a single reasoning agent.
- **Enterprise API & Low-Code Workflow Orchestration:** Gained practical experience integrating Google Workspace APIs (Calendar, Sheets, Docs, Gmail) and designing visual multi-tool AI agent workflows in **Dockerized n8n**.

---

## 6. Folder Structure & How to Run

```text
lab sheet 6/
├── screenshots/                                         # 25 workflow and execution diagrams
├── extracted_images/                                    # Reference diagrams from Lab sheet 6.pdf
├── Lab sheet 6.pdf                                      # Official PUSL3205 Lab Sheet 6 instructions PDF
├── README.md                                            # Lab documentation
├── agent_calc.py                                        # Part A: Desktop Calculator AI Agent
├── agent_multi_tools.py                                 # Exercise: Multi-tool desktop agent (6 tools)
├── agent_memory_rag.py                                  # Parts B & C: SQLite memory + ChromaDB RAG agent
├── agent_google_calendar.py                             # Part D: Google Calendar scheduling agent
├── agent_university_assistant.py                        # Final Exercise: 7-tool Intelligent University Assistant
├── start_n8n.ps1                                        # Part E: PowerShell script to launch n8n in Docker
├── part_e_n8n_calendar_workflow.json                    # Part E: n8n workflow for Ollama + Google Calendar
└── exercise_university_assistant_n8n_workflow.json      # Final Exercise: n8n workflow for University Assistant
```

```powershell
cd "lab sheet 6"
..\.venv\Scripts\Activate.ps1
python agent_calc.py
python agent_multi_tools.py
python agent_memory_rag.py
python agent_google_calendar.py
python agent_university_assistant.py
```
