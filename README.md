# Scholar-Flow: Agentic RAG Research Assistant

Scholar-Flow is an autonomous multi-agent system designed to bridge the gap between "hallucinating chatbots" and academic rigor. It automates the process of searching, reading, and synthesizing research papers from arXiv.

## The 2026 Edge
- **Agentic Workflow:** Built with **LangGraph**, it uses a state-machine architecture to coordinate specialized agents (Searcher, Analyst, Synthesizer).
- **True RAG:** Implements **ChromaDB** for semantic chunking and retrieval, reducing token costs and improving factual accuracy.
- **Human-in-the-Loop:** Features a strategic breakpoint for user approval, ensuring research quality and budget control.

## Architecture
1. **Searcher:** Queries arXiv API and filters for relevance.
2. **Analyst:** Downloads PDFs, indexes content into a Vector DB, and performs semantic retrieval.
3. **Synthesizer:** Generates a structured Markdown report with citations.

## 🛠️ Setup
1. Add your `OPENAI_API_KEY` to the `.env` file.
2. Run with Docker:
   ```bash
   docker-compose up --build