# Scholar-Flow: Multi-Agent RAG Architecture

## 1. System Overview
Scholar-Flow is an Agentic RAG system designed to automate academic research. Unlike a simple chatbot, it uses a **Directed Acyclic Graph (DAG)** to orchestrate specialized agents.

## 2. The Agentic Workflow
The system consists of three primary nodes:
1. **The Searcher (Tool-User):** Interfaces with the arXiv API to find high-impact papers.
2. **The Analyst (RAG Expert):** Downloads PDFs, chunks text, and stores them in a Vector Store to extract methodology and data.
3. **The Synthesizer (Writer):** Compares findings across multiple sources to generate a final report.



## 3. Tech Stack
- **Orchestration:** LangGraph (State Machine)
- **Memory:** Shared `AgentState` TypedDict
- **LLM:** GPT-4o-mini (Primary Reasoning)
- **Vector DB:** ChromaDB (Local RAG)
- **Parser:** PyMuPDF (PDF-to-Text)

## 4. Human-in-the-Loop (HITL)
A breakpoint is inserted after the **Searcher** phase. The system will pause and wait for user confirmation before proceeding to the expensive "PDF Analysis" phase.