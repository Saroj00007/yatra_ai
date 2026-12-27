from collections.abc import Callable , Awaitable

from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage
from langchain.tools.tool_node import ToolCallRequest
from langgraph.types import Command



# generally what it means is when a tool call request is made by llm it generally pass throug this and execute through this. 
@wrap_tool_call
async def protect_sensitive_tools(
    request: ToolCallRequest,
    handler: Callable[[ToolCallRequest], Awaitable[ToolMessage | Command]],
) -> ToolMessage | Command:

    tool_name = request.tool_call["name"]
    tool_call_id = request.tool_call["id"]

    print(f"Middleware intercepted: {tool_name}")

    # Block hotel booking until approval is implemented.
    if tool_name == "book_hotel":
        print("Booking blocked: approval required.")

        return ToolMessage(
            content="This booking requires explicit human approval.",
            tool_call_id=tool_call_id,
        )

    # Allow other tools to execute normally.
    return await  handler(request)