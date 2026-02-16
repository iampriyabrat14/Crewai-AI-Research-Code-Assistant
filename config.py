import os
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()

def get_llm(temp=0):
    return LLM(
        model="openai/gpt-oss-120b",
        api_key=os.getenv("GROQ_API_KEY"),
        # base_url="https://api.groq.com/openai/v1",
        temperature=temp
    )
