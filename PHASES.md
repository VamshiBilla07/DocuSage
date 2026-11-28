# DocuSage: All Phases in One File

Build in order. Finish each phase's "Done when" list before moving on. Commit to git after every phase.
Stack: Python, LangChain, Chroma, local HuggingFace embeddings, Gemini API (free tier), Streamlit, optional FastAPI.

## Table of Contents
| # | Phase | Output | Time |
|---|---|---|---|
| 0 | Setup and first LLM call | "Hello" from Gemini | 1-2 days |
| 1 | Load and chunk the PDF | Chunks with page metadata | 1-2 days |
| 2 | Embeddings and vector DB | Search returns relevant chunks | 2-3 days |
| 3 | The RAG chain | Terminal Q&A (MVP) | 2-3 days |
| 4 | Citations | File + page under answers | 1 day |
| 5 | Streamlit UI | Web chat app | 2-3 days |
| 6 | Memory and multiple PDFs | Follow-ups, multi-doc | 3-4 days |
| 7 | Evaluate and improve | Measured quality gains | 3-5 days |
| 8 | Deploy and portfolio | Live link, polished repo | 2-3 days |
| 9 | FastAPI layer (optional) | HTTP API | 2-3 days |
| 10 | Tests and CI | Green pipeline | 2-3 days |

Gemini note: the code uses `google_genai:gemini-2.5-flash` as an example. Model names change, so check the current list in Google AI Studio and keep the name in `rag/config.py`.

---

# Phase 0: Setup and First LLM Call

**Goal:** a working environment and proof that your API key works.
**Time:** 1-2 days

## Steps

### 1. Create the project
```bash
mkdir docusage && cd docusage
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install langchain langchain-community langchain-text-splitters langchain-chroma \
  langchain-huggingface sentence-transformers chromadb pypdf streamlit python-dotenv
```
Then install ONE provider package:
```bash
pip install langchain-google-genai    # Gemini
# or: pip install langchain-anthropic  # Claude
# or: pip install langchain-openai     # OpenAI
```
Save versions:
```bash
pip freeze > requirements.txt
```

### 3. Protect your secrets
Create `.gitignore`:
```
venv/
.env
chroma_db/
__pycache__/
*.pyc
```
Create `.env` (never commit):
```
GOOGLE_API_KEY=your_key_here
# or ANTHROPIC_API_KEY=...
# or OPENAI_API_KEY=...
```
Create `.env.example` with the same names but empty values.

### 4. Hello, LLM
Create `hello.py`:
```python
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

# Pick one (check provider docs for current model names):
llm = init_chat_model("google_genai:gemini-2.5-flash", temperature=0)
# llm = init_chat_model("anthropic:claude-sonnet-4-5", temperature=0)
# llm = init_chat_model("openai:gpt-4o-mini", temperature=0)

response = llm.invoke("Say hello in one sentence.")
print(response.content)
```
Run: `python hello.py`

### 5. Git
```bash
git init
git add .
git commit -m "Phase 0: setup"
```

## Done when
- [ ] The LLM prints a reply
- [ ] `.env` is listed in `.gitignore`
- [ ] You understand what `llm.invoke()` does

## Learn
- What is a "message" object (`response.content`)?
- Try changing the prompt. Try temperature 0 vs 1.

## If stuck
See [TROUBLESHOOTING](../docs/TROUBLESHOOTING.md).

---

# Phase 1: Load and Chunk the PDF

**Goal:** turn a PDF into small text pieces that remember their page number.
**Time:** 1-2 days

## Concepts
- **Loader:** reads the file; `PyPDFLoader` gives one `Document` per page
- **Document:** has `page_content` (text) and `metadata` (source, page)
- **Chunking:** splitting long text into smaller pieces for better search

## Steps

### 1. Add a sample PDF
Put a 5-10 page PDF in `data/` (a research paper, manual, or notes).

