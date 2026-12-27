"""Command line entry point."""

import asyncio
import sys

from askwell.agent import build_agent
from askwell.tools import database_tools, get_current_time


async def chat() -> None:
    """Answer questions until the user types "exit"."""
    # The server and the agent are created once and shared by every question.
    async with database_tools() as db_tools:
        agent = build_agent([get_current_time, *db_tools])
        messages = []
        while True:
            question = input("You: ").strip()
            if question == "exit":
                break
            if not question:
                continue
            messages.append({"role": "user", "content": question})
            result = await agent.ainvoke({"messages": messages})
            # The result holds the whole conversation, so the agent remembers it.
            messages = result["messages"]
            print("Askwell:", messages[-1].content)


def main() -> None:
    try:
        asyncio.run(chat())
    except ConnectionError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
