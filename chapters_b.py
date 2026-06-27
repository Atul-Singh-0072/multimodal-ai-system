# -*- coding: utf-8 -*-
"""Chapters: System Design, Implementation."""
import os

ROOT = os.path.dirname(__file__)


def _read(rel):
    path = os.path.join(ROOT, rel)
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception:
        return "# source not available"
    # normalise and strip trailing spaces per line
    lines = [ln.rstrip() for ln in text.replace("\t", "    ").split("\n")]
    # drop leading/trailing blank lines
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


def system_design(R):
    R.chapter("SYSTEM DESIGN", bm="sysdesign")
    R.p("System design translates the requirements established during analysis into a concrete "
        "structural and behavioural blueprint. This chapter describes the overall architecture of the "
        "Multimodal AI System, the responsibilities of each module, the way data flows through the "
        "system, the structure of the data it stores, and the technology stack used to realise the "
        "design. The guiding principles are modularity, separation of concerns, and extensibility: each "
        "modality is handled by an independent agent, and common capabilities are factored into shared "
        "services.")

    R.section("ARCHITECTURE DIAGRAM")
    R.p("The architecture is organised into clearly separated layers. At the top, a React single-page "
        "application provides the user interface. Requests travel over HTTP to a Flask REST API, which "
        "forwards them to a central Coordinator Agent. The coordinator classifies each request by "
        "modality and dispatches it to one of the specialised agents. The agents, in turn, rely on a "
        "set of shared services, namely the LLM service, the RAG pipeline, and the memory service, "
        "which themselves depend on external or local infrastructure: a hosted LLM gateway, the "
        "SentenceTransformers embedding model, a FAISS vector index, and a SQLite database. A LangGraph "
        "workflow scaffold sits alongside the coordinator as the foundation for future multi-step "
        "orchestration. Figure 1 depicts this layered, multi-agent architecture.")
    R.figure("fig_architecture.png", "System architecture of the Multimodal AI System", width_in=5.4)
    R.p("The key components of the architecture and their responsibilities are as follows:")
    R.bullets([
        ("Frontend (React + Vite): ", "Presents a unified dashboard with components for chat, PDF "
         "upload and questioning, image analysis, and voice interaction, and communicates with the "
         "backend through HTTP requests."),
        ("REST API (Flask): ", "Exposes endpoints for each interaction type, handles file uploads, and "
         "enables cross-origin requests from the frontend through Flask-CORS."),
        ("Coordinator Agent: ", "Acts as the central router. It inspects the task type of each request "
         "and delegates it to the appropriate specialised agent, keeping the agents decoupled from one "
         "another."),
        ("Specialised agents: ", "The Chat, RAG, Vision, and Voice agents each encapsulate the logic "
         "for one modality. Placeholder Coding and Web-Search agents mark planned extensions."),
        ("Shared services: ", "The LLM service centralises language-model access; the RAG pipeline "
         "(loader, embeddings, vector store) centralises retrieval; and the memory service centralises "
         "persistence."),
        ("Infrastructure: ", "A hosted LLM gateway provides generation, the all-MiniLM-L6-v2 model "
         "provides embeddings, FAISS provides vector search, and SQLite stores conversation history."),
        ("LangGraph workflow: ", "A StateGraph scaffold that establishes the foundation for explicit, "
         "multi-step orchestration of agents in future iterations."),
    ], lettered=True)

    R.section("DATA FLOW DIAGRAM")
    R.p("The data flow diagram (DFD) describes how information moves through the system, independent of "
        "implementation detail. At the context level (Level 0), the Multimodal AI System is a single "
        "process interacting with two external entities: the user, who supplies text, PDF, image, or "
        "audio and receives responses, and external knowledge sources, namely the hosted LLM and any "
        "uploaded documents that form the retrieval corpus.")
    R.p("The Level 1 DFD, shown in Figure 2, decomposes the system into its principal processes. Input "
        "capture receives the raw request and identifies its modality. Task routing, performed by the "
        "coordinator, forwards the request to the correct processing path. Modality processing handles "
        "vision, voice, and chat preparation, while RAG indexing and retrieval manage document chunking, "
        "embedding, and similarity search. LLM inference generates the answer from the assembled prompt "
        "and context, response assembly formats the result, and persistence stores the interaction. "
        "Three data stores support these processes: the FAISS vector store (D1), the SQLite chat "
        "history (D2), and the uploaded-files store (D3).")
    R.figure("fig_dfd.png", "Level 1 Data Flow Diagram of the Multimodal AI System", width_in=5.4)

    R.section("ENTITY-RELATIONSHIP DIAGRAM")
    R.p("Although the current prototype persists only the conversation history, the data model is "
        "designed to accommodate the system's broader needs. The entity-relationship diagram in "
        "Figure 3 captures the principal entities and their relationships. A Session represents one "
        "interaction context and is associated with many Chat records, each storing a user message and "
        "the corresponding AI response. A Document represents an uploaded file and is divided into many "
        "Chunks; each Chunk corresponds to one VectorEntry, which holds its 384-dimensional embedding "
        "and its position in the FAISS index. An Upload entity records the physical file metadata. This "
        "structure preserves referential integrity, supports traceability from an answer back to its "
        "source chunk, and provides a clear path toward persistent, multi-session storage.")
    R.figure("fig_erd.png", "Entity-Relationship Diagram of the Multimodal AI System", width_in=5.4)

    R.section("DATA STORAGE DESIGN")
    R.p("The system stores three kinds of data, each suited to a different store. Conversation history "
        "is persisted in a relational SQLite database, chosen because it is serverless, file-based, and "
        "requires no separate installation, which is ideal for a prototype. The current schema is "
        "deliberately simple: a single chats table holds an auto-incrementing identifier, the user "
        "message, and the AI response, as shown in the entity-relationship diagram. Document embeddings "
        "are stored in the FAISS index together with a parallel list of the original text chunks, so "
        "that a retrieved vector can be mapped back to its text. Uploaded files themselves are written "
        "to dedicated directories on disk, separated by type into PDFs, images, and audio. This division "
        "keeps each store focused on what it does best, relational data in SQLite, high-dimensional "
        "vectors in FAISS, and raw files on disk, and it provides a clean basis for the richer, "
        "persistent schema envisaged in the entity-relationship diagram, in which sessions, documents, "
        "chunks, and predictions are fully linked.")

    R.section("DATABASE SCHEMA DESIGN")
    R.p("The relational portion of the system is intentionally minimal in the prototype, comprising a "
        "single chats table that records each exchange. The schema below defines this table; it stores "
        "an auto-incrementing primary key, the user's message, and the assistant's response. This is "
        "sufficient to satisfy the persistence requirement and to support later review of "
        "conversations, while leaving a clear path to the richer, multi-table schema envisaged in the "
        "entity-relationship diagram.")
    R.code("Current SQLite schema (chats table)",
           "Schema: chats",
           "CREATE TABLE IF NOT EXISTS chats (\n"
           "    id           INTEGER PRIMARY KEY AUTOINCREMENT,\n"
           "    user_message TEXT,\n"
           "    ai_response  TEXT\n"
           ");")
    R.p("The design anticipates a natural extension toward the fuller model. A sessions table would group "
        "related exchanges under a session identifier and a start time; a documents table would record "
        "each uploaded file; and a chunks table would link document text to its position in the vector "
        "index, enabling traceability from an answer back to its source passage. The proposed extended "
        "schema is sketched below to show how the present table fits into the larger design without "
        "requiring it to be implemented now.")
    R.table("Proposed extended relational schema",
            ["Table", "Key columns", "Purpose"],
            [["sessions", "session_id, started_at, modality", "Group exchanges into a context"],
             ["chats", "id, session_id, user_message, ai_response", "Store each turn"],
             ["documents", "doc_id, filename, upload_time, type", "Record uploaded files"],
             ["chunks", "chunk_id, doc_id, text, vector_id", "Link text to vector index"]],
            widths=[1.3, 2.6, 1.9])

    R.section("REQUEST LIFECYCLE")
    R.p("Every request, regardless of modality, follows a consistent lifecycle, illustrated in "
        "Figure 4. The request is received by the API and passed to the coordinator, which classifies "
        "it and selects an agent. The agent pre-processes the input as required for its modality, for "
        "example loading and indexing a PDF, opening an image, or transcribing audio. It then builds a "
        "prompt, augmenting it with retrieved context where appropriate, and invokes the LLM service to "
        "generate a response. Finally, the response is returned to the client and, for chat "
        "interactions, persisted to the database. This uniform lifecycle is what allows diverse "
        "modalities to be served coherently by a single backbone.")
    R.figure("fig_workflow.png", "Request lifecycle across the coordinator and agents", width_in=5.4)

    R.section("TECHNOLOGY STACK")
    R.p("The system is implemented using a focused stack of widely adopted technologies, summarised in "
        "the following table. Python and Flask form the backend; React with Vite forms the frontend; and a set of "
        "specialised libraries provide retrieval, embeddings, document parsing, speech handling, and "
        "persistence.")
    R.table("Technology stack of the Multimodal AI System",
            ["Layer", "Technology", "Purpose"],
            [["Frontend", "React 19, Vite, react-icons", "Single-page user interface and build tooling"],
             ["Backend", "Python 3.11, Flask, Flask-CORS", "REST API and cross-origin support"],
             ["LLM access", "OpenAI-compatible client (OpenRouter)", "Chat-completion inference"],
             ["Orchestration", "LangChain, LangGraph", "Loaders and workflow scaffold"],
             ["Embeddings", "SentenceTransformers (all-MiniLM-L6-v2)", "384-dimensional text embeddings"],
             ["Vector search", "FAISS (faiss-cpu)", "Similarity search over chunks"],
             ["Document parsing", "PyPDF / PyPDFLoader", "Extracting text from PDFs"],
             ["Speech", "SpeechRecognition, pydub, Web Speech API", "Voice input and spoken output"],
             ["Persistence", "SQLite", "Storing conversation history"],
             ["Configuration", "python-dotenv", "Environment-based configuration"]],
            widths=[1.2, 2.4, 2.2])

    R.section("API ENDPOINT SPECIFICATION")
    R.p("The backend exposes a small, deliberately uniform set of REST endpoints, one per interaction "
        "type, so that the frontend depends on a simple and predictable contract. Every endpoint accepts "
        "a POST request carrying either form fields or a file, and returns a JSON object, which keeps "
        "client code symmetrical across modalities. The table specifies each endpoint, the data it "
        "expects, and the response it produces. Keeping this contract small and consistent is what allows "
        "the same backend to serve alternative clients without change.")
    R.table("REST API endpoint specification",
            ["Endpoint", "Method", "Request", "Response (JSON)"],
            [["/", "GET", "(none)", "Health string"],
             ["/chat", "POST", "message (form)", "{response}"],
             ["/upload-pdf", "POST", "file (PDF)", "{response} indexing status"],
             ["/ask-pdf", "POST", "question (form)", "{response} grounded answer"],
             ["/upload-image", "POST", "file + question", "{response} description"],
             ["/upload-audio", "POST", "file (audio)", "{speech, response}"]],
            widths=[1.4, 0.8, 1.8, 1.8])
    R.p("Two design decisions are worth noting. First, the same /chat endpoint serves both typed and "
        "transcribed voice input, because once speech is converted to text it is indistinguishable from "
        "a typed message; this reuse is a direct consequence of routing every modality through a shared "
        "backbone. Second, document interaction is split into two endpoints, one for indexing "
        "(/upload-pdf) and one for querying (/ask-pdf), which mirrors the two phases of the RAG pipeline "
        "and lets a user ask many questions about a document after a single upload.")

    R.section("USE-CASE OVERVIEW")
    R.p("From the user's perspective, the system supports a small, well-defined set of use cases, all "
        "performed by a single actor, the user, through the web interface. A secondary actor, the "
        "external LLM gateway, participates in every use case that requires language generation. The "
        "principal use cases and the components they exercise are summarised below.")
    R.table("Principal use cases of the system",
            ["Use case", "Actor", "Components involved"],
            [["Ask a text question", "User", "ChatBox → /chat → Chat Agent → LLM Service"],
             ["Upload a PDF", "User", "UploadPDF → /upload-pdf → RAG Agent → Vector Store"],
             ["Ask about a PDF", "User", "UploadPDF → /ask-pdf → RAG Agent → LLM Service"],
             ["Analyse an image", "User", "UploadImage → /upload-image → Vision Agent → LLM"],
             ["Speak a query", "User", "VoiceInput → /chat (or /upload-audio) → Voice/Chat"],
             ["Review history", "Developer", "Memory Service → SQLite database"]],
            widths=[1.6, 1.0, 3.2])

    R.section("SEQUENCE OF OPERATIONS")
    R.p("Although every request shares the common lifecycle described above, the precise sequence of "
        "steps differs by modality. The following subsections describe, in order, the operations that "
        "take place for each of the four primary interactions. Together they show how the coordinator "
        "and shared services cooperate to serve heterogeneous inputs through one pipeline.")
    R.subsection("Text Chat Sequence")
    R.bullets([
        "The user types a message in the ChatBox component and presses Send.",
        "The component packages the message as form data and posts it to the /chat endpoint.",
        "The Flask route extracts the message and calls the coordinator with task type 'chat'.",
        "The coordinator dispatches the request to the Chat Agent, which calls the LLM Service.",
        "The LLM Service sends the system and user prompts to the gateway and returns the generated text.",
        "The route saves the message and response through the Memory Service and returns JSON to the client.",
        "The ChatBox appends the response to the conversation and renders it.",
    ], lettered=True)
    R.subsection("PDF Indexing and Question Sequence")
    R.bullets([
        "The user selects a PDF and uploads it; the file is posted to /upload-pdf and saved on the server.",
        "The coordinator routes the request to the RAG Agent for indexing.",
        "The RAG Agent loads the PDF with the document loader and splits it into chunks.",
        "Each chunk is converted to a 384-dimensional embedding and added to the FAISS index with its text.",
        "The user then types a question, which is posted to /ask-pdf and routed to the RAG Agent.",
        "The question is embedded and the most similar chunks are retrieved from the index.",
        "The retrieved text is assembled into a context block and inserted into a constrained prompt.",
        "The LLM Service generates an answer grounded only in the context, which is returned and displayed.",
    ], lettered=True)
    R.subsection("Image Analysis Sequence")
    R.bullets([
        "The user selects an image and types a question, both posted to /upload-image.",
        "The route saves the image and calls the coordinator with task type 'image'.",
        "The coordinator dispatches to the Vision Agent, which opens the image and reads its properties.",
        "The agent builds a structured prompt combining the image properties and the user's question.",
        "The LLM Service answers the prompt, and the descriptive response is returned to the client.",
    ], lettered=True)
    R.subsection("Voice Interaction Sequence")
    R.bullets([
        "In the browser, the VoiceInput component requests microphone access and starts recognition.",
        "The Web Speech API transcribes the spoken phrase into text.",
        "The transcribed text is posted to the /chat endpoint and processed exactly like a typed message.",
        "Alternatively, an uploaded audio file is sent to /upload-audio and transcribed by the Voice Agent.",
        "When the response returns, it is displayed and spoken aloud using the browser's speech synthesis.",
    ], lettered=True)

    R.section("DESIGN PRINCIPLES")
    R.p("Several design principles guided the construction of the system and explain many of its "
        "structural choices:")
    R.bullets([
        ("Separation of concerns: ", "Each agent addresses exactly one modality, and reusable "
         "capabilities are factored into services, so responsibilities never overlap."),
        ("Single responsibility: ", "Every module does one thing well, which keeps files short, "
         "readable, and easy to test in isolation."),
        ("Loose coupling: ", "Agents interact only through the coordinator and shared services, never "
         "directly with one another, so any agent can change without affecting the rest."),
        ("Centralisation of cross-cutting concerns: ", "Model selection, prompting, and persistence are "
         "concentrated in single services, so global changes are made in one place."),
        ("Extensibility by addition: ", "New capabilities are added by introducing new modules rather "
         "than by modifying existing ones, reducing the risk of regressions."),
    ], lettered=True)

    R.section("FRONTEND DESIGN AND USER INTERFACE")
    R.p("The user interface is designed around a single dashboard so that all capabilities are visible "
        "and reachable at once, avoiding the navigation overhead of separate pages. The layout consists "
        "of a sidebar that lists the available modalities and a main content area divided into two "
        "panels. The left panel hosts the conversational chat box, which is the primary mode of "
        "interaction, while the right panel groups the document, image, and voice tools. This "
        "arrangement reflects the relative frequency of use: chat is always available and prominent, "
        "while the upload and voice tools are accessible alongside it. Each tool provides immediate "
        "visual feedback, such as the indexing confirmation for PDFs, the descriptive answer for images, "
        "and the live transcript and spoken reply for voice.")
    R.p("Consistency and simplicity guided the visual design. Every modality follows the same "
        "interaction template, namely provide input, trigger an action, and view the response, so that "
        "once a user understands one tool they understand them all. The interface communicates with the "
        "backend exclusively through the documented REST endpoints, which keeps the client thin and "
        "means the same backend could serve alternative front-ends, such as a mobile application, "
        "without change. This separation of presentation from logic is a deliberate design decision that "
        "supports the portability and extensibility requirements.")

    R.section("FRONTEND STATE MANAGEMENT")
    R.p("Each frontend component manages its own local state using React's hook API, which keeps the "
        "client simple and avoids the overhead of a global state-management library that the modest "
        "scope of the dashboard does not require. The chat component holds the current draft message and "
        "the running list of exchanges; the document component holds the selected file, the pending "
        "question, and the latest answer; the image component holds the file, question, and response; and "
        "the voice component holds the transcript, the spoken reply, and flags for whether it is "
        "listening, loading, or running in an unsupported browser. Because each component owns only the "
        "state it needs, the components remain independent and individually testable, mirroring on the "
        "client the same separation of concerns that governs the backend agents.")
    R.p("State transitions follow a consistent pattern: a user action updates local state optimistically "
        "where appropriate, an asynchronous request is sent to the corresponding endpoint, and the "
        "returned JSON is written back into state, which triggers React to re-render the affected part of "
        "the view. This unidirectional flow, from action to request to state update to render, makes the "
        "interface predictable and easy to reason about, and it localises the effect of any change to "
        "the component that owns the relevant state. The deliberate absence of shared mutable state "
        "between components removes a common source of interface bugs.")

    R.section("ERROR HANDLING AND RELIABILITY DESIGN")
    R.p("Reliability was treated as a first-class design concern because an assistant that fails on "
        "unexpected input is of little practical use. The design anticipates several classes of failure "
        "and handles each gracefully. Unreadable or corrupt files are caught during loading and reported "
        "rather than allowed to crash the request. Empty or malformed messages are tolerated by the "
        "agents. Speech recognition failures, including denied microphone permission and unsupported "
        "browsers, are detected on the client and communicated clearly to the user. Network or service "
        "errors when contacting the LLM gateway are surfaced as ordinary error responses. By containing "
        "failures at the point where they occur and returning informative results, the system remains "
        "responsive and predictable even under adverse conditions, satisfying the reliability "
        "requirement defined during analysis.")

    R.section("SCALABILITY AND DEPLOYMENT CONSIDERATIONS")
    R.p("Although the current target is a single-session prototype, the design anticipates growth. "
        "Because the backend is stateless apart from the in-memory vector index and the SQLite "
        "database, multiple backend instances could in principle run behind a load balancer once the "
        "vector store and database are externalised. The retrieval layer is the component most sensitive "
        "to scale: replacing the in-memory FAISS index with a persistent or distributed vector store "
        "would allow far larger document collections and shared access across sessions. The use of "
        "hosted LLM inference means that the heaviest computation already scales independently of the "
        "application. For deployment, the Flask backend can be served by a production WSGI server and "
        "the React frontend built into static assets served by any web server. These considerations "
        "show that the architecture, while simple today, does not preclude a path to a scalable, "
        "multi-user deployment.")

    R.section("SECURITY AND CONFIGURATION DESIGN")
    R.p("Security and configuration were considered from the outset, appropriate to a prototype. Secrets "
        "such as the LLM gateway API key are never written into source code; instead they are read from "
        "environment variables loaded from a local configuration file that is excluded from version "
        "control. Cross-origin requests are explicitly enabled only for the frontend through Flask-CORS, "
        "and uploaded files are written into dedicated directories that are created on startup. The "
        "language service caps the maximum number of generated tokens per request, which both controls "
        "cost and limits the impact of malformed prompts. These measures address the security and "
        "configurability requirements identified during analysis and establish a foundation on which "
        "stronger controls, such as authentication and input validation, can later be added.")

    R.section("REQUIREMENTS TRACEABILITY")
    R.p("To confirm that the design addresses every quality attribute identified during analysis, the "
        "non-functional requirements are traced to the specific design mechanisms that satisfy them. "
        "Maintaining this traceability ensures that no requirement is left unaddressed and makes it easy "
        "to see, for any quality attribute, exactly which part of the design is responsible for it. The "
        "table below maps each non-functional requirement to its realising mechanism.")
    R.table("Traceability of non-functional requirements to design mechanisms",
            ["Requirement", "Design mechanism that satisfies it"],
            [["Usability (NFR-1)", "Single dashboard; uniform input-action-response template"],
             ["Performance (NFR-2)", "Local retrieval; capped tokens; compact prompts"],
             ["Modularity (NFR-3)", "One agent per modality behind the coordinator"],
             ["Reliability (NFR-4)", "Defensive handling at each entry point"],
             ["Portability (NFR-5)", "Pure Python/Flask backend; static frontend build"],
             ["Maintainability (NFR-6)", "Shared services; loose coupling via interfaces"],
             ["Security (NFR-7)", "Secrets in environment; scoped CORS; token cap"],
             ["Extensibility (NFR-8)", "New agents added without touching existing ones"]],
            widths=[1.9, 3.9])
    R.p("This mapping demonstrates that the architecture was shaped by the requirements rather than "
        "arrived at incidentally, and it provides a checklist against which the implementation and "
        "testing chapters can be assessed.")


