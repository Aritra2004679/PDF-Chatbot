import streamlit as st
import uuid
import os
from embeddings import load_embedding_model
from retriever import build_vector_store, retrieve_docs
from llm import generate_answer
from utils import extract_text_from_pdf, split_text

from db import (
    save_chat,
    load_chat_history,
    load_all_sessions,
    delete_chat_session,
    delete_all_chats
)

# LONG-TERM MEMORY IMPORTS
from memory_embeddings import generate_embedding

from memory_vector_store import (
    add_memory,
    search_memory
)

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="📘 NoteBot Pro",
    layout="wide"
)

st.title("📘 NoteBot Pro - Conversational PDF Chatbot")

# -------------------------------------------------
# SESSION STATES
# -------------------------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "current_pdf" not in st.session_state:
    st.session_state.current_pdf = None

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
with st.sidebar:

    st.header("📂 Upload PDF")

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type="pdf"
    )

    st.divider()

    st.subheader("💬 Previous Chats")

    # Clear All Chats
    if st.button("🗑️ Clear All Chats"):

        delete_all_chats()

        st.session_state.chat_history = []

        st.success("All chats deleted!")

        st.rerun()

    sessions = load_all_sessions()

    for session in sessions:

        session_id, title = session

        col1, col2 = st.columns([4, 1])

        # Load Chat
        with col1:

            if st.button(
                title or "New Chat",
                key=f"load_{session_id}"
            ):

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

                st.rerun()

        # Delete Chat
        with col2:

            if st.button(
                "❌",
                key=f"delete_{session_id}"
            ):

                delete_chat_session(session_id)

                st.success("Chat deleted!")

                st.rerun()

# -------------------------------------------------
# LOAD EMBEDDING MODEL
# -------------------------------------------------
embedding_model = load_embedding_model()

# -------------------------------------------------
# PROCESS PDF
# -------------------------------------------------
if uploaded_file and st.session_state.vector_db is None:

    with st.spinner("📄 Processing PDF..."):

        # Detect new PDF upload
        if st.session_state.current_pdf != uploaded_file.name:

            st.session_state.chat_history = []

            st.session_state.session_id = str(uuid.uuid4())

            st.session_state.current_pdf = uploaded_file.name

        # Save uploaded PDF permanently
        pdf_path = os.path.join(
            "uploads",
            uploaded_file.name
        )
        with open(pdf_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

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

# -------------------------------------------------
# DISPLAY CHAT HISTORY
# -------------------------------------------------
for role, message in st.session_state.chat_history:

    with st.chat_message(role):
        st.markdown(message)

# -------------------------------------------------
# CHAT INPUT
# -------------------------------------------------
query = st.chat_input(
    "Ask questions from your PDF..."
)

# -------------------------------------------------
# HANDLE QUERY
# -------------------------------------------------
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

        # -------------------------------------------------
        # PDF RETRIEVAL
        # -------------------------------------------------
        docs = retrieve_docs(
            st.session_state.vector_db,
            query
        )

        context = "\n".join(
            [doc.page_content for doc in docs]
        )

        # -------------------------------------------------
        # SEMANTIC MEMORY SEARCH
        # -------------------------------------------------
        query_embedding = generate_embedding(query)

        relevant_memories = search_memory(
            query_embedding
        )

        memory_context = "\n".join(
            relevant_memories
        )

        # -------------------------------------------------
        # COMBINED CONTEXT
        # -------------------------------------------------
        enhanced_context = f"""
PDF Context:
{context}

Relevant Past Conversations:
{memory_context}
"""

        # -------------------------------------------------
        # GENERATE ANSWER
        # -------------------------------------------------
        answer = generate_answer(
            query,
            enhanced_context,
            st.session_state.chat_history
        )

        # Show assistant response
        with st.chat_message("assistant"):
            st.markdown(answer)

        st.session_state.chat_history.append(
            ("assistant", answer)
        )

        # -------------------------------------------------
        # SAVE TO POSTGRESQL
        # -------------------------------------------------
        chat_title = query[:30]
        save_chat(
            st.session_state.session_id,
            query,
            answer,
            chat_title,
            st.session_state.current_pdf
        )

        # -------------------------------------------------
        # STORE LONG-TERM MEMORY
        # -------------------------------------------------
        conversation_text = f"""
        User: {query}
        Assistant: {answer}
        """

        embedding = generate_embedding(
            conversation_text
        )

        add_memory(
            embedding,
            conversation_text
        )