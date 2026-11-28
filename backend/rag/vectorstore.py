"""Embeddings and Chroma vector store."""

import hashlib
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from rag.config import CHROMA_DIR, COLLECTION, EMBED_MODEL


def get_embeddings() -> HuggingFaceEmbeddings:
    """Return the HuggingFace embeddings model."""
    return HuggingFaceEmbeddings(model_name=EMBED_MODEL)


def get_vectorstore() -> Chroma:
    """Return the Chroma vector store."""
    return Chroma(
        collection_name=COLLECTION,
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR,
    )


def chunk_id(chunk: Document) -> str:
    """Generate a stable ID for a chunk based on its content and metadata."""
    raw = f"{chunk.metadata.get('source', 'unknown')}|{chunk.metadata.get('page', 0)}|{chunk.page_content}"
    return hashlib.md5(raw.encode()).hexdigest()


def add_chunks(chunks: list[Document]) -> Chroma:
    """Add chunks to the vector store with stable IDs to prevent duplicates."""
    vs = get_vectorstore()
    ids = [chunk_id(c) for c in chunks]
    vs.add_documents(chunks, ids=ids)
    return vs