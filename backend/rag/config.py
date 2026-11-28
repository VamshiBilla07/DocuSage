"""Configuration settings for DocuSage."""

import os

# ChromaDB settings
CHROMA_DIR = "chroma_db"
COLLECTION = "pdf_chunks"

# Embedding model (local, free)
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Chunking settings
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

# Retrieval settings
TOP_K = 4

# LLM settings (Gemini free tier)
# Check current model names at https://ai.google.dev/models/gemini
LLM_MODEL = "google_genai:gemini-2.5-flash"
LLM_TEMPERATURE = 0

# API key from environment
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")