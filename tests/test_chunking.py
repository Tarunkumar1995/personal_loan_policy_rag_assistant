from ingestion.document_chunking import split_documents
from tests.test_doc_loader import axis_doc
from ingestion.generator_id import generator_chunks_ids

# axis doc imported from test_doc loader 
documents = axis_doc

chunks = split_documents(documents)

# print(f"len of the chunks:  {len(chunks)}")
# print(f"metadata {chunks[0].metadata}\n")

# for i, chunk in enumerate(chunks, start=1):
#     print(f"index_{i}\\n")
#     print(f"len of the chunk {len(chunk.page_content)}")
#     print(f"page Content  {chunk.page_content}\n")
#     print(f"metadata {chunk.metadata}\n")

# ids = generator_chunks_ids(chunks)

# print("tot lenght ", len(ids))
# print(ids[:5])