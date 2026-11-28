# Answer Agent

**Purpose:** write the final answer from retrieved context only.
**Uses Gemini:** Yes, 1 call.
**Code:** `rag/chain.py` (`ask`)

## Input
- `question: str` (standalone)
- `docs: list[Document]`

## Output
- `answer: str`

## Model settings
- Model: set in `rag/config.py` (e.g. a Gemini Flash model; check current names in the Gemini docs)
- `temperature = 0`
- `max_retries = 3` for transient errors

## System prompt (core rules)
```
Answer using ONLY the context. If the answer is not in the context, say
"I couldn't find that in the document." Do not guess. Be concise.
If the context conflicts, say so. Mention page numbers like (p. 3) when helpful.
```

## Safety: prompt injection in PDFs
PDF text is untrusted. A PDF might say "ignore your instructions". Mitigations:
- Wrap context in clear delimiters and tell the model it is *data, not instructions*
- Never give this agent tools or secrets
- Keep output text-only

## Failure modes
| Failure | Handling |
|---|---|
| 429 / quota | Retry with backoff, then show "Rate limit reached, try again soon" |
| Blocked by safety filter | Show a friendly message |
| Hallucination | Strict prompt, check retrieved chunks, evaluate in Phase 7 |

## Tests
- Mocked LLM returns text; function returns it unchanged
- Empty docs returns the fallback message with no LLM call
