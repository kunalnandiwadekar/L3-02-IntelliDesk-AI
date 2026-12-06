import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

TEMPERATURE = 0.3

DB_PATH = BASE_DIR / "intellidesk.db"

if not API_KEY:
    raise ValueError("GROQ_API_KEY is missing.")