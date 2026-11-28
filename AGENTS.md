# AGENTS.md

Instructions for AI coding assistants (Claude Code, Cursor, Copilot, Gemini CLI, etc.) working on this repo. Humans: read the README first.

## Project summary
DocuSage: a RAG app. Upload PDFs, ask questions, get answers with page citations.
Stack: Python, LangChain, Chroma, local HuggingFace embeddings, **Gemini API (free tier)**, Streamlit (frontend), FastAPI (backend).

## Commands
```bash
# Setup
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Backend
cd backend
uvicorn api.main:app --reload        # API server (port 8000)
python cli.py                        # Terminal chat (direct RAG)
python hello.py                      # Test LLM connection
python -m eval.run_eval              # evaluation (Phase 7)
pytest -q                            # tests

# Frontend
cd frontend
streamlit run app.py                 # UI (port 8501)

# Lint (from root)
ruff check .
```

## Layout
```
backend/
├── api/
│   └── main.py            # FastAPI endpoints
├── rag/                   # Business logic (core)
│   ├── config.py          # all settings and constants
│   ├── loader.py          # load + chunk PDFs
│   ├── vectorstore.py     # embeddings + Chroma
│   └── chain.py           # retrieve + generate + citations + memory
├── eval/                  # test questions and eval runner
├── tests/                 # unit tests
├── cli.py                 # terminal chat
├── hello.py               # LLM test
└── data/                  # PDF files (gitignored)

frontend/
└── app.py                 # Streamlit UI (calls backend API)

docs/                      # agents, api, adr, guides
chroma_db/                 # vector DB (gitignored)
.env                       # secrets (gitignored!)
```

## Rules
1. **Business logic lives in `backend/rag/`.** UI and API only call functions from `rag/`.
2. **Never hard-code secrets.** Keys come from `.env` (`GOOGLE_API_KEY`). Never print or log keys. Never commit `.env`.
3. **Answers must be grounded.** The prompt must instruct the model to use only retrieved context and to say it can't find the answer otherwise. Do not weaken this.
4. **Citations are required.** Every chunk keeps `source` (file name) and `page` metadata. Page numbers shown to users are `page + 1`.
5. **Respect the free tier.** Do not add loops that call Gemini many times per user action. Max 2 LLM calls per question (rewrite + answer). Use local embeddings.
6. **Temperature 0** for answer generation unless an ADR says otherwise.
7. **Small, testable functions.** Type hints and short docstrings.
8. **Check model names against current Gemini docs** before changing them. Keep the model name in `backend/rag/config.py` only.
9. **Record big decisions as ADRs** in `docs/adr/` (copy `template.md`). Do not silently change the stack.
10. **Update docs** when behavior or endpoints change (`docs/api/`, `docs/agents/`).

## Style
- PEP 8, `ruff`/`black` formatting
- Imports sorted; no wildcard imports
- Errors: raise clear exceptions in `rag/`, convert to friendly messages in UI/API

## Testing expectations
- Unit tests for chunking, citation formatting, and filters
- LLM calls mocked in tests; never hit the real API in CI
- Eval set in `backend/eval/questions.json`; report hit rate before/after retrieval changes

## Do not
- Do not add paid services or new API keys without an ADR
- Do not commit PDFs containing private data, `chroma_db/`, or `.env`
- Do not bypass the retriever by stuffing whole PDFs into prompts
- Do not catch and silence exceptions

## Related docs
- Agents (logical roles in the pipeline): `docs/agents/README.md`
- Gemini API usage: `docs/api/gemini-api.md`
- Service API: `docs/api/internal-api.md`
- Decisions: `docs/adr/README.md`