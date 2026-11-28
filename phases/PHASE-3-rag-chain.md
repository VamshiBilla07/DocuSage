# Phase 3: The RAG Chain

**Goal:** question in, grounded answer out.
**Time:** 2-3 days

## Concepts
- **Retriever:** gets relevant chunks
- **Prompt template:** instructions + context + question
- **Grounding:** forcing the LLM to answer only from the context

## `rag/chain.py`
```python
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from rag.vectorstore import get_vectorstore
from rag.config import TOP_K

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


def get_llm():
    return init_chat_model("google_genai:gemini-2.5-flash", temperature=0)


def format_context(docs):
    return "\n\n".join(
        f"[Page {d.metadata.get('page', 0) + 1}]\n{d.page_content}" for d in docs
    )


def ask(question: str):
    vs = get_vectorstore()
    docs = vs.similarity_search(question, k=TOP_K)
    messages = PROMPT.invoke(
        {"context": format_context(docs), "question": question}
    )
    answer = get_llm().invoke(messages).content
    return answer, docs
```

## Terminal chat: `cli.py`
```python
from rag.chain import ask

while True:
    q = input("\nAsk (or 'quit'): ")
    if q.lower() == "quit":
        break
    answer, docs = ask(q)
    print("\n", answer)
```

## Test cases
1. A question clearly answered in the PDF
2. A question partly answered
3. An unrelated question ("Who won the 2018 World Cup?") -> must say it can't find it
4. A vague question ("tell me more")

## Done when
- [ ] Correct answers for the in-document questions
- [ ] Refuses unrelated questions
- [ ] You can explain the whole flow from memory

Commit: `git commit -am "Phase 3: RAG chain (MVP)"`
