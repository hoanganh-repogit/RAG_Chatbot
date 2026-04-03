# 🤖 RAG Bot — Retrieval-Augmented Generation with LangChain & OpenAI

A lightweight **Retrieval-Augmented Generation (RAG)** chatbot that reads your private PDF documents and answers questions based **strictly** on the content within those documents — no hallucination, no outside knowledge.

Built with **LangChain**, **FAISS** vector database, and **OpenAI Embeddings + GPT**.

---

## 📌 Project Purpose

Standard LLMs answer from their training data, which means they may hallucinate or be unaware of your private/domain-specific documents.

This project solves that by implementing a **RAG pipeline**:
1. **Load** your PDF documents from a local folder.
2. **Chunk** the text into manageable pieces.
3. **Embed** each chunk using OpenAI's `text-embedding-3-small` model.
4. **Store** the embeddings in a FAISS vector database.
5. **Retrieve** the most relevant chunks when a user asks a question.
6. **Generate** an accurate, citation-aware answer using a GPT model — using **only** the retrieved context.

This makes the bot ideal for use cases like:
- Internal company document Q&A
- Research paper comprehension
- Legal or medical document assistants

---

## 🔄 RAG Workflow

![RAG Workflow](images/RAG_Workflow.png)

> The diagram above illustrates the full pipeline: from document loading → chunking → embedding → vector storage → retrieval → LLM response generation.

---

## 🗂️ Project Structure

```
Project_RAG/
├── Paper/                  # 📄 Place your PDF documents here
├── images/
│   └── RAG_Workflow.png    # Workflow diagram
├── RAG_bot.py              # Main RAG pipeline script
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker support
├── .dockerignore
├── .env                    # API keys (NOT committed to Git)
├── .gitignore              # Excludes .env from version control
└── README.md
```

---

## ⚙️ Requirements

### System Requirements
- Python **3.10+**
- `poppler-utils` (for PDF parsing)
- `tesseract-ocr` (optional, for OCR-based PDFs)

> If you're using Docker, all system dependencies are handled automatically.

### Python Dependencies

Install all required packages with:

```bash
pip install -r requirements.txt
```

| Package | Purpose |
|---|---|
| `langchain-core` | Core LangChain abstractions |
| `langchain-community` | Document loaders, FAISS vector store |
| `langchain-text-splitters` | Recursive text chunking |
| `langchain-openai` | OpenAI Embeddings & Chat models |
| `faiss-cpu` | Local vector similarity search |
| `unstructured[pdf]` | PDF document loader |
| `pypdf` | PDF parsing support |
| `python-dotenv` | Load environment variables from `.env` |

---

## 🔑 API Key Setup (OpenAI)

This project uses **OpenAI** for:
- **Embeddings**: `text-embedding-3-small` — converts text chunks into vectors
- **LLM**: `gpt-4o-mini` (or your preferred GPT model) — generates answers

### Steps:

1. Go to [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Create a new secret key
3. In the root of the project, create a `.env` file:

```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxx
```

4. The bot loads it automatically via `python-dotenv`:

```python
from dotenv import load_dotenv
load_dotenv()
```

> ⚠️ **Never share your API key or commit `.env` to Git.** The `.gitignore` already excludes `.env` from version control.

---

## 🚀 How to Run

### Option 1 — Run Locally

1. **Clone the repository:**

```bash
git clone https://github.com/your-username/Project_RAG.git
cd Project_RAG
```

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

3. **Add your PDF files** to the `Paper/` folder.

4. **Create your `.env` file** with your OpenAI API key (see above).

5. **Run the bot:**

```bash
python RAG_bot.py
```

6. **Ask your question** when prompted:

```
Question: What is the main contribution of this paper?
```

---

### Option 2 — Run with Docker

1. **Build the Docker image:**

```bash
docker build -t rag-bot .
```

2. **Run the container** (pass your API key via environment variable):

```bash
docker run -it --env-file .env -v $(pwd)/Paper:/app/Paper rag-bot python RAG_bot.py
```

---

## 🧠 RAG Pipeline — How It Works

```
PDF Files (Paper/)
     │
     ▼
DirectoryLoader (UnstructuredFileLoader)
     │  Load all PDF content
     ▼
RecursiveCharacterTextSplitter
     │  chunk_size=1200, overlap=300
     ▼
OpenAIEmbeddings (text-embedding-3-small)
     │  Convert each chunk → vector
     ▼
FAISS VectorStore (Cosine similarity)
     │  Store & index all vectors
     ▼
Retriever (similarity_score_threshold, top-k=5)
     │  Find most relevant chunks for the question
     ▼
ChatPromptTemplate → ChatOpenAI (GPT)
     │  Answer strictly from context, cite sources
     ▼
StrOutputParser → Final Answer
```

---

## 🔒 Security Notes

| Item | Status |
|---|---|
| `.env` in `.gitignore` | ✅ Excluded from Git |
| API key hardcoded in source | ❌ Never do this |
| API key loaded via `load_dotenv()` | ✅ Correct approach |

---

## 📚 References & Learning Resources

This project was built with reference to the following tutorial:

| Resource | Description | Link |
|---|---|---|
| 🎥 **Build a RAG Chatbot with LangChain** | Step-by-step YouTube tutorial covering the full RAG pipeline using LangChain and OpenAI | [Watch on YouTube of Việt Nguyễn AI](https://www.youtube.com/watch?v=_F7Gnmk5Ta4&t=2242s) |

> 💡 Highly recommended if you want to understand the concepts behind document loading, chunking strategies, embedding, and retrieval-augmented generation from scratch.

---

## 📄 License

This project is for educational and personal use. Feel free to fork and extend it.
