<h1 align="center">🤖 Multimodal AI System</h1>

<p align="center">
  <b>A unified, web-based AI assistant for Text, PDF, Image, and Voice — all in one dashboard.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Backend-000000?logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?logo=react&logoColor=black" alt="React">
  <img src="https://img.shields.io/badge/FAISS-Vector%20Search-0467DF" alt="FAISS">
  <img src="https://img.shields.io/badge/RAG-Grounded%20Answers-2E8B57" alt="RAG">
</p>

---

## 📌 Overview

Most AI assistants understand **only text** — they cannot read your documents, look at images, or listen to your voice. This project solves that by combining **four input types into a single web app**.

A central **Coordinator** looks at every request, decides its type (chat / PDF / image / voice), and sends it to the right **specialised agent**. All agents share a common **LLM**, **retrieval (FAISS)**, and **memory (SQLite)** — so the system stays clean, modular, and easy to extend.

> **In one line:** type a question, upload a PDF and ask about it, analyse an image, or just speak — and get an intelligent answer back, all from one dashboard.

---

## 📸 Screenshots

| Chat | PDF Q&A (RAG) |
|:---:|:---:|
| ![Chat](docs/screenshots/chat.png) | ![PDF RAG](docs/screenshots/pdf-rag.png) |
| **Vision** | **Voice** |
| ![Vision](docs/screenshots/vision.png) | ![Voice](docs/screenshots/voice.png) |

<p align="center"><i>The Flask backend serving requests</i></p>

![Backend](docs/screenshots/backend.png)

---

## ✨ Features

| Modality | What it does |
|----------|--------------|
| 💬 **Chat** | Conversational Q&A through a large language model |
| 📄 **PDF (RAG)** | Upload a PDF and ask questions answered **only** from its content — grounded, low-hallucination |
| 🖼️ **Vision** | Upload an image with a question and get a descriptive answer |
| 🎙️ **Voice** | Speak a query (browser) or upload audio (server) → transcribed, answered, and spoken back |
| 🧠 **Shared backbone** | One LLM, one retrieval pipeline, one memory store — reused by every agent |
| 💾 **History** | Conversations saved in a lightweight database |

---

## 🏗️ Architecture

<p align="center">
  <img src="docs/screenshots/architecture.png" alt="Architecture" width="720">
</p>

```
User (React UI)
      │  HTTP
      ▼
Flask REST API (app.py)
      │
      ▼
Coordinator Agent ── routes by task type ──► Chat / RAG / Vision / Voice agent
      │
      ▼
Shared services:  LLM (OpenRouter) · RAG (SentenceTransformers + FAISS) · Memory (SQLite)
```

---

## 🧰 Tech Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | React, Vite |
| **Backend** | Python, Flask, Flask-CORS |
| **LLM access** | OpenAI-compatible client → OpenRouter |
| **RAG / Embeddings** | SentenceTransformers (`all-MiniLM-L6-v2`, 384-dim) |
| **Vector search** | FAISS (flat L2 index) |
| **PDF parsing** | LangChain `PyPDFLoader` |
| **Speech** | SpeechRecognition (server) + Web Speech API (browser) |
| **Database** | SQLite |

---

## 🚀 Getting Started — Step by Step

> **Prerequisites:** [Python 3.10+](https://www.python.org/downloads/), [Node.js 18+](https://nodejs.org/), and a free [OpenRouter API key](https://openrouter.ai/).

### Step 1 — Clone the repository
```bash
git clone https://github.com/Atul-Singh-0072/multimodal-ai-system.git
cd multimodal-ai-system
```

### Step 2 — Set up the backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

### Step 3 — Add your API key
Create a file named **`.env`** inside the `backend/` folder:
```env
OPENROUTER_API_KEY=your_api_key_here
MODEL_NAME=openai/gpt-3.5-turbo
```
> 🔑 Get a free key at **https://openrouter.ai**. The `.env` file is git-ignored — **never commit it.**

### Step 4 — Run the backend
```bash
python app.py
```
✅ Backend starts at **http://127.0.0.1:5000**

### Step 5 — Run the frontend (in a new terminal)
```bash
cd frontend
npm install
npm run dev
```
✅ Frontend starts at **http://localhost:5173** — open it in your browser.

> Keep **both** terminals running. Stop either with `Ctrl + C`.

---

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| `POST` | `/chat` | Text message → AI response |
| `POST` | `/upload-pdf` | Upload + index a PDF |
| `POST` | `/ask-pdf` | Ask a question about the indexed PDF |
| `POST` | `/upload-image` | Image + question → descriptive answer |
| `POST` | `/upload-audio` | Audio → transcript → AI response |

---

## 🧠 How PDF Q&A (RAG) Works

```
1. PDF upload  →  split into page chunks  →  each chunk → 384-dim embedding  →  stored in FAISS
2. Question    →  embedded the same way   →  FAISS finds the 3 most similar chunks
3. Those chunks + the question  →  sent to the LLM with "answer ONLY from this context"
4. Result: an accurate, document-grounded answer (no made-up facts)
```

<p align="center">
  <img src="docs/screenshots/routing-accuracy.png" alt="Routing accuracy" width="560">
</p>
<p align="center"><i>The coordinator routed 100% of test requests to the correct agent.</i></p>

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
│   │   └── voice_agent.py         # speech-to-text
│   ├── services/
│   │   ├── llm_service.py         # LLM access (OpenRouter)
│   │   └── memory_service.py      # SQLite chat persistence
│   ├── rag/
│   │   ├── document_loader.py     # PDF loading
│   │   ├── embeddings.py          # SentenceTransformers
│   │   └── vector_store.py        # FAISS index
│   └── uploads/                   # pdfs / images / audio (git-ignored)
└── frontend/
    └── src/
        ├── App.jsx                # dashboard layout
        └── components/            # ChatBox, UploadPDF, UploadImage, VoiceInput
```

---

## ⚠️ Limitations & Future Work

- 🖼️ **Vision** currently reasons over image metadata + the question — a clean point to plug in a true vision-language model.
- 💽 **FAISS index is in-memory** — not yet persisted across restarts.
- 🔁 **LangGraph** scaffold is ready for deeper multi-step workflows.
- 👥 **Single-user prototype** — authentication, rate limiting, and streaming are planned next.

---

## 👤 Author

**Atul Singh** — `220060101038`
B.Tech (CSE), College of Engineering Roorkee · Session 2025–2026
Supervisor: *Mr. Aaditya Rathi*

---

<p align="center"><i>⭐ If you find this project useful, consider giving it a star!</i></p>
