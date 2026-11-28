# Phase 8: Deploy and Portfolio

**Goal:** a live link and a GitHub repo you are proud of.
**Time:** 2-3 days

## 1. Pre-flight checklist
- [ ] `.env` is NOT in git history (`git log --all -- .env` shows nothing). If a key leaked, **rotate it** immediately.
- [ ] `requirements.txt` is up to date
- [ ] Errors are handled (missing key, empty PDF, scanned PDF, API failure)
- [ ] Upload size limit and file type check
- [ ] No hard-coded local paths

## 2. Deploy options
| Option | Notes |
|---|---|
| **Streamlit Community Cloud** | Free, easiest. Connect GitHub, set secrets in the dashboard |
| Hugging Face Spaces | Free, supports Streamlit |
| Render / Railway | More control, may cost money |
| Docker + any VPS | Most flexible |

### Streamlit Community Cloud steps
1. Push the repo to GitHub
2. Go to share.streamlit.io, create a new app, pick `app.py`
3. Add API keys under **Secrets** (not in code)
4. Deploy

Note: free hosts have ephemeral disk, so the Chroma DB may reset on restart. That is fine for a demo; state it in the README.

## 3. Cost and safety
- Set a spending limit on your API account
- Consider a daily request cap in the app
- Do not let strangers burn your key: add a password gate (`st.text_input` + secret) or let users enter their own key

## 4. README for your repo
Include:
- One-line pitch + live demo link
- GIF or screenshots
- Architecture diagram
- Tech stack
- How to run locally
- What you learned and what you would improve
- Evaluation results from Phase 7

## 5. Share
- Pin the repo on GitHub
- Post a short write-up on LinkedIn/X with a demo GIF
- Add to your resume: "Built a RAG app with LangChain, Chroma, and Streamlit with citation-backed answers; improved retrieval hit rate from X% to Y%."

## 6. What next
- Project 34: Support Chatbot with Memory (you already built most of it)
- Project 35: Meeting-Booking AI Agent (tool calling)
- Stretch: streaming, reranking, hybrid search, OCR for scanned PDFs

Commit and tag: `git tag v1.0`
