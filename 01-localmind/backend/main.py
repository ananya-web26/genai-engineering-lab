
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import StreamingResponse

from retrieve import retrieve_documents, generate_answer


app = FastAPI(
    title="LocalMind API",
    description="Backend API for LocalMind AI",
    version="1.0.0"
)


# Request data structure
class QuestionRequest(BaseModel):
    question: str


# Health check
@app.get("/health")
def health_check():

    return {
        "status": "success",
        "message": "LocalMind is running!"
    }


# Ask LocalMind
@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question

    context = retrieve_documents(question)

    return StreamingResponse(
        generate_answer(question, context),
        media_type="text/plain"
    )
