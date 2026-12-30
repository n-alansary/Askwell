"""The Askwell agent."""

from langchain.agents import create_agent
from langchain.agents.middleware import ModelCallLimitMiddleware
from langchain.chat_models import init_chat_model

from askwell.config import MAX_MODEL_CALLS, MODEL
from askwell.middleware import plain_text_results
from askwell.prompts import SYSTEM_PROMPT


def build_agent(tools: list, checkpointer):
    """Create the agent. The checkpointer saves its conversations."""
    # "parsed" keeps the model's <think> text out of its answers.
    model = init_chat_model(MODEL, reasoning_format="parsed")
    return create_agent(
        model=model,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        middleware=[
            plain_text_results,
            ModelCallLimitMiddleware(run_limit=MAX_MODEL_CALLS),
        ],
        checkpointer=checkpointer,
    )
