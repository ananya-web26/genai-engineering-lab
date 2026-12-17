
import requests
import chromadb

# 1. Connect to our existing database
client = chromadb.PersistentClient(
    path="./mini_vector_db"
)

collection = client.get_collection(
    name="my_sentences"
)

# 2. Get the user's search question
question = input("Enter your question: ")

# 3. Convert the question into an embedding
response = requests.post(
    "http://localhost:11434/api/embed",
    json={
        "model": "nomic-embed-text",
        "input": question
    }
)

response.raise_for_status()

question_embedding = response.json()["embeddings"][0]

# 4. Search ChromaDB
results = collection.query(
    query_embeddings=[question_embedding],
    n_results=3
)

# 5. Display the results
print("\nMost relevant results:\n")

for i, document in enumerate(results["documents"][0]):
    distance = results["distances"][0][i]

    print(f"{i + 1}. {document}")
    print(f"   Distance: {distance:.4f}")
