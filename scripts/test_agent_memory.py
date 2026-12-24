import asyncio

from dotenv import load_dotenv

from yatra_ai.agents.travel_agent import create_travel_agent
from yatra_ai.llm.langchain_client import create_chat_model


async def main():
    load_dotenv()

    # 1. Initialize the asynchronous model factory.
    model = await create_chat_model()

    # 2. Construct the agent with its checkpointer.
    agent = create_travel_agent(model)

    # 3. Identify this conversation.
    config = {
        "configurable": {
            "thread_id": "yatra-user-001"
        }
    }

    config2 = {
        "configurable": {
            "thread_id": "yatra-user-002"
        }
    }

    # 4. First interaction.
    first_response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "I want to visit Pokhara for 3 days. "
                        "My budget is NPR 20000."
                    ),
                }
            ]
        },
        config=config,
    )

    print("\nFIRST RESPONSE\n")
    print(first_response["messages"][-1].content)

    # 5. Second interaction using the SAME thread.
    second_response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What about the weather there?"
                }
            ]
        },
        config=config,
    )

    print("\nSECOND RESPONSE\n")
    print(second_response["messages"][-1].content)

    # 6. Inspect the conversation history.
    print("\nCOMPLETE CONVERSATION HISTORY\n")

    for message in second_response["messages"]:
        print(f"\n{message.type}: {message.content}")


if __name__ == "__main__":
    asyncio.run(main())