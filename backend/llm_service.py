import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Locate backend/.env
BACKEND_DIR = Path(__file__).resolve().parent
ENV_FILE = BACKEND_DIR / ".env"

load_dotenv(ENV_FILE)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Check backend/.env"
    )

# Connect to Gemini
client = genai.Client(api_key=api_key)


def generate_answer(message, memory):
    prompt = f"""
    You are a helpful and friendly customer support assistant.

    Use the customer's previous conversation when relevant.

    Previous conversation:
    {memory if memory else "No previous conversation."}

    Customer's new message:
    {message}

    Instructions:
    - Reply clearly and politely.
    - Use previous conversation when relevant.
    - Do not invent order details.
    - If you don't know something, ask the customer for clarification.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
