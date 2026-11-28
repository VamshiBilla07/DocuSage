"""DocuSage Frontend - Streamlit UI that calls the backend API."""

import os
import requests
import streamlit as st

# Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
API_KEY = os.getenv("SERVICE_API_KEY")

st.set_page_config(page_title="DocuSage", page_icon="📄", layout="wide")
st.title("📄 DocuSage")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "indexed" not in st.session_state:
    st.session_state.indexed = set()
if "api_key" not in st.session_state:
    st.session_state.api_key = API_KEY or ""


def api_headers():
    """Get headers for API requests."""
    headers = {"Content-Type": "application/json"}
    if st.session_state.api_key:
        headers["X-API-Key"] = st.session_state.api_key
    return headers


def api_request(method: str, endpoint: str, **kwargs):
    """Make an API request with error handling."""
    url = f"{API_BASE_URL}{endpoint}"
    try:
        response = requests.request(method, url, headers=api_headers(), timeout=60, **kwargs)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        st.error(f"Cannot connect to backend at {API_BASE_URL}. Is the API server running?")
        return None
    except requests.exceptions.HTTPError as e:
        st.error(f"API error: {e.response.status_code} - {e.response.text}")
        return None
    except Exception as e:
        st.error(f"Request failed: {str(e)}")
        return None


# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")

    # API configuration
    with st.expander("API Configuration", expanded=not API_KEY):
        api_url = st.text_input("Backend URL", value=API_BASE_URL, key="api_url_input")
        if api_url != API_BASE_URL:
            os.environ["API_BASE_URL"] = api_url
            st.rerun()

        api_key_input = st.text_input(
            "API Key (if required)",
            value=st.session_state.api_key,
            type="password",
            key="api_key_input"
        )
        if api_key_input != st.session_state.api_key:
            st.session_state.api_key = api_key_input

    st.divider()

    # Health check
    if st.button("🔄 Check Backend Health"):
        health = api_request("GET", "/health")
        if health:
            st.success(f"✅ Backend healthy - {health['documents_indexed']} chunks indexed")
        else:
            st.error("❌ Backend unavailable")

    st.divider()

    # Document upload
    st.header("📤 Upload Documents")
    files = st.file_uploader("PDF files", type="pdf", accept_multiple_files=True)

    if files:
        for f in files:
            if f.name in st.session_state.indexed:
                st.info(f"Already indexed: {f.name}")
                continue

            with st.spinner(f"Indexing {f.name}..."):
                files_data = {"file": (f.name, f.getvalue(), "application/pdf")}
                result = api_request("POST", "/documents", files=files_data)

                if result:
                    st.session_state.indexed.add(f.name)
                    st.success(f"✅ Indexed {f.name} ({result['chunks']} chunks)")
                else:
                    st.error(f"Failed to index {f.name}")

    # List indexed documents
    if st.session_state.indexed:
        st.divider()
        st.subheader("📚 Indexed Documents")
        for name in sorted(st.session_state.indexed):
            col1, col2 = st.columns([4, 1])
            with col1:
                st.write(f"• {name}")
            with col2:
                if st.button("🗑️", key=f"del_{name}", help=f"Delete {name}"):
                    result = api_request("DELETE", f"/documents/{name}")
                    if result:
                        st.session_state.indexed.discard(name)
                        st.success(f"Deleted {name}")
                        st.rerun()

    # Clear chat
    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# Main chat area
# Display chat history
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        if m.get("sources"):
            with st.expander("📖 Sources"):
                for s in m["sources"]:
                    st.markdown(f"**{s['file']}, p. {s['page']}**: {s['snippet']}...")

# Chat input
if question := st.chat_input("Ask about your documents..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    # Get assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Prepare history (last 6 messages excluding current)
            history = [
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages[-7:-1]
            ]

            result = api_request("POST", "/chat", json={
                "question": question,
                "history": history
            })

            if result:
                answer = result["answer"]
                sources = result["sources"]
            else:
                answer = "Failed to get response from backend."
                sources = []

        st.markdown(answer)

        if sources:
            with st.expander("📖 Sources"):
                for s in sources:
                    st.markdown(f"**{s['file']}, p. {s['page']}**: {s['snippet']}...")

    # Add assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })