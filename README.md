# 🧠 Hybrid RAG Document Chat System

A **production-style Retrieval Augmented Generation (RAG) system** that allows users to upload documents and chat with them using a hybrid retrieval pipeline.

The system combines **Dense Retrieval (FAISS)** and **Sparse Retrieval (BM25)** with **RRF ranking, LLM reranking, and streaming responses** to provide accurate answers grounded in the uploaded document.

---

## 🚀 Features

- 📄 Upload PDF, DOCX, or TXT documents
- ✂️ Intelligent document chunking
- 🧠 HuggingFace embeddings
- ⚡ FAISS dense vector search
- 🔍 BM25 sparse retrieval
- 🔗 Hybrid retrieval (dense + sparse)
- 📊 Reciprocal Rank Fusion (RRF)
- 🤖 LLM reranking
- 💬 Conversational chat interface
- ⚡ Streaming responses (ChatGPT-style)
- 🧠 Chat history memory
- 📚 Context inspection for retrieved chunks
- 🖥️ Interactive Streamlit UI

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone <repo-url>
cd rag-hybrid-groq-app
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root folder with the following content:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Running the Application

Run the Streamlit UI from the project root:

```bash
streamlit run ui/app.py
```

Open your browser and navigate to:

[http://localhost:8501](http://localhost:8501)

---

## 📂 Project Structure

```plaintext
rag-hybrid-groq-app/
├── app/                # Core application logic
├── configs/            # Configuration files
├── data/               # Uploaded documents and indices
├── scripts/            # Utility scripts
├── tests/              # Test cases
├── ui/                 # Streamlit UI components
└── README.md           # Project documentation
```

---

## 🛠️ Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

---