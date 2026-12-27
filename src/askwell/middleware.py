"""Hooks that run around the agent's tool calls."""

from langchain.agents.middleware import wrap_tool_call


@wrap_tool_call
async def plain_text_results(request, handler):
    """Send tool results to the model as plain text; MCP tools return a list of blocks."""
    message = await handler(request)
    return message.model_copy(update={"content": str(message.text)})
