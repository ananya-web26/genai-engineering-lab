
import requests
import chromadb
from pathlib import Path


# Connect to persistent ChromaDB
CHROMA_PATH = Path(__file__).resolve().parent.parent / "chroma_db"

client = chromadb.PersistentClient(path=str(CHROMA_PATH))

collection = client.get_collection(
    name="localmind_documents"
)


# Convert question into an embedding
def generate_query_embedding(question):

    url = "http://localhost:11434/api/embed"

    payload = {
        "model": "nomic-embed-text",
        "input": question
    }

    response = requests.post(url, json=payload, timeout=120)
    response.raise_for_status()

    result = response.json()

    return result["embeddings"][0]


# Retrieve relevant chunks
def retrieve_documents(question, document_id=None):

    print("\nGenerating question embedding...")

    embedding = generate_query_embedding(question)

    print("Embedding generated!")

    print("\nSearching ChromaDB...")

    # Search only the selected document if an ID is provided
    query_args = {
        "query_embeddings": [embedding],
        "n_results": 3,
        "include": ["documents", "metadatas"]
    }

    if document_id:
        query_args["where"] = {
            "document_id": document_id
        }

    results = collection.query(**query_args)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    print(f"Retrieved {len(documents)} chunks!")

    # Combine retrieved chunks
    context = "\n\n".join(documents)

    # Extract source information
    sources = []

    for metadata in metadatas:

        sources.append({
            "source": metadata["source"],
            "chunk_index": metadata["chunk_index"]
        })

    return context, sources


# Generate answer using Llama 3.2
def generate_answer(question, context):

    url = "http://localhost:11434/api/chat"

    payload = {
        "model": "llama3.2",

        "messages": [
            {
                "role": "system",
                "content": (
                    "You are LocalMind, a helpful document assistant. "
                    "Answer using only the provided context. "
                    "Do not make up information. "
                    "If the answer is not available in the context, "
                    "clearly say that you could not find the information."
                )
            },
            {
                "role": "user",
                "content": f"""
Context:
{context}

Question:
{question}
"""
            }
        ],

        "stream": True
    }

    response = requests.post(
        url,
        json=payload,
        stream=True,
        timeout=120
    )

    response.raise_for_status()

    try:

        for line in response.iter_lines():

            if line:

                chunk = requests.models.complexjson.loads(line)

                content = chunk.get(
                    "message", {}
                ).get("content", "")

                if content:
                    yield content

    finally:
        response.close()
