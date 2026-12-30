"""Settings, read from the environment and .env."""

import os
from pathlib import Path
from urllib.parse import quote

from dotenv import load_dotenv

load_dotenv()

MODEL = "groq:qwen/qwen3.8-27b"

# A question normally takes a few model calls; this stops an agent that keeps looping.
MAX_MODEL_CALLS = 10

# Saved chats. The path is fixed so every run finds the same file.
CHATS_FILE = Path(__file__).resolve().parents[2] / "chats.db"

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))

# The agent's own Postgres user. The first migration creates it.
AGENT_DB_USER = "askwell_reader"


def _uri(user: str, password: str) -> str:
    # quote() keeps characters like @ or / in the password from breaking the URL.
    login = f"{quote(user, safe='')}:{quote(password, safe='')}"
    name = quote(os.environ["POSTGRES_DB"], safe="")
    return f"postgresql://{login}@{POSTGRES_HOST}:{POSTGRES_PORT}/{name}"


def agent_database_uri() -> str:
    """The agent's connection URL. Its user can only read."""
    return _uri(AGENT_DB_USER, os.environ["AGENT_DB_PASSWORD"])


def admin_database_uri() -> str:
    """The admin's connection URL, used by the migrations only."""
    return _uri(os.environ["POSTGRES_USER"], os.environ["POSTGRES_PASSWORD"])
