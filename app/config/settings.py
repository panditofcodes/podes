import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
BOT_USERNAME = os.getenv("BOT_USERNAME", "panditofcodes_bot").strip()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
).strip()

WELCOME_IMAGE = BASE_DIR / "assets" / "welcome-banner.png"

KNOWLEDGE_DIR = BASE_DIR / "knowledge"


def validate_settings():
    if not TELEGRAM_BOT_TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing.")

    if not GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is missing.")

    if not GROQ_MODEL:
        raise RuntimeError("GROQ_MODEL is missing.")
