import os
from dotenv import load_dotenv
import google.generativeai as genai
from ragas.llms import llm_factory

from ragas.metrics.collections import (
    ContextPrecision,
    ContextRecall,
    Faithfulness,
    AnswerRelevancy
)
from google import genai
from ragas.embeddings.base import embedding_factory

load_dotenv()


# Initialize Gemini client


client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
# Create RAGAS evaluator
evaluator_llm = llm_factory(
    "gemini-3.5-flash-lite",
    provider="google",
    client=client
)

print("RAGAS Gemini evaluator initialized successfully")

evaluator_embeddings = embedding_factory(
    provider="huggingface",
    model="sentence-transformers/all-MiniLM-L6-v2"
)


#initialize metrics

context_precision = ContextPrecision(llm=evaluator_llm)

context_recall = ContextRecall(llm =evaluator_llm)

faithfulness = Faithfulness(llm= evaluator_llm)

answer_relevancy = AnswerRelevancy(llm= evaluator_llm, embeddings = evaluator_embeddings)


print("All four RAGAS metrics initialized successfully")

