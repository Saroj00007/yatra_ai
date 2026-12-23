import asyncio
import os

from dotenv import load_dotenv

from yatra_ai.llm.client import create_llm_client
from yatra_ai.llm.structured import generate_structured_output
from yatra_ai.prompts.tourism import TOURISM_ASSISTANT_PROMPT
from yatra_ai.schemas.trip import TripItinerary


load_dotenv()


async def main():
    model = os.getenv("OPENAI_MODEL")

    if not model:
        raise ValueError("OPENAI_MODEL is not configured.")

    user_input = """
    Plan a 3-day trip to Pokhara.

    My total budget is NPR 15,000.
    I enjoy nature, local food, and peaceful places.

    Return a practical itinerary.
    """

    async with create_llm_client() as client:
        itinerary = await generate_structured_output(
            client=client,
            model=model,
            instructions=TOURISM_ASSISTANT_PROMPT,
            user_input=user_input,
            output_schema=TripItinerary,
        )

    print("\nSTRUCTURED ITINERARY\n")
    print(itinerary.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())