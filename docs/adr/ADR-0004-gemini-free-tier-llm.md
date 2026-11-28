# ADR-0004: Use Gemini API free tier as the LLM

- **Status:** Accepted
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
The project owner has a free Gemini API key and no budget for paid APIs.

## Decision
Use a Gemini Flash model through `langchain-google-genai`, with `temperature=0`. Model name lives only in `rag/config.py`. Limit to at most 2 LLM calls per user question.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| Gemini free tier | Free, capable, easy key | Rate limits, free-tier data terms, limits can change |
| OpenAI / Claude API | High quality | Paid |
| Ollama local models | Free, private | Needs good hardware, slower, more setup |

## Consequences
**Good:** zero cost to build and demo.
**Bad:** 429 errors under load; quotas and model names change; do not upload sensitive documents without checking the current free-tier terms; public deployment needs protection against quota abuse.

Mitigations: retry with backoff, friendly error messages, skip the LLM when retrieval is empty, cache repeated questions.

## Revisit when
Quota blocks normal use, the app gets real users, or privacy needs rule out the free tier. LangChain's `init_chat_model` makes switching a one-line change.
