"""Database tools, provided by the Postgres MCP server."""

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from langchain_core.tools import BaseTool
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools

from askwell.config import POSTGRES_HOST, POSTGRES_PORT, agent_database_uri

# The server offers more tools; these are enough to answer questions.
ALLOWED_TOOLS = {"list_schemas", "list_objects", "get_object_details", "execute_sql"}


async def _check_database_is_up() -> None:
    """Fail right away if Postgres is down; the MCP server would retry for 30 seconds."""
    try:
        async with asyncio.timeout(3):
            _, writer = await asyncio.open_connection(POSTGRES_HOST, POSTGRES_PORT)
    except OSError as error:
        raise ConnectionError(
            f"Can't reach Postgres at {POSTGRES_HOST}:{POSTGRES_PORT}. "
            "Start it with: docker compose up -d"
        ) from error
    writer.close()


@asynccontextmanager
async def database_tools() -> AsyncIterator[list[BaseTool]]:
    """Start the MCP server and yield its tools. The server stops when the block ends."""
    await _check_database_is_up()
    client = MultiServerMCPClient(
        {
            "postgres": {
                "transport": "stdio",
                "command": "uvx",
                # "restricted" makes the server refuse anything but reads.
                "args": ["postgres-mcp==0.4.0", "--access-mode=restricted"],
                "env": {"DATABASE_URI": agent_database_uri()},
            }
        }
    )
    async with client.session("postgres") as session:
        tools = await load_mcp_tools(session)
        yield [tool for tool in tools if tool.name in ALLOWED_TOOLS]
