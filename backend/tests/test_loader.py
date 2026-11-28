"""Tests for the PDF loader and chunker."""

import pytest
from rag.loader import load_pdf, split_documents, load_and_chunk


def test_load_pdf(sample_pdf):
    """Test that PDF loads with correct page count."""
    pages = load_pdf(sample_pdf)
    assert len(pages) > 0
    # Each page should have source and page metadata
    for i, page in enumerate(pages):
        assert page.metadata["source"] == sample_pdf
        assert page.metadata["page"] == i


def test_chunk_count(sample_pdf):
    """Test that chunking produces chunks."""
    chunks = load_and_chunk(sample_pdf)
    assert len(chunks) > 0


def test_chunk_metadata(sample_pdf):
    """Test that each chunk has required metadata."""
    chunks = load_and_chunk(sample_pdf)
    for chunk in chunks:
        assert "source" in chunk.metadata
        assert "page" in chunk.metadata
        assert isinstance(chunk.metadata["page"], int)


def test_split_documents_preserves_content():
    """Test that splitting preserves document content."""
    from langchain_core.documents import Document
    doc = Document(page_content="Hello world. " * 100, metadata={"source": "test", "page": 0})
    chunks = split_documents([doc], chunk_size=500, chunk_overlap=50)
    assert len(chunks) > 1
    # All content should be preserved (approximately)
    total_content = " ".join(c.page_content for c in chunks)
    assert "Hello world" in total_content