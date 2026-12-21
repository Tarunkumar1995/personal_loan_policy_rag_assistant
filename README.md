# Personal Loan Policy RAG Assistant

An AI-powered application that answers questions about personal loan policies using official documents from SBI, Axis Bank, and Bajaj Finance.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from loan policy documents and generate context-aware answers using a Large Language Model (LLM).

It also supports conversational question answering, allowing users to ask follow-up questions while maintaining chat history using PostgreSQL.

## Project Objectives

- Retrieve relevant information from personal loan policy documents.
- Answer user queries using document-grounded information.
- Support lender-specific searches.
- Improve retrieval using hybrid search and reranking.
- Maintain conversational context across multiple interactions.
- Evaluate RAG response quality.
- Expose the application through a FastAPI.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Integration | Google Gemini |
| LLM Framework | LangChain |
| Embedding Model | Sentence Transformers (all-MiniLM-L6-v2) |
| Vector Database | ChromaDB |
| Semantic Search | ChromaDB |
| Keyword Search | BM25 |
| Hybrid Retrieval | Ensemble Retriever |
| Reranking | Cross-Encoder |
| API Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Document Processing | PyPDF|
| RAG Evaluation | RAGAS |
| Configuration | Python-dotenv |

## Key Features

- **Document Ingestion:** Loads personal loan policy documents from multiple financial institutions.
- **Text Chunking:** Splits documents into smaller chunks for efficient retrieval.
- **Semantic Search:** Finds relevant document chunks using vector similarity.
- **Keyword Search:** Uses BM25 to retrieve documents based on keyword matching.
- **Hybrid Search:** Combines semantic and keyword retrieval.
- **Reranking:** Reorders retrieved results to improve relevance.
- **Conversational RAG:** Supports follow-up questions using chat history.
- **Persistent Chat History:** Stores conversations in PostgreSQL.
- **REST API:** Provides endpoints through FastAPI.
- **RAG Evaluation:** Uses RAGAS to evaluate answer quality.

## System Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

### Workflow

1. **Document Ingestion**
   - Load PDF documents from SBI, Axis Bank, and Bajaj Finance.
   - Extract text and attach metadata such as lender, document type, and page number.

2. **Text Processing**
   - Split extracted documents into smaller chunks.
   - Generate embeddings using the Sentence Transformers model.

3. **Vector Storage**
   - Store document chunks and embeddings in ChromaDB.
   - Maintain metadata for lender-specific retrieval.

4. **Information Retrieval**
   - Perform semantic search using ChromaDB.
   - Perform keyword search using BM25.
   - Combine results through hybrid retrieval.

5. **Reranking**
   - Use a Cross-Encoder to rerank retrieved document chunks.
   - Select the most relevant context for answer generation.

6. **Answer Generation**
   - Pass the retrieved context and user question to Google Gemini.
   - Generate an answer grounded in the retrieved loan policy documents.

7. **Conversational Memory**
   - Retrieve previous messages using the session ID.
   - Rewrite follow-up questions when necessary.
   - Store user questions and assistant responses in PostgreSQL.

8. **API Layer**
   - Expose the application through FastAPI endpoints.


   ## Project Structure

```text
personal_loan_policy_rag_assistant/
│
├── api/
│   └── main.py
│
├── conversation/
│   └── question_rewriter.py
│
├── database/
│   ├── chat_history.py
│   ├── connection.py
│   ├── create_tables.py
│   └── models.py
│
├── data/
│   └── raw/
│       ├── axis/
│       ├── bajaj/
│       └── sbi/
│
├── evaluation/
│   ├── evaluation_dataset.py
│   ├── ragas_evaluation.py
│   └── run_evaluation.py
│
├── generation/
│   ├── context_preparation.py
│   ├── llm.py
│   ├── prompt_template.py
│   └── query_filter.py
│
├── ingestion/
│   ├── batch_loader.py
│   ├── document_chunking.py
│   ├── embedding.py
│   ├── generator_id.py
│   ├── unified_doc_loader.py
│   └── vector_store.py
│
├── retrieval/
│   ├── bm25_search.py
│   ├── hybrid_search.py
│   ├── reranking.py
│   └── semantic_search.py
│
├── storage/
│   └── chroma_db/
│
├── tests/
│   ├── run_ingestion.py
│   ├── test_chat_history.py
│   ├── test_chunking.py
│   ├── test_doc_loader.py
│   ├── test_embedding_model.py
│   ├── test_llm.py
│   └── test_semantic_search.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

**Note:** The `.env` file contains environment-specific credentials and should not be committed to GitHub. The `storage/chroma_db/` directory contains the locally persisted vector database.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Tarunkumar1995/personal_loan_policy_rag_assistant.git
cd personal_loan_policy_rag_assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GOOGLE_API_KEY=your_google_api_key
DATABASE_URL=postgresql+psycopg://postgres:your_password@localhost:5432/personal_loan_rag
```

