from langchain_chroma import Chroma
from ingestion.generator_id import generator_chunks_ids

def load_vector_store(documents, embeddings, persist_directory= "storage/chroma_db", collection_name = "financial_documents"):

    ids = generator_chunks_ids(documents)

    vector_store = Chroma.from_documents(
        documents= documents,
        embedding= embeddings,
        persist_directory = persist_directory,
        collection_name = collection_name,
        ids = ids,
        collection_metadata={"hnsw:space": "cosine"},
    )

    return vector_store

