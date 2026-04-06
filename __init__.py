from .agent import root_agent, research_agent, task_agent

# Expose these specific agents to the ADK UI dropdown
__all__ = [
    "root_agent", 
    "research_agent", 
    "task_agent"
]