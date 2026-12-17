
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read Hindsight API URL
HINDSIGHT_API_URL = os.getenv(
    "HINDSIGHT_API_URL"
)

# Read Hindsight API key
HINDSIGHT_API_KEY = os.getenv(
    "HINDSIGHT_API_KEY"
)

# Check whether URL exists
if not HINDSIGHT_API_URL:
    raise ValueError("Hindsight URL is missing")

# Check whether API key exists
if not HINDSIGHT_API_KEY:
    raise ValueError("Hindsight API key is missing")
