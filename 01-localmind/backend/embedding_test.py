
import requests
import math

# Generate embeddings
url = "http://localhost:11434/api/embed"

payload = {
    "model": "nomic-embed-text",
    "input": [
        "Frontend engineers build user interfaces.",
        "Developers create the visual parts of websites.",
        "The weather is very sunny today."
    ]
}

response = requests.post(url, json=payload)
response.raise_for_status()

result = response.json()
embeddings = result["embeddings"]

# Display embedding information
for index, vector in enumerate(embeddings):
    print(f"\nText {index + 1}")
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])


# Calculate cosine similarity
def cosine_similarity(vector_a, vector_b):

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    return dot_product / (magnitude_a * magnitude_b)


# Compare sentences
print("\n--- Similarity Results ---")

print("Text 1 vs Text 2:",
      cosine_similarity(embeddings[0], embeddings[1]))

print("Text 1 vs Text 3:",
      cosine_similarity(embeddings[0], embeddings[2]))

print("Text 2 vs Text 3:",
      cosine_similarity(embeddings[1], embeddings[2]))
