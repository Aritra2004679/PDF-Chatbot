# 📘 NoteBot Pro — Conversational PDF Chatbot with Advanced AI Memory

An advanced AI-powered conversational PDF chatbot built using **Retrieval-Augmented Generation (RAG), FAISS Vector Search, Persistent Semantic Memory, PostgreSQL Conversational Memory, and Groq LLM API**.

NoteBot Pro can intelligently answer questions from uploaded PDF documents while maintaining short-term, medium-term, and long-term contextual memory across conversations and sessions.

The project is designed with a scalable architecture inspired by modern AI assistant memory systems and production-grade RAG pipelines.

---

# 🚀 Features

## ✅ Current Features (Phase 1 → Phase 3B)

---

## 📄 PDF Intelligence

* Upload and chat with PDF documents
* Intelligent PDF text extraction
* Semantic chunk-based retrieval
* Multi-turn conversational querying
* Context-aware PDF understanding

---

# 🧠 Conversational Memory System

## ✅ Short-Term Memory

* Active conversational context handling
* Maintains current chat flow
* Preserves immediate dialogue continuity
* Temporary in-session memory management

---

## ✅ Medium-Term Memory

* PostgreSQL-based persistent chat history
* Session-based conversational memory
* Previous chat retrieval
* Session loading & deletion
* Sidebar chat management UI

---

## ✅ Long-Term Semantic Memory

* Persistent FAISS vector memory
* Cross-session semantic recall
* Semantic memory retrieval
* Memory embedding generation
* Persistent memory storage using:

  * `memory.index`
  * `memory_store.pkl`

---

# 🔍 Retrieval-Augmented Generation (RAG)

* FAISS semantic vector search
* Context-aware retrieval pipeline
* Embedding-based similarity search
* Conversational context injection
* Dynamic retrieval flow

---

# 🤖 AI & LLM Integration

* Groq LLaMA API integration
* Fast inference responses
* Context-aware answer generation
* Retrieval-enhanced prompting

---

# ⚡ Engineering & Architecture

* Modular scalable architecture
* Persistent memory pipeline
* Separate embedding modules
* Vector memory abstraction
* Secure API management using `.env`
* Interactive Streamlit interface

---

# 🚀 Planned Phase 4 Features

## 🧠 Advanced Memory Intelligence

* Memory Summarization
* Memory Categorization
* Smart Memory Ranking
* Personalized User Memory
* Reflective AI Memory
* Memory Importance Scoring

---

## 🔍 Advanced Retrieval Systems

* Hybrid Search (Dense + Sparse Retrieval)
* BM25 Integration
* Metadata Filtering
* Cross-Encoder Re-ranking
* Query Expansion
* Retrieval Optimization Pipelines

---

## 📊 RAG Evaluation & Monitoring

* RAGAS Evaluation
* Hallucination Detection
* Faithfulness Metrics
* Retrieval Precision Metrics
* Response Grounding Evaluation

---

## 🌐 Future AI Assistant Capabilities

* Web Search Integration
* Multi-PDF Retrieval
* Streaming Responses
* AI Agent Workflows
* Multi-user Memory Systems
* pgvector Integration

---

# 🧠 How NoteBot Pro Works

## 🔹 Document Processing Pipeline

1. User uploads a PDF document
2. Text is extracted from the PDF
3. Text is split into semantic chunks
4. Embeddings are generated
5. Embeddings are stored in FAISS vector database

---

# 🔹 Conversational Memory Pipeline

## Short-Term Memory

* Maintains active conversational context during the current interaction
* Helps the chatbot understand follow-up questions naturally

---

## Medium-Term Memory

* PostgreSQL stores session-based chat history
* Previous conversations are retrieved for contextual continuity

---

## Long-Term Semantic Memory

* Important conversational memories are embedded
* Memories are stored persistently using FAISS
* Semantic similarity retrieval enables cross-session recall

---

# 🔹 Response Generation Pipeline

6. User asks a question
7. Retriever fetches relevant document chunks
8. Short-term conversational context is injected
9. Medium-term chat history is retrieved
10. Long-term semantic memory retrieves relevant past memories
11. Context is fused intelligently
12. Groq LLM generates contextual response
13. New memories are persistently stored

---

# 🏗️ System Architecture

```text
                         ┌────────────────────┐
                         │    User Uploads    │
                         │      PDF File      │
                         └─────────┬──────────┘
                                   │
                                   ▼
                      ┌────────────────────────┐
                      │     PDF Processing     │
                      │   Text Extraction      │
                      └──────────┬─────────────┘
                                 │
                                 ▼
                      ┌────────────────────────┐
                      │     Text Chunking      │
                      └──────────┬─────────────┘
                                 │
                                 ▼
                      ┌────────────────────────┐
                      │  Embedding Generation  │
                      └──────────┬─────────────┘
                                 │
                                 ▼
                      ┌────────────────────────┐
                      │   FAISS Vector Store   │
                      └──────────┬─────────────┘
                                 │
               ┌─────────────────┴──────────────────┐
               │                                    │
               ▼                                    ▼

    ┌────────────────────┐             ┌────────────────────┐
    │  User Conversation │             │ PostgreSQL Memory  │
    │      Interface     │             │ Medium-Term Memory │
    └─────────┬──────────┘             └─────────┬──────────┘
              │                                  │
              ▼                                  ▼

      ┌──────────────────────────────────────────────────┐
      │      Long-Term Semantic Memory (FAISS)           │
      │                                                  │
      │  memory.index + memory_store.pkl persistence     │
      └─────────────────────┬────────────────────────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   Smart Retrieval    │
                 │   + Context Fusion   │
                 └──────────┬───────────┘
                            ▼
                 ┌──────────────────────┐
                 │      Groq LLM        │
                 └──────────┬───────────┘
                            ▼
                 ┌──────────────────────┐
                 │  AI Generated Reply  │
                 └──────────────────────┘
```

