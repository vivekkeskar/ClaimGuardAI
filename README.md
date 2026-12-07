<div align="center">

# 🛡️ ClaimGuard AI

### AI-Native Multi-Agent Claim Verification & Evidence Intelligence System

**Verify Before You Trust.**

[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-green)](https://www.langchain.com/langgraph)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql)](https://www.mysql.com/)
[![ONNX](https://img.shields.io/badge/ONNX-Runtime-005CED)](https://onnxruntime.ai/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Database-orange)](https://www.trychroma.com/)
[![Render](https://img.shields.io/badge/Render-Deployed-black?logo=render)](https://render.com/)

[Live Application](https://cvugyd4lrbd7yj6agearfq.streamlit.app) ·
[REST API](https://claimguardai-62hi.onrender.com) ·
[Swagger Documentation](https://claimguardai-62hi.onrender.com/docs)

</div>

---

## 📌 Overview

ClaimGuard AI is an AI-powered fact-checking and evidence intelligence platform designed to investigate factual claims using multi-agent AI orchestration, real-time web research, semantic document retrieval, and adaptive Agentic RAG.

Unlike conventional chatbot systems, ClaimGuard AI follows a structured investigation pipeline that collects evidence, evaluates its relevance, assesses source credibility, and generates evidence-grounded verdicts with traceable citations.

The platform supports authenticated users, personalized knowledge bases, investigation history, and downloadable PDF investigation reports.

---

## 🎯 Problem Statement

The rapid growth of online information and AI-generated content makes it increasingly difficult to distinguish factual information from misinformation.

Traditional information retrieval systems often provide answers without sufficient evidence, transparent citations, or systematic source assessment.

ClaimGuard AI addresses these challenges through:

- Automated factual claim decomposition.
- Structured multi-agent investigations.
- Web and document-based evidence retrieval.
- Evidence stance classification.
- Source credibility assessment.
- Adaptive research when evidence is insufficient.
- Transparent verdicts with supporting citations.

---

## 🚀 Live Deployment

| Service | Platform | Link |
|---|---|---|
| Frontend | Streamlit Community Cloud | [Launch Application](https://cvugyd4lrbd7yj6agearfq.streamlit.app) |
| Backend | Render | [Backend API](https://claimguardai-62hi.onrender.com) |
| API Documentation | Swagger UI | [Open Swagger](https://claimguardai-62hi.onrender.com/docs) |
| Health Check | FastAPI | [Backend Health](https://claimguardai-62hi.onrender.com/health) |
| Database | Cloud MySQL | Private |
| Source Code | GitHub | [Repository](https://github.com/vivekkeskar/ClaimGuardAI) |

> The application uses free-tier cloud infrastructure. Initial requests may take longer because of backend cold starts.

---

## ✨ Key Features

### Intelligent Investigation

- Multi-agent factual claim verification.
- Automatic decomposition of complex claims.
- Real-time web research using Tavily API.
- Parallel web and document evidence retrieval.
- Adaptive Agentic RAG with bounded re-research.
- Evidence relevance and stance classification.
- Source credibility assessment.
- Evidence-grounded verdict generation.

### Knowledge Base

- PDF and TXT document uploads.
- Semantic document chunking.
- HuggingFace all-MiniLM-L6-v2 embeddings.
- ONNX Runtime CPU inference.
- ChromaDB vector storage.
- User-specific vector collections.
- Document citations in investigation reports.

### Application Features

- User registration and authentication.
- JWT-based authenticated REST API.
- Argon2 password hashing.
- Cookie-based login persistence.
- Page navigation persistence across browser reloads.
- MySQL-backed investigation history.
- Downloadable PDF investigation reports.
- Clickable web evidence citations.
- Evaluation and analytics dashboard.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User] --> UI[Streamlit Frontend]
    UI -->|HTTPS REST API| API[FastAPI Backend]

    API --> AUTH[JWT Authentication]
    AUTH --> DB[(MySQL Database)]

    AUTH --> LG[LangGraph Workflow]
    LG --> CE[Claim Extraction]
    CE --> RP[Research Planner]

    RP --> WR[Web Research Agent]
    RP --> DR[Document RAG Agent]

    WR --> TV[Tavily API]
    DR --> CH[(ChromaDB)]

    TV --> EV[Evidence Verification]
    CH --> EV

    EV --> SC[Source Credibility]
    SC --> VA[Verdict Agent]

    VA --> DEC{Sufficient Evidence?}
    DEC -->|No and Attempts Remaining| RR[Re-Research Agent]
    RR --> WR
    DEC -->|Yes or Limit Reached| FR[Final Investigation Report]

    FR --> DB
    FR --> UI
    UI --> PDF[PDF Report Download]

    AUTH --> UP[PDF and TXT Upload]
    UP --> TC[Text Extraction and Chunking]
    TC --> EM[HuggingFace Embeddings]
    EM --> ON[ONNX Runtime CPU]
    ON --> CH
```

---

## 🤖 Multi-Agent AI Workflow

| Agent | Responsibility |
|---|---|
| Claim Extraction Agent | Extracts and decomposes factual claims into verifiable sub-claims. |
| Research Planner Agent | Generates targeted research queries and preferred sources. |
| Web Research Agent | Retrieves relevant online evidence using Tavily API. |
| Document RAG Agent | Retrieves semantically relevant chunks from the user's knowledge base. |
| Evidence Verification Agent | Determines whether evidence supports, contradicts, or is insufficient for a claim. |
| Source Credibility Agent | Assigns heuristic credibility classifications to evidence sources. |
| Verdict Agent | Generates evidence-grounded verdicts and citations. |
| Re-Research Agent | Refines research queries when available evidence is insufficient. |

### Investigation Workflow

```mermaid
flowchart LR
    A[Claim] --> B[Extraction]
    B --> C[Planning]
    C --> D[Research]
    D --> E[Verification]
    E --> F[Credibility]
    F --> G[Verdict]
    G --> H{More Evidence Needed?}
    H -->|Yes| I[Adaptive Research]
    I --> D
    H -->|No or Limit Reached| J[Final Report]
```

LangGraph manages agent execution, shared investigation state, parallel research, conditional routing, and bounded research iterations.

---

## 🧠 Agentic RAG Pipeline

ClaimGuard AI combines web-based research with document-based semantic retrieval.

### Document Ingestion

```mermaid
flowchart LR
    A[PDF or TXT] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[ONNX Embeddings]
    D --> E[(ChromaDB)]
```

### Document Retrieval

```mermaid
flowchart LR
    A[Claim] --> B[Query Embedding]
    B --> C[Semantic Search]
    C --> D[Relevant Chunks]
    D --> E[Evidence Verification]
    E --> F[Final Verdict]
```

### RAG Configuration

| Parameter | Configuration |
|---|---|
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |
| Inference Engine | ONNX Runtime CPU |
| Embedding Dimensions | 384 |
| Chunk Size | 500 characters |
| Chunk Overlap | 100 characters |
| Retrieval | Top 3 document chunks |
| Maximum Research Attempts | 2 |
| Supported Documents | PDF and TXT |
| Maximum Upload Size | 10 MB |
| Vector Storage | ChromaDB |
| Collection Isolation | User-specific collections |

Uploaded documents are treated as supplementary evidence and are not automatically considered independently verified facts.

---

## ⚡ Memory Optimization

The application includes optimizations for resource-constrained cloud deployment.

- Lazy loading of AI workflow, evaluation, and RAG modules.
- ONNX Runtime CPU-based embedding inference.
- Cached embedding engine initialization.
- Avoidance of embedding initialization for empty knowledge bases.
- Bounded research iterations.
- Bounded retry handling for Groq rate limits.

The embedding inference implementation was migrated from PyTorch-based execution to ONNX Runtime while retaining the all-MiniLM-L6-v2 model and 384-dimensional embeddings.

A local compatibility sample produced a cosine similarity of 1.0 when rounded to six decimal places.

This sample demonstrates preliminary compatibility rather than comprehensive numerical equivalence across all documents.

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python |
| Agent Orchestration | LangGraph |
| LLM Integration | LangChain |
| LLM Provider | Groq |
| Default LLM | openai/gpt-oss-120b |
| Web Research | Tavily API |
| Retrieval Architecture | Agentic RAG |
| Embedding Model | HuggingFace all-MiniLM-L6-v2 |
| Embedding Inference | ONNX Runtime |
| Vector Database | ChromaDB |
| Backend Framework | FastAPI |
| Communication | REST API / JSON / HTTPS |
| Frontend Framework | Streamlit |
| Relational Database | MySQL |
| Authentication | JWT |
| Password Hashing | Argon2 |
| PDF Processing | PyPDF |
| PDF Report Generation | ReportLab |
| Evaluation | Scikit-learn |
| Automated Testing | Pytest |
| Version Control | Git and GitHub |
| Backend Deployment | Render |
| Frontend Deployment | Streamlit Community Cloud |

---

## ⚖️ Verdict Categories

| Verdict | Description |
|---|---|
| SUPPORTED | Available reliable evidence supports the claim. |
| FALSE | Available reliable evidence contradicts the claim. |
| PARTIALLY_TRUE | Some aspects are supported while others are not. |
| MISLEADING | The claim presents information in a misleading context. |
| UNVERIFIED | Available reliable evidence is insufficient for a definitive conclusion. |

### Evidence Stance

- SUPPORTS
- CONTRADICTS
- INSUFFICIENT

### Source Credibility

- HIGH
- MEDIUM
- LOW
- UNVERIFIED

Credibility classifications are heuristic assessments and do not guarantee factual accuracy.

---

## 🔌 REST API Documentation

Base URL:

```text
https://claimguardai-62hi.onrender.com
```

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| GET | / | Backend information | No |
| GET | /health | Service health check | No |
| POST | /auth/register | Register a user | No |
| POST | /auth/login | Authenticate a user | No |
| GET | /auth/me | Retrieve authenticated user | Yes |
| POST | /verify | Investigate a factual claim | Yes |
| POST | /upload | Upload PDF or TXT document | Yes |
| POST | /evaluate | Execute evaluation pipeline | Yes |
| GET | /history | Retrieve investigation history | Yes |
| DELETE | /history | Clear user investigation history | Yes |

Protected endpoints require a bearer token.

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Example Claim Verification Request

```bash
curl -X POST \
  "https://claimguardai-62hi.onrender.com/verify" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"claim":"Chandrayaan-3 was launched on 14 July 2023."}'
```

Interactive documentation is available through [Swagger UI](https://claimguardai-62hi.onrender.com/docs).

---

## 🗄️ Database Architecture

MySQL stores user accounts and investigation history.

```mermaid
erDiagram
    USERS ||--o{ CLAIM_HISTORY : owns

    USERS {
        int id PK
        varchar full_name
        varchar email UK
        varchar password_hash
        boolean is_active
        timestamp created_at
    }

    CLAIM_HISTORY {
        int id PK
        int user_id FK
        text claim
        json result
        float execution_time
        timestamp created_at
    }
```

### Vector Database

ChromaDB stores document embeddings in user-specific collections.

```text
claimguard_user_1
claimguard_user_2
claimguard_user_N
```

Evaluation uses a separate collection to avoid mixing user-specific document evidence with evaluation data.

---

## 🔐 Authentication and Security

- JWT-based authentication.
- Argon2 password hashing.
- Authenticated API endpoints.
- User-specific investigation history.
- User-specific document collections.
- Parameterized MySQL queries.
- Environment-based secret configuration.
- API rate limiting.
- File type and upload size validation.
- TLS certificate and hostname verification for cloud MySQL.
- Time-limited access tokens.

The current implementation is designed for an educational project and portfolio demonstration. It has not undergone an independent production security audit.

---

## 📂 Project Structure

```text
ClaimGuardAI/
├── backend/
│   ├── agents/
│   │   ├── claim_extraction_agent.py
│   │   ├── research_planner_agent.py
│   │   ├── web_research_agent.py
│   │   ├── document_rag_agent.py
│   │   ├── evidence_verification_agent.py
│   │   ├── source_credibility_agent.py
│   │   ├── verdict_agent.py
│   │   └── reresearch_agent.py
│   ├── api/
│   │   ├── routes.py
│   │   ├── schemas.py
│   │   └── history_routes.py
│   ├── auth/
│   │   ├── dependencies.py
│   │   ├── routes.py
│   │   ├── schemas.py
│   │   ├── security.py
│   │   └── service.py
│   ├── database/
│   │   ├── db.py
│   │   └── history_service.py
│   ├── evaluation/
│   │   ├── dataset.json
│   │   ├── evaluator.py
│   │   ├── metrics.py
│   │   └── citation_validator.py
│   ├── rag/
│   │   ├── embeddings.py
│   │   └── ingest.py
│   ├── services/
│   │   ├── groq_service.py
│   │   ├── tavily_service.py
│   │   ├── rate_limiter.py
│   │   ├── retry_service.py
│   │   └── structured_output.py
│   ├── workflow/
│   │   ├── graph.py
│   │   └── state.py
│   ├── config.py
│   └── main.py
├── frontend/
│   ├── app.py
│   ├── auth_ui.py
│   ├── pdf_report.py
│   └── premium_loader.py
├── data/
│   └── documents/
│       └── astronomy.txt
├── tests/
│   ├── test_api.py
│   ├── test_authenticated_api.py
│   ├── test_authentication.py
│   ├── test_history.py
│   ├── test_rag.py
│   ├── test_rate_limiter.py
│   └── test_structured_output.py
├── .streamlit/
│   └── config.toml
├── .gitignore
├── requirements.txt
└── README.md
```

Runtime-generated document uploads, vector databases, credentials, and virtual environments are excluded from version control.

---

## 💻 Local Installation

### Prerequisites

- Python 3.13
- Git
- MySQL Server
- Groq API key
- Tavily API key

### 1. Clone the Repository

```bash
git clone https://github.com/vivekkeskar/ClaimGuardAI.git
cd ClaimGuardAI
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

macOS / Linux:

```bash
source venv/bin/activate
```

Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
GROQ_MODEL=openai/gpt-oss-120b

DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_user
DB_PASSWORD=your_mysql_password
DB_NAME=claimguard_db
DB_SSL=false

JWT_SECRET_KEY=your_secure_random_secret
```

Generate a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Never commit real credentials or API keys to GitHub.

### 5. Configure MySQL

Create the database and required tables using MySQL.

```sql
CREATE DATABASE IF NOT EXISTS claimguard_db;

USE claimguard_db;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS claim_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    claim TEXT NOT NULL,
    result JSON NOT NULL,
    execution_time FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);
```

### 6. Start the Backend

```bash
python -m uvicorn backend.main:app \
  --host 127.0.0.1 \
  --port 8003
```

Backend:

```text
http://127.0.0.1:8003
```

Swagger:

```text
http://127.0.0.1:8003/docs
```

### 7. Start the Frontend

Open a separate terminal and activate the virtual environment.

```bash
python -m streamlit run frontend/app.py
```

Frontend:

```text
http://localhost:8501
```

---

## 📖 Application Usage

1. Open the ClaimGuard AI application.
2. Create an account or sign in.
3. Navigate to Verify Claim.
4. Enter a factual claim.
5. Start the investigation.
6. Review the generated verdict and supporting evidence.
7. Download the PDF investigation report.
8. Access previous investigations through History.

To include document-based evidence:

1. Navigate to Knowledge Base.
2. Select a PDF or TXT document.
3. Click Add to Knowledge Base.
4. Wait for document indexing to complete.
5. Investigate a claim relevant to the uploaded document.

---

## 📄 PDF Investigation Reports

Each downloadable investigation report includes:

- Original claim.
- Extracted sub-claims.
- Investigation execution time.
- Research attempts.
- Evidence-grounded verdict.
- Executive findings.
- Web and document citations.
- Source credibility and evidence stance.
- Clickable original web source links.
- Important AI reliability notice.

Reports are generated using ReportLab.

---

## 🧪 Testing and Evaluation

The project includes automated tests covering:

- REST API behavior.
- Authenticated endpoints.
- Authentication.
- Investigation history.
- RAG functionality.
- API rate limiting.
- Structured LLM output handling.

### Run Automated Tests

Configure a dedicated test MySQL database before running the test suite.

Do not run database tests against the production database.

```bash
pytest tests/ -v
```

### Recorded Test Result

The final local regression test run completed with:

```text
41 passed, 1 warning in 2.02s
```

All 41 automated tests passed after the ONNX Runtime and lazy-loading optimizations. The remaining warning is related to langchain-community deprecation.

### Evaluation Pipeline

The evaluation module measures:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- End-to-end accuracy.
- Citation reference validity.
- Average execution time.
- Successful and failed evaluations.

Run a limited evaluation:

```bash
python -m backend.evaluation.evaluator --limit 2
```

Evaluation uses external AI and research APIs and may consume API quota.

Citation validation checks citation consistency and references; it does not independently establish factual truth.

---

## 📊 Demonstrated Investigation

### Example Claim

> Chandrayaan-3 was launched on 14 July 2023.

| Metric | Recorded Result |
|---|---|
| Verdict | SUPPORTED |
| Execution Time | 33.58 seconds |
| Research Attempts | 1 |
| Sub-Claims | 1 |
| Total Citations | 6 |
| Web Evidence | 5 |
| Document Evidence | 1 |

Evidence included sources from ISRO, ESA, Britannica, Reuters, and an uploaded TXT document.

The uploaded document was classified as UNVERIFIED supplementary evidence.

This is a recorded example from a successful investigation, not a general performance benchmark or accuracy guarantee.

---

## ☁️ Deployment Architecture

```mermaid
flowchart LR
    U[User Browser] --> S[Streamlit Community Cloud]
    S -->|HTTPS REST API| R[Render FastAPI Backend]
    R --> M[(Cloud MySQL)]
    R --> G[Groq API]
    R --> T[Tavily API]
    R --> C[(ChromaDB)]
    R --> O[ONNX Runtime]
```

### Backend Deployment — Render

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
python -m uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

Configure backend environment variables through the Render dashboard.

### Frontend Deployment — Streamlit Community Cloud

- Repository: ClaimGuardAI
- Branch: main
- Main file: frontend/app.py

Configure the backend URL in Streamlit secrets:

```toml
API_URL = "https://claimguardai-62hi.onrender.com"
```

---

## ⚠️ Current Limitations

- Free-tier backend instances may experience cold starts.
- Cloud memory and CPU resources are limited.
- Groq and Tavily usage is subject to API quotas.
- Render's ephemeral filesystem may lose uploaded documents and ChromaDB data after restarts or redeployments.
- Source credibility classifications are heuristic.
- AI-generated verdicts can contain errors.
- Uploaded documents are not independently authenticated.
- JWT logout clears the client session but does not provide server-side token revocation.
- Full multilingual PDF font support is not implemented.
- The platform has not undergone comprehensive load testing or an independent security audit.

Users should independently verify important claims and avoid uploading confidential documents.

---

## 🔮 Future Enhancements

- Persistent cloud vector storage.
- Expanded multilingual claim verification.
- Improved document management.
- Advanced source credibility analysis.
- Larger independent evaluation datasets.
- Improved session revocation and authentication controls.
- Comprehensive performance and security testing.

These are potential future enhancements, not currently implemented features.

---

## 👨‍💻 Developer

Developed as an AI engineering and full-stack portfolio project demonstrating:

- Multi-agent AI system design.
- Agentic Retrieval-Augmented Generation.
- LLM integration and structured outputs.
- Semantic search and vector databases.
- REST API development.
- Authentication and relational database integration.
- Automated testing and evaluation.
- Cloud deployment and memory optimization.

**GitHub:** [vivekkeskar](https://github.com/vivekkeskar)

---

<div align="center">

### ClaimGuard AI

**Evidence First. Intelligence Second. Trust Through Verification.**

⭐ Star the repository if you find this project useful.

</div>
