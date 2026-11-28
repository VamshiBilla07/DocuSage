# ADR-0005: Use Chroma as the vector database

- **Status:** Accepted
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
We need a vector store that a beginner can run locally with no account, that persists to disk, and supports metadata filters (for per-document search).

## Decision
Use Chroma with a local `persist_directory` (`chroma_db/`).

## Options considered
| Option | Pros | Cons |
|---|---|---|
| Chroma | Local, simple, persistent, metadata filters | Not built for large multi-user production |
| FAISS | Very fast, popular | Persistence and metadata handling are more manual |
| Pinecone / hosted DBs | Scalable, managed | Signup, limits, cost, overkill |
| pgvector | Production-grade | Requires Postgres setup |

## Consequences
**Good:** zero setup; easy to inspect and reset (delete the folder).
**Bad:** free hosting often has ephemeral disks, so data can vanish on restart; single-process friendly only.

## Revisit when
We need multi-user persistence, large corpora, or reliable hosted storage.
