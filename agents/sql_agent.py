from crewai import Agent
from config import get_llm

def create_sql_agent():
    return Agent(
        role="Senior DuckDB SQL Expert",
        goal="Generate correct SQL strictly using provided schema",
        backstory="You never invent columns. You strictly follow schema.",
        verbose=True,
        allow_delegation=False,
        llm=get_llm(0)
    )
