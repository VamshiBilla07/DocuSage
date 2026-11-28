---
description: Pre-demo readiness check for the hackathon
---
Go through the "Demo checklist" and "Fallback plan" in `HACKATHON.md` and verify what you can from the repo:
- Sample PDFs exist and `chroma_db/` is populated
- `.env.example` exists, `.env` is gitignored, no secrets in tracked files (`git ls-files`, grep for key patterns)
- App starts without errors (`streamlit run app.py`, check logs only)
- Error handling exists for 429 and empty retrieval
- README has run instructions
Output a pass/fail list and the top 3 risks. Do not call the Gemini API unless I say so.
