from ingestion.embedding import get_embedding
from tests.test_chunking import chunks
from ingestion.vector_store import load_vector_store

embedding = get_embedding()

# query =  "Banks must verify customer identity under KYC regulations."
# vector = embedding.embed_query(query)
# print("Embedding dimensions:", len(vector))
# print("Embedding vector:", vector)

vector_store = load_vector_store(chunks, embedding)

# # 1. Vector store object
# print(vector_store)

# # 2. Number of stored chunks
# print("Total chunks:", vector_store._collection.count())

# # 3. Collection name
# print("Collection:", vector_store._collection.name)

# # 4. Collection metadata
# print("Collection metadata:", vector_store._collection.metadata)

results = vector_store.get(limit =5)

print("ID's ", results["ids"])
# print("Text:", results["documents"])
# print("Metadata:", results["metadatas"])

