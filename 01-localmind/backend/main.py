
from fastapi import FastAPI
from pydantic import BaseModel

from retrieve import retrieve_documents, generate_answer


# Create FastAPI application
app = FastAPI(
    title="LocalMind API",
    description="Backend API for LocalMind AI",
    version="1.0.0"
)


# Define the expected request structure
class QuestionRequest(BaseModel):

    question: str


# Health check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "success",
        "message": "LocalMind is running!"
    }


# Ask question endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question

    print("\nReceived question:", question)

    # Retrieve relevant document chunks
    context, sources = retrieve_documents(question)

    # Generate complete answer from Llama
    answer = "".join(
        generate_answer(question, context)
    )

    # Return answer and source references
    return {
        "answer": answer,
        "sources": sources
    }
