# DocuSage: Hackathon Kit

**Name:** DocuSage
**Tagline:** The wise assistant for your documents. Every answer, cited.
**One-liner:** DocuSage lets you chat with any PDF and shows the exact page behind every answer, so you can trust what the AI says.

---

## 1. The 60-90 second pitch script

**Hook (10s)**
"Raise your hand if you've ever Ctrl+F'd through a 200-page PDF at midnight. Now raise it if an AI ever gave you a confident answer that turned out to be completely made up."

**Problem (15s)**
"Students, lawyers, analysts, and support teams all drown in documents. Chatbots promise help, but they hallucinate, and you can't tell when. If you can't verify the answer, you can't use it."

**Solution (15s)**
"DocuSage is a chat assistant for your own documents. Upload a PDF, ask in plain English, and get an answer written only from your document, with the page number right beside it."

**Live demo (30-40s)**
1. Show a pre-loaded PDF (already indexed).
2. Ask a question. Answer appears with sources. Open the source snippet.
3. Ask a follow-up ("And what about the second case?"). It understands.
4. Ask something not in the document. It says: "I couldn't find that in the document."

"Notice it didn't guess. That's the difference."

**How it works (10s)**
"We split the PDF into chunks, turn them into embeddings stored in Chroma, find the closest chunks to your question, and let Gemini answer using only those. Citations come from metadata, not from the AI, so page numbers can't be invented."

**Close (10s)**
"DocuSage: don't trust the AI, check the page. Thank you."

---

## 2. Slide deck outline (6 slides)

| # | Slide | Content |
|---|---|---|
| 1 | Title | DocuSage logo, tagline, team name |
| 2 | Problem | Documents are long; AI hallucinates; no way to verify. One striking stat or a short story |
| 3 | Solution | One screenshot of the app: question, answer, sources |
| 4 | How it works | Simple diagram: PDF -> chunks -> embeddings -> retrieve -> Gemini -> answer + citations |
| 5 | Why it's different | Grounded answers, citation from metadata, refuses when unsure, free-tier friendly |
| 6 | Impact and next steps | Who benefits (students, legal, HR, support); roadmap: OCR, highlight in PDF, multi-language |

Keep text minimal; use the live demo as the star.

---

## 3. Demo checklist

**The night before**
- [ ] Pre-index 2 sample PDFs (one short, one long) and confirm `chroma_db/` works
- [ ] Prepare 5 tested questions: 3 answerable, 1 follow-up, 1 unanswerable
- [ ] Cache or record answers for those questions (see fallback plan)
- [ ] Record a 60-second backup screen video
- [ ] Check your Gemini quota in AI Studio
- [ ] Charge laptop, bring charger and an HDMI/USB-C adapter

**Right before**
- [ ] Wi-Fi tested, mobile hotspot ready
- [ ] Browser zoomed to 125%, notifications off, clean tab bar
- [ ] App already running, sample PDF already loaded
- [ ] `.env` key valid; no secrets visible on screen

**During**
- [ ] Speak while the answer loads (the spinner shouldn't feel like dead air)
- [ ] Show the sources expander, not just the answer
- [ ] End on the "I couldn't find that" moment

### Fallback plan
| Risk | Plan |
|---|---|
| Gemini 429 / quota | Answer cache for demo questions; or switch to the backup video |
| No internet | Pre-recorded video; local embeddings still work for retrieval-only demo |
| App crash | Restart ready in a second terminal; keep backup video open |
| PDF won't load | Use the pre-indexed sample |

---

## 4. Build plan for a 24-48 hour hackathon

| Block | Tasks |
|---|---|
| Hours 0-3 | Setup, Gemini key, load and chunk PDF (Phases 0-1) |
| Hours 3-8 | Embeddings, Chroma, RAG chain, citations (Phases 2-4) |
| Hours 8-14 | Streamlit UI, upload, chat history (Phase 5) |
| Hours 14-20 | Memory, multi-PDF, error handling (Phase 6) |
| Hours 20-26 | Wow features (below), polish UI |
| Hours 26-30 | Demo data, caching, README, deck |
| Final hours | Rehearse pitch 3 times, record backup video |

If you only have one day: do Phases 0-5, add one wow feature, skip the rest.

---

## 5. Features that impress judges (pick 1-2)

1. **Highlighted source text:** show the exact chunk with the matching phrase highlighted
2. **Confidence badge:** High / Medium / Low from retrieval scores; low confidence warns the user
3. **With vs. without RAG:** side-by-side panel where a plain LLM guesses and DocuSage answers correctly
4. **Demo mode:** one-click sample document so judges can try it in 5 seconds
5. **Multi-document chat** with a document filter
6. **Export:** download the Q&A as Markdown with citations

Easiest wins: 4 (demo mode), 2 (confidence badge), 1 (highlighted text).

---

## 6. Judging criteria and how DocuSage scores

| Criterion | Your angle |
|---|---|
| Problem and impact | Information overload; trust in AI answers |
| Technical depth | RAG pipeline, embeddings, vector DB, grounding, evaluation numbers |
| Innovation | Citations from metadata, refusal behavior, confidence badge |
| Usability and design | Clean chat UI, sources in one click, demo mode |
| Completeness | Works end to end, deployed link, tests |
| Presentation | Short story, live demo, backup plan |

**Bring numbers.** Phase 7 gives you "retrieval hit rate improved from X% to Y%". One real metric beats ten adjectives.

---

## 7. Likely judge questions and answers

**How do you stop hallucinations?**
The model gets only retrieved chunks, temperature 0, and strict instructions to say it can't find the answer. Citations come from metadata, so page numbers can't be fabricated.

**What if the PDF is scanned?**
Today we need text PDFs. Next step is OCR (Tesseract or a vision model).

**How is this different from uploading a PDF into a chatbot?**
Citations are deterministic, it works across many documents, it refuses when unsure, and retrieval is measured and tuned with an evaluation set.

**How does it scale or protect privacy?**
Embeddings run locally; only the retrieved snippets go to the LLM. For production we'd swap in a hosted vector DB and a privacy-compliant LLM tier. (Check the current Gemini free-tier data terms before using sensitive documents.)

**Why Gemini?**
Free tier, strong quality, easy to swap. The model is one line in `rag/config.py`.

**What would you build next?**
OCR, in-PDF highlighting, multilingual support, user accounts, and sentence-level citations.

---

## 8. Team roles (if you have a team)
| Role | Owns |
|---|---|
| Backend / RAG | `rag/`, evaluation |
| Frontend | Streamlit UI, demo mode |
| Presenter | Pitch, deck, Q&A |
| Docs / QA | README, test questions, backup video |

---

## 9. Submission checklist
- [ ] Public GitHub repo with README, GIF, architecture diagram
- [ ] No secrets in git history
- [ ] Live demo link (Streamlit Community Cloud) or video link
- [ ] Short project description (below)
- [ ] Deck exported to PDF

### Devpost-style description (copy and edit)
**Inspiration:** We were tired of searching through long PDFs and distrusting AI answers we couldn't verify.
**What it does:** DocuSage answers questions about your documents using only their content and shows the exact page behind every answer.
**How we built it:** Python, LangChain, Chroma, local HuggingFace embeddings, Gemini API, Streamlit.
**Challenges:** Reducing wrong retrievals, keeping page citations accurate, working within free-tier limits.
**Accomplishments:** Citation-backed answers, refusal when the answer isn't in the document, measured retrieval improvements.
**What we learned:** Most RAG bugs are retrieval bugs; evaluation beats guessing.
**What's next:** OCR, highlighting in the PDF, multilingual support.
