
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pathlib import Path
import shutil
import uuid

from retrieve import retrieve_documents, generate_answer
from ingest_pdf import ingest_pdf


# Create FastAPI application
app = FastAPI(
    title="LocalMind API",
    description="Backend API for LocalMind AI",
    version="2.0.0"
)


# Upload directory
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


# Request structure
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

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    print("\nReceived question:", question)

    # Retrieve relevant document chunks
    context, sources = retrieve_documents(question)

    # Generate answer using Llama
    answer = "".join(
        generate_answer(question, context)
    )

    return {
        "answer": answer,
        "sources": sources
    }


# Upload PDF endpoint
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    document_id = uuid.uuid4().hex
    file_path = UPLOAD_DIR / f"{document_id}.pdf"

    try:

        # Save uploaded PDF
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process PDF and store embeddings
        result = ingest_pdf(
            file_path,
            document_id=document_id
        )

        return {
            "status": "success",
            "message": "PDF uploaded and processed successfully!",
            **result
        }

    except Exception as e:

        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        await file.close()
