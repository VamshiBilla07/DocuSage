# Evaluator Agent

**Purpose:** measure quality so improvements are based on data.
**Uses Gemini:** Optional (LLM-as-judge). Default checks are free.
**Code:** `eval/run_eval.py`, `eval/questions.json`

## Input
`questions.json`
```json
[{"q": "...", "expected_page": 4, "keywords": ["x", "y"], "answerable": true}]
```

## Metrics
| Metric | How | LLM needed |
|---|---|---|
| Retrieval hit rate | expected page in top-k | No |
| Keyword match | expected keywords in answer | No |
| Refusal accuracy | unanswerable questions get "can't find" | No |
| Faithfulness (optional) | judge: is every claim supported by context? | Yes |

## Output
A table plus a summary line, appended to `eval/RESULTS.md`:
`| date | config | hit rate | keyword score | refusal acc | notes |`

## Free-tier tips
- Run the retrieval-only metric as often as you like (no API calls)
- Run the full answer eval sparingly; add `time.sleep` between calls
- Use 15-30 questions, not hundreds

## Rules
Change one variable at a time (chunk size, k, model, prompt) and re-run.
