from ingestion.batch_loader import batch_loading
from ingestion.document_chunking import split_documents
from ingestion.embedding import get_embedding
from ingestion.vector_store import load_vector_store
from retrieval.bm25_search import create_bm25_retriever
from retrieval.semantic_search import similarity_search
from retrieval.hybrid_search import hybrid_search
from langchain_core.runnables import RunnableLambda
from retrieval.reranking import create_re_ranker, create_compressor_retriever
from generation.generator import prepare_context
from generation.llm import load_llm
from generation.prompt_template import prompt
from langchain_core.output_parsers import StrOutputParser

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

# print(f"length of the documents {len(all_docs)}\n")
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
    
#BM25 (Keyword search)
query = "What are the eligibility requirements for personal loan?"
filter = {
    "lender": ["sbi", "axis"],
    "document_type": "terms_and_conditions"
}

bm25_retriever = create_bm25_retriever(chunks, query, top_k=4)
# for i, doc in enumerate(bm25_retriever, start=1):
#     print(f"index_{i}\n")
#     print("page_content: ", doc.page_content)
#     print("metadata ", doc.metadata)

#semantic search with filter
semantic_search = RunnableLambda(lambda q:
                                 [doc for doc, score in  similarity_search(vector_store,q,
                  similarity_threshold=0.5  ,filter={"$and":[{"lender" : {"$in" :["sbi", "axis"]}}, {"document_type": "terms_and_conditions"}]})])



bm25 = RunnableLambda(lambda q: create_bm25_retriever(chunks,q,filter=filter))

hybrid_retrieval = hybrid_search(semantic_search,bm25,query, top_k=10)

# for i, doc in enumerate(hybrid_retrieval, start=1):
#     print(f"Result {i}: {doc.metadata['file_name']} | page {doc.metadata['page_number']}")
#     print(doc.page_content[:300])
#     print("-----")


#Reanking


re_ranker = create_re_ranker(top_n=5)

compressor = create_compressor_retriever(
    base_retriever=RunnableLambda(lambda q: hybrid_search(semantic_search,bm25,q, top_k=10)),
    base_compressor=re_ranker
)

results = compressor.invoke(query)
# for i , doc in enumerate(results, start=1):
#     print(f"index_{i}\n")
#     print(f"Result {i}: {doc.metadata['file_name']} | page {doc.metadata['page_number']}")
#     print("text_content ", doc.page_content)
#     print(doc.metadata)
#     print("-" * 80)

context = prepare_context(results)

# print(len(context))
# print(context)

llm  = load_llm()

chain = prompt | llm | StrOutputParser()

def answer_generation(query):

    docs = compressor.invoke(query)

    if not docs:
        return "I could not find this in document"

    context = prepare_context(docs)

    answer = chain.invoke({"context" : context , "question" : query})

    return answer, docs

answer, docs = answer_generation("What is the processing fee?")

print(answer)
print("\nSources:")
for i, doc in enumerate(docs, start=1):
    print(f"[{i}] {doc.metadata['file_name']}, page {doc.metadata['page_number']}")