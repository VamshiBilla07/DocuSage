"""RAG chain: retrieve, generate answer, and format citations."""

import os
from typing import Optional
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document
from rag.vectorstore import get_vectorstore
from rag.config import TOP_K, LLM_MODEL, LLM_TEMPERATURE

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

PROMPT = ChatPromptTemplate.from_template(
    """You are a helpful assistant answering questions about a document.
Use ONLY the context below. If the answer is not in the context,
say "I couldn't find that in the document." Do not guess.

Context:
{context}

Question: {question}

Answer:"""
)

REWRITE = ChatPromptTemplate.from_template(
    """Given the chat history and a follow-up question, rewrite the follow-up
as a standalone question. Return only the question.

History:
{history}

Follow-up: {question}

Standalone question:"""
)


def get_llm():
    """Return the LLM instance."""
    return init_chat_model(LLM_MODEL, temperature=LLM_TEMPERATURE)


def format_context(docs: list[Document]) -> str:
    """Format retrieved documents into context string with page citations."""
    return "\n\n".join(
        f"[Page {d.metadata.get('page', 0) + 1}]\n{d.page_content}" for d in docs
    )


def format_sources(docs: list[Document]) -> list[dict]:
    """Format sources for display: file, page, snippet."""
    seen = {}
    for d in docs:
        name = os.path.basename(d.metadata.get("source", "unknown"))
        page = d.metadata.get("page", 0) + 1
        seen.setdefault((name, page), d.page_content[:200].replace("\n", " "))
    return [
        {"file": f, "page": p, "snippet": s}
        for (f, p), s in sorted(seen.items())
    ]


def condense_question(question: str, history: list[dict]) -> str:
    """Rewrite a follow-up question into a standalone question."""
    if not history:
        return question
    # Keep last 6 messages to control cost
    recent_history = history[-6:]
    text = "\n".join(f"{m['role']}: {m['content']}" for m in recent_history)
    llm = get_llm()
    return llm.invoke(REWRITE.invoke({"history": text, "question": question})).content


def ask(question: str, history: Optional[list[dict]] = None) -> tuple[str, list[dict]]:
    """
    Ask a question and get an answer with sources.

    Args:
        question: The user's question.
        history: Optional chat history for follow-up questions.

    Returns:
        Tuple of (answer, sources).
    """
    # Condense follow-up questions
    standalone_question = condense_question(question, history or [])

    # Retrieve relevant chunks
    vs = get_vectorstore()
    docs = vs.similarity_search(standalone_question, k=TOP_K)

    # If no relevant docs found, return fallback without calling LLM
    if not docs:
        return "I couldn't find that in the document.", []

    # Generate answer
    messages = PROMPT.invoke(
        {"context": format_context(docs), "question": question}
    )
    answer = get_llm().invoke(messages).content

    # Format sources
    sources = format_sources(docs)

    return answer, sources