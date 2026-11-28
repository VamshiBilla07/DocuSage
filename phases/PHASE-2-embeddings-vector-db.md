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
