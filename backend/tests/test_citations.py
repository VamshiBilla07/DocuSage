"""Tests for citation formatting."""

from rag.chain import format_sources
from langchain_core.documents import Document


def test_format_sources_basic():
    """Test basic source formatting."""
    docs = [
        Document(page_content="Content from page 1", metadata={"source": "doc.pdf", "page": 0}),
        Document(page_content="Content from page 2", metadata={"source": "doc.pdf", "page": 1}),
    ]
    sources = format_sources(docs)
    assert len(sources) == 2
    assert sources[0]["file"] == "doc.pdf"
    assert sources[0]["page"] == 1
    assert sources[1]["page"] == 2


def test_format_sources_deduplicates_pages():
    """Test that multiple chunks from same page are deduplicated."""
    docs = [
        Document(page_content="First chunk page 1", metadata={"source": "doc.pdf", "page": 0}),
        Document(page_content="Second chunk page 1", metadata={"source": "doc.pdf", "page": 0}),
        Document(page_content="Chunk page 2", metadata={"source": "doc.pdf", "page": 1}),
    ]
    sources = format_sources(docs)
    assert len(sources) == 2  # Two unique pages
    assert sources[0]["page"] == 1
    assert sources[1]["page"] == 2


def test_format_sources_pages_are_1_indexed():
    """Test that page numbers shown to users are 1-indexed."""
    docs = [
        Document(page_content="Content", metadata={"source": "doc.pdf", "page": 0}),
        Document(page_content="Content", metadata={"source": "doc.pdf", "page": 4}),
    ]
    sources = format_sources(docs)
    assert sources[0]["page"] == 1
    assert sources[1]["page"] == 5


def test_format_sources_different_files():
    """Test sources from different files."""
    docs = [
        Document(page_content="Content", metadata={"source": "file1.pdf", "page": 0}),
        Document(page_content="Content", metadata={"source": "file2.pdf", "page": 0}),
    ]
    sources = format_sources(docs)
    assert len(sources) == 2
    assert sources[0]["file"] == "file1.pdf"
    assert sources[1]["file"] == "file2.pdf"