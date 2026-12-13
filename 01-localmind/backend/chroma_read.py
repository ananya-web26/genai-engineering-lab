import chromadb

client = chromadb.PersistentClient(
    path="../chroma_db"
)

collection = client.get_collection(
    name="localmind_documents"
)

results = collection.get(
    ids=["test1"]
)

print(results["documents"])