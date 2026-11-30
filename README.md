# ClaimGuard AI

### AI-Native Multi-Agent Claim Verification & Evidence Intelligence System

## Overview

ClaimGuard AI is an intelligent fact-checking platform that combines multi-agent AI, Agentic RAG, web research, and document retrieval to investigate factual claims and generate evidence-grounded verdicts.

## Key Features

- Multi-Agent Claim Verification
- Real-Time Web Research
- PDF and TXT Document Retrieval
- Agentic RAG with Adaptive Research
- Evidence Verification
- Source Credibility Assessment
- Evidence-Based Verdicts and Citations
- JWT Authentication
- Argon2 Password Hashing
- User-Specific Knowledge Base
- MySQL Investigation History
- FastAPI REST API
- Streamlit Frontend
- Automated Testing and Evaluation

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Agent Orchestration | LangGraph |
| LLM Integration | LangChain |
| LLM Provider | Groq |
| Web Search | Tavily API |
| Vector Database | ChromaDB |
| Embeddings | HuggingFace |
| Retrieval | Agentic RAG |
| Backend | FastAPI |
| Frontend | Streamlit |
| Database | MySQL |
| Testing | Pytest |
| Version Control | GitHub |
| Backend Deployment | Render (Planned) |
| Frontend Deployment | Streamlit Cloud (Planned) |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B -->|REST API| C[FastAPI Backend]
    C --> D[JWT Authentication]
    D --> E[Claim Extraction]
    E --> F[Research Planner]
    F --> G[Web Research - Tavily]
    F --> H[Document RAG - ChromaDB]
    G --> I[Evidence Verification]
    H --> I
    I --> J[Source Credibility]
    J --> K[Verdict Agent]
    K --> L{Sufficient Evidence?}
    L -->|No - Attempts Remaining| M[Re-Research Agent]
    M --> F
    L -->|Yes or Limit Reached| N[Final Report]
    N --> O[MySQL History]
    N --> B
```

## Multi-Agent AI Workflow

| Agent | Responsibility |
|---|---|
| Claim Extraction | Decomposes factual claims |
| Research Planner | Generates research queries |
| Web Research | Retrieves online evidence |
| Document RAG | Retrieves relevant document chunks |
| Evidence Verification | Classifies evidence stance |
| Source Credibility | Assesses source reliability |
| Verdict Agent | Generates evidence-grounded verdicts |
| Re-Research Agent | Performs adaptive research |

## Agentic RAG Pipeline

PDF/TXT Upload → Text Extraction → Chunking → Embeddings → ChromaDB → Semantic Retrieval → Evidence Verification → Final Verdict

### RAG Configuration

- Embedding Model: all-MiniLM-L6-v2
- Embedding Dimensions: 384
- Chunk Size: 500 characters
- Chunk Overlap: 100 characters
- Retrieval: Top 3 document chunks
- Maximum Research Attempts: 2
- User-specific vector collections
- Maximum Upload Size: 10 MB

## Verdict Categories

- SUPPORTED
- FALSE
- PARTIALLY_TRUE
- MISLEADING
- UNVERIFIED

Uploaded documents provide supplementary evidence and are not automatically considered independently verified facts.

