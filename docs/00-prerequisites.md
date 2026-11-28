# Prerequisites

You do not need to master these. Know enough to follow along.

## 1. Python basics (must have)
- Variables, functions, loops, lists, dictionaries
- Importing packages, `pip install`
- Virtual environments (`venv`)
- Reading/writing files
- Classes: just enough to read them

**Practice:** write a function that reads a text file and returns word counts.

## 2. Command line basics
`cd`, `ls`/`dir`, `mkdir`, running `python file.py`.

## 3. Git basics
`git init`, `add`, `commit`, `push`.

## 4. APIs and keys
- What an API is: your code sends a request, gets a response
- API keys are passwords; never share or commit them
- Environment variables and `.env` files

## 5. LLM concepts (20-30 minutes total)
- **Prompt:** the text you send to the model
- **Tokens:** pieces of words; you pay per token
- **Context window:** how much text the model can read at once
- **Hallucination:** the model confidently making things up. RAG reduces this.
- **Temperature:** randomness. Use 0 for factual Q&A.

## 6. Embeddings (10-minute intro)
Text becomes a list of numbers. Similar meanings give similar numbers. "car" and "automobile" land close together; "banana" lands far away. Searching by closeness of meaning is how RAG finds relevant text.

## Free ways to get an LLM API key
- **Google AI Studio (Gemini):** free tier, good for learning
- **OpenAI / Anthropic:** paid, small credits go far for this project
- **Ollama:** run models locally for free (needs a decent computer)

## Suggested learning order
1. Python refresher (2-3 days if rusty)
2. Call any LLM API once
3. Watch a "What is RAG" video
4. Start Phase 0
