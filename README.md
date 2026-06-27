![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Groq-purple)
![RAG](https://img.shields.io/badge/Architecture-Agentic%20RAG-orange)
![FAISS](https://img.shields.io/badge/Vector%20DB-FAISS-green)
![Status](https://img.shields.io/badge/Status-Active%20Development-success)
📌 Agentic RAG Assistant (ARA)
An AI-powered Agentic Retrieval-Augmented Generation (RAG) system that combines LLM reasoning, vector search, and tool-based agents to intelligently answer questions from custom documents and structured data.

🚀 Overview
ARA is a modular AI assistant that:
Ingests documents (PDF / text / CSV)
Splits them into semantic chunks
Generates embeddings for retrieval
Uses vector similarity search to fetch relevant context
Employs an LLM-based agent to reason and generate answers
Supports tool usage for structured queries (e.g., CSV operations)

🧠 Key Features
📄 Document ingestion and chunking
🔎 Semantic search using embeddings
🤖 Agent-based reasoning (tool-augmented LLM)
📊 CSV querying support via tool integration
⚡ Fast retrieval-augmented responses
🧩 Modular architecture (easy to extend)

🏗️ Architecture
User Query
   ↓
Agent (LLM Controller)
   ↓
Retriever (Vector Search)
   ↓
Relevant Chunks + Tools (CSV / utilities)
   ↓
LLM Response Generation
   ↓
Final Answer

📁 Project Structure
ARA/
│── app.py              # Streamlit / main interface
│── agent.py            # Agent logic (LLM + decision making)
│── rag.py              # Embedding + retrieval pipeline
│── tools.py            # Tool definitions for agents
│── csv_tool.py         # CSV querying tool
│── requirements.txt    # Dependencies
│── .gitignore
│── .env.example        # (recommended)

⚙️ Installation
1. Clone the repository
git clone https://github.com/fizaM21/Agentic-Rag-Assistant-.git
cd Agentic-Rag-Assistant-
2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install dependencies
pip install -r requirements.txt

🔐 Environment Variables
Create a .env file in the root directory:
GROQ_API_KEY=your_api_key_here

▶️ Run the Application
streamlit run app.py

🧩 Example Use Cases
Ask questions from uploaded PDFs
Query structured CSV datasets using natural language
Build internal knowledge base assistants
Research assistants for documents
AI-powered data exploration tool

🛠️ Tech Stack
Python 🐍
LangChain / LLM Agents (conceptually)
Vector Embeddings
Groq API (LLM inference)
Streamlit (UI)
FAISS / vector store (if used in your rag.py)

📈 Future Improvements
Multi-document chat memory
Hybrid search (keyword + semantic)
Support for web scraping ingestion
Role-based agent system
API backend (FastAPI)
Deployment on cloud (HuggingFace / AWS)

⚠️ Security Note
This project uses environment variables for API keys.
Never hardcode secrets in source code.

👤 Author
Fiza M
GitHub: https://github.com/fizaM21

📜 License
This project is for educational and research purposes.
