# Architecture

## Two pipelines

### A. Indexing (runs once per PDF)
```
PDF -> Load pages -> Split into chunks -> Embed each chunk -> Store in Chroma
                                                     (chunk text + vector + metadata)
```

### B. Querying (runs for every question)
```
Question -> Embed question -> Search Chroma (top k chunks)
         -> Build prompt (instructions + chunks + question)
         -> LLM -> Answer + sources (from chunk metadata)
```

## Diagram
```
 [PDF] --> loader.py --> chunks --> vectorstore.py --> [Chroma DB]
                                                          |
 [User question] --> chain.py --> retriever ---------------+
                          |                top-k chunks
                          v
                      prompt + LLM --> answer + citations --> app.py (UI)
```

## Key design decisions
| Decision | Choice | Why |
|---|---|---|
| Chunk size | ~1000 chars, 150 overlap | Big enough for meaning, small enough for precise retrieval |
| top-k | 4 | Balance of context and noise |
| Temperature | 0 | Consistent factual answers |
| Embeddings | Local HuggingFace | Free, no API limits |
| Metadata | filename + page | Required for citations |

## Why overlap?
A sentence may be cut at a chunk boundary. Overlap keeps context on both sides.

## Failure modes to remember
1. **Bad chunks:** text extracted badly (scanned PDFs have no text)
2. **Bad retrieval:** right info exists but wasn't found
3. **Bad generation:** right chunks found but the LLM ignored them
Debug in that order.
