
import chromadb
import requests

sentences = [
    "I love machine learning",
    "Python is a programming language",
    "Artificial intelligence is fascinating",
    "I enjoy playing cricket"
]

# Generate embeddings
response = requests.post(
    "http://localhost:11434/api/embed",
    json={
        "model": "nomic-embed-text",
        "input": sentences
    }
)

response.raise_for_status()
embeddings = response.json()["embeddings"]

# Connect to existing database
client = chromadb.PersistentClient(
    path="./mini_vector_db"
)

# Create a separate cosine collection
cosine_collection = client.get_or_create_collection(
    name="my_sentences_cosine",
    metadata={"hnsw:space": "cosine"}
)

# Store the same sentences and embeddings
cosine_collection.upsert(
    ids=["1", "2", "3", "4"],
    documents=sentences,
    embeddings=embeddings
)

# Search query
question = input("Enter your question: ")

query_response = requests.post(
    "http://localhost:11434/api/embed",
    json={
        "model": "nomic-embed-text",
        "input": question
    }
)

query_response.raise_for_status()

query_embedding = query_response.json()["embeddings"][0]

# Search in both collections
l2_collection = client.get_collection(
    name="my_sentences"
)

l2_results = l2_collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

cosine_results = cosine_collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

print("\n--- L2 DISTANCE RESULTS ---")

for doc, distance in zip(
    l2_results["documents"][0],
    l2_results["distances"][0]
):
    print(f"{doc} | Distance: {distance:.4f}")

print("\n--- COSINE DISTANCE RESULTS ---")

for doc, distance in zip(
    cosine_results["documents"][0],
    cosine_results["distances"][0]
):
    print(f"{doc} | Distance: {distance:.4f}")
