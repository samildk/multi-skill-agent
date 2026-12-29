import os
from functools import lru_cache

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


@lru_cache
def get_llm() -> ChatOpenAI:
    load_dotenv()
    return ChatOpenAI(
        model=os.environ["MODEL_NAME"],
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://openrouter.ai/api/v1",
        temperature=0,
        max_retries=5,
        timeout=60,
    )