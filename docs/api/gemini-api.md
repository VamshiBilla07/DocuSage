# Gemini API Guide (Free Tier)

## 1. Get a free key
1. Open Google AI Studio (aistudio.google.com) and sign in
2. Create an API key
3. Put it in `.env`:
```
GOOGLE_API_KEY=your_key_here
```
4. Never commit `.env`. If a key leaks, delete it in AI Studio and create a new one.

## 2. Install
```bash
pip install langchain-google-genai python-dotenv
```

## 3. Use it in this project
```python
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
llm = init_chat_model(
    "google_genai:gemini-2.5-flash",   # keep the name in rag/config.py
    temperature=0,
    max_retries=3,
)
print(llm.invoke("Hello!").content)
```
Model names change. Check the current list in AI Studio / the Gemini docs and update `rag/config.py` only.

## 4. Free tier: what to know
- Limits are measured per **project**, not per key
- Dimensions: requests per minute (RPM), tokens per minute (TPM), requests per day (RPD)
- Daily quotas reset at **midnight Pacific time**
- Limits differ per model, and preview/experimental models are stricter
- The exact numbers change; view yours in **AI Studio** (rate limit page) rather than trusting a blog post
- Specified limits are not guaranteed
- Check the current terms about how free-tier data may be used before uploading private or sensitive PDFs. Use public or non-sensitive documents while learning.

## 5. Staying inside the limits
| Tactic | How |
|---|---|
| Local embeddings | HuggingFace model, zero API calls for indexing |
| Max 2 LLM calls per question | Rewriter (follow-ups only) + Answer |
| Skip the LLM when retrieval is empty | Return fallback text |
| Cap context | top-k 4, ~1000-char chunks |
| Limit history | last 6 messages |
| Cache answers | Same question + same docs = reuse the answer (`st.cache_data` or a dict) |
| Throttle evals | `time.sleep(5)` between questions |
| Show friendly errors | Catch 429 and tell the user to retry |

## 6. Common errors
| Error | Meaning | Fix |
|---|---|---|
| 400 INVALID_ARGUMENT | Bad request or bad parameters | Check model name and inputs |
| 401/403 | Bad or missing key / permissions | Check `.env`, region, key status |
| 404 | Model not found | Update model name |
| 429 RESOURCE_EXHAUSTED | Rate limit or quota hit | Backoff, wait, reduce calls; daily limit resets at midnight Pacific |
| 500/503 | Temporary server issue | Retry with backoff |
| Empty response / blocked | Safety filter | Rephrase; handle gracefully |

## 7. Retry with backoff (starter)
```python
import time

def call_with_retry(fn, tries=4, base=2):
    for i in range(tries):
        try:
            return fn()
        except Exception as e:
            msg = str(e).lower()
            transient = "429" in msg or "503" in msg or "resource_exhausted" in msg
            if not transient or i == tries - 1:
                raise
            time.sleep(base ** i)   # 1s, 2s, 4s
```
Usage: `call_with_retry(lambda: llm.invoke(prompt))`

## 8. Optional: Gemini embeddings
Possible via `GoogleGenerativeAIEmbeddings`, but it spends quota on every chunk. This project uses local embeddings by default (see ADR-0003).

## 9. Security
- Key only in `.env` or host secrets
- When deployed publicly, protect your app (password or user-supplied key) so strangers can't use up your quota
- Treat PDF text as untrusted input (prompt injection), see the Answer Agent doc
