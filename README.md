# 📘 NoteBot Pro – AI-Powered PDF Chatbot

An intelligent PDF chatbot built using **Retrieval-Augmented Generation (RAG), Vector Search, and Large Language Models (LLMs)** to answer questions directly from your uploaded notes.

---

## 🚀 Features

* 📄 Upload and chat with PDF documents
* 🔍 Semantic search using **FAISS vector database**
* 🤖 RAG (Retrieval-Augmented Generation) using **Groq LLaMA API**
* 🧠 Context-aware answer generation
* ⚡ Fast inference with Groq API
* 💬 Chat-based UI using **Streamlit**
* 🔐 Secure API handling using `.env`
* 🧩 Modular and scalable architecture

---

## 🧠 How It Works

1. User uploads a PDF
2. Text is extracted using pdfplumber
3. Text is split into chunks
4. Chunks are converted into embeddings
5. Stored in FAISS vector database
6. User enters a query
7. Relevant chunks are retrieved
8. LLM generates answer using RAG
9. Response is displayed in chat UI

---

## 🏗️ Architecture

```
PDF → Text Extraction → Chunking → Embeddings → FAISS → Retrieval → LLM → Answer
```

---

## 🧰 Tech Stack

### Backend

* Python
* Streamlit
* LangChain
* FAISS
* Sentence Transformers
* Groq LLaMA (LLM API)
* pdfplumber

---

## 📂 Project Structure

```
notebot-pro/
│
├── app.py            # Streamlit UI
├── embeddings.py     # Embedding model
├── retriever.py      # FAISS vector store
├── llm.py            # Groq LLM integration
├── utils.py          # PDF processing & chunking
│
├── requirements.txt  # Dependencies
├── README.md         # Documentation
└── .gitignore
```

---

## ⚙️ Setup Instructions

### 🔹 1. Clone the repository

```
git clone https://github.com/your-username/notebot-pro.git
cd notebot-pro
```

---

### 🔹 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
```

---

### 🔹 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 🔹 4. Setup environment variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

### 🔹 5. Run the application

```
streamlit run app.py
```

---

## 🧪 Usage

1. Upload a PDF file
2. Ask any question from your notes
3. Get instant AI-generated answers

---

## 📌 Example

**Input:**

```
What is a linked list?
```

**Output:**

```
A linked list is a linear data structure where elements are stored in nodes...
```

---

## 🔐 Security

* API keys are stored securely using `.env`
* `.env` is excluded via `.gitignore`

---

## 🧠 Key Concepts Used

* Retrieval-Augmented Generation (RAG)
* Vector similarity search
* Embedding models
* Prompt engineering
* LLM inference optimization

---

## 🚀 Deployment

### Streamlit Cloud

1. Push code to GitHub
2. Go to https://share.streamlit.io
3. Select your repository
4. Add environment variable:

   * `GROQ_API_KEY`

---

### Render / Other Platforms

```
streamlit run app.py
```

---

## 🎯 Future Improvements

* ✨ Streaming responses (typing effect like ChatGPT)
* 📄 Highlight answers inside PDF
* 📚 Multi-document support
* 🔎 Better ranking (re-ranking models)
* 💾 Persistent vector database

---

## ⚠️ Limitations

* Answers depend on document quality
* No persistent storage yet
* Single document processing

---
## 👨‍💻 Author

**Aritra Chakraborty**

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

---

## 📌 Important Notes

* Do NOT upload `.env` file to GitHub
* Always keep API keys private

Create a `.gitignore` file:

```
.env
__pycache__/
```

---


