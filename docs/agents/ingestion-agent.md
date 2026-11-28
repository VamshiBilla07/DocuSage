# Ingestion Agent

**Purpose:** turn an uploaded PDF into searchable chunks stored in Chroma.
**Uses Gemini:** No (local embeddings).
**Code:** `rag/loader.py`, `rag/vectorstore.py`

## Input
- PDF file path (or uploaded bytes saved to a temp file)
- Display name (original file name)

## Steps
1. `PyPDFLoader` loads one `Document` per page
2. Drop pages with empty text; warn if all pages are empty (likely scanned)
3. `RecursiveCharacterTextSplitter` (1000 chars, 150 overlap)
4. Set `metadata["source"]` to the display name
5. Compute stable ID per chunk (hash of source + page + text)
6. Embed locally and `add_documents(chunks, ids=ids)` to Chroma

## Output
`{"file": str, "pages": int, "chunks": int}`

## Failure modes
| Failure | Handling |
|---|---|
| Corrupt or encrypted PDF | Raise `IngestionError("Could not read PDF")` |
| No extractable text | Raise `IngestionError("PDF has no text (scanned?)")` |
| Duplicate upload | Stable IDs make it idempotent |
| Huge PDF | Enforce a max pages/size limit in config |

## Tests
- Chunk count > 0 for a sample PDF
- Every chunk has `source` and `page`
- Ingesting twice does not increase the collection count
