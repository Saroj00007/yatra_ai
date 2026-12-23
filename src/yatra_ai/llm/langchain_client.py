import os

from langchain_openai import ChatOpenAI


async def create_chat_model() -> ChatOpenAI:
    model_name = os.getenv("OPENAI_MODEL")

    if not model_name:
        raise ValueError("OPENAI_MODEL is not configured.")

    model = ChatOpenAI(
        model=model_name,
        timeout=30,
        max_retries=2,
    )

    return model