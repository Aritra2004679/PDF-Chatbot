# 📘 Conversational PDF Reader RAG Chatbot

An intelligent AI-powered conversational chatbot built using **Retrieval-Augmented Generation (RAG), FAISS Vector Search, Groq LLM API, and PostgreSQL-based Medium-Term Memory**.

This chatbot can answer questions from uploaded PDF documents while maintaining contextual conversations using stored chat history.

The project is designed with a scalable architecture and future integration plans for:

- Hybrid Search
- Re-ranking Pipelines
- RAG Evaluation Frameworks
- Advanced Retrieval Optimization
- Long-Term Conversational Memory

---

# 🚀 Features

## ✅ Current Features

- 📄 Upload and chat with PDF documents
- 💬 Conversational chatbot interface
- 🧠 Medium-term conversational memory
- 🗂️ PostgreSQL chat history storage
- 🔍 Semantic search using FAISS vector database
- 🤖 Retrieval-Augmented Generation (RAG)
- ⚡ Fast inference using Groq LLaMA API
- 🔐 Secure API management using `.env`
- 🧩 Modular and scalable architecture
- 💬 Interactive Streamlit UI

---

## 🚀 Planned Future Features

- 🔀 Hybrid Search (Dense + Sparse Retrieval)
- 🎯 Re-ranking using Cross-Encoder Models
- 📊 RAG Evaluation Metrics
- 🧠 Long-term Memory Systems
- 🌐 Web Search Integration
- 📚 Multi-document Retrieval
- ⚡ Streaming Responses
- 🗃️ Persistent Vector Databases
- 📄 PDF Highlighting
- 🔎 Query Expansion & Retrieval Optimization

---

# 🧠 How It Works

1. User uploads a PDF document
2. Text is extracted from the document
3. Text is split into chunks
4. Embeddings are generated
5. Embeddings are stored in FAISS vector database
6. User asks a question
7. Retriever fetches relevant chunks
8. Previous conversation history is fetched from PostgreSQL
9. LLM generates context-aware responses
10. Chat history is stored back into PostgreSQL

---

# 🏗️ Architecture

```text
                 ┌────────────────────┐
                 │    User Uploads    │
                 │      PDF File      │
                 └─────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   PDF Processing    │
                │  Text Extraction    │
                └─────────┬───────────┘
                          │
                          ▼
                ┌─────────────────────┐
                │   Text Chunking     │
                └─────────┬───────────┘
                          │
                          ▼
                ┌─────────────────────┐
                │ Embedding Generation│
                └─────────┬───────────┘
                          │
                          ▼
                ┌─────────────────────┐
                │   FAISS Vector DB   │
                └─────────┬───────────┘
                          │
          ┌───────────────┴────────────────┐
          │                                │
          ▼                                ▼
 ┌─────────────────┐              ┌──────────────────┐
 │ User Query      │              │ PostgreSQL Memory│
 │ Conversational  │              │ Chat History     │
 └────────┬────────┘              └────────┬─────────┘
          │                                 │
          └──────────────┬──────────────────┘
                         ▼
               ┌─────────────────────┐
               │   Retriever + RAG   │
               └─────────┬───────────┘
                         ▼
               ┌─────────────────────┐
               │      Groq LLM       │
               └─────────┬───────────┘
                         ▼
               ┌─────────────────────┐
               │  AI Generated Reply │
               └─────────────────────┘
```

---

# 🧰 Tech Stack

## Backend & AI

- Python
- Streamlit
- LangChain
- FAISS
- Sentence Transformers
- Groq LLaMA API
- PostgreSQL
- psycopg2
- pdfplumber

---

# 📂 Project Structure

```text
ChatBotProject/
│
├── app.py              # Main Streamlit application
├── db.py               # PostgreSQL memory handling
├── embeddings.py       # Embedding generation
├── llm.py              # Groq LLM integration
├── retriever.py        # Retrieval pipeline using FAISS
├── utils.py            # PDF processing and chunking
├── test_memory.py      # PostgreSQL memory testing
│
├── requirements.txt    # Project dependencies
├── README.md           # Documentation
├── .env                # Environment variables
└── .gitignore
```

---

# ⚙️ Setup Instructions

## 🔹 1. Clone the Repository

```bash
git clone https://github.com/your-username/chatbot-project.git

cd chatbot-project
```

---

## 🔹 2. Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 🔹 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🛢️ PostgreSQL Setup

## 🔹 4. Install PostgreSQL

Download PostgreSQL from:

https://www.postgresql.org/download/

---

## 🔹 5. Create Database

Open PostgreSQL terminal and run:

```sql
CREATE DATABASE chatbot_memory;
```

---

## 🔹 6. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key

DB_NAME=chatbot_memory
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

# 🧪 Test PostgreSQL Memory

```bash
python test_memory.py
```

---

# 💬 Usage

1. Launch the Streamlit application
2. Upload a PDF document
3. Ask questions conversationally
4. Chatbot retrieves relevant document context
5. Previous chat history is remembered
6. AI generates contextual responses

---

# 📌 Example Conversation

## User

```text
What is machine learning?
```

## Chatbot

```text
Machine learning is a subset of artificial intelligence that enables systems to learn from data automatically.
```

---

## User

```text
Can you summarize it in one line?
```

## Chatbot

```text
Machine learning allows computers to learn patterns from data.
```

The chatbot remembers previous conversational context through PostgreSQL-based medium-term memory.

---

# 🧠 Key Concepts Used

## Retrieval & Search

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Similarity Search
- Embedding Models

---

## Conversational AI

- Context-Aware Response Generation
- Conversational Memory
- Medium-Term Memory
- Chat History Retrieval

---

## Planned Advanced RAG Techniques

- Hybrid Search
- Re-ranking Pipelines
- Retrieval Optimization
- Query Expansion
- RAG Evaluation Metrics
- Cross-Encoder Re-ranking
- Long-Term Memory

---

# 🔐 Security

- API keys stored securely using `.env`
- Database credentials hidden from source code
- `.env` excluded using `.gitignore`

---

# 🚀 Deployment

## Streamlit Cloud

1. Push project to GitHub
2. Open Streamlit Cloud
3. Deploy repository
4. Add environment variables

---

## Local Deployment

```bash
streamlit run app.py
```

---

# 📊 Future Roadmap

## 🔹 Retrieval Improvements

- Hybrid Dense + Sparse Retrieval
- BM25 Integration
- Cross-Encoder Re-ranking
- Metadata Filtering

---

## 🔹 Memory Enhancements

- Long-Term Memory
- Session-Based Memory
- Memory Summarization

---

## 🔹 Evaluation & Monitoring

- RAGAS Evaluation
- Faithfulness Metrics
- Hallucination Detection
- Retrieval Precision Metrics

---

## 🔹 User Experience

- Streaming Responses
- Chat Export
- PDF Highlighting
- Multi-PDF Support

---

# ⚠️ Limitations

- Response quality depends on PDF quality
- PostgreSQL setup required for memory
- Large PDFs may increase retrieval latency
- Optimized mainly for text-based PDFs

---

# 🧹 .gitignore

Create a `.gitignore` file:

```gitignore
.env
__pycache__/
*.pyc
venv/
.faiss/
```

---

# 👨‍💻 Author

**Aritra Chakraborty**

---

# ⭐ Support

If you like this project, give it a ⭐ on GitHub!

---

# 📌 Important Notes

- Never upload `.env` file to GitHub
- Keep API keys and database credentials private
- Ensure PostgreSQL service is running before launching the chatbot
- Activate the virtual environment before running the application

---