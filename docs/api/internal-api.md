# Service API (FastAPI, optional Phase 9)

A thin HTTP layer over `rag/` so any frontend can use the app. Streamlit can keep calling `rag/` directly; this API is for React apps, mobile, or learning backend skills.

Base URL (local): `http://localhost:8000`
Interactive docs (auto-generated): `http://localhost:8000/docs`

## Conventions
- JSON in, JSON out (except upload: `multipart/form-data`)
- Errors use one shape:
```json
{"error": {"code": "NO_DOCUMENTS", "message": "Upload a PDF first."}}
```
- Optional auth: header `X-API-Key: <your-service-key>` (set `SERVICE_API_KEY` in `.env`)

## Endpoints

### GET /health
Liveness check.
```json
200 {"status": "ok"}
```

### POST /documents
Upload and index a PDF.
- Body: `multipart/form-data`, field `file` (PDF, max size from config)
```json
201 {"file": "report.pdf", "pages": 12, "chunks": 41}
```
Errors: `400 INVALID_FILE`, `413 FILE_TOO_LARGE`, `422 NO_TEXT_FOUND`

### GET /documents
List indexed documents.
```json
200 {"documents": [{"file": "report.pdf", "chunks": 41}]}
```

### DELETE /documents/{file}
Remove a document's chunks.
```json
200 {"deleted": "report.pdf"}
```
Errors: `404 NOT_FOUND`

### POST /chat
Ask a question.
Request:
```json
{
  "question": "What is the refund policy?",
  "history": [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}],
  "file": "report.pdf"
}
```
`history` and `file` are optional. `file` limits the search to one document.

Response:
```json
200 {
  "answer": "Refunds are allowed within 30 days (p. 4).",
  "sources": [{"file": "report.pdf", "page": 4, "snippet": "Customers may request..."}],
  "standalone_question": "What is the refund policy?"
}
```
Errors: `400 EMPTY_QUESTION`, `404 NO_DOCUMENTS`, `429 RATE_LIMITED` (Gemini quota; includes `retry_after` when known), `502 LLM_ERROR`

## Error codes
| Code | HTTP | Meaning |
|---|---|---|
| INVALID_FILE | 400 | Not a readable PDF |
| FILE_TOO_LARGE | 413 | Over size limit |
| NO_TEXT_FOUND | 422 | PDF has no extractable text |
| EMPTY_QUESTION | 400 | Blank question |
| NO_DOCUMENTS | 404 | Nothing indexed yet |
| NOT_FOUND | 404 | Unknown document |
| RATE_LIMITED | 429 | Gemini quota reached |
| LLM_ERROR | 502 | Upstream model failure |
| UNAUTHORIZED | 401 | Missing/bad `X-API-Key` |

## Starter code: `api/main.py`
```python
import os, tempfile
from fastapi import FastAPI, UploadFile, File, HTTPException, Header, Depends
from pydantic import BaseModel
from rag.loader import load_and_chunk
from rag.vectorstore import add_chunks
from rag.chain import ask

app = FastAPI(title="DocuSage API", version="1.0")

def check_key(x_api_key: str | None = Header(default=None)):
    expected = os.getenv("SERVICE_API_KEY")
    if expected and x_api_key != expected:
        raise HTTPException(401, {"error": {"code": "UNAUTHORIZED", "message": "Bad API key"}})

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    question: str
    history: list[Message] = []
    file: str | None = None

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/documents", status_code=201, dependencies=[Depends(check_key)])
async def upload(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, {"error": {"code": "INVALID_FILE", "message": "PDF only"}})
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
    try:
        chunks = load_and_chunk(tmp.name)
        for c in chunks:
            c.metadata["source"] = file.filename
        if not chunks:
            raise HTTPException(422, {"error": {"code": "NO_TEXT_FOUND", "message": "No text in PDF"}})
        add_chunks(chunks)
    finally:
        os.unlink(tmp.name)
    return {"file": file.filename, "chunks": len(chunks)}

@app.post("/chat", dependencies=[Depends(check_key)])
def chat(req: ChatRequest):
    if not req.question.strip():
        raise HTTPException(400, {"error": {"code": "EMPTY_QUESTION", "message": "Ask something"}})
    answer, sources = ask(req.question, history=[m.model_dump() for m in req.history])
    return {"answer": answer, "sources": sources}
```
Install and run:
```bash
pip install fastapi uvicorn python-multipart
uvicorn api.main:app --reload
```

## Try it with curl
```bash
curl -F "file=@data/sample.pdf" http://localhost:8000/documents
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What is this document about?"}'
```

## Versioning
Breaking changes go under a new prefix (`/v2/...`) and get an ADR.
