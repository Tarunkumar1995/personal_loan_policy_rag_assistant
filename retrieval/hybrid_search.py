from langchain_classic.retrievers import EnsembleRetriever

def hybrid_search(semantic_search, bm25_search, query, top_k =5):

    result = EnsembleRetriever(
        retrievers=[semantic_search, bm25_search],
        weights=[0.5,0.5]
        
    )

    return result.invoke(query)[:top_k]