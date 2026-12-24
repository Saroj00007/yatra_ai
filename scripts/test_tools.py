import asyncio

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

from yatra_ai.llm.langchain_client import create_chat_model
from yatra_ai.tools.destination import get_destination_info


async def main():
    load_dotenv()

    model = await create_chat_model()

    model_with_tools = model.bind_tools(
        [get_destination_info]
    )

    messages = [
        HumanMessage(
            content="Use the destination information tool to tell me about Pokhara."
        )
    ]

    response = await model_with_tools.ainvoke(messages)

    print("\nMODEL RESPONSE\n")
    print(response)

    print("\nTOOL CALLS\n")
    print(response.tool_calls)


if __name__ == "__main__":
    asyncio.run(main())