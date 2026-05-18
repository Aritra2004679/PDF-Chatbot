import streamlit as st
import uuid
from embeddings import load_embedding_model
from retriever import build_vector_store, retrieve_docs
from llm import generate_answer
from utils import extract_text_from_pdf, split_text

from db import (
    save_chat,
    load_chat_history,
    load_all_sessions
)

# PAGE CONFIG
st.set_page_config(
    page_title="📘 NoteBot Pro",
    layout="wide"
)
st.title("📘 NoteBot Pro - Conversational PDF Chatbot")

# SESSION STATES
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "current_pdf" not in st.session_state:
    st.session_state.current_pdf = None

# SIDEBAR
with st.sidebar:
    st.header("📂 Upload PDF")
    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type="pdf"
    )
    st.divider()
    st.subheader("💬 Previous Chats")
    sessions = load_all_sessions()
    for session in sessions:
        session_id, title = session
        if st.button(title or "New Chat"):
            st.session_state.session_id = session_id
            st.session_state.chat_history = []
            previous_chats = load_chat_history(session_id)
            for user_msg, bot_msg in previous_chats:
                st.session_state.chat_history.append(
                    ("user", user_msg)
                )
                st.session_state.chat_history.append(
                    ("assistant", bot_msg)
                )

# LOAD EMBEDDING MODEL
embedding_model = load_embedding_model()

# PROCESS PDF
if uploaded_file and st.session_state.vector_db is None:
    with st.spinner("📄 Processing PDF..."):

        # Detect new PDF upload
        if st.session_state.current_pdf != uploaded_file.name:
            st.session_state.chat_history = []
            st.session_state.session_id = str(uuid.uuid4())
            st.session_state.current_pdf = uploaded_file.name

        # Extract text
        text = extract_text_from_pdf(uploaded_file)

        # Split text
        chunks = split_text(text)

        # Build vector store
        vector_db = build_vector_store(
            chunks,
            embedding_model
        )
        st.session_state.vector_db = vector_db
    st.success("✅ PDF processed successfully!")

# DISPLAY CHAT HISTORY
for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(message)

# CHAT INPUT
query = st.chat_input(
    "Ask questions from your PDF..."
)

# HANDLE QUERY
if query:
    if st.session_state.vector_db is None:
        st.warning("⚠️ Please upload a PDF first.")
    else:

        # Show user message
        with st.chat_message("user"):
            st.markdown(query)
        st.session_state.chat_history.append(
            ("user", query)
        )

        # Retrieve docs
        docs = retrieve_docs(
            st.session_state.vector_db,
            query
        )
        context = "\n".join(
            [doc.page_content for doc in docs]
        )

        # Generate answer
        answer = generate_answer(
            query,
            context,
            st.session_state.chat_history
        )

        # Show assistant response
        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.chat_history.append(
            ("assistant", answer)
        )

        # Create title
        chat_title = query[:30]

        # Save to PostgreSQL
        save_chat(
            st.session_state.session_id,
            query,
            answer,
            chat_title
        )