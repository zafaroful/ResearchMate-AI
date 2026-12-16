"""Application settings loaded from the project .env or process environment."""

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
DATABASE_PATH = BASE_DIR / os.getenv("DATABASE_PATH", "research_memory.db")
MAX_RESEARCH_RETRIES = int(os.getenv("MAX_RESEARCH_RETRIES", "2"))
if MAX_RESEARCH_RETRIES < 0:
    raise ValueError("MAX_RESEARCH_RETRIES must be non-negative.")


def get_llm() -> ChatOpenAI:
    """Create a chat client using credentials from the environment."""
    if not os.getenv("OPENAI_API_KEY", "").strip():
        raise ValueError("OpenAI API key is missing. Check your .env file.")

    # ChatOpenAI reads the key directly. Request retries are separate from research retries.
    return ChatOpenAI(
        model=OPENAI_MODEL,
        temperature=0,
        timeout=30,
        max_retries=2,
    )
