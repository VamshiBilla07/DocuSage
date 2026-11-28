"""Tests for the vector store."""

import tempfile
import shutil
from langchain_core.documents import Document
from rag.vectorstore import get_embeddings, get_vectorstore, add_chunks, chunk_id


def test_embeddings_load():
    """Test that embedding model loads."""
    embeddings = get_embeddings()
    assert embeddings is not None
    # Test embedding a simple text
    vec = embeddings.embed_query("test")
    assert isinstance(vec, list)
    assert len(vec) > 0


def test_chunk_id_stable():
    """Test that chunk IDs are stable for same content."""
    doc1 = Document(page_content="Hello world", metadata={"source": "test.pdf", "page": 0})
    doc2 = Document(page_content="Hello world", metadata={"source": "test.pdf", "page": 0})
    assert chunk_id(doc1) == chunk_id(doc2)


def test_chunk_id_different_content():
    """Test that different content produces different IDs."""
    doc1 = Document(page_content="Hello world", metadata={"source": "test.pdf", "page": 0})
    doc2 = Document(page_content="Goodbye world", metadata={"source": "test.pdf", "page": 0})
    assert chunk_id(doc1) != chunk_id(doc2)


def test_add_chunks_no_duplicates(tmp_path):
    """Test that adding same chunks twice doesn't create duplicates."""
    # Use a temp directory for Chroma
    chroma_dir = tmp_path / "chroma_test"

    # Patch the config
    import rag.vectorstore as vs_module
    original_chroma_dir = vs_module.CHROMA_DIR
    vs_module.CHROMA_DIR = str(chroma_dir)

    try:
        # Create test chunks
        chunks = [
            Document(page_content="Test content 1", metadata={"source": "test.pdf", "page": 0}),
            Document(page_content="Test content 2", metadata={"source": "test.pdf", "page": 1}),
        ]

        # Add chunks first time
        vs1 = add_chunks(chunks)
        count1 = vs1._collection.count()

        # Add same chunks second time
        vs2 = add_chunks(chunks)
        count2 = vs2._collection.count()

        # Count should be the same (no duplicates)
        assert count1 == count2
        assert count1 == 2
    finally:
        vs_module.CHROMA_DIR = original_chroma_dir
        # Cleanup
        if chroma_dir.exists():
            shutil.rmtree(chroma_dir)