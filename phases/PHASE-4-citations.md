# Phase 4: Citations

**Goal:** every answer shows where it came from.
**Time:** 1 day

## Why
Citations let users verify answers and build trust. They are what separates a demo from a real tool.

## Steps

### 1. Add a helper in `rag/chain.py`
```python
import os

def format_sources(docs):
    seen = {}
    for d in docs:
        name = os.path.basename(d.metadata.get("source", "unknown"))
        page = d.metadata.get("page", 0) + 1
        seen.setdefault((name, page), d.page_content[:200].replace("\n", " "))
    return [
        {"file": f, "page": p, "snippet": s}
        for (f, p), s in sorted(seen.items())
    ]
```

### 2. Return sources from `ask`
```python
def ask(question: str):
    ...
    return answer, format_sources(docs)
```

### 3. Update `cli.py`
```python
answer, sources = ask(q)
print("\n", answer)
print("\nSources:")
for s in sources:
    print(f" - {s['file']}, page {s['page']}: {s['snippet']}...")
```

## Optional upgrade: inline citations
Ask the LLM to cite pages in the text: add to the prompt
`"After each claim, cite the page like (p. 3)."`
Then compare with the metadata-based sources. If they disagree, trust the metadata.

## Done when
- [ ] Each answer lists file + page
- [ ] Page numbers match the real PDF (check 3 manually)

Commit: `git commit -am "Phase 4: citations"`
