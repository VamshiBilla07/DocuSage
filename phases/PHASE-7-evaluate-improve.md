# Phase 7: Evaluate and Improve

**Goal:** improve answer quality with evidence, not guesses.
**Time:** 3-5 days

## 1. Build a test set (`eval/questions.json`)
At least 15 questions for one PDF:
```json
[
  {"q": "What is the main conclusion?", "expected_page": 8, "keywords": ["accuracy", "95%"]},
  {"q": "Who won the 2018 World Cup?", "expected_page": null, "keywords": []}
]
```
Include: easy facts, multi-part questions, numbers, and 3+ unanswerable questions.

## 2. Measure
### Retrieval hit rate
Did the expected page appear in the top-k?
```python
hit = any(d.metadata["page"] + 1 == item["expected_page"] for d in docs)
```
### Answer check
Does the answer contain the expected keywords? For unanswerable questions, does it say it cannot find the answer?

Print a table and record the baseline score.

## 3. Improvement experiments
Change ONE thing at a time and re-run the test set.

| Experiment | Try |
|---|---|
| Chunk size | 500 / 1000 / 1500 |
| Overlap | 50 / 150 / 300 |
| top-k | 3 / 4 / 6 / 8 |
| Embedding model | `all-MiniLM-L6-v2` vs `BAAI/bge-small-en-v1.5` |
| MMR search | `search_type="mmr"` for diverse results |
| Prompt wording | Stricter vs friendlier |
| Reranker | Cross-encoder to re-sort top 10 into top 4 |
| Hybrid search | BM25 keyword + vector |

## 4. Log results (`eval/RESULTS.md`)
| Date | Change | Hit rate | Answer score | Notes |
|---|---|---|---|---|

## Done when
- [ ] Baseline score recorded
- [ ] At least 3 experiments logged
- [ ] You can explain why the best setup won

Commit: `git commit -am "Phase 7: evaluation"`