### 2. Create `rag/__init__.py` (empty) and `rag/loader.py`
```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_pdf(path: str):
    """Return a list of Documents, one per page."""
    return PyPDFLoader(path).load()


def split_documents(docs, chunk_size=1000, chunk_overlap=150):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def load_and_chunk(path: str, chunk_size=1000, chunk_overlap=150):
    return split_documents(load_pdf(path), chunk_size, chunk_overlap)
```

### 3. Test it: `test_phase1.py`
```python
from rag.loader import load_pdf, load_and_chunk

path = "data/sample.pdf"
pages = load_pdf(path)
chunks = load_and_chunk(path)

print("Pages:", len(pages))
print("Chunks:", len(chunks))
print("--- Chunk 0 ---")
print(chunks[0].page_content)
print(chunks[0].metadata)   # {'source': 'data/sample.pdf', 'page': 0}
```

### 4. Experiment
Try `chunk_size` 300, 1000, 2000. Look at how the chunks change. Too small loses context; too large dilutes meaning.

## Notes
- `page` is **0-indexed**. Add 1 when showing users.
- If `page_content` is empty or garbage, the PDF is likely scanned images. You would need OCR (e.g. `pytesseract`). Use a text-based PDF for now.

## Done when
- [ ] Page count matches the real PDF
- [ ] Chunks look readable
- [ ] Every chunk has `page` in metadata
- [ ] You can explain chunk size vs overlap

Commit: `git commit -am "Phase 1: loader"`

---

# Phase 2: Embeddings and Vector Database

**Goal:** store chunks so you can search them by meaning.
**Time:** 2-3 days. This is the heart of RAG.

## Concepts
- **Embedding model:** text -> vector (list of numbers)
- **Vector DB (Chroma):** stores vectors and finds the nearest ones
- **Similarity search:** "which chunks are closest to this question?"
- **Persistence:** saving the DB to disk so you do not re-embed every run

## Steps

### 1. `rag/config.py`
```python
CHROMA_DIR = "chroma_db"
COLLECTION = "pdf_chunks"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
TOP_K = 4
```

### 2. `rag/vectorstore.py`
```python
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from rag.config import CHROMA_DIR, COLLECTION, EMBED_MODEL


def get_embeddings():
    return HuggingFaceEmbeddings(model_name=EMBED_MODEL)


def get_vectorstore():
    return Chroma(
        collection_name=COLLECTION,
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR,
    )


def add_chunks(chunks):
    vs = get_vectorstore()
    vs.add_documents(chunks)
    return vs
```
The first run downloads the embedding model (~90 MB). That is normal.

### 3. Test: `test_phase2.py`
```python
from rag.loader import load_and_chunk
from rag.vectorstore import add_chunks, get_vectorstore

chunks = load_and_chunk("data/sample.pdf")
add_chunks(chunks)

vs = get_vectorstore()
results = vs.similarity_search("What is this document about?", k=4)
for r in results:
    print("PAGE", r.metadata["page"] + 1)
    print(r.page_content[:300])
    print("-----")
```

### 4. Check retrieval quality
Write 5 questions whose answers you know are in the PDF. For each, check whether the right chunk appears in the top 4. If not, tune chunk size or k.

## Common pitfall: duplicates
Running the test twice adds the same chunks twice. Delete the `chroma_db/` folder to reset, or use stable IDs (Phase 6).

## Done when
- [ ] `chroma_db/` folder exists
- [ ] Search returns relevant chunks for 4 of 5 test questions
- [ ] You can explain what an embedding is to a friend

## Bonus
Use `similarity_search_with_score` and look at the scores.

Commit: `git commit -am "Phase 2: vector store"`

---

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

---

# Phase 4: Citations

**Goal:** every answer shows where it came from.
**Time:** 1 day

## Why
Citations let users verify answers and build trust. They are what separates a demo from a real tool.

## Steps

