from langchain_core.output_parsers import StrOutputParser

from yatra_ai.llm.langchain_client import create_chat_model
from yatra_ai.prompts.travel import TRAVEL_PROMPT


async def create_travel_chain():
    model = await  create_chat_model()

    output_parser = StrOutputParser()

    travel_chain = (
        TRAVEL_PROMPT
        | model
        | output_parser
    )

    return travel_chain