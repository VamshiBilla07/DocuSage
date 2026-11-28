# Progress Tracker

## Phase 0: Setup
- [ ] Python 3.10+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] API key stored in `.env`
- [ ] LLM replies to "Hello"
- [ ] Git repo initialized, `.env` ignored

## Phase 1: Load and chunk
- [ ] PDF loads, page count is correct
- [ ] Text splits into chunks
- [ ] Each chunk has page metadata
- [ ] I experimented with 2+ chunk sizes

## Phase 2: Embeddings and vector DB
- [ ] Embedding model runs
- [ ] Chunks saved in Chroma
- [ ] DB persists between runs
- [ ] Similarity search returns sensible results for 5 test questions

## Phase 3: RAG chain
- [ ] Prompt tells LLM to use only the context
- [ ] Answers questions from the PDF
- [ ] Says "I don't know" for unrelated questions

## Phase 4: Citations
- [ ] Answer shows file name + page numbers
- [ ] Source snippets viewable

## Phase 5: UI
- [ ] File upload works
- [ ] Chat input and history displayed
- [ ] Sources shown under each answer
- [ ] Loading spinner while processing

## Phase 6: Memory and multi-PDF
- [ ] Follow-up questions work ("what about the second one?")
- [ ] Multiple PDFs can be indexed
- [ ] Can filter by document

## Phase 7: Evaluate and improve
- [ ] Test set of 15+ questions created
- [ ] Baseline score recorded
- [ ] 2+ improvements tried and compared

## Phase 8: Deploy and portfolio
- [ ] README with screenshots/GIF
- [ ] No secrets in git history
- [ ] Deployed (Streamlit Community Cloud or similar)
- [ ] Shared on LinkedIn/GitHub
