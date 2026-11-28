---
description: Run the evaluation and log the results
---
1. Run `python -m eval.run_eval`. Warn me first if it will make many Gemini calls, and keep requests throttled for the free tier.
2. Summarize retrieval hit rate, keyword score, and refusal accuracy.
3. Append a row to `eval/RESULTS.md` with date, current config (chunk size, overlap, top-k, embedding model), the scores, and notes.
4. Compare with the previous row and say what changed and what to try next. Change one variable at a time.
