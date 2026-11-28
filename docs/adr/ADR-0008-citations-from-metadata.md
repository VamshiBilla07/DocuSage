# ADR-0008: Build citations from chunk metadata

- **Status:** Accepted
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
Users need to verify answers. We could ask the LLM to write citations, or compute them ourselves.

## Decision
Generate the sources list from retrieved chunk metadata (`source`, `page`) in code. Optionally let the LLM add inline "(p. N)" mentions, but metadata is the source of truth.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| Metadata-based | Deterministic, no hallucinated pages, no extra LLM call | Shows what was retrieved, not necessarily what was used |
| LLM-written citations | Fine-grained, inline | Can invent or mis-number pages |
| Both | Best UX | Need to handle disagreement |

## Consequences
Reliable page references at no quota cost. UI labels them "Sources consulted" to stay honest.

## Revisit when
We want sentence-level attribution (e.g. structured output with quoted spans).
