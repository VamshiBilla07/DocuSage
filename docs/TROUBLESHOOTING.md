# Troubleshooting

## Setup
| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Activate the venv; `pip install` the missing package |
| `ImportError` from langchain | Package layout changes often. Check current docs for the import path |
| API key error / 401 | Check `.env` name, call `load_dotenv()`, restart terminal |
| 429 / quota exceeded | Rate limit. Wait, use a smaller model, or reduce calls |
| Model not found (404) | Model names change. Check the provider's model list |

## PDF and chunks
| Problem | Fix |
|---|---|
| Empty text | Scanned PDF. Use a text PDF or add OCR |
| Weird spacing or broken words | Try `PyMuPDFLoader` (`pip install pymupdf`) |
| Tables look garbled | Hard problem. Try `pdfplumber` or an LLM-based parser |

## Retrieval
| Problem | Fix |
|---|---|
| Wrong chunks returned | Print them. Adjust chunk size, k, or embedding model |
| Same chunks repeated | Use MMR or stable IDs |
| Duplicates after re-run | Delete `chroma_db/` or use hash IDs |
| Answer is in PDF but not found | Chunk may split the answer; increase overlap |

## Answers
| Problem | Fix |
|---|---|
| Hallucinations | Stricter prompt, temperature 0, check retrieved context |
| "I don't know" too often | k too low, chunks too small, or question too vague |
| Ignores context | Shorten context, put question at the end, use a stronger model |

## Streamlit
| Problem | Fix |
|---|---|
| App re-indexes every click | Track indexed files in `st.session_state` |
| Slow startup | `@st.cache_resource` for embeddings and vector store |
| Secrets not found when deployed | Add them in the host's Secrets settings |

## Debugging habit
1. Print the chunks
2. Print the retrieved docs
3. Print the final prompt
4. Only then blame the LLM
