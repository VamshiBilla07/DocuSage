"""FastAPI backend for DocuSage."""

import os
import tempfile
from fastapi import FastAPI, File, UploadFile, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

# Import RAG modules
from rag.chain import ask
from rag.loader import load_and_chunk
from rag.vectorstore import add_chunks, get_vectorstore
from rag.config import CHROMA_DIR

app = FastAPI(title="DocuSage API", version="1.0.0")

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Key dependency (optional - for production)
API_KEY = os.getenv("SERVICE_API_KEY")


async def verify_api_key(x_api_key: Optional[str] = Header(None)):
    if API_KEY and x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")


# Request/Response models
class ChatRequest(BaseModel):
    question: str
    history: Optional[list[dict]] = None


class ChatResponse(BaseModel):
    answer: str
    sources: list[dict]


class DocumentResponse(BaseModel):
    filename: str
    chunks: int


class HealthResponse(BaseModel):
    status: str
    documents_indexed: int


@app.get("/health", response_model=HealthResponse)
async def health():
    """Health check endpoint."""
    vs = get_vectorstore()
    count = vs._collection.count()
    return HealthResponse(status="ok", documents_indexed=count)


@app.post("/documents", response_model=DocumentResponse, dependencies=[Depends(verify_api_key)])
async def upload_document(file: UploadFile = File(...)):
    """Upload and index a PDF document."""
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        chunks = load_and_chunk(tmp_path)
        for c in chunks:
            c.metadata["source"] = file.filename
        add_chunks(chunks)
        os.unlink(tmp_path)

        return DocumentResponse(filename=file.filename, chunks=len(chunks))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process document: {str(e)}")


@app.get("/documents", dependencies=[Depends(verify_api_key)])
async def list_documents():
    """List all indexed documents."""
    vs = get_vectorstore()
    # Get unique sources from metadata
    results = vs._collection.get(include=["metadatas"])
    sources = set()
    for meta in results.get("metadatas", []):
        if meta and "source" in meta:
            sources.add(meta["source"])
    return {"documents": sorted(list(sources))}


@app.delete("/documents/{filename}", dependencies=[Depends(verify_api_key)])
async def delete_document(filename: str):
    """Delete a document by filename."""
    vs = get_vectorstore()
    try:
        vs.delete(where={"source": filename})
        return {"message": f"Deleted {filename}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete: {str(e)}")


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Ask a question about the indexed documents."""
    try:
        answer, sources = ask(request.question, request.history)
        return ChatResponse(answer=answer, sources=sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate answer: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)