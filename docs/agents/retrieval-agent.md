# Retrieval Agent

**Purpose:** find the chunks most relevant to the question.
**Uses Gemini:** No.
**Code:** `rag/vectorstore.py`

## Input
- `question: str`
- `k: int` (default 4)
- `source_filter: str | None` (limit to one document)

## Output
`list[Document]` with `page_content` and `metadata` (`source`, `page`)

## Strategy (start simple, improve in Phase 7)
1. Similarity search, k=4
2. Try MMR for variety
3. Try a relevance score threshold to avoid weak matches
4. Later: hybrid (BM25 + vector), reranker

## Empty-result rule
If no chunk passes the threshold, return `[]`. The Answer Agent will then reply "I couldn't find that in the document." without calling the LLM, which also saves quota.

## Failure modes
| Failure | Handling |
|---|---|
| Empty vector store | Return a clear "upload a PDF first" error |
| Wrong chunks | Print and inspect; tune chunking, k, model |
| Repeated near-duplicates | Use MMR |

## Tests
- Known question returns the known page in top-k
- Filter returns only chunks from that source
