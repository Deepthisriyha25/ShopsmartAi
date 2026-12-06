
from fastapi import FastAPI
from pydantic import BaseModel

from backend.services.rag_service import ShopSmartRAG


app = FastAPI(
    title="ShopSmart AI API",
    description="AI-powered shopping assistant",
    version="1.0"
)

# Initialize our RAG assistant
assistant = ShopSmartRAG()


# Define the input format
class ChatRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ShopSmart AI API!"
    }


# Chat endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    answer = assistant.get_answer(request.question)

    return {
        "question": request.question,
        "answer": answer
    }
