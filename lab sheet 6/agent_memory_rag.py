import sqlite3
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from langchain_ollama import ChatOllama
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings

# ----------------- 1. SQLite Long-Term Memory Setup -----------------
DB_PATH = "student_memory.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS memory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key TEXT UNIQUE,
                value TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

init_db()

@tool
def save_student_memory(key: str, value: str) -> str:
    """Saves a piece of personal user info into long-term database memory.
    Example: key='student_name', value='Alex'
    """
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT OR REPLACE INTO memory (key, value) VALUES (?, ?)", (key, value))
        conn.commit()
    return f"[SAVED TO SQLITE] {key} = {value}"

@tool
def search_student_memory(key_or_query: str) -> str:
    """Retrieves stored information about the student (e.g. name, preferences) from SQLite."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT key, value FROM memory WHERE key LIKE ? OR value LIKE ?", 
                       (f"%{key_or_query}%", f"%{key_or_query}%"))
        rows = cursor.fetchall()
        if not rows:
            return "No matching memories found in database."
        return "\n".join([f"{k}: {v}" for k, v in rows])

# ----------------- 2. RAG Knowledge Base Tool -----------------
@tool
def search_university_knowledge(query: str) -> str:
    """Searches university handbook, degree modules, and policy documents."""
    try:
        # Connect to ChromaDB created in Lab 5 (or mock fallback if uninitialized)
        embeddings = OllamaEmbeddings(model="qwen3-embedding:0.6b")
        vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
        docs = vectorstore.similarity_search(query, k=2)
        if docs:
            return "\n---\n".join([d.page_content for d in docs])
    except Exception:
        pass
    # Fallback response for testing if vector store path is empty
    return "Handbook Course Info: Computer Science Degree modules include MA301.3 Advanced Mathematics for Computing and CS303.3 Computational Theory."

# ----------------- 3. Calculator Tool -----------------
@tool
def calculate_math(expression: str) -> str:
    """Performs mathematical calculations like '25 * 4' or '100 / 5'."""
    try:
        clean = expression.replace("x", "*").replace(" ", "")
        ans = eval(clean, {"__builtins__": None}, {})
        return f"Calculation result: {ans}"
    except Exception as e:
        return f"Error calculating: {e}"

# ----------------- 4. Agent Assembly -----------------
tools = [calculate_math, save_student_memory, search_student_memory, search_university_knowledge]
tool_map = {t.name: t for t in tools}
llm = ChatOllama(model="llama3.2:3b", temperature=0).bind_tools(tools)

# Conversational session loop
chat_history = []

def chat_with_agent(user_input: str):
    print(f"\nYou: {user_input}")
    
    # System instructions guide when to store and retrieve memory
    system_prompt = SystemMessage(content=(
        "You are an Intelligent Student AI Agent. "
        "1. When the user asks a math calculation, call calculate_math. "
        "2. When the user tells you their name or personal fact, call save_student_memory. "
        "3. When asked about user details, call search_student_memory. "
        "4. When asked about university degrees, modules, or rules, call search_university_knowledge."
    ))
    
    messages = [system_prompt] + chat_history + [HumanMessage(content=user_input)]
    response = llm.invoke(messages)

    if response.tool_calls:
        for call in response.tool_calls:
            t_name = call["name"]
            t_args = call["args"]
            print(f"[TOOL SELECTED] {t_name} with {t_args}")
            tool_res = tool_map[t_name].invoke(t_args)
            print(f"[TOOL RESULT] {tool_res}")
            messages.append(response)
            messages.append(ToolMessage(content=str(tool_res), tool_call_id=call["id"]))
        
        final_response = llm.invoke(messages)
        answer = final_response.content
    else:
        answer = response.content

    # Update short-term memory
    chat_history.append(HumanMessage(content=user_input))
    chat_history.append(AIMessage(content=answer))
    print(f"Agent: {answer}")

if __name__ == "__main__":
    # Test conversational memory & RAG queries
    chat_with_agent("My name is Alex and I study Computer Science.")
    chat_with_agent("What is my name?")
    chat_with_agent("What are the main subjects in the Computer Science degree program?")