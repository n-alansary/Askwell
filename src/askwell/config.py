"""Settings, read from the environment and .env."""

from dotenv import load_dotenv

load_dotenv()

MODEL = "groq:qwen/qwen3.8-27b"
