import requests

sentences = [
    "I love machine learning",
    "Python is a programming language",
    "Artificial intelligence is fascinating",
    "I enjoy playing cricket"
]

url = "http://localhost:11434/api/embed"

response = requests.post(url, json={
    "model": "nomic-embed-text",
    "input": sentences
})

result = response.json()

embeddings = result["embeddings"]

for i, sentence in enumerate(sentences):
    print("\nSentence:", sentence)
    print("Dimensions:", len(embeddings[i]))