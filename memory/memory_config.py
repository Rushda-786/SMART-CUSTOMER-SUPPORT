
import os
from pathlib import Path
from dotenv import load_dotenv

# Locate the project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load environment variables from backend/.env
ENV_FILE = PROJECT_ROOT / "backend" / ".env"
load_dotenv(ENV_FILE)

# Read Hindsight API settings
HINDSIGHT_API_URL = os.getenv("HINDSIGHT_API_URL")
HINDSIGHT_API_KEY = os.getenv("HINDSIGHT_API_KEY")

# Validate configuration
if not HINDSIGHT_API_URL:
    raise ValueError("Hindsight URL is missing. Check backend/.env")

if not HINDSIGHT_API_KEY:
    raise ValueError("Hindsight API key is missing. Check backend/.env")
