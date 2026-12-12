

# def similarity_search(vector_store, query, top_k=4, filters=None):

#     relevant_docs = vector_store.similarity_search(
#         query,
#         k=top_k,
#         filter=filters
#     )

#     return relevant_docs


def similarity_search(vector_store, query, top_k =5, filter =None, similarity_threshold = None):

    result = vector_store.similarity_search_with_score(query, k= top_k,
                                                         filter = filter)

    relevant_docs = filter_by_threshold(result, similarity_threshold)

    return relevant_docs

def filter_by_threshold(result, threshold):
    relevant_docs =[]
    for doc, score in result:
        similarity  = 1- score
        if threshold is None or similarity >= threshold:
            relevant_docs.append((doc,similarity))

    return relevant_docs