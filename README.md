![alt text](image.png)
![alt text](image-1.png)
RAG Project (Gemini + ChromaDB)

A simple Retrieval-Augmented Generation (RAG) system built using Google Gemini embeddings + LLM + ChromaDB.
This project allows you to upload documents (like PDFs) and ask questions over them using AI.

🚀 Features
📄 Load PDF documents
✂️ Split documents into chunks
🧠 Generate embeddings using Gemini (text-embedding-004)
📦 Store embeddings in ChromaDB
🔍 Semantic search over documents
🤖 Generate answers using Gemini Flash model
🏗️ Architecture
PDF Document
     ↓
Text Loader (PyPDF)
     ↓
Text Chunking
     ↓
Gemini Embeddings
     ↓
Chroma Vector DB
     ↓
Top-K Retrieval
     ↓
Gemini LLM (Answer Generation)
🧰 Tech Stack
Python 3.10+
Google Gemini API (google-genai)
ChromaDB
LangChain (utilities)
PyPDF
dotenv
📦 Installation
1. Clone the repo
git clone https://github.com/your-username/rag-project.git
cd rag-project
2. Create virtual environment
uv venv
uv sync
3. Install dependencies
uv add chromadb google-genai python-dotenv pypdf
4. Setup environment variables

Create a .env file:

GEMINI_FLASH_MODEL="gemini-1.5-flash"
GEMINI_EMBEDDING_MODEL="text-embedding-004"

GOOGLE_API_KEY=your_api_key_here

CHUNK_SIZE=500
CHUNK_OVERLAP=50
RAG_COLLECTION="rag-collection"
PDF_PATH="docs/your_file.pdf"
▶️ Run the project
uv run main.py
💡 Example Usage
Ask question: What is Mano's experience?

Output:

Mano has experience in Java, Spring Boot, React, MySQL, and MongoDB...
🧠 Key Concepts
🔹 Chunking

Large documents are split into smaller chunks so embeddings stay meaningful.

🔹 Embeddings

Text is converted into vectors using Gemini embedding model:

text → vector (numbers representing meaning)
🔹 Vector Search

ChromaDB finds the most similar chunks to your question.

🔹 RAG Flow

Combines retrieval + generation:

Retrieve context → Send to LLM → Generate answer
📁 Project Structure
rag_projects/
│
├── main.py
├── config/
│   └── constants.py
├── embeddings/
│   └── gemini_embedding.py
├── vectorstore/
│   └── chroma_store.py
├── loaders/
├── splitters/
├── docs/
└── .env
⚠️ Known Issues
Requires valid Gemini API key
Embedding model must be text-embedding-004
ChromaDB stores data locally by default
🔮 Future Improvements
🔥 Add FastAPI backend
💬 Build chatbot UI (Streamlit / React)
📊 Add source citations (page-level tracking)
🔍 Hybrid search (BM25 + vector)
🧠 Multi-document support
👨‍💻 Author

Built by Mano 🚀
Learning and building production-grade AI systems.