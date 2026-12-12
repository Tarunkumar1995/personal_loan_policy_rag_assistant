from tests.run_ingestion import vector_store
from retrieval.semantic_search import similarity_search

queries = [
    # "What is the minimum age for a personal loan?",
    # "What are the personal loan eligibility requirements?",
    # "What is the processing fee?"

    "What are the eligibility requirements for an SBI personal loan?"
]

for query in queries:
    result=  similarity_search(vector_store, query, filter ={
        "$and" : [{"lender" :{"$in": ["sbi", "axis"]}}, {"document_type" : "terms_and_conditions"}]}, similarity_threshold=0.5)
    print(f"Question {query}\n")

    for i, (doc, score)in enumerate(result,start=1):
        print(f"index {i}\n")
        print(f"{score:.3f}")
       
        print(f"Page Content {doc.page_content} \n")
        print(f"metadata {doc.metadata}\n")

    