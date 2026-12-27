"""The Askwell agent."""

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

from askwell.config import MODEL
from askwell.prompts import SYSTEM_PROMPT
from askwell.tools import get_current_time


def build_agent(tools: list):
    """Create the agent with the given tools."""
    # "parsed" keeps the model's <think> text out of its answers.
    model = init_chat_model(MODEL, reasoning_format="parsed")
    return create_agent(model=model, tools=tools, system_prompt=SYSTEM_PROMPT)


def ask(question: str) -> str:
    """Send one question to the agent and return its answer."""
    agent = build_agent([get_current_time])
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    return result["messages"][-1].content
