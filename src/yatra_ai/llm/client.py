
import logging

from openai import AsyncOpenAI

logger = logging.getLogger(__name__)


def create_llm_client() -> AsyncOpenAI:
    """
    Create an asynchronous OpenAI client.

    API credentials are loaded from environment variables
    by the SDK.
    """

    return AsyncOpenAI(
        timeout=30.0,
        max_retries=2,
    )


async def generate_text(
    client: AsyncOpenAI,
    model: str,
    instructions: str,
    user_input: str,
) -> str:
    """
    Send an input to an LLM and return generated text.
    """

    response = await client.responses.create(
        model=model,
        instructions=instructions,
        input=user_input,
    )

    logger.info(
        "LLM request completed. request_id=%s",
        response._request_id,
    )

    return response.output_text
