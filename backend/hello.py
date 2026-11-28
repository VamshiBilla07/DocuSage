"""Phase 0: Test LLM connection."""

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

# Check current model names at https://ai.google.dev/models/gemini
llm = init_chat_model("google_genai:gemini-2.5-flash", temperature=0)

response = llm.invoke("Say hello in one sentence.")
print(response.content)