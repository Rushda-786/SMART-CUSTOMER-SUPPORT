# Smart Customer Support Agent – Backend

## Overview
The backend is built using FastAPI and Google Gemini AI. It provides intelligent customer support responses using customer conversation history.

## Technologies Used
- Python
- FastAPI
- Google Gemini API
- Hindsight (persistent AI memory integration – pending)
- Uvicorn

## Features
- AI-powered customer support responses.
- Customer-specific conversation handling.
- REST API endpoints.
- Temporary conversation memory during development.
- Planned persistent memory integration using Hindsight.

## API Endpoints

### GET /
Checks whether the backend is running.

### GET /health
Checks backend health.

### POST /chat
Accepts a customer ID and message and returns an AI-generated response.

Example request:

```json
{
  "customer_id": "CUST001",
  "message": "Where is my order?"
}
```

## Setup Instructions

1. Clone the project repository.
2. Navigate to the backend folder.
3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows CMD:

```cmd
venv\Scripts\activate.bat
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
```

7. Start the backend:

```bash
python -m uvicorn app:app --reload
```

8. Open the API documentation:

http://127.0.0.1:8000/docs

## Team Responsibility
Member 2 – Backend Development
