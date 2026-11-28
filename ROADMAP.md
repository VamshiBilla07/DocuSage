# Roadmap

## Timeline (about 3-5 weeks at 1-2 hours/day)

| Phase | Goal | Time | Output |
|---|---|---|---|
| 0 | Setup + first LLM call | 1-2 days | "Hello" reply from LLM |
| 1 | Load PDF, chunk it | 1-2 days | Printed chunks with page metadata |
| 2 | Embeddings + vector DB | 2-3 days | Search returns relevant chunks |
| 3 | RAG chain | 2-3 days | Terminal Q&A over your PDF |
| 4 | Citations | 1 day | Answers list file + page |
| 5 | Streamlit UI | 2-3 days | Web chat app |
| 6 | Memory + multi-PDF | 3-4 days | Follow-up questions work |
| 7 | Evaluate + improve | 3-5 days | Measurably better answers |
| 8 | Deploy + portfolio | 2-3 days | Live link + polished GitHub |

## Milestones
- **MVP (end of Phase 3):** Ask questions about a PDF in the terminal.
- **v1 (end of Phase 5):** Usable web app with citations.
- **v2 (end of Phase 6):** Conversational, multi-document.
- **v3 (end of Phase 8):** Deployed, documented, portfolio-ready.

## Rules for yourself
1. Finish each phase's checklist before the next.
2. Test every piece in isolation before combining.
3. Commit to git at the end of every phase.
4. Use a short PDF (5-10 pages) while developing.
5. When answers are bad, print the retrieved chunks first. Most bugs are retrieval bugs.

## Stretch goals (after v3)
- Hybrid search (keyword + vector)
- Reranking
- Highlight source text inside the PDF
- Support DOCX/TXT/web pages
- Streaming answers
- User login and saved chats
