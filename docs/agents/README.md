# Agents Overview

In this project an **agent** is a small component with one job, clear inputs and outputs, and a place in the pipeline. Some use the LLM (Gemini); some do not. Keeping roles separate makes debugging easy.

> Beginner note: these are *roles in a pipeline*, not autonomous AI. Truly autonomous tool-calling agents come in Project 35 (Meeting-Booking Agent).

## Pipeline

```
 UPLOAD                                  QUESTION
   |                                        |
   v                                        v
[Ingestion Agent]                  [Query Rewriter Agent]  (LLM, only if chat history)
   load -> chunk -> embed -> store          |
   |                                        v
   v                                [Retrieval Agent]  (no LLM)
[Chroma DB] <---------------------------- search top-k
                                            |
                                            v
                                    [Answer Agent]  (LLM)
                                            |
                                            v
                                  [Citation Agent]  (no LLM)
                                            |
                                            v
                                     answer + sources

 OFFLINE:  [Evaluator Agent] runs a test set and scores the pipeline
```

## Agents at a glance

| Agent | Uses Gemini? | Module | Doc |
|---|---|---|---|
| Ingestion | No | `rag/loader.py`, `rag/vectorstore.py` | [ingestion-agent.md](ingestion-agent.md) |
| Query Rewriter | Yes | `rag/chain.py` | [query-rewriter-agent.md](query-rewriter-agent.md) |
| Retrieval | No | `rag/vectorstore.py` | [retrieval-agent.md](retrieval-agent.md) |
| Answer | Yes | `rag/chain.py` | [answer-agent.md](answer-agent.md) |
| Citation | No | `rag/chain.py` | [citation-agent.md](citation-agent.md) |
| Evaluator | Optional | `eval/run_eval.py` | [evaluator-agent.md](evaluator-agent.md) |

## Free-tier budget per question
- Rewriter: 0 or 1 call (only on follow-ups)
- Answer: 1 call
- Everything else is local
So at most **2 Gemini calls per question**. Keep it that way.

## Contract template (use for any new agent)
```
Name:
Purpose:
Input:
Output:
Uses LLM:
Failure modes:
Tests:
```
