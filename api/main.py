from fastapi import FastAPI, HTTPException
from tests.run_ingestion import generate_answer, chat
from pydantic import BaseModel, Field
from generation.llm import load_llm
import logging

logger = logging.getLogger(__name__)

llm = load_llm()

app = FastAPI(
    title="Personal Loan RAG Assitant",
    description= "API answering for personal laon rag assistant",
    version= "1.0.0"
)

@app.get("/")
def home():
    return {
        "message" : "Personal Loan RAG Assistant API is running"
    }

@app.get("/health")
def health_check():
    return{
        "status": "healthy"
    }

  #request Schema
class QuestionRequest(BaseModel):
    question : str =Field(min_length= 3, description="loan policy question")

class ChatRequest(BaseModel):

    question : str =Field(min_length=3, description="loan policy Question")
    session_id : str 

@app.post("/ask")
def ask_question(request : QuestionRequest):

    if not request.question.strip():
         raise HTTPException(
        status_code=400,
        detail="Question cannot be empty"
      )
    
    try:

        result = generate_answer(request.question, llm)

        return {
            "question" : request.question,
            "answer" : result["answer"],
            "sources" : result["sources"]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate answer: {str(e)}"
        )

@app.post("/chat")
def chat_endpoint(request : ChatRequest):
    try:
       result = chat(request.session_id, request.question,llm)

    except Exception as e:
        logger.exception(f"RAG failed {e}"),
        raise HTTPException(status_code=500, detail="An internal servor occured")

    return{
        "answer" : result["answer"],
        "sources" : result["sources"]
    }

