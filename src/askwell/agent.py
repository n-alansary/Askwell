from datetime import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

load_dotenv()  # reads GROQ_API_KEY from .env

# "parsed" keeps the model's <think> text out of its answers.
model = init_chat_model("groq:qwen/qwen3.8-27b", reasoning_format="parsed")

SYSTEM_PROMPT = "You are Askwell, a helpful assistant. Keep your answers short and clear."


def get_current_time(timezone: str) -> str:
    """Get the current date and time in a timezone.

    Args:
        timezone: IANA timezone name, for example "Africa/Cairo".
    """
    try:
        now = datetime.now(ZoneInfo(timezone))
    except (KeyError, ValueError, OSError):
        return f"Unknown timezone: {timezone}"
    return now.strftime("%A, %d %B %Y, %H:%M")


agent = create_agent(
    model=model,
    tools=[get_current_time],
    system_prompt=SYSTEM_PROMPT,
)


def ask(question: str) -> str:
    """Send one question to the agent and return its answer."""
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    return result["messages"][-1].content


if __name__ == "__main__":
    print(ask(input("You: ")))