### 1. Add a helper in `rag/chain.py`
```python
import os

def format_sources(docs):
    seen = {}
    for d in docs:
        name = os.path.basename(d.metadata.get("source", "unknown"))
        page = d.metadata.get("page", 0) + 1
        seen.setdefault((name, page), d.page_content[:200].replace("\n", " "))
    return [
        {"file": f, "page": p, "snippet": s}
        for (f, p), s in sorted(seen.items())
    ]
```

### 2. Return sources from `ask`
```python
def ask(question: str):
    ...
    return answer, format_sources(docs)
```

### 3. Update `cli.py`
```python
answer, sources = ask(q)
print("\n", answer)
print("\nSources:")
for s in sources:
    print(f" - {s['file']}, page {s['page']}: {s['snippet']}...")
```

## Optional upgrade: inline citations
Ask the LLM to cite pages in the text: add to the prompt
`"After each claim, cite the page like (p. 3)."`
Then compare with the metadata-based sources. If they disagree, trust the metadata.

## Done when
- [ ] Each answer lists file + page
- [ ] Page numbers match the real PDF (check 3 manually)

Commit: `git commit -am "Phase 4: citations"`

---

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

---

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

---

# Phase 7: Evaluate and Improve

**Goal:** improve answer quality with evidence, not guesses.
**Time:** 3-5 days

## 1. Build a test set (`eval/questions.json`)
At least 15 questions for one PDF:
```json
[
  {"q": "What is the main conclusion?", "expected_page": 8, "keywords": ["accuracy", "95%"]},
  {"q": "Who won the 2018 World Cup?", "expected_page": null, "keywords": []}
]
```
Include: easy facts, multi-part questions, numbers, and 3+ unanswerable questions.

## 2. Measure
### Retrieval hit rate
Did the expected page appear in the top-k?
```python
hit = any(d.metadata["page"] + 1 == item["expected_page"] for d in docs)
```
### Answer check
Does the answer contain the expected keywords? For unanswerable questions, does it say it cannot find the answer?

Print a table and record the baseline score.

## 3. Improvement experiments
Change ONE thing at a time and re-run the test set.

| Experiment | Try |
|---|---|
| Chunk size | 500 / 1000 / 1500 |
| Overlap | 50 / 150 / 300 |
| top-k | 3 / 4 / 6 / 8 |
| Embedding model | `all-MiniLM-L6-v2` vs `BAAI/bge-small-en-v1.5` |
| MMR search | `search_type="mmr"` for diverse results |
| Prompt wording | Stricter vs friendlier |
| Reranker | Cross-encoder to re-sort top 10 into top 4 |
| Hybrid search | BM25 keyword + vector |

## 4. Log results (`eval/RESULTS.md`)
| Date | Change | Hit rate | Answer score | Notes |
|---|---|---|---|---|

## Done when
- [ ] Baseline score recorded
- [ ] At least 3 experiments logged
- [ ] You can explain why the best setup won

Commit: `git commit -am "Phase 7: evaluation"`

---

# Phase 8: Deploy and Portfolio

**Goal:** a live link and a GitHub repo you are proud of.
**Time:** 2-3 days

## 1. Pre-flight checklist
- [ ] `.env` is NOT in git history (`git log --all -- .env` shows nothing). If a key leaked, **rotate it** immediately.
- [ ] `requirements.txt` is up to date
- [ ] Errors are handled (missing key, empty PDF, scanned PDF, API failure)
- [ ] Upload size limit and file type check
- [ ] No hard-coded local paths

## 2. Deploy options
| Option | Notes |
|---|---|
| **Streamlit Community Cloud** | Free, easiest. Connect GitHub, set secrets in the dashboard |
| Hugging Face Spaces | Free, supports Streamlit |
| Render / Railway | More control, may cost money |
| Docker + any VPS | Most flexible |

### Streamlit Community Cloud steps
1. Push the repo to GitHub
2. Go to share.streamlit.io, create a new app, pick `app.py`
3. Add API keys under **Secrets** (not in code)
4. Deploy

Note: free hosts have ephemeral disk, so the Chroma DB may reset on restart. That is fine for a demo; state it in the README.

