# Query Rewriter Agent

**Purpose:** convert a follow-up question into a standalone one so retrieval works.
**Uses Gemini:** Yes, 1 call, only when chat history exists.
**Code:** `rag/chain.py` (`condense`)

## Example
History: "What is the refund policy?" / answer about refunds
Follow-up: "And for international orders?"
Rewritten: "What is the refund policy for international orders?"

## Input
- `question: str`
- `history: list[{"role", "content"}]` (last 6 messages max)

## Output
- `standalone_question: str`

## Prompt rules
- Return only the question, no explanation
- Do not answer it
- Keep names, numbers, and terms from the history
- If already standalone, return unchanged

## Failure modes
| Failure | Handling |
|---|---|
| LLM error / rate limit | Fall back to the original question |
| Rewrites too creatively | Lower temperature to 0; shorten history |

## Tests
- No history returns the question unchanged (and makes no LLM call)
- A follow-up with a pronoun gets the noun filled in (mocked LLM)
