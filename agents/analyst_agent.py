from crewai import Agent
from config import get_llm

def create_analyst_agent():
    return Agent(
        role="Business Analyst",
        goal="Analyze dataset and extract insights",
        backstory="Expert in revenue trends, KPIs, and product analysis.",
        verbose=True,
        llm=get_llm(0.3)
    )
