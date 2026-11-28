# ADR-0001: Use RAG instead of fine-tuning

- **Status:** Accepted
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
We want an LLM to answer questions about users' own PDFs, with sources. The documents change per user and per upload. Budget is zero; skill level is beginner.

## Decision
Use Retrieval-Augmented Generation: retrieve relevant chunks at question time and pass them to the LLM.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| RAG | No training, instant updates, citations possible, cheap | Quality depends on retrieval |
| Fine-tuning | Can change style/behavior | Costly, slow, bad at adding fresh facts, no natural citations |
| Paste whole PDF in prompt | Simplest | Hits context/quota limits, noisy, no citations |

## Consequences
**Good:** works with any new PDF immediately; answers traceable to pages; learnable.
**Bad:** need chunking, embeddings, and a vector DB; retrieval bugs cause bad answers.

## Revisit when
Documents become tiny enough to fit comfortably in the context window, or we need a specialized writing style.
