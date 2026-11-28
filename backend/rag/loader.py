"""Load and chunk PDF documents."""

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from rag.config import CHUNK_SIZE, CHUNK_OVERLAP


def load_pdf(path: str) -> list[Document]:
    """Return a list of Documents, one per page."""
    return PyPDFLoader(path).load()


def split_documents(
    docs: list[Document],
    chunk_size: int = CHUNK_SIZE,
    chunk_overlap: int = CHUNK_OVERLAP,
) -> list[Document]:
    """Split documents into chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def load_and_chunk(
    path: str,
    chunk_size: int = CHUNK_SIZE,
    chunk_overlap: int = CHUNK_OVERLAP,
) -> list[Document]:
    """Load a PDF and split it into chunks."""
    return split_documents(load_pdf(path), chunk_size, chunk_overlap)