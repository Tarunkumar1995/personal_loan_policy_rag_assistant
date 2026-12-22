from ingestion.batch_loader import batch_loading
from ingestion.document_chunking import split_documents
from retrieval.bm25_search import create_bm25_retriever


documents = batch_loading("data/raw/sbi")
chunks = split_documents(documents)
print(chunks)
query = "What is the processing fee for an SBI personal loan?"

results = create_bm25_retriever(
    chunks=chunks,
    query=query,
    top_k=5,
)


print("Retrieved documents:", len(results))
for index, doc in enumerate(results, start=1):
    print(f"\nDocument {index}")
    print("Content:", doc.page_content[:50])
    print("Metadata:", doc.metadata)
