import chromadb
import requests
from pathlib import Path
from pdf_reader import extract_text_from_pdf


# Find the PDF
BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = BASE_DIR.parent / "documents" / "sample.pdf"


# Extract text
text = extract_text_from_pdf(str(PDF_PATH))

print("PDF loaded successfully!")
print("Total characters:", len(text))


# Split text into chunks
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

    response = requests.post(url, json=payload)
    response.raise_for_status()

    result = response.json()

    return result["embeddings"]

chunks = create_chunks(text)
embeddings = generate_embeddings(chunks)

# Connect to persistent ChromaDB
client = chromadb.PersistentClient(
    path="../chroma_db"
)

# Get or create our collection
collection = client.get_or_create_collection(
    name="localmind_documents"
)

# Generate a unique ID for each chunk
ids = [
    f"sample-pdf-chunk-{i}"
    for i in range(len(chunks))
]

# Store chunks, embeddings and metadata
collection.upsert(
    ids=ids,
    documents=chunks,
    embeddings=embeddings,
    metadatas=[
        {
            "source": "sample.pdf",
            "chunk_index": i
        }
        for i in range(len(chunks))
    ]
)

print("Documents stored successfully!")
print("Total documents in ChromaDB:", collection.count())

print("Total embeddings:", len(embeddings))
print("Dimensions:", len(embeddings[0]))
print("Total chunks created:", len(chunks))
print("\nFirst chunk:")
print(chunks[0])