## 3. Cost and safety
- Set a spending limit on your API account
- Consider a daily request cap in the app
- Do not let strangers burn your key: add a password gate (`st.text_input` + secret) or let users enter their own key

## 4. README for your repo
Include:
- One-line pitch + live demo link
- GIF or screenshots
- Architecture diagram
- Tech stack
- How to run locally
- What you learned and what you would improve
- Evaluation results from Phase 7

## 5. Share
- Pin the repo on GitHub
- Post a short write-up on LinkedIn/X with a demo GIF
- Add to your resume: "Built a RAG app with LangChain, Chroma, and Streamlit with citation-backed answers; improved retrieval hit rate from X% to Y%."

## 6. What next
- Project 34: Support Chatbot with Memory (you already built most of it)
- Project 35: Meeting-Booking AI Agent (tool calling)
- Stretch: streaming, reranking, hybrid search, OCR for scanned PDFs

Commit and tag: `git tag v1.0`

---

# Phase 9: FastAPI Service Layer (Optional)

**Goal:** expose your RAG pipeline over HTTP so any frontend can use it.
**Time:** 2-3 days
**Read first:** `docs/api/internal-api.md` and `docs/adr/ADR-0009-optional-fastapi-layer.md`

## Concepts
- **REST endpoint:** a URL your app answers (`POST /chat`)
- **Pydantic model:** validates request bodies
- **Thin API:** the API only calls `rag/`; no logic is duplicated

## Steps
1. Install: `pip install fastapi uvicorn python-multipart`
2. Create `api/__init__.py` and `api/main.py` using the starter code in `docs/api/internal-api.md`
3. Add `GET /documents` and `DELETE /documents/{file}` (list and delete by `source` metadata)
4. Add the error shape `{"error": {"code", "message"}}` everywhere
5. Add `SERVICE_API_KEY` to `.env` and require `X-API-Key`
6. Run: `uvicorn api.main:app --reload`, then open `http://localhost:8000/docs`
7. Test with curl:
```bash
curl -F "file=@data/sample.pdf" http://localhost:8000/documents
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" \
  -d '{"question": "What is this document about?"}'
```
8. Catch Gemini 429 errors and return `429 RATE_LIMITED`

## Done when
- [ ] Upload, chat, list, delete all work from `/docs`
- [ ] Wrong API key returns 401
- [ ] Quota errors return a clean 429, not a crash
- [ ] Streamlit still works (it can keep calling `rag/` directly)

Commit: `git commit -am "Phase 9: FastAPI layer"`

---

# Phase 10: Tests and CI

**Goal:** catch bugs automatically and keep the project healthy.
**Time:** 2-3 days

## Steps
1. `pip install pytest ruff` and create `tests/`
2. Unit tests (no API calls):
   - `test_loader.py`: chunk count > 0, every chunk has `source` and `page`
   - `test_citations.py`: duplicate pages collapse, pages are 1-indexed
   - `test_vectorstore.py`: use a temp directory; ingesting twice does not duplicate
   - `test_chain.py`: **mock the LLM**; empty retrieval returns the fallback with no LLM call
3. Mock example:
```python
from unittest.mock import MagicMock, patch

def test_empty_docs_skips_llm():
    with patch("rag.chain.get_llm") as get_llm:
        get_llm.return_value = MagicMock()
        # call your function with docs=[] and assert get_llm().invoke was not called
```
4. API tests with FastAPI's `TestClient` for `/health` and error cases
5. Lint: `ruff check .`
6. GitHub Actions: create `.github/workflows/ci.yml`
```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements.txt pytest ruff
      - run: ruff check .
      - run: pytest -q
```
CI must never use the real Gemini key. Tests mock the LLM.

## Done when
- [ ] `pytest` passes locally and in GitHub Actions
- [ ] CI badge added to the README
- [ ] Core logic has at least one test per agent

Commit: `git commit -am "Phase 10: tests and CI"`
