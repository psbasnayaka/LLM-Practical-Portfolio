import subprocess
import time
import pyautogui
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from langchain_ollama import ChatOllama

# 1. Define the Desktop Calculator Tool
@tool
def open_calculator(expression: str) -> str:
    """Opens Windows Calculator, inputs a math expression, and calculates the result.
    Pass an expression like '25*4' or '7*4'.
    """
    print(f"\n[EXECUTING] Opening Windows Calculator for expression: {expression}...")
    try:
        # Launch Windows Calculator
        subprocess.Popen("calc.exe")
        time.sleep(1.2)  # Wait for calculator window to open

        # Type the expression and press enter
        # Replace multiplication and division with keyboard symbols
        clean_expr = expression.replace(" ", "").replace("x", "*")
        pyautogui.write(clean_expr, interval=0.1)
        pyautogui.press("enter")
        time.sleep(0.5)

        # Calculate result in Python as a verifiable return value
        result = eval(clean_expr, {"__builtins__": None}, {})
        print(f"[SUCCESS] Expression '{expression}' entered into Calculator. Result: {result}")
        return f"Successfully calculated {expression} = {result} via Windows Calculator."
    except Exception as e:
        return f"Error executing calculator: {str(e)}"

# 2. Initialize LLM and Bind Tool
llm = ChatOllama(model="llama3.2:3b", temperature=0)
tools = [open_calculator]
llm_with_tools = llm.bind_tools(tools)
tool_map = {t.name: t for t in tools}

# 3. Agent Execution Loop
def run_agent(query: str):
    print(f"\nYou: {query}")
    messages = [
        SystemMessage(content=(
            "You are a helpful desktop assistant. When the user asks to calculate or "
            "perform any math calculation, you MUST call the open_calculator tool. "
            "Never compute the answer directly yourself. Pass the math expression to the tool."
        )),
        HumanMessage(content=query)
    ]

    response = llm_with_tools.invoke(messages)

    if response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            print(f"[TOOL SELECTED] {tool_name}")
            print(f"[TOOL ARGUMENTS] {tool_args}")

            selected_tool = tool_map[tool_name]
            tool_output = selected_tool.invoke(tool_args)
            print(f"[TOOL RESULT] {tool_output}")

            messages.append(response)
            messages.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call["id"]))

        final_response = llm_with_tools.invoke(messages)
        print(f"\nAgent: {final_response.content}")
    else:
        print(f"\nAgent: {response.content}")

if __name__ == "__main__":
    run_agent("perform 7*4")