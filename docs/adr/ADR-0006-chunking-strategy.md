# ADR-0006: Chunk size 1000 / overlap 150

- **Status:** Accepted
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
Chunk size strongly affects retrieval. Too small loses context; too large dilutes meaning and wastes tokens on the free tier.

## Decision
Use `RecursiveCharacterTextSplitter` with `chunk_size=1000` and `chunk_overlap=150` as the starting default, with top-k = 4. Values live in `rag/config.py`.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| 500 / 50 | Precise matches | Fragmented context |
| 1000 / 150 | Balanced | May split tables or long sections |
| 2000 / 300 | Rich context | Noisier retrieval, more tokens |
| Per-page chunks | Simple citations | Pages vary wildly in size |

## Consequences
Good starting point; tuned later with evidence from the Phase 7 evaluation. The splitter keeps page metadata so citations still work.

## Revisit when
Eval results (hit rate) favor another setting, or documents are mostly tables/code.
