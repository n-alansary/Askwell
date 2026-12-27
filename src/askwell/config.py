"""Settings, read from the environment and .env."""

import os
from urllib.parse import quote

from dotenv import load_dotenv

load_dotenv()

MODEL = "groq:qwen/qwen3.8-27b"

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))


def database_uri() -> str:
    """Build the Postgres connection URL from the POSTGRES_* variables."""
    # quote() keeps characters like @ or / in the password from breaking the URL.
    user = quote(os.environ["POSTGRES_USER"], safe="")
    password = quote(os.environ["POSTGRES_PASSWORD"], safe="")
    name = quote(os.environ["POSTGRES_DB"], safe="")
    return f"postgresql://{user}:{password}@{POSTGRES_HOST}:{POSTGRES_PORT}/{name}"
