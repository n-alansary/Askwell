"""Command line entry point."""

import asyncio
import sys

import groq
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from askwell.agent import build_agent
from askwell.config import CHATS_FILE
from askwell.tools import database_tools, get_current_time


async def chat() -> None:
    """Answer questions until the user types "exit"."""
    # The same name continues the same chat, even in a later run.
    thread_id = input("Chat name: ").strip() or "default"
    config = {"configurable": {"thread_id": thread_id}}
    # The server and the agent are created once and shared by every question.
    async with (
        database_tools() as db_tools,
        AsyncSqliteSaver.from_conn_string(str(CHATS_FILE)) as checkpointer,
    ):
        agent = build_agent([get_current_time, *db_tools], checkpointer)
        while True:
            question = input("You: ").strip()
            if question == "exit":
                break
            if not question:
                continue
            # Only the new question is sent; the checkpointer adds the earlier messages.
            message = {"role": "user", "content": question}
            try:
                result = await agent.ainvoke({"messages": [message]}, config)
            except groq.APIError as error:
                # Groq's client has already retried; keep the chat open.
                print("Couldn't get an answer from the model:", error)
                continue
            print("Askwell:", result["messages"][-1].content)


def main() -> None:
    try:
        asyncio.run(chat())
    except ConnectionError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
