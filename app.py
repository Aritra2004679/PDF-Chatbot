import streamlit as st
from embeddings import load_embedding_model
from retriever import build_vector_store, retrieve_docs
from llm import generate_answer
from utils import extract_text_from_pdf, split_text

st.set_page_config(page_title="📘 NoteBot Pro", layout="wide")
st.title("📘 NoteBot Pro - Chat with Your Notes")

# Sidebar
with st.sidebar:
    st.header("📂 Upload PDF")
    uploaded_file = st.file_uploader("Upload your notes", type="pdf")

    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.session_state.vector_db = None

# Session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

# Cache embedding model
@st.cache_resource
def get_embedding_model():
    return load_embedding_model()

embedding_model = get_embedding_model()

# Process PDF
if uploaded_file and st.session_state.vector_db is None:
    with st.spinner("🔍 Processing PDF..."):
        text = extract_text_from_pdf(uploaded_file)
        chunks = split_text(text)
        vector_db = build_vector_store(chunks, embedding_model)
        st.session_state.vector_db = vector_db
    st.success("✅ PDF processed successfully!")

# Chat input
query = st.chat_input("Ask something from your notes...")

if query:
    if st.session_state.vector_db is None:
        st.warning("⚠️ Please upload a PDF first.")
    else:
        st.session_state.chat_history.append(("user", query))

        with st.spinner("🤖 Generating answer..."):
            docs = retrieve_docs(st.session_state.vector_db, query)

            if not docs:
                answer = "⚠️ No relevant content found in the document."
            else:
                context = "\n".join([doc.page_content for doc in docs])
                context = context[:3000]  # limit context size
                answer = generate_answer(query, context)

        st.session_state.chat_history.append(("assistant", answer))

# Display chat
for role, msg in st.session_state.chat_history:
    with st.chat_message(role):
        st.write(msg)