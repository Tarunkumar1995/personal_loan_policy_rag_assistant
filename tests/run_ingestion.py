from ingestion.batch_loader import batch_loading
from ingestion.document_chunking import split_documents
from ingestion.embedding import get_embedding
from ingestion.vector_store import load_vector_store

file_metadata ={
    "sbi_fair_practice_lending_code" : {"lender" : "sbi", "document_category" : "personal_loan",
                                                             "document_type" : "fair_practice_code", "institution_type" : "bank"},

    "sbi_loan_terms" : {"lender" : "sbi", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions",  "institution_type" : "bank"},
   
    "axis_loan_fplc" : {"lender" : "axis",  "document_category" : "personal_loan",  "document_type" : "fair_practice_code",  "institution_type" : "bank" },

    "axis_loan_terms" : {"lender" : "axis", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions", "institution_type" : "bank"},

    "bajaj_finance_fplc": {"lender" : "bajaj",  "document_category" : "personal_loan",  "document_type" : "fair_practice_code",  "institution_type" : "nbfc" },

    "bajaj_finance_loan_terms" : {"lender" : "bajaj ", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions", "institution_type" : "bank"}


}

all_docs = batch_loading(r"data\raw", file_metadata= file_metadata)

print(f"length of the documents {len(all_docs)}\n")
#print(f"metadata: \n {all_docs[0].metadata}")

# CHUNKING
chunks = split_documents(all_docs)

# for index, chunk in enumerate(chunks, start=1):
#     if chunk.metadata["file_name"] == "sbi_loan_terms.pdf":
#         print(f"\nChunk: {index}")
#         print(f"Page: {chunk.metadata.get('page_number')}")
#         print("-" * 60)
#         print(chunk.page_content)
#         print("-" * 60)

#print("Tot length of chunks ", len(chunks))
# print(f"page content  {chunks[0].page_content}\n")
# print("metadata ", chunks[0].metadata)


#Embedding anf Storing in Vector Store
embedding_model = get_embedding()
vector_store = load_vector_store(chunks, embedding_model)

# print(f"Tot lenght of vector store {vector_store._collection.count()}\n")

# print(f"Name {vector_store._collection_name}\n")
# print(f"metadata {vector_store._collection_metadata}\n")

# result = vector_store.get(limit=1)
# print("Id's ", result["ids"])
    
