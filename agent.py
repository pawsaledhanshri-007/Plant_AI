import os
import sqlite3
import logging
import google.cloud.logging
from dotenv import load_dotenv

from google.adk import Agent
from google.adk.tools.tool_context import ToolContext
from google.adk.tools.langchain_tool import LangchainTool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

# --- Setup Logging and Environment ---
cloud_logging_client = google.cloud.logging.Client()
cloud_logging_client.setup_logging()
load_dotenv()

model_name = os.getenv("MODEL", "gemini-2.5-flash")
DB_FILE = "/tmp/garden_data.db" # Saved to /tmp to fix Cloud Run read-only error

# --- Database Initialization ---
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plant_name TEXT,
            task_description TEXT,
            status TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# --- Custom Tools ---
def add_garden_task(tool_context: ToolContext, plant_name: str, task_description: str) -> dict[str, str]:
    """Stores a new garden management task in the database."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute(
        "INSERT INTO tasks (plant_name, task_description, status) VALUES (?, ?, ?)", 
        (plant_name, task_description, 'pending')
    )
    conn.commit()
    conn.close()
    logging.info(f"Added task: {task_description} for {plant_name}")
    return {"status": "success", "message": f"Task '{task_description}' for {plant_name} saved successfully."}

def list_pending_tasks(tool_context: ToolContext) -> dict[str, list]:
    """Retrieves all pending garden tasks from the database."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT plant_name, task_description FROM tasks WHERE status='pending'")
    tasks = [{"plant": row[0], "task": row[1]} for row in c.fetchall()]
    conn.close()
    return {"pending_tasks": tasks}

# --- Langchain Tool ---
wikipedia_tool = LangchainTool(
    tool=WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
)

# --- Agent Definitions ---

# Sub-Agent 1
research_agent = Agent(
    name="research_agent",
    model=model_name,
    description="The domain expert for researching plant care, origins, and botany.",
    instruction="""
    You are the research specialist. Use the Wikipedia tool to look up detailed 
    information about plants. Always synthesize your findings into a concise summary.
    """,
    tools=[wikipedia_tool]
)

# Sub-Agent 2
task_agent = Agent(
    name="task_agent",
    model=model_name,
    description="The system manager that handles schedules and structured data storage.",
    instruction="""
    You manage the garden database. Use your tools to add tasks or retrieve lists 
    of pending chores when asked.
    """,
    tools=[add_garden_task, list_pending_tasks]
)

# Main Supervisor Agent (Must be named root_agent)
root_agent = Agent(
    name="plant_ai",
    model=model_name,
    description="The primary entry point that coordinates research and task management.",
    instruction="""
    You are the Garden AI Supervisor. Analyze the user's prompt and delegate:
    1. If they ask about a plant, delegate to 'research_agent'.
    2. If they want to schedule a task or check their list, delegate to 'task_agent'.
    3. If they ask for both, coordinate both sub-agents.
    Always provide a friendly final summary.
    """,
    sub_agents=[research_agent, task_agent]
)