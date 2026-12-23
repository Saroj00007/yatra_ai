
import asyncio
import logging
import os

from dotenv import load_dotenv

from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)

from yatra_ai.llm.client import (
    create_llm_client,
    generate_text,
)

from yatra_ai.prompts.tourism import TOURISM_ASSISTANT_PROMPT


async def main():
    load_dotenv()

    model = os.getenv("OPENAI_MODEL")

    if not model:
        raise RuntimeError("OPENAI_MODEL is missing.")

    client = create_llm_client()

    try:
        async with client:
            answer = await generate_text(
                client=client,
                model=model,
                instructions=TOURISM_ASSISTANT_PROMPT,
                user_input=(
                    "Suggest three interesting "
                    "destinations in Nepal."
                ),
            )

            print("\nYatraAI:")
            print(answer)

    except AuthenticationError:
        print("Authentication failed. Check your API key.")

    except RateLimitError:
        print("Rate limit or quota error.")

    except APITimeoutError:
        print("The request timed out.")

    except APIConnectionError:
        print("Could not connect to the LLM provider.")

    except APIStatusError as error:
        print("API error:", error.status_code)
        print("Request ID:", error.request_id)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
