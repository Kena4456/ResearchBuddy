
# ResearchBuddy

**ResearchBuddy** is an autonomous multi-agent RAG system designed to streamline academic research. It automates the process of searching arXiv, analyzing dense PDFs, and generating structured synthesis reports.

## 🚀 Features
* **Multi-Agent Orchestration**: Built with LangGraph to coordinate specialized Searcher, Analyst, and Writer agents.
* **Human-in-the-Loop**: Interactive workflow allows users to curate search results before proceeding to deep analysis.
* **Local RAG Indexing**: Automatically chunks and indexes PDFs into a local ChromaDB vector store.
* **Dockerized Environment**: Fully containerized for one-click setup and reproducible research.

## 🛠️ Tech Stack
* **Framework**: LangGraph / LangChain
* **LLM/Embeddings**: OpenAI (GPT-4o / text-embedding-3-small)
* **Vector DB**: ChromaDB
* **Infrastructure**: Docker & Docker Compose
* **Parsing**: PyMuPDF

## 📦 Getting Started
1. Clone the repo: `git clone https://github.com/Kena4456/ResearchBuddy`
2. Add your `OPENAI_API_KEY` to the `.env` file.
3. Run with Docker:
   ```bash
   docker compose run scholar-flow