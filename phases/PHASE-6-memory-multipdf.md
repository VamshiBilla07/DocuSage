# Phase 6: Chat Memory and Multiple PDFs

**Goal:** follow-up questions work, and you can chat across several documents.
**Time:** 3-4 days

## Part A: Conversational memory

### The problem
User: "What is the refund policy?" -> answer.
User: "And for international orders?" -> the retriever sees only this sentence and finds nothing useful.

### The fix: rewrite the follow-up into a standalone question
```python
REWRITE = ChatPromptTemplate.from_template(
    """Given the chat history and a follow-up question, rewrite the follow-up
as a standalone question. Return only the question.

History:
{history}

Follow-up: {question}

Standalone question:"""
)

def condense(question, history, llm):
    if not history:
        return question
    text = "\n".join(f"{m['role']}: {m['content']}" for m in history[-6:])
    return llm.invoke(REWRITE.invoke({"history": text, "question": question})).content
```

### Updated flow
```
history + question -> condense -> standalone question -> retrieve -> answer
```
Update `ask(question, history=None)`: condense first, retrieve with the standalone question, but show the user's original question in the UI. Keep only the last ~6 messages to control cost.

## Part B: Multiple PDFs

### 1. Stable IDs to prevent duplicates
```python
import hashlib

def chunk_id(chunk):
    raw = f"{chunk.metadata['source']}|{chunk.metadata.get('page')}|{chunk.page_content}"
    return hashlib.md5(raw.encode()).hexdigest()

vs.add_documents(chunks, ids=[chunk_id(c) for c in chunks])
```

### 2. Filter by document
```python
retriever_kwargs = {"k": 4}
if selected_file:
    retriever_kwargs["filter"] = {"source": selected_file}
docs = vs.similarity_search(question, **retriever_kwargs)
```
Add a sidebar `st.selectbox("Search in", ["All documents"] + list(indexed))`.

### 3. Other ideas
- A "Clear chat" button
- A "Delete document" button (`vs.delete(where={"source": name})` or via the underlying collection)
- Show which document each source came from

## Done when
- [ ] "And what about X?" follow-ups give correct answers
- [ ] Two PDFs indexed; questions retrieve from the right one
- [ ] Uploading the same PDF twice creates no duplicates
- [ ] Document filter works

Commit: `git commit -am "Phase 6: memory and multi-pdf"`
