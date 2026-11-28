# ADR-0007: Use Streamlit for the UI

- **Status:** Accepted
- **Date:** 2026-11-26
- **Deciders:** Project owner

## Context
The builder is a beginner who knows Python, not JavaScript. We need file upload and a chat interface quickly, and free deployment.

## Decision
Use Streamlit (`st.chat_message`, `st.chat_input`, `st.file_uploader`). Keep logic in `rag/`; `app.py` only handles display.

## Options considered
| Option | Pros | Cons |
|---|---|---|
| Streamlit | Pure Python, fast, free hosting | Reruns script each interaction, limited layout control |
| Gradio | Also simple, good for demos | Less app-like control |
| React + FastAPI | Full control, portfolio value | Much more work for a beginner |

## Consequences
**Good:** a working UI in an afternoon.
**Bad:** state management quirks (`st.session_state`); not ideal for many concurrent users.

## Revisit when
We need a custom frontend (see ADR-0009).
