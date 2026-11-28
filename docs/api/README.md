# API Docs Index

Two different "APIs" appear in this project. Don't mix them up.

| API | Who calls whom | Doc |
|---|---|---|
| **Gemini API** (external) | Your app calls Google | [gemini-api.md](gemini-api.md) |
| **Service API** (yours, optional FastAPI) | Frontends call your app | [internal-api.md](internal-api.md) |

```
Browser / Streamlit / mobile app
        |  (your Service API)
        v
   FastAPI / rag/ code
        |  (Gemini API)
        v
   Google Gemini
```
