from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import CrossEncoderReranker
from langchain_community.cross_encoders import HuggingFaceCrossEncoder

def create_re_ranker(top_n =5):

    model = HuggingFaceCrossEncoder(
         model_name="cross-encoder/ms-marco-MiniLM-L-6-v2"
    )

    compressor = CrossEncoderReranker(
        model=model,
        top_n= top_n
    )

    return compressor

def create_compressor_retriever(base_compressor, base_retriever):

    compressor_retriever = ContextualCompressionRetriever(
        base_compressor= base_compressor,
        base_retriever= base_retriever
    )

    return compressor_retriever

