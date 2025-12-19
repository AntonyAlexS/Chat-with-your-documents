import streamlit as st
import ollama
from utils import extract_text

MODEL_NAME = "gpt-oss:120b-cloud"

st.set_page_config(page_title="Chat with Your Documents", layout="wide")
st.title("📄 Chat with Your Documents")

# ---------- Session State ----------
if "doc_text" not in st.session_state:
    st.session_state.doc_text = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- Upload Section ----------
if st.session_state.doc_text is None:
    uploaded_file = st.file_uploader(
        "Upload a PDF or TXT file (Max 200 MB)",
        type=["pdf", "txt"]
    )

    if uploaded_file:
        if uploaded_file.size > 200 * 1024 * 1024:
            st.error("❌ File size exceeds 200 MB limit.Please upload a smaller file.")
            st.stop()
            
        with st.spinner("Reading document..."):
            st.session_state.doc_text = extract_text(uploaded_file)

        st.success("✅ Document uploaded successfully")
        st.info("You can now chat. Type `exit` to upload a new document.")

# ---------- Chat Section ----------
if st.session_state.doc_text:

    user_input = st.chat_input("Ask anything about the document (type `exit` to reset)")

    if user_input:

        # ✅ SAFE EXIT HANDLING
        if user_input.lower().strip() == "exit":
            st.session_state.doc_text = None
            st.session_state.messages = []
            st.rerun()
            st.stop()

        # Add user message
        st.session_state.messages.append(
            {"role": "user", "content": user_input}
        )

        # System prompt (document context)
        system_prompt = {
            "role": "system",
            "content": f"""
You are a helpful assistant.
Answer strictly using the document below.
If the answer is not found, say so clearly.

DOCUMENT:
{st.session_state.doc_text}
"""
        }

        messages = [system_prompt] + st.session_state.messages

        with st.spinner("Thinking..."):
            response = ollama.chat(
                model=MODEL_NAME,
                messages=messages
            )

        assistant_reply = response["message"]["content"]

        st.session_state.messages.append(
            {"role": "assistant", "content": assistant_reply}
        )

    # ---------- Display Chat ----------
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
