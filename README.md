# Chat with PDF 📄🤖

An AI-powered PDF chatbot built using Streamlit, LangChain, FAISS, and Groq that allows users to upload PDFs and ask questions about their content.

---

## 🚀 Live Demo

🌐 https://chattwithpdf.streamlit.app/

---

# Features

- 📄 Upload PDF files
- 🤖 Ask questions from the PDF
- ⚡ Fast AI responses using Groq
- 🧠 Semantic search using embeddings
- 🔍 Vector similarity search with FAISS
- 💬 Interactive Streamlit chat interface
- 🆓 Uses free/open-source models

---

# Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Streamlit | Frontend UI |
| LangChain | RAG pipeline |
| FAISS | Vector database |
| Sentence Transformers | Embeddings |
| Groq API | LLM inference |
| PyPDF | PDF text extraction |

---

# Project Architecture

```text
User Uploads PDF
        ↓
PDF Text Extraction
        ↓
Text Chunking
        ↓
Embeddings Generation
        ↓
FAISS Vector Store
        ↓
User Question
        ↓
Similarity Search
        ↓
Relevant Context Retrieval
        ↓
Groq LLM
        ↓
Final Answer
