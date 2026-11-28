"""Tests for the RAG chain."""

from unittest.mock import MagicMock, patch
from rag.chain import ask, format_context, condense_question
from langchain_core.documents import Document


def test_format_context():
    """Test context formatting includes page numbers."""
    docs = [
        Document(page_content="Content 1", metadata={"page": 0}),
        Document(page_content="Content 2", metadata={"page": 1}),
    ]
    context = format_context(docs)
    assert "[Page 1]" in context
    assert "[Page 2]" in context
    assert "Content 1" in context
    assert "Content 2" in context


def test_empty_docs_skips_llm():
    """Test that empty retrieval returns fallback without calling LLM."""
    with patch("rag.chain.get_vectorstore") as mock_vs, \
         patch("rag.chain.get_llm") as mock_llm:

        # Mock empty retrieval
        mock_vs.return_value.similarity_search.return_value = []

        answer, sources = ask("What is this about?")

        # Should return fallback message
        assert "couldn't find" in answer.lower()
        assert sources == []

        # LLM should NOT have been called
        mock_llm.assert_not_called()


def test_ask_calls_llm_with_context():
    """Test that ask calls LLM with formatted context when docs exist."""
    mock_docs = [
        Document(page_content="Test content", metadata={"source": "test.pdf", "page": 0})
    ]

    with patch("rag.chain.get_vectorstore") as mock_vs, \
         patch("rag.chain.get_llm") as mock_llm:

        mock_vs.return_value.similarity_search.return_value = mock_docs
        mock_llm.return_value.invoke.return_value = MagicMock(content="Test answer")

        answer, sources = ask("What is this about?")

        # Should call LLM
        mock_llm.return_value.invoke.assert_called_once()

        # Check the prompt includes context
        call_args = mock_llm.return_value.invoke.call_args[0][0]
        assert "Test content" in str(call_args)
        assert "Page 1" in str(call_args)

        assert answer == "Test answer"
        assert len(sources) == 1


def test_condense_question_no_history():
    """Test that condense_question returns original question when no history."""
    result = condense_question("What is this?", [])
    assert result == "What is this?"


def test_condense_question_with_history():
    """Test that condense_question rewrites follow-up."""
    with patch("rag.chain.get_llm") as mock_llm:
        mock_llm.return_value.invoke.return_value = MagicMock(content="Standalone question")

        history = [
            {"role": "user", "content": "What is the refund policy?"},
            {"role": "assistant", "content": "The policy is 30 days."},
        ]
        result = condense_question("And for international?", history)

        mock_llm.return_value.invoke.assert_called_once()
        assert result == "Standalone question"