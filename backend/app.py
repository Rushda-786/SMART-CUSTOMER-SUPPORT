
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.memory_service import (
    retrieve_conversation,
    remember_conversation
)

from backend.llm_service import generate_answer


app = FastAPI(
    title="Smart Customer Support Agent"
)


# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Customer message format
class ChatRequest(BaseModel):
    customer_id: str
    message: str


# Chat API
@app.post("/chat")
def chat(request: ChatRequest):

    customer_id = request.customer_id
    message = request.message

    # Retrieve previous customer conversations
    memory = retrieve_conversation(customer_id, message)

    # Generate response using memory
    answer = generate_answer(message, memory)

    # Save the new conversation
    remember_conversation(customer_id, message, answer)

    return {
        "customer_id": customer_id,
        "question": message,
        "answer": answer
    }


# Home API
@app.get("/")
def home():
    return {
        "message": "Smart Customer Support Backend Running!"
    }


# Health check
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

