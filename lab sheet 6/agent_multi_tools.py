import os
import glob
import platform
import subprocess
import time
from datetime import datetime
import psutil
import pyautogui
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from langchain_ollama import ChatOllama

# Tool 1: Calculator
@tool
def calculate_math(expression: str) -> str:
    """Calculates mathematical expressions like '25 * 4' or '100 / 5'."""
    try:
        clean = expression.replace("x", "*").replace(" ", "")
        ans = eval(clean, {"__builtins__": None}, {})
        return f"Calculation result: {ans}"
    except Exception as e:
        return f"Error: {e}"

# Tool 2: Date and Time
@tool
def get_current_datetime() -> str:
    """Retrieves the current date, time, and day of the week."""
    now = datetime.now()
    return now.strftime("Date: %Y-%m-%d, Time: %H:%M:%S (%A)")

# Tool 3: Notepad Writer
@tool
def open_notepad_and_write(text: str) -> str:
    """Opens Windows Notepad and types the provided text into it."""
    subprocess.Popen("notepad.exe")
    time.sleep(1.0)
    pyautogui.write(text, interval=0.05)
    return f"Opened Notepad and typed: '{text}'"

# Tool 4: File Search
@tool
def search_files(directory: str, extension_or_name: str) -> str:
    """Searches for files matching a name or extension in a specified directory.
    Example directory: 'D:\\MSC AI' or '.'
    """
    if not os.path.exists(directory):
        return f"Directory '{directory}' does not exist."
    pattern = os.path.join(directory, f"*{extension_or_name}*")
    matches = glob.glob(pattern)
    if not matches:
        return f"No files matching '{extension_or_name}' found in '{directory}'."
    return f"Found {len(matches)} files:\n" + "\n".join(matches[:10])

# Tool 5: File Creation
@tool
def create_text_file(directory: str, filename: str, content: str) -> str:
    """Creates a text file with user-provided content in the specified directory."""
    os.makedirs(directory, exist_ok=True)
    filepath = os.path.join(directory, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Successfully created file at: {filepath} with content: '{content}'"

# Tool 6: System Information
@tool
def get_system_specs() -> str:
    """Retrieves operating system details, processor info, CPU cores, and RAM."""
    ram_gb = round(psutil.virtual_memory().total / (1024 ** 3), 2)
    return (
        f"OS: {platform.system()} {platform.release()} ({platform.version()})\n"
        f"Processor: {platform.processor()}\n"
        f"CPU Cores: {psutil.cpu_count(logical=True)}\n"
        f"Total RAM: {ram_gb} GB"
    )

# Setup Agent
tools = [
    calculate_math,
    get_current_datetime,
    open_notepad_and_write,
    search_files,
    create_text_file,
    get_system_specs
]
tool_map = {t.name: t for t in tools}
llm = ChatOllama(model="llama3.2:3b", temperature=0).bind_tools(tools)

def run_test_query(query: str):
    print(f"\n==========================================")
    print(f"User: {query}")
    messages = [
        SystemMessage(content=(
            "You are an intelligent desktop assistant with access to system tools. "
            "Always pick the appropriate tool to fulfill the user's request. "
            "Provide the file directory accurately if specified."
        )),
        HumanMessage(content=query)
    ]
    response = llm.invoke(messages)
    if response.tool_calls:
        for call in response.tool_calls:
            t_name = call["name"]
            t_args = call["args"]
            print(f"[TOOL INVOKED] {t_name} with {t_args}")
            res = tool_map[t_name].invoke(t_args)
            print(f"[TOOL RESULT] {res}")
            messages.append(response)
            messages.append(ToolMessage(content=str(res), tool_call_id=call["id"]))
        final = llm.invoke(messages)
        print(f"Agent: {final.content}")
    else:
        print(f"Agent: {response.content}")

if __name__ == "__main__":
    # The 6 required test queries from Page 2 of the Lab Sheet:
    test_queries = [
        "Calculate 25 * 4",
        "What is the date today?",
        "Open Notepad and write Hello Students",
        "Find all PDF files in .",  # or D:\\MSC AI
        "Create a file called test.txt in . with Hello World",
        "Show my computer specifications"
    ]
    for q in test_queries:
        run_test_query(q)
        