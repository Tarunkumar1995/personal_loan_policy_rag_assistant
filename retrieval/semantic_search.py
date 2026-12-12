

def similarity_search(vector_store, query, top_k =3, filter =None, similarity_threshold = 0.5):

    result = vector_store.similarity_search_with_score(query, k= top_k,
                                                         filter = filter)

    relevant_docs = filter_by_threshold(result, similarity_threshold)

    return relevant_docs

def filter_by_threshold(result, threshold):
    relevant_docs =[]
    for doc, score in result:
        similarity  = 1- score
        if similarity >= threshold:
            relevant_docs.append((doc,similarity))

    return relevant_docs