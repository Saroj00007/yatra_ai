import asyncio

from dotenv import load_dotenv

from yatra_ai.agents.travel_agent import create_travel_agent
from yatra_ai.llm.langchain_client import create_chat_model


async def main():
    load_dotenv()

    # 1. Initialize the asynchronous model factory.
    model = await create_chat_model()

    # 2. Construct the agent graph.
    agent = create_travel_agent(model)

    # 3. Prepare the initial conversation state.
    inputs = {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Tell me about bardiya and its popular attractions. "
                    "Use the destination information tool."
                ),
            }
        ]
    }

    # 4. Execute the agent asynchronously.
    result = await agent.ainvoke(inputs)

    # 5. Display the final conversation message.
    final_message = result["messages"][-1]

    print("\nYATRAAI RESPONSE\n")
    print(final_message.content)

    # 6. Display the execution history.
    print("\nEXECUTION HISTORY\n")

    for message in result["messages"]:
        print(f"\nMESSAGE TYPE: {message.type}")
        print(f"CONTENT: {message.content}")

        if getattr(message, "tool_calls", None):
            print(f"TOOL CALLS: {message.tool_calls}")


if __name__ == "__main__":
    asyncio.run(main())