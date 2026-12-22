import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(model: str = "openai/gpt-oss-120b", temperature: float = 0.3) -> ChatGroq:
    """Return a configured ChatGroq chat model instance."""
    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")
    return ChatGroq(model=model, temperature=temperature)