---

# 🧰 Tech Stack

## 🔹 AI & Machine Learning

* Python
* LangChain
* FAISS
* Sentence Transformers
* Retrieval-Augmented Generation (RAG)
* Semantic Search
* Vector Similarity Search

---

## 🔹 LLM & APIs

* Groq LLaMA API

---

## 🔹 Database & Memory

* PostgreSQL
* psycopg2
* Persistent FAISS Memory Store

---

## 🔹 Frontend

* Streamlit

---

## 🔹 PDF Processing

* pdfplumber

---

# 📂 Project Structure

```text
NoteBotPro/
│
├── app.py                     # Main Streamlit application
├── db.py                      # PostgreSQL memory handling
├── embeddings.py              # Main embedding generation
├── llm.py                     # Groq LLM integration
├── retriever.py               # Retrieval pipeline
├── utils.py                   # PDF processing utilities
│
├── memory_embeddings.py       # Long-term memory embeddings
├── memory_vector_store.py     # Persistent FAISS memory system
│
├── memory/
│   ├── memory.index           # Persistent FAISS index
│   └── memory_store.pkl       # Semantic memory storage
│
├── uploads/                   # Uploaded PDFs
│
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

# ⚙️ Setup Instructions

# 🔹 1. Clone Repository

```bash
git clone https://github.com/your-username/notebot-pro.git

cd notebot-pro
```

---

# 🔹 2. Create Virtual Environment

## Windows

```bash
python -m venv venv

venv\Scripts\activate
```

---

## Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

# 🔹 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🛢️ PostgreSQL Setup

# 🔹 4. Install PostgreSQL

Download PostgreSQL from:

https://www.postgresql.org/download/

---

# 🔹 5. Create Database

```sql
CREATE DATABASE Chatbot_memory_db;
```

---

# 🔹 6. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key

DB_NAME=Chatbot_memory_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 💬 Usage Workflow

1. Launch the Streamlit application
2. Upload a PDF document
3. Ask questions conversationally
4. AI retrieves relevant document context
5. Short-term memory maintains active conversation flow
6. Medium-term memory loads previous chat history
7. Long-term semantic memory retrieves related past memories
8. LLM generates contextual responses
9. Memories are persistently stored

---

# 🧠 Memory Architecture

# 🔹 Short-Term Memory

* Active conversational context
* Maintains immediate dialogue continuity
* Temporary in-session reasoning support

---

# 🔹 Medium-Term Memory

Stored in PostgreSQL:

* Chat history
* Session conversations
* Recent contextual memory

---

# 🔹 Long-Term Semantic Memory

Stored using persistent FAISS:

* Semantic memories
* Cross-session recall
* Contextual memory retrieval
* Memory embeddings

Persistence files:

```text
memory/
├── memory.index
└── memory_store.pkl
```

---

# 📌 Key AI Concepts Used

# 🔹 Retrieval & Search

* Retrieval-Augmented Generation (RAG)
* Semantic Search
* Dense Vector Retrieval
* Embedding Similarity Search

---

# 🔹 Conversational AI

* Context-Aware Response Generation
* Short-Term Memory
* Medium-Term Memory
* Long-Term Semantic Memory
* Persistent AI Memory
* Conversational Continuity

---

# 🔹 Advanced RAG Concepts

* Vector Databases
* Memory Retrieval Systems
* Persistent Semantic Storage
* Retrieval Optimization
* Context Fusion

---

# 🔐 Security

* API keys secured using `.env`
* Database credentials hidden from source code
* `.env` excluded using `.gitignore`
* Persistent memory stored locally

---

# 🚀 Deployment

# Streamlit Cloud

1. Push project to GitHub
2. Open Streamlit Cloud
3. Deploy repository
4. Add environment variables

---

# Local Deployment

```bash
streamlit run app.py
```

---

# 📊 Future Roadmap

# 🔹 Memory Intelligence

* Memory Summarization
* Reflective Memory
* Memory Categorization
* Importance Scoring

---

# 🔹 Retrieval Optimization

* Hybrid Retrieval
* BM25 Search
* Cross-Encoder Re-ranking
* Query Expansion

---

# 🔹 AI Evaluation

* RAGAS
* Hallucination Detection
* Groundedness Metrics

---

# 🔹 User Experience

* Multi-PDF Support
* Streaming Responses
* Chat Export
* PDF Highlighting

---

# ⚠️ Current Limitations

* Optimized mainly for text-based PDFs
* Large PDFs may increase retrieval latency
* Local FAISS persistence only
* No distributed vector storage yet

---

# 🧹 Recommended .gitignore

```gitignore
.env
__pycache__/
*.pyc
venv/

memory/
uploads/
```

---

# 👨‍💻 Author

**Aritra Chakraborty**

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!

---

# 📌 Important Notes

* Never upload `.env` to GitHub
* Keep API keys private
* Ensure PostgreSQL service is running
* Activate virtual environment before running
* Backup `memory/` folder regularly for persistent memory preservation