def implementation(R):
    R.chapter("IMPLEMENTATION", bm="implementation")
    R.p("This chapter describes the implementation of the Multimodal AI System. The implementation "
        "follows the layered, multi-agent design presented in the previous chapter and emphasises "
        "modularity and reproducibility: the backend is organised into small, single-responsibility "
        "Python modules, and the frontend into focused React components. Each major module is presented "
        "below together with its source code and an explanation of its behaviour. The code listings are "
        "taken directly from the project source.")

    R.section("DEVELOPMENT METHODOLOGY")
    R.p("The system was developed using an incremental and iterative methodology. Rather than attempting "
        "to build all modalities at once, each capability was implemented and validated in turn, "
        "beginning with the simplest. The text-chat path was built first to establish the LLM service "
        "and the coordinator. The RAG pipeline was added next, introducing the document loader, the "
        "embedding module, and the vector store. The vision and voice agents followed, reusing the "
        "existing services wherever possible. Finally, the React frontend was developed to bring the "
        "modalities together, and the memory service and LangGraph scaffold were integrated. This "
        "incremental approach meant that a working system existed at every stage, that each new "
        "component could be tested against a stable base, and that the shared services were refined as "
        "more agents came to depend on them. The clean module boundaries described earlier were a "
        "direct consequence of this methodology.")

    R.section("PROJECT STRUCTURE")
    R.p("The project is divided into a backend and a frontend. The backend groups its code into agents, "
        "services, a retrieval (RAG) package, a graph package for orchestration, a database directory, "
        "and an uploads directory. The frontend is a standard Vite-based React application with a small "
        "set of components, one per modality. This structure makes the responsibility of each file "
        "immediately clear and allows components to be developed and tested independently.")
    R.code("Directory structure of the project",
           "Project Structure",
           "multimodal-ai-system/\n"
           "├── backend/\n"
           "│   ├── app.py                  # Flask REST API and endpoints\n"
           "│   ├── requirements.txt        # Python dependencies\n"
           "│   ├── agents/\n"
           "│   │   ├── coordinator_agent.py # routes requests by task type\n"
           "│   │   ├── chat_agent.py        # conversational queries\n"
           "│   │   ├── rag_agent.py         # PDF indexing and Q&A\n"
           "│   │   ├── vision_agent.py      # image + question\n"
           "│   │   ├── voice_agent.py       # speech-to-text\n"
           "│   │   ├── coding_agent.py      # planned\n"
           "│   │   └── websearch_agent.py   # planned\n"
           "│   ├── services/\n"
           "│   │   ├── llm_service.py        # LLM access (OpenRouter)\n"
           "│   │   └── memory_service.py     # SQLite chat persistence\n"
           "│   ├── rag/\n"
           "│   │   ├── document_loader.py    # PDF loading\n"
           "│   │   ├── embeddings.py         # SentenceTransformers\n"
           "│   │   └── vector_store.py       # FAISS index\n"
           "│   ├── graph/\n"
           "│   │   └── workflow.py           # LangGraph scaffold\n"
           "│   ├── database/memory.db        # SQLite database\n"
           "│   └── uploads/                  # pdfs / images / audio\n"
           "└── frontend/\n"
           "    ├── index.html\n"
           "    └── src/\n"
           "        ├── main.jsx\n"
           "        ├── App.jsx               # dashboard layout\n"
           "        └── components/\n"
           "            ├── ChatBox.jsx\n"
           "            ├── UploadPDF.jsx\n"
           "            ├── UploadImage.jsx\n"
           "            └── VoiceInput.jsx")
    R.p("The clear separation between agents (which decide what to do), services (which provide reusable "
        "capabilities), and the RAG package (which implements retrieval) is central to the "
        "maintainability of the system. Adding a new capability typically means adding one agent and, "
        "if needed, one service, without modifying the existing modules.")

    R.section("TECHNOLOGIES USED")
    R.p("The backend is written in Python and relies on Flask for the web layer, with Flask-CORS to "
        "permit requests from the React development server. LangChain community loaders parse PDFs, "
        "SentenceTransformers produces embeddings, FAISS performs vector search, and SQLite stores "
        "conversation history. The OpenAI Python client is configured against an OpenRouter base URL to "
        "access hosted language models, and python-dotenv loads configuration from a local environment "
        "file. Speech recognition on the server uses the SpeechRecognition library, while the frontend "
        "uses the browser's built-in Web Speech API. The frontend itself is built with React and Vite, "
        "providing fast development and a modern component model. The complete dependency list is given "
        "below.")
    R.code("Backend dependencies (requirements.txt)",
           "Module 0: Backend Dependencies",
           _read("backend/requirements.txt"))

    R.section("ENVIRONMENT SETUP AND CONFIGURATION")
    R.p("Setting up the system involves preparing the Python backend, the Node-based frontend, and the "
        "configuration file that holds the LLM credentials. The backend dependencies are installed from "
        "the requirements file into a virtual environment, and the frontend dependencies are installed "
        "with the Node package manager. The commands below summarise the setup.")
    R.code("Commands to set up and run the project",
           "Setup and Run Commands",
           "# ---- Backend ----\n"
           "cd backend\n"
           "python -m venv venv\n"
           "venv\\Scripts\\activate          # Windows (use source venv/bin/activate on Linux/macOS)\n"
           "pip install -r requirements.txt\n"
           "python app.py                   # starts the Flask API on http://127.0.0.1:5000\n"
           "\n"
           "# ---- Frontend ----\n"
           "cd frontend\n"
           "npm install\n"
           "npm run dev                     # starts the Vite dev server")
    R.p("Configuration is supplied through a local .env file in the backend directory, which is loaded "
        "at runtime by python-dotenv and is excluded from version control. It contains the API key for "
        "the LLM gateway and the name of the model to use, keeping these secrets out of the source code "
        "as required by the security design.")
    R.code("Environment configuration (.env)",
           "Environment Configuration",
           "OPENROUTER_API_KEY=your_api_key_here\n"
           "MODEL_NAME=openai/gpt-3.5-turbo")
    R.p("Once the backend and frontend are running, the application is accessed through the browser at "
        "the Vite development URL, and all four modalities are immediately available from the unified "
        "dashboard.")

    R.section("CODING AND MODULES")
    R.p("The implementation is organised into the modules described below. For each module, the source "
        "code is listed first, followed by an explanation of its role and behaviour.")

    # ---- Module 1: app.py
    R.code("The Flask application and REST endpoints (app.py)",
           "Module 1: Flask Application and REST Endpoints",
           _read("backend/app.py"))
    R.p("This module is the entry point of the backend. It creates a Flask application, enables "
        "cross-origin requests so the React frontend can communicate with it, and ensures that the "
        "upload directories for PDFs, images, and audio exist. It then defines the REST endpoints that "
        "expose the system's capabilities: the /chat endpoint forwards a text message to the "
        "coordinator and stores the resulting conversation; /upload-pdf saves an uploaded document and "
        "asks the coordinator to index it; /ask-pdf answers a question about the indexed document; "
        "/upload-image saves an image and forwards it with a question to the vision path; and "
        "/upload-audio saves an audio file, transcribes it to text, and processes it as a chat query. "
        "Each endpoint returns a JSON response, giving the frontend a simple and uniform contract.")

    # ---- Module 2: coordinator
    R.code("The coordinator agent (coordinator_agent.py)",
           "Module 2: Coordinator Agent",
           _read("backend/agents/coordinator_agent.py"))
    R.p("The coordinator is the heart of the multi-agent design. It receives a task type and the "
        "associated data, and dispatches the request to the appropriate specialised agent: chat "
        "requests go to the chat agent, PDF indexing and PDF questions go to the RAG agent, and image "
        "requests go to the vision agent. By centralising routing in one place, the coordinator keeps "
        "the individual agents independent of one another and makes it straightforward to add new task "
        "types in future. This is the software realisation of the routing role shown in the "
        "architecture diagram.")

    # ---- Module 3: chat agent
    R.code("The chat agent (chat_agent.py)",
           "Module 3: Chat Agent",
           _read("backend/agents/chat_agent.py"))
    R.p("The chat agent handles general conversational queries. It is intentionally thin: it delegates "
        "the actual language generation to the shared LLM service and returns the response. This "
        "thinness is deliberate, because it demonstrates how a modality agent can remain a small, "
        "focused wrapper around shared capabilities, leaving cross-cutting concerns such as model "
        "selection and prompting to the service layer.")

    # ---- Module 4: llm service
    R.code("The LLM service (llm_service.py)",
           "Module 4: LLM Service",
           _read("backend/services/llm_service.py"))
    R.p("The LLM service centralises all access to the language model. It loads configuration from the "
        "environment, constructs an OpenAI-compatible client pointed at the OpenRouter gateway, and "
        "exposes a single ask_llm function. That function sends a system prompt, which instructs the "
        "model to give short, professional answers, together with the user's prompt, and returns the "
        "generated text. Because every agent ultimately calls this one function, the choice of model, "
        "the system prompt, and limits such as the maximum number of generated tokens can be changed in "
        "a single place. Keeping the API key in an environment variable rather than in source code also "
        "satisfies the security requirement identified during analysis.")

    # ---- Module 5: rag agent
    R.code("The RAG agent (rag_agent.py)",
           "Module 5: Retrieval-Augmented Generation Agent",
           _read("backend/agents/rag_agent.py"))
    R.p("The RAG agent implements document question-answering in two phases. During indexing, it loads "
        "the uploaded PDF, splits it into chunks, converts each chunk into an embedding, and adds the "
        "embeddings and their text to the vector store. During question-answering, it embeds the user's "
        "question, retrieves the most similar chunks from the store, and assembles them into a context "
        "block. It then constructs a prompt that explicitly instructs the language model to answer only "
        "from the supplied context, which is the mechanism that grounds answers in the document and "
        "suppresses hallucination. This separation of indexing and querying mirrors the standard RAG "
        "pattern described in the literature review.")

    # ---- Module 6: document loader
    R.code("The document loader (document_loader.py)",
           "Module 6: Document Loader",
           _read("backend/rag/document_loader.py"))
    R.p("The document loader wraps the LangChain community PyPDFLoader. Given the path to a PDF, it "
        "returns the document split into page-level units, each carrying its text content. Isolating "
        "document parsing in its own module means that support for other formats, such as plain text or "
        "Word documents, can be added later by extending this single function without affecting the "
        "rest of the retrieval pipeline.")

    # ---- Module 7: embeddings
    R.code("The embedding module (embeddings.py)",
           "Module 7: Embedding Generation",
           _read("backend/rag/embeddings.py"))
    R.p("This module loads the all-MiniLM-L6-v2 SentenceTransformers model once at import time and "
        "exposes a create_embedding function that converts a piece of text into a dense numerical "
        "vector. The chosen model produces compact 384-dimensional embeddings that capture semantic "
        "meaning while remaining fast enough for interactive use. The same function is used both to "
        "embed document chunks during indexing and to embed the user's question during retrieval, which "
        "guarantees that queries and documents live in the same vector space.")

    # ---- Module 8: vector store
    R.code("The FAISS vector store (vector_store.py)",
           "Module 8: Vector Store",
           _read("backend/rag/vector_store.py"))
    R.p("The vector store manages the FAISS index that enables semantic search. It creates a flat "
        "L2-distance index of dimension 384, matching the embedding size, and maintains a parallel list "
        "of the original text chunks. The add_vectors function appends new embeddings and their text, "
        "while search_vectors embeds-free similarity search returns the text of the most similar chunks "
        "for a given query vector. Using a flat index keeps the prototype simple and exact; for much "
        "larger corpora, FAISS also offers approximate indexes that trade a small amount of accuracy "
        "for greatly increased speed.")

    # ---- Module 9: vision agent
    R.code("The vision agent (vision_agent.py)",
           "Module 9: Vision Agent",
           _read("backend/agents/vision_agent.py"))
    R.p("The vision agent extends the assistant to images. It opens the uploaded image with the Pillow "
        "library, reads its basic properties, and constructs a structured prompt that combines those "
        "properties with the user's question. The prompt is then answered by the shared LLM service. "
        "This design establishes the complete image pathway, from client upload to a grounded textual "
        "answer, and provides a clean integration point at which a dedicated vision-language model can "
        "later be substituted to perform true visual understanding without altering the surrounding "
        "architecture.")

    # ---- Module 10: voice agent
    R.code("The voice agent (voice_agent.py)",
           "Module 10: Voice Agent",
           _read("backend/agents/voice_agent.py"))
    R.p("The voice agent converts spoken audio into text on the server. It uses the SpeechRecognition "
        "library to read an uploaded audio file and transcribe it with the Google recognizer, returning "
        "the recognised text. The /upload-audio endpoint then feeds this text into the ordinary chat "
        "path, so voice input is treated exactly like typed input once transcribed. This reinforces the "
        "architectural principle that every modality converges on the same conversational backbone.")

    # ---- Module 11: memory service
    R.code("The memory service (memory_service.py)",
           "Module 11: Memory Service",
           _read("backend/services/memory_service.py"))
    R.p("The memory service provides lightweight persistence using SQLite. At import time it connects to "
        "the database and creates a chats table if it does not already exist, with columns for an "
        "auto-incrementing identifier, the user message, and the AI response. The save_chat function "
        "inserts a new row for each interaction. Storing conversations enables later review and "
        "analysis and lays the groundwork for richer, session-aware memory in future versions, as "
        "reflected in the entity-relationship diagram.")

    # ---- Module 12: workflow
    R.code("The LangGraph workflow scaffold (workflow.py)",
           "Module 12: LangGraph Workflow Scaffold",
           _read("backend/graph/workflow.py"))
    R.p("This module establishes a LangGraph StateGraph that will host future multi-step orchestration. "
        "It defines a state dictionary, registers a node, sets the entry point, and compiles the graph. "
        "While the present system performs routing through the coordinator function, this scaffold "
        "provides a clear, idiomatic foundation for evolving the system toward explicit graph-based "
        "workflows, in which agents can be chained, branched, and looped with full visibility into the "
        "execution state.")

    R.section("FRONTEND IMPLEMENTATION")
    R.p("The frontend is a React application created with Vite. It presents a single dashboard that "
        "unifies all modalities. The main application component lays out a sidebar and a content area "
        "containing the chat box and the upload and voice panels, while each modality is implemented as "
        "an independent component that communicates with the corresponding backend endpoint.")

    # ---- Module 13: App.jsx
    R.code("The main application layout (src/App.jsx)",
           "Module 13: Main Application Component",
           _read("frontend/src/App.jsx"))
    R.p("The App component defines the overall layout of the dashboard. A sidebar lists the available "
        "modalities, and the main content area is divided into a left panel containing the chat box and "
        "a right panel containing the PDF, image, and voice components. This composition brings all of "
        "the system's capabilities together into a single, coherent screen, fulfilling the requirement "
        "for a unified interface.")

    # ---- Module 14: ChatBox
    R.code("The chat component (src/components/ChatBox.jsx)",
           "Module 14: Chat Component",
           _read("frontend/src/components/ChatBox.jsx"))
    R.p("The ChatBox component manages the conversational interface. It keeps the current message and "
        "the running list of messages in React state, renders user and AI messages with distinct "
        "styles, and, when the user sends a message, posts it to the /chat endpoint and appends the "
        "returned response to the conversation. This provides the familiar chat experience that anchors "
        "the assistant.")

    # ---- Module 15: UploadPDF
    R.code("The PDF component (src/components/UploadPDF.jsx)",
           "Module 15: PDF Upload and Question Component",
           _read("frontend/src/components/UploadPDF.jsx"))
    R.p("The UploadPDF component handles document interaction in two steps. First, the user selects a "
        "PDF and uploads it to the /upload-pdf endpoint, which triggers indexing on the server. Then "
        "the user can type a question, which is sent to the /ask-pdf endpoint, and the grounded answer "
        "is displayed. This component is the client-side counterpart of the RAG agent.")

    # ---- Module 16: UploadImage
    R.code("The image component (src/components/UploadImage.jsx)",
           "Module 16: Image Upload Component",
           _read("frontend/src/components/UploadImage.jsx"))
    R.p("The UploadImage component lets the user select an image and ask a question about it. It posts "
        "both the file and the question to the /upload-image endpoint and displays the descriptive "
        "answer returned by the vision agent. It is the client-side entry point to the vision modality.")

    # ---- Module 17: VoiceInput
    R.code("The voice component (src/components/VoiceInput.jsx)",
           "Module 17: Voice Interaction Component",
           _read("frontend/src/components/VoiceInput.jsx"))
    R.p("The VoiceInput component implements a hands-free conversational loop in the browser. It uses "
        "the Web Speech API to recognise speech, requests microphone permission, and, once a phrase is "
        "recognised, sends the transcribed text to the /chat endpoint. When the response arrives, it is "
        "displayed and also spoken aloud using the browser's speech-synthesis interface, completing a "
        "natural voice interaction. The component also handles the cases where speech recognition is "
        "unsupported or permission is denied, satisfying the reliability requirement.")

    R.section("DESIGN PATTERNS AND BEST PRACTICES")
    R.p("Several established software-engineering patterns and practices are visible in the "
        "implementation and contribute to its clarity and maintainability:")
    R.bullets([
        ("Facade / service layer: ", "The LLM and memory services act as facades that hide the details "
         "of the external API and the database behind a single simple function, so callers need not "
         "know how generation or persistence is performed."),
        ("Mediator / router: ", "The coordinator acts as a mediator between the API and the agents, "
         "centralising the dispatch logic and preventing direct dependencies between agents."),
        ("Strategy: ", "Each agent encapsulates an interchangeable strategy for handling a modality; "
         "the coordinator selects the appropriate strategy at runtime based on the task type."),
        ("Separation of frontend and backend: ", "A clean HTTP contract between the React client and "
         "the Flask API allows the two to evolve independently."),
        ("Configuration through environment: ", "Secrets and model selection are externalised, following "
         "the widely recommended practice of keeping configuration out of code."),
        ("Defensive programming: ", "File reading and speech transcription are wrapped so that "
         "malformed or unsupported inputs are handled gracefully rather than crashing the server."),
    ], lettered=True)
    R.p("Adhering to these patterns means the codebase remains small, readable, and easy to extend. A "
        "developer wishing to add a new modality can follow the existing template, creating one agent, "
        "registering it with the coordinator, and reusing the shared services, without needing to "
        "understand the internals of the other agents.")

    R.section("CODE QUALITY AND MAINTAINABILITY")
    R.p("Throughout the implementation, attention was paid to keeping the code readable and "
        "maintainable, since a clear codebase is essential for a project intended to be studied and "
        "extended. Files are kept short and each is responsible for a single concern, names are chosen "
        "to be self-explanatory, and the directory structure mirrors the conceptual architecture so "
        "that a reader can locate any capability quickly. Imports are organised by origin, and the "
        "shared services expose minimal, well-named functions, so callers depend on small interfaces "
        "rather than on internal detail. This discipline means that common maintenance tasks, such as "
        "changing the language model, adjusting the system prompt, altering the number of retrieved "
        "chunks, or adding a new endpoint, each touch only one place in the code. The result is a "
        "codebase that is approachable for a new developer and resilient to change, which directly "
        "supports the maintainability and extensibility goals of the project.")

    R.section("PROMPT DESIGN")
    R.p("The behaviour of every agent ultimately depends on the prompt it sends to the language model, "
        "so prompt design is a small but critical part of the implementation. Three distinct prompting "
        "strategies are used across the system. The chat agent relies on a system prompt, defined once "
        "in the LLM service, that establishes the assistant's persona and instructs it to give short, "
        "professional answers; the user's message is then passed through unmodified. The RAG agent uses "
        "a grounding prompt that wraps the retrieved document context in explicit instructions to answer "
        "only from that context, which is the key to faithful, low-hallucination document answers. The "
        "vision agent uses a structured prompt that presents the image properties and the user's "
        "question in a clear, labelled format so that the model can produce a focused response.")
    R.p("Centralising the chat persona in the service while letting each agent shape its own task "
        "prompt strikes a balance between consistency and flexibility: the assistant speaks with one "
        "voice, yet each modality can frame its task appropriately. The grounding prompt in particular "
        "illustrates how a simple instruction, telling the model to use only the supplied context, "
        "transforms the reliability of the output without any change to the model itself. Refining these "
        "prompts is one of the most cost-effective ways to improve the system, and the centralised "
        "design makes such refinement straightforward.")

    R.section("CONFIGURATION AND ENVIRONMENT MANAGEMENT")
    R.p("All environment-specific values are externalised from the source code and loaded at runtime, "
        "which keeps secrets out of the repository and makes the same code portable across machines. The "
        "python-dotenv library reads a local .env file in the backend directory, populating the process "
        "environment with the LLM gateway API key and the model name. The LLM service then reads these "
        "values when it constructs the client, so changing the provider or the model is a matter of "
        "editing one line of configuration rather than touching code. The .env file is excluded from "
        "version control through the project's ignore rules, satisfying the security requirement that "
        "credentials never appear in source. This approach follows the widely adopted twelve-factor "
        "guidance of storing configuration in the environment, and it cleanly separates the parts of the "
        "system that change between deployments from the parts that do not.")

    R.section("INPUT VALIDATION AND DEFENSIVE HANDLING")
    R.p("Because non-text modalities are especially prone to malformed input, the implementation handles "
        "errors defensively at each entry point rather than allowing a single bad request to crash the "
        "server. Uploaded files are written into dedicated directories that are created on startup, so a "
        "missing folder never causes a failure. File reading in the document and vision paths is "
        "wrapped so that an unreadable or corrupt file produces an informative response instead of an "
        "unhandled exception. Empty or missing message fields are tolerated by the agents, which return "
        "a sensible result rather than failing. On the client, the voice component detects denied "
        "microphone permission and unsupported browsers and communicates the situation to the user in "
        "plain language. By containing each class of failure at the point where it arises, the system "
        "remains responsive and predictable under adverse conditions, directly realising the reliability "
        "behaviour specified in the design chapter.")

    R.section("BUILD, RUN AND DEPLOYMENT NOTES")
    R.p("Running the system in development requires two processes: the Flask backend, which serves the "
        "REST API, and the Vite development server, which serves the React frontend with hot reloading. "
        "The backend is started from its virtual environment after installing the pinned dependencies, "
        "and the frontend is started with the Node package manager. During development the two run on "
        "separate ports, and Flask-CORS permits the browser to call the backend across that origin "
        "boundary. For a production-style deployment, the React application is compiled into static "
        "assets that any web server can host, while the Flask application is served behind a production "
        "WSGI server rather than the development server. The table summarises the principal commands and "
        "the role of each, consolidating the setup described earlier into a single reference.")
    R.table("Build and run commands by component",
            ["Component", "Command", "Effect"],
            [["Backend deps", "pip install -r requirements.txt", "Install Python dependencies"],
             ["Backend run", "python app.py", "Start Flask API on port 5000"],
             ["Frontend deps", "npm install", "Install Node dependencies"],
             ["Frontend run", "npm run dev", "Start Vite dev server"],
             ["Frontend build", "npm run build", "Produce static production assets"]],
            widths=[1.4, 2.6, 1.8])

    R.section("END-TO-END REQUEST WALKTHROUGH")
    R.p("To consolidate the preceding descriptions, it is helpful to trace a single document question "
        "from start to finish. Suppose a user uploads a lecture-notes PDF and then asks, “What is the "
        "definition given for retrieval-augmented generation?”")
    R.bullets([
        "The user selects the PDF in the UploadPDF component and clicks Upload PDF; the browser posts the file to the /upload-pdf endpoint.",
        "The Flask route saves the file to the uploads directory and calls the coordinator with task type 'pdf'.",
        "The coordinator invokes the RAG agent, which loads the PDF, splits it into chunks, embeds each chunk with all-MiniLM-L6-v2, and adds the vectors and text to the FAISS index. A success message is returned.",
        "The user types the question and clicks Ask PDF; the browser posts it to /ask-pdf.",
        "The coordinator routes the question to the RAG agent, which embeds the question and searches the FAISS index for the three most similar chunks.",
        "The retrieved chunks are concatenated into a context block and inserted into the grounding prompt, which instructs the model to answer only from that context.",
        "The LLM service sends the prompt to the gateway and returns the generated answer, which quotes or paraphrases the relevant passage from the notes.",
        "The answer is returned as JSON and displayed in the response box, grounded in the user's own document.",
    ], lettered=True)
    R.p("This walkthrough demonstrates how the individual modules, the coordinator, the RAG agent, the "
        "embedding module, the vector store, and the LLM service, cooperate to turn a raw document and a "
        "natural-language question into a trustworthy, grounded answer, exercising the full retrieval "
        "pathway described throughout this chapter.")
