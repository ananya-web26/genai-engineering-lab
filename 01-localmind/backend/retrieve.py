
import requests
import chromadb
import json


# Connect to ChromaDB
client = chromadb.PersistentClient(path="../chroma_db")

collection = client.get_collection(name="localmind_documents")


# Generate embeddings for the question
def generate_query_embedding(question):

    url = "http://localhost:11434/api/embed"

    payload = {
        "model": "nomic-embed-text",
        "input": question
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()

    result = response.json()

    return result["embeddings"][0]


# Retrieve relevant documents
def retrieve_documents(question):

    print("\nGenerating question embedding...")

    embedding = generate_query_embedding(question)

    print("Embedding generated!")

    print("\nSearching ChromaDB...")

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    documents = results["documents"][0]

    print(f"Retrieved {len(documents)} chunks!")

    context = "\n\n".join(documents)

    return context


# Generate answer using Ollama
def generate_answer(question, context):

    url = "http://localhost:11434/api/chat"

    payload = {
        "model": "llama3.2",

        "messages": [
            {
                "role": "system",
                "content": """
                You are LocalMind, a document-based AI assistant.
                Answer using only the provided context.
                If the answer is unavailable, say so clearly.
                """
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
        stream=True
    )

    response.raise_for_status()

    try:
        for line in response.iter_lines():

            if line:

                chunk = json.loads(line)

                content = chunk.get("message", {}).get("content", "")

                if content:
                    yield content

    finally:
        response.close()
