# Multimodal AI System

A unified, web-based AI assistant that accepts **text, PDF documents, images, and voice** as input and produces intelligent natural-language responses through a single coordinated interface.

Built with a modular **multi-agent architecture**: a central Coordinator classifies each request by modality and routes it to a specialised agent, while all agents share a common LLM, retrieval, and memory backbone.

---

## ✨ Features

| Modality | What it does |
|----------|--------------|
| **Chat** | Conversational Q&A via an LLM |
| **PDF (RAG)** | Upload a PDF, ask questions answered **only** from its content (grounded, low-hallucination) |
| **Vision** | Upload an image with a question and get a descriptive answer |
| **Voice** | Speak a query (browser) or upload audio (server) → transcribed and answered, with spoken reply |

---

## 🏗️ Architecture

```
User (React UI)
      │  HTTP
      ▼
Flask REST API (app.py)
      │
      ▼
Coordinator Agent  ── routes by task type ──►  Chat / RAG / Vision / Voice agent
      │
      ▼
Shared services:  LLM (OpenRouter)  ·  RAG (SentenceTransformers + FAISS)  ·  Memory (SQLite)
```

---

## 🧰 Tech Stack

- **Backend:** Python, Flask, Flask-CORS
- **LLM access:** OpenAI-compatible client → OpenRouter (`gpt-3.5-turbo`)
- **RAG:** SentenceTransformers (`all-MiniLM-L6-v2`, 384-dim) + FAISS (flat L2 index)
- **PDF parsing:** LangChain `PyPDFLoader`
- **Speech:** SpeechRecognition (server) + Web Speech API (browser)
- **Persistence:** SQLite
- **Frontend:** React + Vite

---

## 📁 Project Structure

```
multimodal-ai-system/
├── backend/
│   ├── app.py                     # Flask REST API + endpoints
│   ├── requirements.txt
│   ├── agents/
│   │   ├── coordinator_agent.py   # routes requests by task type
│   │   ├── chat_agent.py          # conversational queries
│   │   ├── rag_agent.py           # PDF indexing + grounded Q&A
│   │   ├── vision_agent.py        # image + question
│   │   ├── voice_agent.py         # speech-to-text
│   │   ├── coding_agent.py        # planned
│   │   └── websearch_agent.py     # planned
│   ├── services/
│   │   ├── llm_service.py         # LLM access (OpenRouter)
│   │   └── memory_service.py      # SQLite chat persistence
│   ├── rag/
│   │   ├── document_loader.py     # PDF loading
│   │   ├── embeddings.py          # SentenceTransformers
│   │   └── vector_store.py        # FAISS index
│   ├── graph/workflow.py          # LangGraph scaffold (future orchestration)
│   ├── database/memory.db         # SQLite database
│   └── uploads/                   # pdfs / images / audio
└── frontend/
    └── src/
        ├── App.jsx                # dashboard layout
        └── components/            # ChatBox, UploadPDF, UploadImage, VoiceInput
```

---

## 🚀 Setup & Run

### 1. Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows  (source venv/bin/activate on Linux/macOS)
pip install -r requirements.txt
python app.py                  # starts on http://127.0.0.1:5000
```

### 2. Configure environment
Create a file `backend/.env`:
```
OPENROUTER_API_KEY=your_api_key_here
MODEL_NAME=openai/gpt-3.5-turbo
```
> Get a free key at https://openrouter.ai. The `.env` file is git-ignored — never commit it.

### 3. Frontend
```bash
cd frontend
npm install
npm run dev                    # starts the Vite dev server
```
Open the Vite URL shown in the terminal (e.g. http://localhost:5173).

---

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/chat` | Text message → AI response |
| POST | `/upload-pdf` | Upload + index a PDF |
| POST | `/ask-pdf` | Ask a question about the indexed PDF |
| POST | `/upload-image` | Image + question → descriptive answer |
| POST | `/upload-audio` | Audio → transcript → AI response |

---

## ⚠️ Known Limitations / Future Work

- **Vision agent** reasons over image metadata + the question rather than true pixel content — a clean integration point for a dedicated vision-language model.
- **FAISS index is in-memory** — not persisted across restarts.
- **Coding / Web-Search agents** are planned placeholders (not yet wired into the coordinator).
- **Single-user prototype** — no authentication, rate limiting, or multi-user isolation yet.

---

## 👤 Author

**Atul Singh** (220060101038) — B.Tech CSE, College of Engineering Roorkee.
Final-year project, Session 2025–2026.
