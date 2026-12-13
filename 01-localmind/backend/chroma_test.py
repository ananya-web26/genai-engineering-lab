
import chromadb

client = chromadb.PersistentClient(
    path="../chroma_db"
)

collection = client.get_or_create_collection(
    name="localmind_documents"
)

collection.add(
    ids=["test1"],
    documents=["Frontend engineers build user interfaces using React."],
    embeddings=[[0.1, 0.2, 0.3, 0.4]]
)

print("Document stored successfully!")

print("Total documents:", collection.count())
