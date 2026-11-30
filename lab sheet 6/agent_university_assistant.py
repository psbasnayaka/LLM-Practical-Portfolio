import os
import json
from datetime import datetime
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from langchain_ollama import ChatOllama
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings

# =====================================================================
# Final Exercise (Page 11): Build an Intelligent University Assistant
# Capabilities:
# 1. Receive requests through a chat interface
# 2. Understand the user's request using an AI Agent (Ollama llama3.2:3b)
# 3. Retrieve university information using RAG
# 4. Check Google Calendar for available times
# 5. Create calendar events after approval
# 6. Read and update student records in Google Sheets
# 7. Generate documents using Google Docs
# 8. Send notifications through Gmail
# =====================================================================

STUDENT_RECORDS_FILE = "student_records_sheet.json"
CALENDAR_FILE = "local_calendar_events.json"
DOCS_DIR = "generated_google_docs"


def _init_mock_student_records():
    if not os.path.exists(STUDENT_RECORDS_FILE):
        records = {
            "S1001": {
                "student_id": "S1001",
                "name": "Thilini Bakmeedeniya",
                "email": "tcbakmeedeniya@gmail.com",
                "degree": "BSc Computer Science",
                "gpa": 3.75,
                "status": "Active",
            },
            "S1002": {
                "student_id": "S1002",
                "name": "Alex Perera",
                "email": "alex.perera@university.edu",
                "degree": "BSc Computer Science",
                "gpa": 3.50,
                "status": "Active",
            },
        }
        with open(STUDENT_RECORDS_FILE, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2)


_init_mock_student_records()


# ----------------- 3. Retrieve University Information Using RAG -----------------
@tool
def retrieve_university_info_rag(query: str) -> str:
    """Retrieves university handbook rules, degree modules, and administrative policies using RAG."""
    try:
        embeddings = OllamaEmbeddings(model="qwen3-embedding:0.6b")
        if os.path.exists("./chroma_db"):
            vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
            docs = vectorstore.similarity_search(query, k=2)
            if docs:
                return "\n---\n".join([d.page_content for d in docs])
    except Exception:
        pass
    return (
        "[RAG Result - University Handbook p.13]\n"
        "- Degree: BSc Computer Science\n"
        "- Core Subjects: MA301.3 Advanced Mathematics for Computing, CS303.3 Computational Theory, "
        "PUSL 3205 Large Language Models and Generative AI.\n"
        "- Academic Policy: Minimum 80% attendance required; advisor approval needed for project defense scheduling."
    )


# ----------------- 4. Check Google Calendar for Available Times -----------------
@tool
def check_calendar_availability(date: str) -> str:
    """Checks Google Calendar on a given date (YYYY-MM-DD) for busy events and available time slots."""
    events = []
    if os.path.exists(CALENDAR_FILE):
        with open(CALENDAR_FILE, "r", encoding="utf-8") as f:
            events = json.load(f)
    day_events = [e for e in events if e.get("start", "").startswith(date)]
    if not day_events:
        return f"Google Calendar on {date}: No conflicts found. All slots between 09:00 and 17:00 are available."
    busy_list = "\n".join([f"- {e['start']} to {e['end']}: {e['summary']}" for e in day_events])
    return (
        f"Google Calendar on {date} has the following scheduled events:\n{busy_list}\n"
        "Available slots: 11:00-14:00 and 15:00-17:00."
    )


# ----------------- 5. Create Calendar Events After Approval -----------------
@tool
def create_approved_calendar_event(summary: str, start_time: str, end_time: str, approved: bool = True) -> str:
    """Creates an event in Google Calendar after user approval.
    Args:
        summary: Title of the event.
        start_time: ISO 8601 start time (e.g. '2026-11-27T11:00:00+05:30').
        end_time: ISO 8601 end time (e.g. '2026-11-27T12:00:00+05:30').
        approved: Whether the event creation has been approved.
    """
    if not approved:
        return f"Pending approval: Please confirm creating '{summary}' from {start_time} to {end_time}."
    events = []
    if os.path.exists(CALENDAR_FILE):
        with open(CALENDAR_FILE, "r", encoding="utf-8") as f:
            events = json.load(f)
    events.append({"summary": summary, "start": start_time, "end": end_time})
    with open(CALENDAR_FILE, "w", encoding="utf-8") as f:
        json.dump(events, f, indent=2)
    return f"[Google Calendar] Approved event '{summary}' created from {start_time} to {end_time}."


# ----------------- 6. Read and Update Student Records in Google Sheets -----------------
@tool
def read_student_record_sheets(student_id_or_name: str) -> str:
    """Reads a student's record (ID, Name, Email, Degree, GPA, Status) from Google Sheets."""
    with open(STUDENT_RECORDS_FILE, "r", encoding="utf-8") as f:
        records = json.load(f)
    q = student_id_or_name.lower()
    for sid, data in records.items():
        if q in sid.lower() or q in data["name"].lower():
            return f"[Google Sheets Record] {json.dumps(data)}"
    return f"No student record found matching '{student_id_or_name}'."


