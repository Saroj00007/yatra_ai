import asyncio


from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage

from yatra_ai.llm.langchain_client import create_chat_model


load_dotenv()


async def main():
    model = create_chat_model()

    messages = [
        SystemMessage(
            content="You are a helpful Nepal tourism assistant."
        ),
        HumanMessage(
            content="Recommend three destinations in Nepal for nature lovers."
        ),
    ]

    response = await model.ainvoke(messages=messages)

    print("\nMODEL RESPONSE\n")
    print(response.content)

    print("\nUSAGE METADATA\n")
    print(response.usage_metadata)

    print("\nRESPONSE METADATA\n")
    print(response.response_metadata)

    print("\nMESSAGE ID\n")
    print(response.id)


if __name__ == "__main__":
    asyncio.run(main())