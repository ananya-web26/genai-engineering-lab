import requests
import chromadb

# 1. Our sentences
sentences = [
    "I love machine learning",
    "Python is a programming language",
    "Artificial intelligence is fascinating",
    "I enjoy playing cricket"
]

# 2. Generate embeddings using Ollama
response = requests.post(
    "http://localhost:11434/api/embed",
    json={
        "model": "nomic-embed-text",
        "input": sentences
    }
)

embeddings = response.json()["embeddings"]

# 3. Connect to ChromaDB
client = chromadb.PersistentClient(
    path="./mini_vector_db"
)

# 4. Create a collection
collection = client.get_or_create_collection(
    name="my_sentences"
)

# 5. Store sentences and embeddings
collection.add(
    ids=["1", "2", "3", "4"],
    documents=sentences,
    embeddings=embeddings
)

print("Embeddings stored successfully!")
print("Total records:", collection.count())
print("\nStored records:")

data = collection.get()

for document in data["documents"]:
    print("-", document)