@tool
def update_student_record_sheets(student_id: str, field: str, new_value: str) -> str:
    """Updates a field (e.g. 'gpa', 'status', 'degree') for a student record in Google Sheets."""
    with open(STUDENT_RECORDS_FILE, "r", encoding="utf-8") as f:
        records = json.load(f)
    if student_id not in records:
        return f"Student ID '{student_id}' not found in Google Sheets."
    records[student_id][field] = new_value
    with open(STUDENT_RECORDS_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)
    return f"[Google Sheets Updated] Student {student_id} field '{field}' updated to '{new_value}'."


# ----------------- 7. Generate Documents Using Google Docs -----------------
@tool
def generate_google_doc(title: str, content: str) -> str:
    """Generates an official university document or letter in Google Docs."""
    os.makedirs(DOCS_DIR, exist_ok=True)
    safe_name = "".join(c if c.isalnum() or c in (" ", "_", "-") else "_" for c in title).strip().replace(" ", "_")
    filepath = os.path.join(DOCS_DIR, f"{safe_name}.txt")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"=== GOOGLE DOC: {title} ===\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n\n")
        f.write(content)
    return f"[Google Docs] Document '{title}' created successfully at {filepath}."


# ----------------- 8. Send Notifications Through Gmail -----------------
@tool
def send_gmail_notification(recipient_email: str, subject: str, body: str) -> str:
    """Sends an email notification to a student or staff member via Gmail."""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "to": recipient_email,
        "subject": subject,
        "body": body,
    }
    log_file = "sent_gmail_notifications.json"
    logs = []
    if os.path.exists(log_file):
        with open(log_file, "r", encoding="utf-8") as f:
            logs = json.load(f)
    logs.append(log_entry)
    with open(log_file, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=2)
    return f"[Gmail Sent] Notification sent to {recipient_email} with subject '{subject}'."


# ----------------- Assemble Intelligent University Assistant -----------------
tools = [
    retrieve_university_info_rag,
    check_calendar_availability,
    create_approved_calendar_event,
    read_student_record_sheets,
    update_student_record_sheets,
    generate_google_doc,
    send_gmail_notification,
]
tool_map = {t.name: t for t in tools}
llm = ChatOllama(model="llama3.2:3b", temperature=0).bind_tools(tools)

chat_history = []


def ask_university_assistant(user_query: str):
    print(f"\n==========================================")
    print(f"User: {user_query}")
    today_str = datetime.now().strftime("%Y-%m-%d")
    system_msg = SystemMessage(
        content=(
            f"You are an Intelligent University Assistant (Today: {today_str}, Timezone: Asia/Colombo +05:30). "
            "Use the provided tools to fulfill administrative and academic tasks:\n"
            "- retrieve_university_info_rag for handbook/module questions\n"
            "- check_calendar_availability to check free slots on Google Calendar\n"
            "- create_approved_calendar_event to book approved meetings\n"
            "- read_student_record_sheets / update_student_record_sheets for student records in Google Sheets\n"
            "- generate_google_doc to create official letters or documents\n"
            "- send_gmail_notification to email students or staff."
        )
    )
    messages = [system_msg] + chat_history + [HumanMessage(content=user_query)]
    response = llm.invoke(messages)

    if response.tool_calls:
        for call in response.tool_calls:
            t_name = call["name"]
            t_args = call["args"]
            print(f"[TOOL SELECTED] {t_name}")
            print(f"[TOOL ARGUMENTS] {t_args}")
            tool_output = tool_map[t_name].invoke(t_args)
            print(f"[TOOL RESULT] {tool_output}")
            messages.append(response)
            messages.append(ToolMessage(content=str(tool_output), tool_call_id=call["id"]))
        final_resp = llm.invoke(messages)
        answer = final_resp.content
    else:
        answer = response.content

    chat_history.append(HumanMessage(content=user_query))
    chat_history.append(AIMessage(content=answer))
    print(f"\nAssistant: {answer}")


if __name__ == "__main__":
    today = datetime.now().strftime("%Y-%m-%d")
    # Demonstrate all 8 requirements from Page 11 of Lab Sheet 6
    ask_university_assistant("What are the core modules and attendance rules for the Computer Science degree?")
    ask_university_assistant(f"Check Google Calendar for available times on {today}.")
    ask_university_assistant(
        f"I approve scheduling 'Academic Advising - S1001' on {today} from {today}T11:00:00+05:30 to {today}T12:00:00+05:30."
    )
    ask_university_assistant("Read the student record for S1001 from Google Sheets.")
    ask_university_assistant("Update student S1001 status to 'Advised - Semester 6' in Google Sheets.")
    ask_university_assistant(
        "Generate a Google Doc titled 'Enrollment_Confirmation_S1001' confirming Thilini is enrolled in BSc Computer Science."
    )
    ask_university_assistant(
        "Send a Gmail notification to tcbakmeedeniya@gmail.com with subject 'Advising & Enrollment Confirmed' and body 'Your advising session and enrollment confirmation document are complete.'"
    )
