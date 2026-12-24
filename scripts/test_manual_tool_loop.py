import asyncio

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, ToolMessage

from yatra_ai.llm.langchain_client import create_chat_model
from yatra_ai.tools.destination import get_destination_info


async def main():
    load_dotenv()

    # 1. Create the chat model.
    model = await create_chat_model()

    # 2. Register the available tool.
    tools = [get_destination_info]

    model_with_tools = model.bind_tools(tools)

    # 3. Prepare the conversation.
    messages = [
        HumanMessage(
            content="Tell me about Pokhara using the destination information tool."
        )
    ]

    # 4. Ask the model to respond.
    ai_message = await model_with_tools.ainvoke(messages)

    # Keep the model's response in the conversation.
    messages.append(ai_message)

    # 5. Execute requested tools.
    for tool_call in ai_message.tool_calls:

        if tool_call["name"] == "get_destination_info":

            tool_result = await get_destination_info.ainvoke(
                tool_call["args"]
            )

            tool_message = ToolMessage(
                content=tool_result,
                tool_call_id=tool_call["id"],
            )

            messages.append(tool_message)

    # 6. Ask the model to produce its final response.
    final_response = await model_with_tools.ainvoke(messages)

    print("\nFINAL RESPONSE\n")
    print(final_response.content)


if __name__ == "__main__":
    asyncio.run(main())