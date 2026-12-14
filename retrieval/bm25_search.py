from langchain_community.retrievers import BM25Retriever

def create_bm25_retriever(chunks, query, top_k = 5, filters =None):

    if filters:
        chunks =[
          c  for c in chunks 
              if all(
                  c.metadata.get(k) in (v if isinstance(v, list) else [v])
                  for k,v in filters.items()
              )
        ]

    if not chunks:
        return []
    
    retriever = BM25Retriever.from_documents(
        documents = chunks,
        k = top_k
    )

    return retriever.invoke(query)

