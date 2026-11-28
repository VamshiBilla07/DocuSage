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
