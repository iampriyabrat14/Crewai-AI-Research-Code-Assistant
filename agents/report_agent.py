from crewai import Agent
from config import get_llm

def create_report_agent():
    return Agent(
        role="Executive Report Writer",
        goal="Create professional business summary",
        backstory="Writes concise and executive-ready reports.",
        verbose=True,
        llm=get_llm(0.3)
    )
