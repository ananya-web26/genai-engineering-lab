
import chromadb
import requests
from pathlib import Path
import uuid

from pdf_reader import extract_text_from_pdf


BASE_DIR = Path(__file__).resolve().parent
CHROMA_PATH = BASE_DIR.parent / "chroma_db"


def create_chunks(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


def generate_embeddings(chunks):
    url = "http://localhost:11434/api/embed"

    payload = {
        "model": "nomic-embed-text",
        "input": chunks
    }

    response = requests.post(url, json=payload, timeout=120)
    response.raise_for_status()

    return response.json()["embeddings"]


def ingest_pdf(pdf_path, document_id=None):
    pdf_path = Path(pdf_path)

    text = extract_text_from_pdf(str(pdf_path))

    if not text.strip():
        raise ValueError("The PDF contains no extractable text.")

    chunks = create_chunks(text)

    if not chunks:
        raise ValueError("No text chunks could be created.")

    embeddings = generate_embeddings(chunks)

    client = chromadb.PersistentClient(
        path=str(CHROMA_PATH)
    )

    collection = client.get_or_create_collection(
        name="localmind_documents"
    )

    if document_id is None:
        document_id = uuid.uuid4().hex

    ids = [
        f"{document_id}-chunk-{i}"
        for i in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=[
            {
                "source": pdf_path.name,
                "document_id": document_id,
                "chunk_index": i
            }
            for i in range(len(chunks))
        ]
    )

    return {
        "document_id": document_id,
        "filename": pdf_path.name,
        "total_chunks": len(chunks)
    }
