# ADR-0002: Use LangChain as the framework

- **Status:** Accepted
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
The roadmap stack lists LangChain. We need loaders, splitters, vector store wrappers, and model wrappers that work with Gemini and Chroma.

## Decision
Use LangChain for loading, splitting, vector store, prompts, and the chat model wrapper. Keep our own thin functions in `rag/` so the app is not tied to LangChain internals.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| LangChain | Many integrations, lots of tutorials, matches roadmap | API and imports change often |
| LlamaIndex | Strong RAG focus | Another thing to learn |
| Raw SDKs only | Full control, fewer dependencies | More code to write |

## Consequences
**Good:** fast progress; easy to swap LLM or vector DB.
**Bad:** version churn. Pin versions in `requirements.txt` and wrap LangChain calls inside `rag/`.

## Revisit when
Upgrades keep breaking the code, or we need behavior LangChain makes awkward.
