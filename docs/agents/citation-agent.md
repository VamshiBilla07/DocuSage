# Citation Agent

**Purpose:** list where the answer came from, using chunk metadata (not the LLM).
**Uses Gemini:** No.
**Code:** `rag/chain.py` (`format_sources`)

## Input
`docs: list[Document]` returned by the Retrieval Agent

## Output
```python
[{"file": "report.pdf", "page": 3, "snippet": "first ~200 chars..."}]
```

## Rules
- Page shown to users = `metadata["page"] + 1`
- De-duplicate by (file, page); sort by file then page
- Use metadata as the source of truth; if the LLM's inline "(p. 3)" disagrees, trust metadata
- Snippets are trimmed and newline-free

## Limitation
Citations show what was *retrieved*, not proof that the model used every chunk. Be honest about that in the UI ("Sources consulted").

## Tests
- Two chunks on the same page produce one citation
- Page numbers are 1-indexed
