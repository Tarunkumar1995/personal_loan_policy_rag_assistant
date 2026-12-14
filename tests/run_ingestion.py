from ingestion.batch_loader import batch_loading
from ingestion.document_chunking import split_documents
from ingestion.embedding import get_embedding
from ingestion.vector_store import load_vector_store
from retrieval.bm25_search import create_bm25_retriever
from retrieval.semantic_search import similarity_search
from retrieval.hybrid_search import hybrid_search
from langchain_core.runnables import RunnableLambda
from retrieval.reranking import create_re_ranker, create_compressor_retriever
from generation.context_preparation import prepare_context, extract_sources
from generation.llm import load_llm
from generation.prompt_template import prompt
from langchain_core.output_parsers import StrOutputParser
from generation.query_filter import build_chroma_filter, extract_lender_filter

file_metadata ={
    "sbi_fair_practice_lending_code" : {"lender" : "sbi", "document_category" : "personal_loan",
                                                             "document_type" : "fair_practice_code", "institution_type" : "bank"},

    "sbi_loan_terms" : {"lender" : "sbi", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions",  "institution_type" : "bank"},
   
    "axis_loan_fplc" : {"lender" : "axis",  "document_category" : "personal_loan",  "document_type" : "fair_practice_code",  "institution_type" : "bank" },

    "axis_loan_terms" : {"lender" : "axis", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions", "institution_type" : "bank"},

    "bajaj_finance_fplc": {"lender" : "bajaj",  "document_category" : "personal_loan",  "document_type" : "fair_practice_code",  "institution_type" : "nbfc" },

    "bajaj_finance_loan_terms" : {"lender" : "bajaj", "document_category" : "personal_loan",
                                                             "document_type" : "terms_and_conditions", "institution_type" : "bank"}


}

all_docs = batch_loading(r"data\raw", file_metadata= file_metadata)

# CHUNKING
chunks = split_documents(all_docs)


#Embedding anf Storing in Vector Store
embedding_model = get_embedding()
vector_store = load_vector_store(chunks, embedding_model)
    
#BM25 (Keyword search)
query = "What are the eligibility requirements for personal loan?"

#semantic search with filter
semantic_search = RunnableLambda(lambda q:
                                 [doc for doc, score in  similarity_search(vector_store,q,
                  similarity_threshold=0.5, filter= build_chroma_filter(q))])
#filter={"$and":[{"lender" : "sbi"}, {"document_type": "terms_and_conditions"}]}



bm25 = RunnableLambda(lambda q: create_bm25_retriever(chunks,q,filters= {
             "document_type": "terms_and_conditions",
            **(extract_lender_filter(q) or {})}))

hybrid_retrieval = hybrid_search(semantic_search,bm25,query, top_k=10)


#Reanking
re_ranker = create_re_ranker(top_n=5)

compressor = create_compressor_retriever(
    base_retriever=RunnableLambda(lambda q: hybrid_search(semantic_search,bm25,q, top_k=10)),
    base_compressor=re_ranker
)

llm = load_llm()

def generate_answer(query, llm):

    if not query or not query.strip():
        raise ValueError("Query cannot be empty")

    docs =  compressor.invoke(query)

    context = prepare_context(docs)

    if not context:
         return {
            "answer": "No relevant information was found in the provided documents.",
            "sources": []
        }

    formatted_prompt = prompt.invoke({
        "context" : context,

        "question" : query
    })

    try:

        response = llm.invoke(formatted_prompt)

    except Exception as e:
         raise RuntimeError(f"LLM generation failed: {e}") from e

    content = response.content
    if isinstance(content, str):
        answer = content
    elif isinstance(content, list):
        answer = "\n".join(
            block.get("text", "")
            if isinstance(block, dict) and block.get("type") == "text"
            else str(block)
            for block in content
            if isinstance(block, dict) or isinstance(block, str)
        )
    else:
        answer = str(content)
    return {
        "answer" : answer,
        "sources" : extract_sources(docs)
    }

query = "What is the processing fee for a Bajaj Finance personal loan?"


answer = generate_answer(query = "What is the processing fee for a Bajaj Finance personal loan?", llm= llm)
# text = "\n" .join(block["text"] for block in answer["answer"] if block.get("type") == "text")

print("Answer\n")
print(answer["answer"])
print()
print("Sources \n")
print(answer["sources"])