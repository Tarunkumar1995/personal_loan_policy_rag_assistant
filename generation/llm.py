from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

def load_llm(model="gemini-3.5-flash-lite"):

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(f"GOOGLE_API_KEY not found. Check your .env file.")

    return ChatGoogleGenerativeAI(
        model =model,
        google_api_key = api_key
    )

