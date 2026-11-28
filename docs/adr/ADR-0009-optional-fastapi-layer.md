# ADR-0009: Add an optional FastAPI layer

- **Status:** Proposed
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
Streamlit calls `rag/` directly, which is fine for the MVP. A separate frontend, mobile app, or backend-skills practice would need an HTTP API.

## Decision
Add `api/main.py` (FastAPI) as a thin wrapper over `rag/`, documented in `docs/api/internal-api.md`. It is optional and must not duplicate logic.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| FastAPI | Typed, auto docs at `/docs`, popular | Another service to run and deploy |
| Flask | Simple | Less built-in validation/docs |
| No API | Least work | No other clients possible |

## Consequences
**Good:** enables new frontends; good portfolio material; testable via curl.
**Bad:** needs auth and rate limiting before public deployment, or strangers can burn the Gemini quota.

## Revisit when
We build a non-Streamlit frontend. Move status to Accepted at that point.
