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
from generation.query_filter import build_chroma_filter, extract_lender_filter
from conversation.chat_history import add_messages, get_messages
from conversation.question_rewriter import rewrite_question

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
query = "What are the eligibility requirements for SBI personal loan?"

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
            "sources": [],
            "retrieved_contexts" : []
        }

    try:
        formatted_prompt = prompt.invoke({
                "context" : context,
        
                "question" : query
            })

        response = llm.invoke(formatted_prompt)

        content = response.content

        return {
            "answer" : "\n\n--\n\n".join(block["text"] for block in content if block.get("type") == "text").strip(),
            "sources" : extract_sources(docs),
            "retrieved_contexts" : "\n".join(doc.page_content for doc in docs)
            }
    except Exception as e:
             raise RuntimeError(f"LLM generation failed: {e}") from e


answer = generate_answer(query = "What is the processing fee for an SBI personal loan?", llm= llm)

# print("Answer")
# print(answer["answer"])
# print("Docs")
# print(answer["retrieved_contexts"])



def chat(session_id, query, llm):

    if not session_id or not session_id.strip():
        raise ValueError("Session ID cannot be empty")

    if not query or not query.strip():
        raise ValueError("Question cannot be empty")

    history = get_messages(session_id)
    rewrite_query = rewrite_question(question=query, chat_history= history, llm=llm)
    
    print("Query ", query)
    print("Question writing ", rewrite_query)

    result = generate_answer(rewrite_query,llm)

    add_messages(session_id, "user", query)
     
    add_messages(session_id, "assistant", result["answer"])

    return result

#print(chat(session_id="sbi",query = "whats the minimum age ?", llm=llm))

# print(chat("sbi", "What is the processing fee for an SBI personal loan?", llm))
# print(chat("sbi", "What is the minimum age?", llm))


