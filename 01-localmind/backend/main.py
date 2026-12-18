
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
    version="2.1.0"
)


# Configure upload directory
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


# Request structure for asking questions
class QuestionRequest(BaseModel):
    question: str
    document_id: str | None = None


# Health check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "success",
        "message": "LocalMind is running!"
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

        # Extract, chunk, embed and store PDF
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

    try:

        # Retrieve relevant chunks from selected PDF
        context, sources = retrieve_documents(
            question,
            document_id=request.document_id
        )

        if not context.strip():
            return {
                "answer": "I couldn't find relevant information in the selected document.",
                "sources": []
            }

        # Generate answer using Llama 3.2
        answer = "".join(
            generate_answer(question, context)
        )

        return {
            "answer": answer,
            "sources": sources
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
