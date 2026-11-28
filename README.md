<<<<<<< HEAD
# DocuSage

A RAG (Retrieval-Augmented Generation) app that answers questions about PDFs and cites the page numbers.

## Architecture

```
┌─────────────────┐     HTTP/JSON      ┌─────────────────┐
│   Frontend      │ ◄─────────────────► │    Backend      │
│  (Streamlit)    │                     │   (FastAPI)     │
└─────────────────┘                     └────────┬────────┘
                                                  │
                    ┌─────────────────────────────┼─────────────────────────────┐
                    │                             │                             │
                    ▼                             ▼                             ▼
             ┌─────────────┐              ┌─────────────┐              ┌─────────────┐
             │  rag/       │              │  rag/       │              │  rag/       │
             │  loader.py  │              │  vectorstore│              │  chain.py   │
             │             │              │  .py        │              │             │
             └─────────────┘              └─────────────┘              └─────────────┘
                    │                             │                             │
                    ▼                             ▼                             ▼
             PDF Loading                    ChromaDB +                   LLM (Gemini)
             & Chunking                     Embeddings                   + Citations
```

## Features

- 📄 Upload multiple PDFs
- 💬 Ask questions in natural language
- 📚 Get answers with page citations
- 🔄 Follow-up questions with conversation memory
- 🎯 Filter by document
- 🔍 Local embeddings (no API cost for embeddings)
- 💰 Uses Gemini free tier for LLM
- 🌐 Separate frontend/backend for scalability

## Quick Start

### 1. Clone and setup

```bash
cd docusage
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Add your API key

Copy `.env.example` to `.env` and add your Gemini API key:

```
GOOGLE_API_KEY=your_key_here
# Optional: for production API auth
SERVICE_API_KEY=your_service_key_here
```

Get a free key at [Google AI Studio](https://aistudio.google.com/apikey).

### 3. Start the backend (Terminal 1)

```bash
cd backend
uvicorn api.main:app --reload --port 8000
```

API docs available at: http://localhost:8000/docs

### 4. Start the frontend (Terminal 2)

```bash
cd frontend
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Project Structure

```
docusage/
├── backend/                    # FastAPI Backend
│   ├── api/
│   │   ├── __init__.py
│   │   └── main.py            # FastAPI endpoints
│   ├── rag/                   # RAG Business Logic
│   │   ├── __init__.py
│   │   ├── config.py          # All settings
│   │   ├── loader.py          # PDF loading + chunking
│   │   ├── vectorstore.py     # Embeddings + Chroma
│   │   └── chain.py           # RAG chain + citations + memory
│   ├── eval/                  # Evaluation
│   │   ├── __init__.py
│   │   ├── questions.json
│   │   └── run_eval.py
│   ├── tests/                 # Unit tests
│   │   ├── __init__.py
│   │   ├── conftest.py
│   │   ├── test_loader.py
│   │   ├── test_citations.py
│   │   ├── test_vectorstore.py
│   │   └── test_chain.py
│   ├── cli.py                 # Terminal chat (direct RAG)
│   ├── hello.py               # Phase 0: test LLM
│   ├── requirements.txt
│   └── data/                  # PDF files (gitignored)
│
├── frontend/                   # Streamlit Frontend
│   ├── app.py                 # Streamlit UI (calls backend API)
│   └── requirements.txt
│
├── chroma_db/                 # Vector DB (gitignored, created at runtime)
├── .env                       # Secrets (gitignored!)
├── .env.example
├── .gitignore
├── requirements.txt           # Combined dependencies
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST | `/documents` | Upload and index a PDF |
| GET | `/documents` | List indexed documents |
| DELETE | `/documents/{filename}` | Delete a document |
| POST | `/chat` | Ask a question |

### Example API Usage

```bash
# Upload a document
curl -F "file=@data/sample.pdf" http://localhost:8000/documents

# Ask a question
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What is this document about?"}'

# List documents
curl http://localhost:8000/documents
```

## Development

### Run tests (backend)

```bash
cd backend
pytest -q
```

### Run evaluation

```bash
cd backend
python -m eval.run_eval
```

### Lint

```bash
ruff check .
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Gemini API key | Yes |
| `SERVICE_API_KEY` | API key for backend auth (optional) | No |
| `API_BASE_URL` | Frontend: backend URL (default: http://localhost:8000) | No |

## Phases

This project is built in phases (see `PHASES.md`):

- Phase 0: Setup and first LLM call
- Phase 1: Load and chunk PDF
- Phase 2: Embeddings and vector DB
- Phase 3: RAG chain (MVP)
- Phase 4: Citations
- Phase 5: Streamlit UI
- Phase 6: Memory and multiple PDFs
- Phase 7: Evaluate and improve
- Phase 8: Deploy and portfolio
- Phase 9: FastAPI layer ✓ (implemented)
- Phase 10: Tests and CI

## License

MIT
=======
# DocuSage
>>>>>>> 0ee51b783eef2b74018cb2c8906f95dd4b9657a3
