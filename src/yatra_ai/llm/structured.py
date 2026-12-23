from typing import TypeVar, cast

from openai import AsyncOpenAI
from pydantic import BaseModel


T = TypeVar("T", bound=BaseModel)


async def generate_structured_output(
    client: AsyncOpenAI,
    model: str,
    instructions: str,
    user_input: str,
    output_schema: type[T],
) -> T:
    response = await client.responses.parse(
        model=model,
        instructions=instructions,
        input=user_input,
        text_format=output_schema,
    )

    parsed_output = response.output_parsed

    if parsed_output is None:
        raise ValueError(
            "The model did not return a parsed structured response. "
            f"Status: {response.status}. "
            f"Incomplete details: {response.incomplete_details}"
        )

    return cast(T, parsed_output)