Replace the placeholder values with your actual credentials.

### 5. Set Up PostgreSQL

- Install and start PostgreSQL.
- Create a database named `personal_loan_rag`.
- Run the following command to create the chat history table:

```bash
python -m database.create_tables
```

### 6. Prepare the Documents

Place the personal loan policy PDF documents in their respective folders:

- `data/raw/sbi/`
- `data/raw/axis/`
- `data/raw/bajaj/`

### 7. Initialize the Vector Database

Run the project's ingestion script to load, process, embed, and store the documents in ChromaDB.

## Running the Application

### Start the FastAPI Server

From the project root directory, run:

```bash
uvicorn api.main:app --reload
```

The application will start at:

```text
http://127.0.0.1:8000
```

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome message |
| GET | `/health` | Check application health |
| POST | `/ask` | Ask a question about loan policies |
| POST | `/chat` | Ask questions with conversational history |

### API Documentation

FastAPI automatically generates interactive API documentation.

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

Use the Swagger UI to explore and test the available endpoints.


## API Usage Examples

### 1. Ask a Loan Policy Question

**Endpoint:** `POST /ask`

**Request Body:**

```json
{
  "question": "What is the processing fee for an SBI personal loan?"
}
```

**Response:**

{
  "question": "What is the processing fee for an SBI personal loan?",
  "answer": "Based on the provided context, the processing fee for an SBI personal loan is:\n\n* **1.50% of the Loan Amount + applicable tax** (Minimum ₹1,000/-, Maximum ₹15,000/-).\n* Concessions may apply for specific employers based on individual agreements.\n* The bank may also extend concessions in processing fees during promotional campaigns.\n\n**Source:** sbi_loan_terms.pdf, Page: 1",
  "sources": [
    {
      "lender": "sbi",
      "file_name": "sbi_loan_terms.pdf",
      "page_number": 1
    },
    {
      "lender": "sbi",
      "file_name": "sbi_loan_terms.pdf",
      "page_number": 2
    }
  ]
}


### 2. Ask Follow-up Questions

**Endpoint:** `POST /chat`

**Request Body:**

```json
{
  "question": "What is the processing fee for an SBI personal loan?",
  "session_id": "sbi"
}
```

**Response:**

{
  "answer": "The processing fee for an SBI personal loan is 1.50% of the loan amount plus applicable tax, with a minimum of ₹1,000/- and a maximum of ₹15,000/-. Concessions may be provided for specific employers based on individual agreements, and the bank may also extend concessions during promotional campaigns. \n\n*(Source: sbi_loan_terms.pdf, Page 1)*",
  "sources": [
    {
      "lender": "sbi",
      "file_name": "sbi_loan_terms.pdf",
      "page_number": 1
    },
    {
      "lender": "sbi",
      "file_name": "sbi_loan_terms.pdf",
      "page_number": 2
    }
  ]
}

**Follow-up Questions**

{
  "question": "What is the minimum age required?",
  "session_id": "sbi"
}

**Response** 

{
  "answer": "Based on the provided context, the information regarding the minimum age required for an SBI personal loan is not available. \n\n*(Source: sbi_loan_terms.pdf, Page 1)*",
  "sources": [
    {
      "lender": "sbi",
      "file_name": "sbi_loan_terms.pdf",
      "page_number": 1
    },
    {
      "lender": "sbi",
      "file_name": "sbi_loan_terms.pdf",
      "page_number": 2
    }
  ]
}

### 3. Health Check

**Endpoint:** `GET /health`

**Response:**

```json
{
  "status": "healthy"
}
```

### 4. Application Status

**Endpoint:** `GET /`

**Response:**

```json
{
  "message": "Personal Loan RAG Assistant API is running"
}
```