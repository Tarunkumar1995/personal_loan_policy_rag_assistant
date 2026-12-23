
import logging

logger = logging.getLogger(__name__)

# def similarity_search(vector_store, query, top_k=4, filters=None):

#     if vector_store is None:
#         raise ValueError("Vector Store is empty")

#     if not query or not query.strip():
#         raise ValueError("Query cannot be empty")
    
#     if top_k <= 0 and isinstance(top_k, int):
#         raise ValueError("top_k must be greater than zero and postive number")

#     if filters is not None and not isinstance(filters, dict):
#         raise TypeError("Filters should be of type dict")

#     try:
#         logger.info("similarity search started")
#         relevant_docs = vector_store.similarity_search(
#             query,
#             k=top_k,
#             filter=filters,
#         )

#         logger.info("similarity search completed | length of docs %d", len(relevant_docs))

#         return relevant_docs
    
#     except Exception:
#        logger.exception("Similarity search failed")
#        raise



def similarity_search_with_score( vector_store, query,top_k=5, filter=None, similarity_threshold=None ):

    if vector_store is None:
        raise ValueError("Vector store must be provided")

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query must be a non-empty string")

    if isinstance(top_k, bool) or not isinstance(top_k, int) or top_k <= 0:
        raise ValueError("top_k must be a positive integer")

    if filter is not None and not isinstance(filter, dict):
        raise TypeError("Filter must be a dictionary")

    if similarity_threshold is not None:
        if not isinstance(similarity_threshold, (int, float)):
            raise TypeError("Similarity threshold must be numeric")

        if not 0 <= similarity_threshold <= 1:
            raise ValueError("Similarity threshold must be between 0 and 1")

    try:
        logger.info("Starting semantic search | top_k: %d", top_k)

        results = vector_store.similarity_search_with_score(
            query=query,
            k=top_k,
            filter=filter
        )

        relevant_docs = filter_by_threshold(
            results,
            similarity_threshold
        )

        logger.info(
            "Semantic search completed | Retrieved: %d | Retained: %d",
            len(results),
            len(relevant_docs)
        )

        return relevant_docs

    except Exception:
        logger.exception("Semantic search failed")
        raise


def filter_by_threshold(results, threshold):

    relevant_docs = []

    for doc, score in results:

        similarity = 1 - score

        if threshold is None or similarity >= threshold:
            relevant_docs.append((doc, similarity))

    return relevant_docs
