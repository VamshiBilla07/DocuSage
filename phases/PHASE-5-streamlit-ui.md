# Phase 5: Streamlit UI

**Goal:** a web chat app with PDF upload.
**Time:** 2-3 days

## Concepts
- Streamlit re-runs the script on every interaction
- `st.session_state` keeps data between runs
- `st.chat_message` and `st.chat_input` give a chat look

## `app.py`
```python
import os
import tempfile
import streamlit as st
from rag.loader import load_and_chunk
from rag.vectorstore import add_chunks
from rag.chain import ask

st.set_page_config(page_title="DocuSage", page_icon="📄")
st.title("📄 DocuSage")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "indexed" not in st.session_state:
    st.session_state.indexed = set()

# Sidebar: upload
with st.sidebar:
    st.header("Upload")
    files = st.file_uploader("PDF files", type="pdf", accept_multiple_files=True)
    if files:
        for f in files:
            if f.name in st.session_state.indexed:
                continue
            with st.spinner(f"Indexing {f.name}..."):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(f.read())
                chunks = load_and_chunk(tmp.name)
                for c in chunks:
                    c.metadata["source"] = f.name   # nice name for citations
                add_chunks(chunks)
                os.unlink(tmp.name)
                st.session_state.indexed.add(f.name)
            st.success(f"Indexed {f.name} ({len(chunks)} chunks)")

# Chat history
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        if m.get("sources"):
            with st.expander("Sources"):
                for s in m["sources"]:
                    st.markdown(f"**{s['file']}, p. {s['page']}**: {s['snippet']}...")

# Input
if question := st.chat_input("Ask about your PDF"):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer, sources = ask(question)
        st.markdown(answer)
        with st.expander("Sources"):
            for s in sources:
                st.markdown(f"**{s['file']}, p. {s['page']}**: {s['snippet']}...")
    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "sources": sources}
    )
```

Run: `streamlit run app.py`

## Cache the vector store (speeds things up)
```python
@st.cache_resource
def cached_vs():
    return get_vectorstore()
```

## Done when
- [ ] Upload, index, ask, get answer + sources in the browser
- [ ] Errors show a friendly message (wrap `ask` in try/except)
- [ ] Re-uploading the same file does not duplicate chunks

Commit: `git commit -am "Phase 5: UI"`
