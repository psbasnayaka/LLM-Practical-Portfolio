import os
import json
from datetime import datetime, timedelta, timezone
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from langchain_ollama import ChatOllama

# Optional Google Calendar API imports (pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib)
try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    GOOGLE_API_AVAILABLE = True
except ImportError:
    GOOGLE_API_AVAILABLE = False

SCOPES = ["https://www.googleapis.com/auth/calendar"]
CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"
MOCK_CALENDAR_FILE = "local_calendar_events.json"


def get_calendar_service():
    """Authenticates with Google Calendar OAuth 2.0 if credentials.json is available."""
    if not GOOGLE_API_AVAILABLE or not os.path.exists(CREDENTIALS_FILE):
        return None

    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, "w", encoding="utf-8") as token:
            token.write(creds.to_json())

    return build("calendar", "v3", credentials=creds)


def _load_local_events():
    if os.path.exists(MOCK_CALENDAR_FILE):
        with open(MOCK_CALENDAR_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    # Seed default events for today so checking schedule works out-of-the-box
    today_str = datetime.now().strftime("%Y-%m-%d")
    default_events = [
        {
            "summary": "PUSL 3205 - LLM & Generative AI Lab Session",
            "start": f"{today_str}T09:00:00+05:30",
            "end": f"{today_str}T11:00:00+05:30",
        },
        {
            "summary": "Project Supervisor Meeting",
            "start": f"{today_str}T14:00:00+05:30",
            "end": f"{today_str}T15:00:00+05:30",
        },
    ]
    with open(MOCK_CALENDAR_FILE, "w", encoding="utf-8") as f:
        json.dump(default_events, f, indent=2)
    return default_events


def _save_local_event(event_obj):
    events = _load_local_events()
    events.append(event_obj)
    with open(MOCK_CALENDAR_FILE, "w", encoding="utf-8") as f:
        json.dump(events, f, indent=2)


# ----------------- Tool 1: Check Today's Schedule -----------------
@tool
def check_today_schedule() -> str:
    """Checks today's schedule and retrieves upcoming events from Google Calendar."""
    service = get_calendar_service()
    now = datetime.now(timezone.utc)
    start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0).isoformat()
    end_of_day = now.replace(hour=23, minute=59, second=59, microsecond=0).isoformat()

    if service:
        print("[EXECUTING] Fetching today's events from Google Calendar API...")
        events_result = (
            service.events()
            .list(
                calendarId="primary",
                timeMin=start_of_day,
                timeMax=end_of_day,
                singleEvents=True,
                orderBy="startTime",
            )
            .execute()
        )
        events = events_result.get("items", [])
        if not events:
            return "No upcoming events found for today in Google Calendar."
        lines = ["Today's Google Calendar Schedule:"]
        for event in events:
            start = event["start"].get("dateTime", event["start"].get("date"))
            lines.append(f"- {start}: {event.get('summary', 'Untitled Event')}")
        return "\n".join(lines)
    else:
        print("[EXECUTING] credentials.json not found; using local simulated Google Calendar store...")
        events = _load_local_events()
        today_prefix = datetime.now().strftime("%Y-%m-%d")
        todays_events = [e for e in events if e["start"].startswith(today_prefix)]
        if not todays_events:
            return "No events scheduled for today."
        lines = [f"Today's Schedule ({today_prefix}):"]
        for e in todays_events:
            lines.append(f"- {e['start']} to {e['end']}: {e['summary']}")
        return "\n".join(lines)


# ----------------- Tool 2: Create New Calendar Event -----------------
@tool
def create_calendar_event(summary: str, start_time: str, end_time: str, description: str = "") -> str:
    """Creates a new event in Google Calendar.
    Args:
        summary: Title or name of the event (e.g., 'Study Group Meeting').
        start_time: ISO 8601 start datetime (e.g., '2026-11-27T16:00:00+05:30').
        end_time: ISO 8601 end datetime (e.g., '2026-11-27T17:00:00+05:30').
        description: Optional description of the event.
    """
    service = get_calendar_service()
    event_body = {
        "summary": summary,
        "description": description,
        "start": {"dateTime": start_time, "timeZone": "Asia/Colombo"},
        "end": {"dateTime": end_time, "timeZone": "Asia/Colombo"},
    }

    if service:
        print(f"[EXECUTING] Creating event '{summary}' in Google Calendar API...")
        created_event = service.events().insert(calendarId="primary", body=event_body).execute()
        return f"Event created successfully in Google Calendar: {created_event.get('htmlLink')}"
    else:
        print(f"[EXECUTING] Creating event '{summary}' in local Google Calendar simulator...")
        _save_local_event(
            {
                "summary": summary,
                "start": start_time,
                "end": end_time,
                "description": description,
            }
        )
        return (
            f"Successfully created calendar event '{summary}' from {start_time} to {end_time} "
            f"(TimeZone: Asia/Colombo)."
        )


# ----------------- Agent Setup -----------------
tools = [check_today_schedule, create_calendar_event]
tool_map = {t.name: t for t in tools}
llm = ChatOllama(model="llama3.2:3b", temperature=0).bind_tools(tools)


def run_calendar_agent(query: str):
    print(f"\n==========================================")
    print(f"You: {query}")
    today_date = datetime.now().strftime("%Y-%m-%d")
    messages = [
        SystemMessage(
            content=(
                f"You are a Google Calendar AI Assistant. Today's date is {today_date} (Timezone: Asia/Colombo, +05:30). "
                "1. When the user asks to check today's schedule or upcoming events, call check_today_schedule. "
                "2. When the user asks to create or schedule an event, call create_calendar_event with ISO 8601 "
                f"timestamps (e.g. '{today_date}T16:00:00+05:30')."
            )
        ),
        HumanMessage(content=query),
    ]

    response = llm.invoke(messages)
    if response.tool_calls:
        for call in response.tool_calls:
            t_name = call["name"]
            t_args = call["args"]
            print(f"[TOOL SELECTED] {t_name}")
            print(f"[TOOL ARGUMENTS] {t_args}")
            res = tool_map[t_name].invoke(t_args)
            print(f"[TOOL RESULT] {res}")
            messages.append(response)
            messages.append(ToolMessage(content=str(res), tool_call_id=call["id"]))
        final = llm.invoke(messages)
        print(f"\nAgent: {final.content}")
    else:
        print(f"\nAgent: {response.content}")


if __name__ == "__main__":
    today_str = datetime.now().strftime("%Y-%m-%d")
    run_calendar_agent("What is on my schedule today?")
    run_calendar_agent(f"Create a new calendar event called 'AI Lab Review' today ({today_str}) from 16:00 to 17:00.")
    run_calendar_agent("Check my today's schedule again.")
