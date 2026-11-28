# ADR-0003: Use local HuggingFace embeddings

- **Status:** Accepted
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
We use the Gemini free tier, whose quota is limited per project (requests per minute and per day). Indexing a PDF means embedding dozens or hundreds of chunks, and re-indexing is common while learning.

## Decision
Embed text locally with `sentence-transformers/all-MiniLM-L6-v2` via `langchain-huggingface`. Keep Gemini quota for answering questions.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| Local MiniLM | Free, offline, no quota, fast on CPU | ~90 MB download, English-focused, less accurate than larger models |
| Gemini embeddings | Strong quality, one provider | Spends quota per chunk; rate limits slow indexing |
| Larger local model (bge) | Better quality | Slower, bigger |

## Consequences
**Good:** indexing never fails due to quota; zero cost.
**Bad:** model download on first run; heavier deploy image; must not mix embedding models in one collection (re-index if the model changes).

## Revisit when
Retrieval quality in Phase 7 is poor, documents are multilingual, or deployment size becomes a problem.
