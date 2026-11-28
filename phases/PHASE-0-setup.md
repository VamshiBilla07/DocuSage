# Phase 0: Setup and First LLM Call

**Goal:** a working environment and proof that your API key works.
**Time:** 1-2 days

## Steps

### 1. Create the project
```bash
mkdir docusage && cd docusage
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install langchain langchain-community langchain-text-splitters langchain-chroma \
  langchain-huggingface sentence-transformers chromadb pypdf streamlit python-dotenv
```
Then install ONE provider package:
```bash
pip install langchain-google-genai    # Gemini
# or: pip install langchain-anthropic  # Claude
# or: pip install langchain-openai     # OpenAI
```
Save versions:
```bash
pip freeze > requirements.txt
```

### 3. Protect your secrets
Create `.gitignore`:
```
venv/
.env
chroma_db/
__pycache__/
*.pyc
```
Create `.env` (never commit):
```
GOOGLE_API_KEY=your_key_here
# or ANTHROPIC_API_KEY=...
# or OPENAI_API_KEY=...
```
Create `.env.example` with the same names but empty values.

### 4. Hello, LLM
Create `hello.py`:
```python
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

# Pick one (check provider docs for current model names):
llm = init_chat_model("google_genai:gemini-2.5-flash", temperature=0)
# llm = init_chat_model("anthropic:claude-sonnet-4-5", temperature=0)
# llm = init_chat_model("openai:gpt-4o-mini", temperature=0)

response = llm.invoke("Say hello in one sentence.")
print(response.content)
```
Run: `python hello.py`

### 5. Git
```bash
git init
git add .
git commit -m "Phase 0: setup"
```

## Done when
- [ ] The LLM prints a reply
- [ ] `.env` is listed in `.gitignore`
- [ ] You understand what `llm.invoke()` does

## Learn
- What is a "message" object (`response.content`)?
- Try changing the prompt. Try temperature 0 vs 1.

## If stuck
See [TROUBLESHOOTING](../docs/TROUBLESHOOTING.md).
