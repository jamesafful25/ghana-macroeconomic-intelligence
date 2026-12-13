
import os
from pathlib import Path
from dotenv import load_dotenv


# Locate the project's root directory
BASE_DIR = Path(__file__).resolve().parents[3]

# Locate the root .env file
ENV_FILE = BASE_DIR / ".env"

# Load environment variables
load_dotenv(ENV_FILE)


# Application settings
APP_NAME = os.getenv("APP_NAME", "Ghana Macroeconomic Intelligence API")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

# Database settings
DATABASE_HOST = os.getenv("DATABASE_HOST", "localhost")
DATABASE_PORT = int(os.getenv("DATABASE_PORT", "3306"))
DATABASE_NAME = os.getenv("DATABASE_NAME", "ghana_macroeconomic_db")
DATABASE_USER = os.getenv("DATABASE_USER", "root")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD", "")
FRED_API_KEY = os.getenv("FRED_API_KEY")

# OpenAI settings
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")