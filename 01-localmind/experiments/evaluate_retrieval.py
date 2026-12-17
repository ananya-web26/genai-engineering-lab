reciprocal_ranks = []
import requests
import chromadb

from evaluation_dataset import test_cases

# Connect to our existing database
client = chromadb.PersistentClient(
    path="./mini_vector_db"
)

collection = client.get_collection(
    name="my_sentences_cosine"
)

hits = 0
k = 3

# Evaluate every test question
for test in test_cases:

    question = test["question"]
    expected = test["expected"]

    # Generate question embedding
    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "nomic-embed-text",
            "input": question
        }
    )

    response.raise_for_status()

    query_embedding = response.json()["embeddings"][0]

    # Retrieve Top 3 documents
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    retrieved_documents = results["documents"][0]

    # Check whether expected document was retrieved
    if expected in retrieved_documents:
        print(f"HIT  : {question}")
        hits += 1
    else:
        print(f"MISS : {question}")

    print("Retrieved:", retrieved_documents)
    print()

# Calculate Hit Rate
hit_rate = (hits / len(test_cases)) * 100

print("----------------------------")
print("Total Questions:", len(test_cases))
print("Successful Hits:", hits)
print(f"Hit Rate@{k}: {hit_rate:.2f}%")
