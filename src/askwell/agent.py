"""The Askwell agent."""

import asyncio

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

from askwell.config import MODEL
from askwell.middleware import plain_text_results
from askwell.prompts import SYSTEM_PROMPT
from askwell.tools import database_tools, get_current_time


def build_agent(tools: list):
    """Create the agent with the given tools."""
    # "parsed" keeps the model's <think> text out of its answers.
    model = init_chat_model(MODEL, reasoning_format="parsed")
    return create_agent(
        model=model,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        middleware=[plain_text_results],
    )


async def ask_async(question: str) -> str:
    """Send one question to the agent and return its answer."""
    async with database_tools() as db_tools:
        agent = build_agent([get_current_time, *db_tools])
        result = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})
    return result["messages"][-1].content


def ask(question: str) -> str:
    """Same as ask_async, for code that is not async."""
    return asyncio.run(ask_async(question))
