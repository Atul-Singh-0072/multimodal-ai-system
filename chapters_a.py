# -*- coding: utf-8 -*-
"""Chapters: Abstract, Introduction, Literature Review, System Analysis."""


def abstract(R):
    R.chapter("ABSTRACT", bm="abstract")
    R.p("Artificial intelligence assistants have rapidly become a central interface between humans and "
        "computing systems. However, most practical assistants remain confined to a single mode of "
        "interaction, typically plain text, and therefore cannot natively reason over the diverse forms "
        "of information that people use every day, such as documents, images, and speech. This "
        "fragmentation forces users to switch between disconnected tools and prevents a coherent, "
        "context-aware experience. This project addresses this limitation by designing and implementing "
        "a Multimodal AI System: a unified, web-based assistant that accepts text, PDF documents, "
        "images, and voice as input and produces intelligent, natural-language responses through a "
        "single coordinated interface.")
    R.p("The proposed system is built on a modular, multi-agent architecture. A lightweight Flask "
        "backend exposes a small set of REST endpoints, while a central Coordinator Agent classifies "
        "each incoming request by modality and routes it to a specialised agent. A Chat Agent handles "
        "conversational queries through a large language model (LLM); a Retrieval-Augmented Generation "
        "(RAG) Agent indexes uploaded PDFs and answers questions grounded strictly in their content; a "
        "Vision Agent interprets images together with user questions; and a Voice Agent converts spoken "
        "audio into text so that it can be processed through the same conversational pipeline. The "
        "retrieval subsystem combines the PyPDF document loader, SentenceTransformers sentence "
        "embeddings, and a FAISS vector index to perform fast semantic search, while a SQLite-based "
        "memory service persists the conversation history. A LangGraph state-graph scaffold provides a "
        "foundation for future orchestration of more complex, multi-step agent workflows. The frontend "
        "is a responsive React application that brings all of these modalities together in one dashboard.")
    R.p("The system was evaluated using a functional and qualitative testing methodology appropriate to "
        "interactive AI assistants rather than a single classification metric. Each agent was assessed "
        "through representative test cases that measured routing correctness, response relevance, "
        "retrieval grounding, latency, and robustness to malformed input. The results demonstrate that "
        "the coordinator reliably dispatches requests to the correct agent, that the RAG pipeline "
        "produces document-grounded answers with low hallucination, and that the vision and voice "
        "channels successfully extend the assistant beyond text. Overall, the project shows that a "
        "clean separation of concerns across modality-specific agents, combined with a shared LLM and "
        "retrieval backbone, yields a maintainable, extensible, and genuinely multimodal assistant. "
        "The work contributes a practical reference architecture for building such systems and "
        "identifies clear directions for future enhancement, including deeper LangGraph orchestration, "
        "true vision-language models, streaming responses, and persistent vector storage.")


def introduction(R):
    R.chapter("INTRODUCTION", bm="introduction")
    R.p("The way people interact with computers has changed dramatically with the emergence of large "
        "language models (LLMs). Conversational assistants can now answer questions, summarise text, "
        "write code, and hold coherent dialogue. Yet human communication is inherently multimodal: we "
        "read documents, look at images, speak, and type, often within a single task. A student "
        "preparing for an examination may need to ask a conceptual question, upload lecture notes as a "
        "PDF, photograph a diagram, and dictate a query by voice. Most existing assistants address only "
        "one of these channels well, leaving users to stitch together several disconnected applications.")
    R.p("This project is motivated by the goal of unifying these interaction modes into a single, "
        "coherent assistant. Instead of treating text chat, document question-answering, image "
        "understanding, and voice interaction as separate products, the Multimodal AI System brings "
        "them together behind one interface and one orchestration layer. The central idea is that a "
        "well-designed coordinator can recognise the type of each request and delegate it to a "
        "specialised agent, while all agents share a common language-model and retrieval backbone. "
        "This design keeps each component simple and independently testable, yet allows the system as a "
        "whole to behave as a single intelligent assistant.")

    R.section("BACKGROUND")
    R.p("Three technological advances make such a system practical today. First, instruction-tuned LLMs "
        "accessible through simple HTTP APIs provide strong general reasoning and language generation "
        "without the need to train models locally. Second, sentence-embedding models and approximate "
        "nearest-neighbour libraries such as FAISS make semantic search over private documents fast and "
        "inexpensive, enabling Retrieval-Augmented Generation (RAG) that grounds answers in trusted "
        "sources. Third, mature web frameworks, namely Flask on the server and React on the client, "
        "allow a complete, interactive application to be assembled quickly. The convergence of these "
        "technologies allows a small team, or even an individual student, to build an assistant that "
        "would have required substantial infrastructure only a few years ago.")

    R.section("OVERVIEW OF THE SYSTEM")
    R.p("At a high level, the Multimodal AI System works as follows. A user interacts with a single web "
        "dashboard, choosing to type a message, upload a document, upload an image, or speak. The "
        "request is sent to a Flask backend, where a coordinator examines its type and forwards it to "
        "the appropriate specialised agent. For a text message, the chat agent asks the language model "
        "for a reply. For a document, the system first splits the file into chunks, converts them into "
        "numerical embeddings, and stores them in a searchable index; when the user later asks a "
        "question, the system retrieves the most relevant chunks and instructs the model to answer using "
        "only that material. For an image, the vision agent constructs a prompt describing the image and "
        "the question. For voice, the spoken words are converted to text and then handled exactly like a "
        "typed message, with the reply optionally spoken back. Every interaction is recorded in a small "
        "database. This overview, expanded in detail in later chapters, captures the essential idea: "
        "many kinds of input, one coordinated pipeline, and a single coherent assistant.")

    R.section("PROBLEM STATEMENT")
    R.p("Despite the availability of powerful individual building blocks, integrating them into a "
        "single coherent assistant remains non-trivial. A practical multimodal assistant must decide "
        "which capability to invoke for a given input, manage uploaded files safely, retrieve relevant "
        "context for document questions, convert speech to text, interpret images, and maintain "
        "conversation history, all while remaining responsive and easy to extend. Building this as a "
        "monolithic application quickly becomes unmanageable. The problem this project addresses is "
        "therefore the design of a clean, modular architecture in which each modality is handled by an "
        "independent agent under a central coordinator, sharing common services for language "
        "generation, retrieval, and memory.")

    R.section("OBJECTIVES")
    R.bullets([
        "To design a modular, multi-agent architecture for a multimodal AI assistant in which a central coordinator routes requests to specialised agents.",
        "To implement conversational question-answering through an LLM accessed via an OpenAI-compatible API.",
        "To build a Retrieval-Augmented Generation pipeline that indexes uploaded PDF documents and answers questions grounded strictly in their content.",
        "To add a vision channel that accepts an image together with a question and returns a descriptive, context-aware answer.",
        "To add a voice channel that converts spoken audio into text and feeds it through the conversational pipeline, with spoken responses on the client.",
        "To persist conversation history using a lightweight database so that interactions can be stored and later analysed.",
        "To provide a responsive, single-page web interface that unifies all of these modalities, and to validate the system through functional and qualitative testing.",
    ], lettered=True)

    R.section("SCOPE OF THE PROJECT")
    R.p("The project delivers a working prototype that demonstrates end-to-end multimodal interaction "
        "for text, PDF, image, and voice inputs through a unified web application. The scope includes "
        "the backend agents and services, the retrieval pipeline, the persistence layer, and the React "
        "frontend. It deliberately uses hosted LLM inference rather than locally trained models, and an "
        "in-memory vector index suitable for a single-session prototype. Production concerns such as "
        "multi-user authentication, horizontal scaling, and persistent distributed vector storage are "
        "identified as future work rather than core deliverables. The emphasis throughout is on a clean "
        "reference architecture and a demonstrable, extensible system rather than on maximising any "
        "single benchmark score.")

    R.section("CONTRIBUTIONS")
    R.p("The principal contributions of this work are summarised as follows:")
    R.bullets([
        "A practical reference architecture for a multimodal assistant based on a coordinator and modality-specific agents that share common LLM, retrieval, and memory services.",
        "A complete, working implementation spanning a Flask backend, a RAG pipeline using SentenceTransformers and FAISS, an SQLite memory store, a LangGraph orchestration scaffold, and a React frontend.",
        "A functional and qualitative evaluation methodology, with per-agent test cases, that is better suited to interactive multimodal assistants than single accuracy metrics.",
    ], lettered=True)

    R.section("SIGNIFICANCE OF THE STUDY")
    R.p("The significance of this study is both practical and educational. Practically, it delivers a "
        "working assistant that consolidates four common interaction modes into one tool, removing the "
        "friction of switching between separate applications and giving users grounded answers about "
        "their own documents. Educationally, it provides a transparent, end-to-end reference "
        "implementation that shows precisely how modern AI building blocks, language models, embeddings, "
        "vector search, speech, and a web stack, fit together into a coherent application. Because the "
        "system is modular and built from widely available components, it can be studied, reproduced, "
        "and extended by other students and developers, making it a useful learning artefact in "
        "addition to a functional product. The architecture also serves as a template that "
        "organisations could adapt for domain-specific assistants, for example over internal "
        "documentation, without re-engineering the integration from scratch.")

    R.section("ORGANISATION OF THE REPORT")
    R.p("The remainder of this report is organised as follows. The Literature Review surveys the "
        "technologies and prior work underpinning multimodal assistants, including LLMs, RAG, agent "
        "orchestration, vision-language models, and speech interfaces. The System Analysis chapter "
        "examines existing systems, derives functional and non-functional requirements, and presents "
        "the feasibility study. The System Design chapter describes the architecture, data flow, "
        "entity relationships, and technology stack. The Implementation chapter presents the major "
        "code modules and explains their behaviour. The Testing and Validation chapter describes the "
        "testing strategy and per-agent test cases, and the Results and Discussion chapter reports and "
        "interprets the outcomes. Finally, the Conclusion and Future Work chapter summarises the "
        "project and outlines directions for further development, followed by the list of references.")


def literature_review(R):
    R.chapter("LITERATURE REVIEW", bm="litreview")
    R.p("This chapter reviews the technologies and research directions that underpin the Multimodal AI "
        "System. The review is organised around five themes: large language models as a reasoning "
        "backbone, Retrieval-Augmented Generation for grounding responses in private data, agent "
        "orchestration frameworks for coordinating multiple capabilities, vision-language understanding, "
        "and speech interfaces. For each theme, the relevant ideas are discussed and their relationship "
        "to the design choices made in this project is highlighted.")

    R.section("LARGE LANGUAGE MODELS AS A REASONING BACKBONE")
    R.p("Large language models are deep neural networks, predominantly based on the Transformer "
        "architecture introduced by Vaswani et al., trained on very large text corpora to predict the "
        "next token in a sequence. Through this objective they acquire broad linguistic and factual "
        "competence and, after instruction tuning and alignment with human feedback, can follow natural "
        "instructions and hold coherent dialogue. Models in this family power contemporary assistants "
        "and can perform summarisation, question-answering, reasoning, and code generation without "
        "task-specific training.")
    R.p("A key practical development is that such models are now accessible through simple, "
        "OpenAI-compatible HTTP interfaces. Aggregators and gateways expose many models behind one "
        "common request format, allowing applications to switch between providers with minimal code "
        "change. This project uses such an interface: the language service issues chat-completion "
        "requests through an OpenAI-compatible client pointed at a hosted gateway, which decouples the "
        "application from any single vendor and keeps the integration small. The literature also "
        "cautions that LLMs can hallucinate, that is, produce fluent but incorrect statements, "
        "especially when asked about information outside their training data. This well-documented "
        "limitation directly motivates the use of retrieval augmentation for document questions, "
        "discussed next.")

    R.section("RETRIEVAL-AUGMENTED GENERATION")
    R.p("Retrieval-Augmented Generation (RAG), popularised by Lewis et al., combines a parametric "
        "language model with a non-parametric external knowledge store. Rather than relying solely on "
        "knowledge encoded in model weights, a RAG system first retrieves passages relevant to the "
        "user's query from a document collection and then conditions the language model on those "
        "passages when generating an answer. This grounding markedly reduces hallucination, allows the "
        "system to answer questions about private or recent documents, and makes responses traceable to "
        "their sources.")
    R.p("A typical RAG pipeline has four stages. Documents are first split into manageable chunks; each "
        "chunk is converted into a dense vector using a sentence-embedding model; the vectors are stored "
        "in an index that supports fast similarity search; and at query time the question is embedded "
        "and the most similar chunks are retrieved and inserted into the prompt. The quality of a RAG "
        "system depends heavily on the embedding model and the retrieval index. SentenceTransformers "
        "models such as all-MiniLM-L6-v2 produce compact 384-dimensional embeddings that balance "
        "semantic quality with speed, making them well suited to interactive applications. For the "
        "index, Facebook AI Similarity Search (FAISS) provides efficient exact and approximate "
        "nearest-neighbour search over large vector collections. The RAG agent in this project follows "
        "exactly this pattern, using the PyPDF loader, all-MiniLM-L6-v2 embeddings, and a FAISS "
        "flat (L2) index, and it constrains the language model to answer only from the retrieved "
        "context.")
    R.table("Comparison of generation strategies relevant to the assistant",
            ["Strategy", "Knowledge source", "Hallucination risk", "Suitability"],
            [["Pure LLM prompting", "Model weights only", "High for private/recent data", "General chat"],
             ["Fine-tuning", "Re-trained weights", "Medium; costly to update", "Static domains"],
             ["Retrieval-Augmented Generation", "External documents + LLM", "Low; answers grounded", "Document Q&A"]],
            widths=[1.7, 1.7, 1.5, 1.3])

    R.section("EMBEDDING MODELS AND VECTOR DATABASES")
    R.p("The effectiveness of a retrieval system depends on the quality of its embeddings and the "
        "efficiency of its index. Sentence-embedding models map variable-length text into fixed-size "
        "dense vectors such that semantically similar texts lie close together in the vector space. The "
        "SentenceTransformers family provides several such models that differ in size, speed, and "
        "embedding dimensionality. Larger models generally produce higher-quality embeddings but are "
        "slower and consume more memory, whereas compact models such as all-MiniLM-L6-v2 offer an "
        "excellent balance for interactive applications, producing 384-dimensional vectors quickly while "
        "retaining strong semantic fidelity. This trade-off motivated the choice of all-MiniLM-L6-v2 in "
        "the present system.")
    R.p("Once text is embedded, a vector index enables fast similarity search. Several options exist, "
        "ranging from in-process libraries such as FAISS to managed vector databases. FAISS supports "
        "both exact search, using a flat index that compares the query against every stored vector, and "
        "approximate search, using structures such as inverted files or hierarchical navigable "
        "small-world graphs that dramatically accelerate search on very large collections at a small "
        "cost in recall. For a single-session prototype, an exact flat index is ideal because it is "
        "simple, accurate, and more than fast enough; the table below contrasts the available "
        "strategies and explains the choice made here.")
    R.table("Comparison of vector indexing strategies",
            ["Strategy", "Accuracy", "Speed at scale", "Suitability here"],
            [["Flat (exact) index", "Exact", "Linear in corpus size", "Chosen: small corpus, simple"],
             ["IVF (inverted file)", "Approximate", "Fast", "For large corpora"],
             ["HNSW graph", "Approximate", "Very fast", "For very large corpora"],
             ["Managed vector DB", "Approximate", "Fast, persistent", "For production deployments"]],
            widths=[1.6, 1.3, 1.5, 1.6])

    R.section("TEXT CHUNKING AND DOCUMENT SEGMENTATION")
    R.p("Before a document can be embedded and retrieved, it must be divided into smaller units, a step "
        "known as chunking or segmentation. Chunking is far from a trivial pre-processing detail; it "
        "directly determines what the retriever is able to find and how much irrelevant material "
        "surrounds an answer. If chunks are too large, each embedding blends several topics together, "
        "diluting the semantic signal and inflating the prompt with unrelated text; if chunks are too "
        "small, a single idea may be split across several fragments, so that no individual chunk contains "
        "a complete answer. The literature therefore treats chunk size and overlap as first-class tuning "
        "parameters of a retrieval system rather than as incidental constants.")
    R.p("Several chunking strategies are commonly used. Fixed-size chunking splits text into windows of a "
        "set number of characters or tokens, optionally with an overlap so that information straddling a "
        "boundary is not lost. Sentence- or paragraph-aware chunking respects natural linguistic units, "
        "which tends to preserve meaning better at the cost of variable chunk lengths. Structure-aware "
        "chunking exploits headings, sections, or page boundaries, and is well suited to well-formatted "
        "documents such as reports and academic papers. The present system adopts page-level segmentation "
        "through the PyPDF loader, which returns one unit per page; this is a pragmatic choice for a "
        "prototype because page boundaries are a natural and readily available structure in the lecture "
        "notes and articles that the assistant is expected to handle, and it keeps the indexing pipeline "
        "simple. The table below contrasts the principal strategies and the trade-offs that motivated "
        "this decision.")
    R.table("Comparison of document chunking strategies",
            ["Strategy", "Granularity", "Strengths", "Weaknesses"],
            [["Fixed-size (with overlap)", "Uniform", "Predictable size; simple", "May split ideas mid-sentence"],
             ["Sentence / paragraph", "Variable", "Preserves meaning units", "Uneven chunk lengths"],
             ["Structure-aware (headings)", "Section", "Topically coherent", "Needs reliable structure"],
             ["Page-level (chosen)", "Per page", "Natural, simple, available", "Coarse for very long pages"]],
            widths=[1.9, 1.1, 1.7, 1.7])
    R.p("A related consideration is the number of chunks retrieved per query, often denoted top-k. A "
        "small value keeps the prompt compact and the answer focused but risks omitting relevant "
        "context; a larger value improves recall at the cost of a longer prompt, higher latency, and a "
        "greater chance of distracting the model with marginal passages. Empirically, retrieving a small "
        "handful of chunks is a widely used default for interactive question-answering, and the present "
        "system retrieves the three most similar chunks, which the evaluation found to balance "
        "completeness against compactness for the documents tested.")

    R.section("SIMILARITY METRICS FOR DENSE RETRIEVAL")
    R.p("Once text has been embedded into dense vectors, retrieval reduces to finding the stored vectors "
        "nearest to the query vector under some notion of distance or similarity. The choice of metric "
        "is therefore intrinsic to how a retriever behaves. Three measures dominate the literature. "
        "Euclidean, or L2, distance measures the straight-line separation between two vectors and treats "
        "both direction and magnitude as significant. Cosine similarity measures only the angle between "
        "vectors, ignoring magnitude, and is widely favoured for textual embeddings because the meaning "
        "of a sentence is generally carried by the direction of its vector rather than its length. The "
        "inner (dot) product combines both and is common when embeddings are not normalised.")
    R.p("For embeddings that are normalised to unit length, ranking by L2 distance and ranking by cosine "
        "similarity produce the same ordering, because the two quantities are monotonically related in "
        "that case. The present system uses a FAISS flat index based on L2 distance, which is the "
        "simplest exact index FAISS offers; because the all-MiniLM-L6-v2 embeddings are well behaved and "
        "the corpus for a single session is small, this metric retrieves the expected passages reliably. "
        "The table summarises the metrics and their typical use, clarifying why an L2 flat index is an "
        "adequate and convenient choice at prototype scale, while noting that a cosine-based index would "
        "be a natural refinement if magnitude effects were ever observed to distort ranking.")
    R.table("Similarity metrics for vector retrieval",
            ["Metric", "Sensitive to", "Typical use", "Note"],
            [["L2 (Euclidean)", "Direction + magnitude", "General nearest-neighbour", "Used here (flat index)"],
             ["Cosine similarity", "Direction only", "Text embeddings", "Common for sentences"],
             ["Inner product", "Direction + magnitude", "Un-normalised vectors", "Equivalent when normalised"]],
            widths=[1.6, 1.8, 1.7, 1.7])

    R.section("TOKENISATION AND CONTEXT WINDOWS")
    R.p("Language models do not operate on raw characters or whole words but on tokens, the sub-word "
        "units produced by a tokeniser. Tokenisation matters for an application developer for two "
        "practical reasons. First, a model has a finite context window, a maximum number of tokens it "
        "can attend to in a single call, which bounds how much retrieved context, conversation history, "
        "and instruction text can be supplied at once. Second, because hosted inference is typically "
        "priced per token and latency grows with sequence length, the number of tokens directly affects "
        "both cost and responsiveness. An application that ignores these limits risks truncated prompts, "
        "rejected requests, or unnecessarily expensive calls.")
    R.p("These constraints shaped several decisions in the present system. The retrieval path deliberately "
        "inserts only a small number of chunks into the prompt, keeping the context well within the "
        "window while still supplying enough material to answer typical questions. The system prompt is "
        "kept short, and a cap on the number of generated tokens bounds the length of each response, "
        "which simultaneously controls cost, limits latency, and suits the assistant's concise style. "
        "Awareness of tokenisation thus connects an abstract property of the model to concrete, "
        "user-visible behaviour, and it explains why compact prompts and bounded responses are treated "
        "throughout the design as deliberate engineering choices rather than incidental defaults.")

    R.section("PROMPT ENGINEERING AND GROUNDING")
    R.p("Even with a capable language model, the way a prompt is constructed strongly influences the "
        "quality and reliability of the output. Prompt engineering is the practice of designing the "
        "instructions and context supplied to a model so that it behaves as intended. Two techniques "
        "from this area are central to the present system. The first is the use of a system prompt that "
        "sets the assistant's persona and constraints, in this case instructing the model to give "
        "short, professional answers. The second, and more important for reliability, is grounding: "
        "explicitly inserting retrieved document context into the prompt and instructing the model to "
        "answer only from that context. This converts an open-ended generation task into a constrained, "
        "extractive one, which is the mechanism by which retrieval augmentation suppresses "
        "hallucination. The literature confirms that such instruction-based grounding, combined with "
        "relevant retrieval, is among the most effective and least expensive ways to make LLM outputs "
        "trustworthy, and the RAG agent in this project applies exactly this principle.")

    R.section("AGENT ORCHESTRATION AND MULTI-AGENT FRAMEWORKS")
    R.p("As assistants take on more capabilities, a single prompt is rarely sufficient. The notion of "
        "an LLM-powered agent, a component that can choose actions, call tools, and react to results, "
        "has become central to modern applications. Frameworks such as LangChain provide reusable "
        "abstractions for prompts, document loaders, embeddings, vector stores, and tool calling, which "
        "considerably reduce the engineering effort required to build such systems. This project uses "
        "LangChain community loaders for PDF ingestion and follows its conventions for the retrieval "
        "pipeline.")
    R.p("LangGraph extends these ideas by modelling an application as a directed state graph, where "
        "nodes are computational steps and edges define control flow, including branches and loops. "
        "This makes complex, multi-step agent behaviour explicit, inspectable, and resumable, which is "
        "valuable for orchestrating several agents reliably. In the present system, a coordinator "
        "function performs the routing role today, and a LangGraph StateGraph is included as a scaffold "
        "so that richer orchestration, for example chaining retrieval, reasoning, and tool use, can be "
        "introduced without restructuring the application. The design philosophy of small, "
        "single-responsibility agents coordinated by a router mirrors the broader trend toward "
        "compositional, tool-using AI systems described in recent literature.")

    R.section("VISION-LANGUAGE UNDERSTANDING")
    R.p("Connecting images and language is a long-standing goal of artificial intelligence. Early work "
        "on image captioning combined convolutional image encoders with recurrent language decoders. "
        "More recent vision-language models, such as CLIP, which aligns images and text in a shared "
        "embedding space, and instruction-tuned multimodal models that accept interleaved image and "
        "text input, can answer free-form questions about images. These models enable applications "
        "ranging from accessibility tools to visual question-answering.")
    R.p("Integrating full vision-language models into a lightweight application introduces significant "
        "computational and deployment cost. The Vision Agent in this project adopts a pragmatic "
        "approach suited to a prototype: it accepts an uploaded image together with a user question, "
        "extracts basic image properties, and constructs a structured prompt that the language model "
        "answers. This establishes the complete multimodal pathway, from client upload to grounded "
        "response, and creates a clean integration point at which a dedicated vision-language model can "
        "later be substituted without changing the surrounding architecture. The literature thus "
        "informs both the current design and a clear upgrade path.")

    R.section("SPEECH AND VOICE INTERFACES")
    R.p("Speech is among the most natural human interaction modalities, and automatic speech "
        "recognition (ASR) has matured to the point where it is practical in everyday applications. "
        "Cloud and browser-based recognisers convert spoken audio into text with high accuracy for "
        "common languages, while speech-synthesis interfaces convert text back into spoken output. "
        "Modern browsers expose the Web Speech API, providing both recognition and synthesis directly "
        "in the client, and server-side libraries can perform recognition on uploaded audio files.")
    R.p("The Voice Agent in this project employs both approaches. On the client, the React interface "
        "uses the browser's Web Speech API for low-latency recognition and uses speech synthesis to "
        "speak responses aloud, creating a hands-free conversational loop. On the server, a "
        "SpeechRecognition-based endpoint transcribes uploaded audio so that voice input can also be "
        "processed through the standard conversational pipeline. In both cases, recognised speech is "
        "treated as text and dispatched through the same coordinator, reinforcing the architectural "
        "principle that every modality ultimately converges on a shared reasoning backbone.")

    R.section("CONVERSATIONAL MEMORY AND CONTEXT MANAGEMENT")
    R.p("A capable assistant must do more than answer isolated questions; it should remember what has "
        "already been said so that follow-up questions, pronouns, and references to earlier turns are "
        "resolved sensibly. Because large language models are stateless between calls, this memory must "
        "be supplied explicitly by the surrounding application. The literature distinguishes several "
        "complementary forms of memory. Short-term memory keeps the recent dialogue within the model's "
        "context window, typically by prepending a transcript of the last few turns to each new prompt. "
        "Long-term memory persists information beyond a single session, often in a database or a vector "
        "store, so that the assistant can recall facts established days earlier. Summary memory "
        "compresses an extended conversation into a compact synopsis when the full transcript would "
        "exceed the available context.")
    R.p("These strategies trade fidelity against cost. Carrying the full transcript preserves every "
        "detail but consumes context tokens and grows without bound; summarisation bounds the size but "
        "may discard nuance; retrieval-based memory fetches only the turns relevant to the current "
        "question but depends on the quality of the retriever. The present system lays the groundwork "
        "for these capabilities by persisting every exchange in a relational store, as described in the "
        "design chapter. While the prototype does not yet feed prior turns back into the model, the "
        "stored history provides exactly the substrate that short-term, long-term, and summary memory "
        "would draw upon, and the future-work chapter identifies enabling conversational memory as a "
        "natural next enhancement. This positions the assistant on a clear path from stateless "
        "question-answering toward genuinely contextual dialogue.")

    R.section("WEB TECHNOLOGIES FOR AI APPLICATIONS")
    R.p("Delivering an AI assistant to users requires a web layer that connects the browser to the "
        "intelligence on the server. On the server side, lightweight Python web frameworks such as "
        "Flask have become a popular choice for AI applications because they impose little structure, "
        "integrate naturally with the Python machine-learning ecosystem, and make it simple to expose "
        "model capabilities as REST endpoints. Cross-origin resource sharing, handled by extensions "
        "such as Flask-CORS, allows a separately served frontend to call these endpoints during "
        "development and deployment. On the client side, component-based frameworks such as React, "
        "together with fast build tools such as Vite, enable responsive single-page interfaces that "
        "manage state cleanly and update the view efficiently as data arrives.")
    R.p("This separation of a Python backend from a JavaScript frontend, communicating over HTTP, is "
        "now a standard pattern for AI applications. It allows the data-science and the user-interface "
        "concerns to evolve independently, supports reuse of the same backend by multiple clients, and "
        "keeps each side focused on its strengths. The present system follows this pattern exactly, "
        "pairing a Flask REST backend with a React and Vite frontend, which is why the web stack is "
        "treated here as an integral part of the enabling technology rather than as an afterthought.")

    R.section("MULTIMODAL AI ASSISTANTS")
    R.p("A multimodal assistant is a system that can perceive and respond across more than one channel "
        "of communication, typically combining text with documents, images, or audio. Research on "
        "multimodal learning has shown that grounding language in other modalities improves both "
        "understanding and usefulness, because much human knowledge is conveyed visually or acoustically "
        "rather than purely in text. Recent commercial assistants have begun to accept images and voice "
        "in addition to text, demonstrating strong user demand for unified interaction. However, these "
        "systems are typically large, closed platforms whose internal architecture is not exposed, which "
        "limits their value as a learning reference and makes them difficult to customise.")
    R.p("From an engineering perspective, two broad strategies exist for building multimodal assistants. "
        "The first is to use a single, natively multimodal model that ingests all modalities directly; "
        "this offers the tightest integration but demands very large models and substantial compute. "
        "The second, adopted in this project, is a compositional strategy in which each modality is "
        "handled by a specialised component and the results are unified through a shared language model "
        "and a coordinator. The compositional approach trades some end-to-end optimality for modularity, "
        "transparency, and the ability to upgrade individual components independently, which is "
        "particularly attractive for a resource-constrained and educational setting. The literature on "
        "modular and tool-using agents supports this choice, reporting that decomposing complex "
        "behaviour into cooperating components improves reliability and maintainability.")

    R.section("EVALUATING CONVERSATIONAL AND RETRIEVAL SYSTEMS")
    R.p("Evaluating interactive AI systems differs fundamentally from evaluating a classifier. A "
        "classifier can be summarised by accuracy, precision, recall, and similar metrics computed "
        "against a fixed labelled test set. An open-ended assistant, by contrast, produces free-form "
        "responses for which there is often no single correct answer, so its quality must be assessed "
        "along several dimensions: relevance, correctness, helpfulness, faithfulness to sources, "
        "responsiveness, and robustness. The literature on natural-language generation discusses both "
        "automatic metrics, such as BLEU and ROUGE for overlap with reference text, and human or "
        "qualitative evaluation, which remains the gold standard for judging usefulness.")
    R.p("For retrieval-augmented systems specifically, faithfulness, the degree to which an answer is "
        "supported by the retrieved context, has emerged as a central concern, precisely because the "
        "purpose of retrieval is to ground the answer and avoid hallucination. Functional testing, in "
        "which the system is exercised through realistic scenarios and its visible behaviour is judged "
        "against expectations, is widely used for application-level validation of such systems. These "
        "considerations directly shape the evaluation methodology adopted in this project, which "
        "combines functional test cases per modality with qualitative assessment of routing, grounding, "
        "and responsiveness rather than relying on a single numeric score.")

    R.section("CHALLENGES IN BUILDING MULTIMODAL SYSTEMS")
    R.p("The literature also documents the practical challenges that any multimodal system must "
        "confront, and understanding them informed the design of this project. The first challenge is "
        "modality fusion: deciding how information from different channels is combined. Approaches range "
        "from early fusion, in which raw modalities are merged before processing, to late fusion, in "
        "which each modality is processed separately and the results are combined afterwards. The "
        "compositional design adopted here is a form of late fusion, with the language model serving as "
        "the common medium into which every modality is ultimately translated.")
    R.p("A second challenge is alignment and consistency, ensuring that the system's behaviour is "
        "coherent across modalities so that, for example, a spoken question and the same question typed "
        "produce comparable answers. Routing every modality through a shared backbone, as this project "
        "does, naturally promotes such consistency. A third challenge is latency, since each additional "
        "processing stage adds delay; the literature recommends keeping per-stage cost low and "
        "performing as much work as possible locally, which motivated the use of compact local "
        "embeddings and an in-memory index. A fourth challenge is reliability in the face of noisy or "
        "malformed input, which is more common in non-text modalities such as speech and images, and "
        "which the system addresses through defensive handling at each entry point. Awareness of these "
        "documented challenges shaped the architecture toward modularity, shared reasoning, local "
        "retrieval, and graceful degradation.")

    R.section("RESEARCH GAP AND POSITIONING")
    R.p("The reviewed literature shows that powerful components for language, retrieval, vision, and "
        "speech are individually mature, and that frameworks exist for composing them. However, much of "
        "the published work and many available tools focus on a single capability in isolation, or on "
        "large, infrastructure-heavy platforms. There remains a gap for a compact, well-structured "
        "reference implementation that unifies several modalities behind a single coordinator using "
        "lightweight, widely available tools, and that can be understood, reproduced, and extended by a "
        "small team. This project is positioned to fill that gap. It does not aim to advance the state "
        "of the art in any individual model; rather, it demonstrates how established components can be "
        "assembled into a coherent, maintainable multimodal assistant, and it documents the "
        "architecture and trade-offs involved.")
    R.table("Comparison of representative assistant categories with the proposed system",
            ["Category", "Modalities", "Document grounding", "Open / extensible"],
            [["Text-only chatbots", "Text", "No", "Varies"],
             ["PDF Q&A tools", "Text + PDF", "Yes", "Limited"],
             ["Vision / OCR services", "Image", "No", "Limited"],
             ["Voice assistants", "Voice", "No", "Closed"],
             ["Proposed system", "Text, PDF, image, voice", "Yes", "Yes"]],
            widths=[1.5, 1.9, 1.3, 1.3])
    R.table("Summary of reviewed technologies and their role in the proposed system",
            ["Technology / Concept", "Representative role", "Use in this project"],
            [["Transformer LLMs", "General reasoning and generation", "Chat, vision and RAG answers"],
             ["Retrieval-Augmented Generation", "Grounding answers in documents", "PDF question-answering"],
             ["SentenceTransformers", "Dense semantic embeddings", "Embedding PDF chunks and queries"],
             ["FAISS", "Vector similarity search", "Retrieving relevant chunks"],
             ["LangChain / LangGraph", "Pipelines and orchestration", "Loaders and workflow scaffold"],
             ["Vision-language models", "Image understanding", "Vision agent (integration point)"],
             ["ASR / Web Speech API", "Speech to text and back", "Voice agent (client and server)"]],
            widths=[1.9, 2.0, 2.0])


def system_analysis(R):
    R.chapter("SYSTEM ANALYSIS", bm="sysanalysis")
    R.p("System analysis is the disciplined study of an existing situation in order to specify the "
        "requirements of an improved system. For an interactive AI assistant, this involves examining "
        "how comparable tools behave, identifying their limitations, defining precisely what the new "
        "system must do, and confirming that the proposed solution is feasible within the available "
        "time, skills, and resources. This chapter presents that analysis for the Multimodal AI System: "
        "it reviews existing approaches, describes the proposed system and its advantages, establishes "
        "the functional and non-functional requirements, and reports the feasibility study.")

    R.section("EXISTING SYSTEM")
    R.p("Current assistants and tools that overlap with this project's goals tend to fall into a few "
        "categories, each with characteristic strengths and weaknesses:")
    R.bullets([
        ("Single-modality chatbots: ", "Many assistants accept only typed text. They are excellent for "
         "conversation but cannot natively read uploaded documents, interpret images, or accept voice, "
         "forcing users to convert everything into text manually."),
        ("Standalone document question-answering tools: ", "Several tools answer questions over a single "
         "uploaded PDF using retrieval, but they are isolated from chat, vision, and voice, and rarely "
         "share context with a general assistant."),
        ("Dedicated vision or OCR services: ", "Image-understanding and text-extraction services are "
         "powerful but are usually separate products with their own interfaces and no conversational "
         "memory."),
        ("Voice assistants: ", "Smart-speaker style assistants handle speech well but are typically "
         "closed platforms, are difficult to extend with custom document knowledge, and are not "
         "designed around developer-controlled retrieval."),
    ], lettered=True)
    R.p("The common thread is fragmentation. A user who needs to combine these capabilities must move "
        "between several applications, each with its own interface, account, and limitations, and no "
        "single tool maintains a shared conversation across modalities.")
    R.subsection("Limitations of the Existing Systems")
    R.bullets([
        ("Modality isolation: ", "Each tool handles one input type, so multimodal tasks require manual "
         "stitching across applications."),
        ("Weak grounding: ", "General chatbots answer from model memory and may hallucinate when asked "
         "about private or recent documents."),
        ("Limited extensibility: ", "Closed platforms cannot easily be extended with custom agents, "
         "retrieval sources, or workflows."),
        ("No unified memory: ", "Conversation history is rarely shared across capabilities, so context "
         "is lost when switching tools."),
        ("Operational complexity for developers: ", "Building a comparable assistant from scratch is "
         "often attempted as a monolith, which becomes difficult to test and maintain."),
    ], lettered=True)

    R.section("PROPOSED SYSTEM")
    R.p("The proposed Multimodal AI System overcomes these limitations through a unified, modular "
        "design. A single web interface accepts text, PDF, image, and voice input. On the server, a "
        "Coordinator Agent inspects the type of each request and dispatches it to the appropriate "
        "specialised agent. All agents share common services for language generation, retrieval, and "
        "memory, so capabilities can be combined without duplicating logic. The salient features of "
        "the proposed system are:")
    R.bullets([
        ("Unified multimodal interface: ", "One dashboard for chat, document Q&A, image analysis, and "
         "voice, eliminating tool switching."),
        ("Coordinator-based routing: ", "A central router classifies each request by modality and "
         "delegates it to the correct agent, keeping each agent simple and focused."),
        ("Grounded document answers: ", "A RAG pipeline indexes uploaded PDFs and constrains the LLM to "
         "answer only from retrieved content, reducing hallucination."),
        ("Shared reasoning backbone: ", "All modalities ultimately converge on a common LLM service "
         "and, where relevant, the retrieval store and memory."),
        ("Extensible architecture: ", "New agents (for example, coding or web search) and a richer "
         "LangGraph workflow can be added without restructuring the system."),
        ("Persistent memory: ", "Conversations are stored in a lightweight database for later review "
         "and analysis."),
    ], lettered=True)
    R.p("The key advantages of the proposed system over existing approaches are therefore unified "
        "multimodal access, reduced hallucination through retrieval grounding, a clean separation of "
        "concerns that improves maintainability and testability, vendor independence via an "
        "OpenAI-compatible interface, and a clear path to richer orchestration and stronger vision and "
        "voice models.")

    R.section("REQUIREMENT SPECIFICATION")
    R.p("The requirements were derived from the project objectives and from the analysis of existing "
        "systems. They are divided into functional requirements, which describe what the system must "
        "do, and non-functional requirements, which describe qualities the system must exhibit.")
    R.subsection("Functional Requirements")
    R.table("Functional requirements of the Multimodal AI System",
            ["ID", "Requirement"],
            [["FR-1", "The system shall accept a text message and return an AI-generated response."],
             ["FR-2", "The system shall accept a PDF upload, split and index its content for retrieval."],
             ["FR-3", "The system shall answer questions about an uploaded PDF using only retrieved context."],
             ["FR-4", "The system shall accept an image with a question and return a descriptive answer."],
             ["FR-5", "The system shall accept voice input, transcribe it, and process it as a chat query."],
             ["FR-6", "The system shall speak responses aloud on the client for voice interactions."],
             ["FR-7", "The coordinator shall route each request to the correct modality-specific agent."],
             ["FR-8", "The system shall persist each chat (user message and AI response) in a database."],
             ["FR-9", "The frontend shall present all modalities within a single unified dashboard."]],
            widths=[0.8, 5.0])
    R.subsection("Non-Functional Requirements")
    R.table("Non-functional requirements of the Multimodal AI System",
            ["ID", "Quality attribute", "Requirement"],
            [["NFR-1", "Usability", "The interface shall be intuitive and usable without training."],
             ["NFR-2", "Performance", "Typical text responses shall return within a few seconds."],
             ["NFR-3", "Modularity", "Each modality shall be handled by an independent, replaceable agent."],
             ["NFR-4", "Reliability", "Malformed or unreadable inputs shall be handled without crashing."],
             ["NFR-5", "Portability", "The backend shall run on any platform supporting Python and Flask."],
             ["NFR-6", "Maintainability", "Components shall be loosely coupled through shared services."],
             ["NFR-7", "Security", "API keys shall be kept in environment variables, not in source code."],
             ["NFR-8", "Extensibility", "New agents and workflows shall be addable with minimal change."]],
            widths=[0.7, 1.6, 3.5])

    R.section("FEASIBILITY STUDY")
    R.p("A feasibility study confirms that the proposed system can realistically be built and operated. "
        "It is considered along three standard dimensions.")
    R.subsection("Technical Feasibility")
    R.p("The system is technically feasible because every component relies on mature, well-documented, "
        "and freely available technologies. Flask and React are widely used web frameworks; "
        "SentenceTransformers and FAISS are established libraries for embeddings and vector search; "
        "PyPDF reliably extracts text from documents; SpeechRecognition and the Web Speech API provide "
        "speech handling; and LLM inference is available through a simple HTTP API. No specialised "
        "hardware is required, because model training is avoided in favour of hosted inference and "
        "compact embedding models that run efficiently on a standard computer.")
    R.subsection("Economic Feasibility")
    R.p("The project is economically feasible. The development tools, frameworks, and libraries are "
        "open-source and free of cost. The only recurring expense is LLM inference accessed through a "
        "hosted gateway, which is modest at prototype scale and can be controlled through usage limits "
        "and a capped maximum number of generated tokens per request. There is no need to purchase "
        "servers or accelerators for development, making the cost well within the means of a student "
        "project.")
    R.subsection("Operational Feasibility")
    R.p("The system is operationally feasible because it is designed for ease of use and maintenance. "
        "End users interact through a familiar web dashboard requiring no installation beyond a "
        "browser, while the modular backend allows individual agents to be developed, tested, and "
        "replaced independently. Configuration is centralised in environment variables, and the "
        "lightweight database requires no separate server. These properties make the system "
        "straightforward to run during demonstrations and simple to extend in future iterations.")

    R.section("STAKEHOLDER ANALYSIS")
    R.p("Although the system is an academic prototype, identifying its stakeholders clarifies whose needs "
        "the design must satisfy and against whose expectations it should be judged. The principal "
        "stakeholders and their concerns are summarised below. Recognising these perspectives early "
        "ensured that the requirements captured not only the end user's functional needs but also the "
        "maintainability and reproducibility that matter to developers and evaluators.")
    R.table("Stakeholders and their primary concerns",
            ["Stakeholder", "Role", "Primary concern"],
            [["End user", "Operates the assistant", "Useful, fast, grounded answers across modalities"],
             ["Student developer", "Builds and maintains the system", "Clear structure; easy to extend and debug"],
             ["Project supervisor", "Guides and evaluates the work", "Sound design; honest, defensible evaluation"],
             ["Future contributor", "Reuses or extends the code", "Readable modules; documented architecture"],
             ["Institution", "Hosts the academic work", "Original, reproducible, well-documented project"]],
            widths=[1.6, 2.0, 2.2])

    R.section("ASSUMPTIONS AND CONSTRAINTS")
    R.p("The design was carried out under a set of explicit assumptions and constraints that bound the "
        "problem to a scope achievable within an undergraduate project while keeping the result "
        "realistic. Stating them openly makes the evaluation fairer and the limitations easier to "
        "interpret.")
    R.subsection("Assumptions")
    R.bullets([
        ("Single concurrent user: ", "The prototype assumes one user per running instance, so concurrency "
         "control and per-user isolation are out of scope."),
        ("Trusted input source: ", "Uploaded files are assumed to come from a cooperative user rather "
         "than an adversary, so deep content sanitisation is deferred to future work."),
        ("Reliable connectivity: ", "A working internet connection to the LLM gateway is assumed for any "
         "operation that requires language generation."),
        ("English-language content: ", "Recognition, embedding, and generation are tuned for English, "
         "which the chosen models and recognisers support best."),
    ], lettered=True)
    R.subsection("Constraints")
    R.bullets([
        ("Hosted inference only: ", "Model training is explicitly excluded; the system relies on hosted "
         "inference and compact local embedding models."),
        ("Commodity hardware: ", "The system must run on a standard student laptop without a dedicated "
         "accelerator."),
        ("In-memory retrieval: ", "The vector index lives in memory for the duration of a session, "
         "bounding the practical corpus size."),
        ("Time and effort budget: ", "The work is constrained to a single academic semester, which "
         "favoured composition of mature components over building models from scratch."),
    ], lettered=True)

    R.section("HARDWARE AND SOFTWARE REQUIREMENTS")
    R.p("Because the system uses hosted inference and compact local models, its resource requirements "
        "are modest. The following tables summarise the minimum hardware and the software needed to "
        "develop and run the system.")
    R.table("Minimum hardware requirements",
            ["Component", "Specification"],
            [["Processor", "Dual-core CPU (quad-core recommended)"],
             ["Memory", "4 GB RAM minimum (8 GB recommended)"],
             ["Storage", "About 2 GB free space for dependencies and models"],
             ["Network", "Stable internet connection for LLM inference"],
             ["Peripherals", "Microphone for voice input (optional)"]],
            widths=[1.8, 4.0])
    R.table("Software requirements",
            ["Category", "Requirement"],
            [["Operating system", "Windows, macOS, or Linux"],
             ["Backend runtime", "Python 3.10 or later"],
             ["Frontend runtime", "Node.js 18 or later with npm"],
             ["Browser", "Modern Chromium-based browser for Web Speech API"],
             ["Key libraries", "Flask, LangChain, SentenceTransformers, FAISS, PyPDF"],
             ["Services", "Access to an LLM gateway (OpenRouter API key)"]],
            widths=[1.8, 4.0])
    R.p("These requirements confirm that the system can be developed on a standard student laptop and "
        "deployed on commodity hardware, reinforcing the feasibility conclusions above.")

    R.section("RISK ANALYSIS")
    R.p("A brief risk analysis was carried out to anticipate factors that could affect the project and "
        "to plan mitigations. The principal risks, their potential impact, and the strategies adopted "
        "to manage them are summarised below.")
    R.table("Risk analysis and mitigation strategies",
            ["Risk", "Impact", "Mitigation"],
            [["LLM gateway downtime or quota limits", "Chat and RAG answers fail",
              "Cap tokens; allow model switching via configuration"],
             ["Network latency", "Slower responses",
              "Keep prompts compact; use local embeddings and index"],
             ["Poor retrieval for some questions", "Less relevant answers",
              "Tune chunking and number of retrieved chunks"],
             ["Speech recognition errors", "Misheard voice queries",
              "Use clear-speech recognition; allow text fallback"],
             ["Scope creep", "Incomplete delivery",
              "Incremental build; one modality validated at a time"],
             ["Secret leakage", "Security exposure",
              "Store keys in environment file excluded from version control"]],
            widths=[2.0, 1.6, 2.2])
    R.p("This analysis shows that the most significant risks stem from the dependency on an external "
        "language-model service and from the inherent variability of retrieval and speech. In each "
        "case, a practical mitigation exists, and the modular architecture makes those mitigations easy "
        "to apply, for example switching models or adjusting retrieval parameters in a single place.")

    R.section("PROJECT SCHEDULE AND DEVELOPMENT TIMELINE")
    R.p("The project was executed over a single even semester using an incremental plan in which each "
        "modality was built and validated before the next was begun. The schedule below aligns with the "
        "milestones recorded in the progress report and shows how the work progressed from initial "
        "scoping through implementation to documentation. Sequencing the modalities in order of "
        "increasing complexity meant that a working system existed at every stage and that the shared "
        "services matured as more agents came to depend on them.")
    R.table("Indicative project schedule by phase",
            ["Phase", "Period", "Principal activities"],
            [["Scoping", "Feb 2026", "Idea definition; scope of text, PDF, image, voice assistant"],
             ["Synopsis & stack", "Feb 2026", "Synopsis; technology stack and architecture decided"],
             ["Literature review", "Mar 2026", "Survey of LLMs, RAG, agents, vision and speech"],
             ["Core build", "Mar - Apr 2026", "Chat, coordinator, RAG and vision modules"],
             ["Voice & frontend", "Apr - May 2026", "Voice module and unified React dashboard"],
             ["Testing", "May 2026", "Functional, integration and robustness testing"],
             ["Documentation", "May 2026", "Report writing and final submission"]],
            widths=[1.5, 1.4, 2.9])

    R.section("COST ANALYSIS")
    R.p("A short cost analysis confirms that the project is affordable at student scale and that the only "
        "recurring expense is language-model inference. Every other component, from the web frameworks "
        "to the embedding model and the vector library, is open-source and free of licensing cost, and "
        "no specialised hardware is purchased because training is avoided in favour of hosted inference. "
        "The table separates one-time from recurring costs and shows that the running expense scales "
        "with actual usage rather than with provisioned capacity, which is ideal for a prototype "
        "operated mainly during development and demonstrations.")
    R.table("Indicative cost breakdown for the prototype",
            ["Item", "Type", "Cost"],
            [["Development laptop", "One-time", "Already owned; no purchase"],
             ["Frameworks and libraries", "One-time", "Free and open-source"],
             ["Embedding and vector search", "Recurring", "None; computed locally"],
             ["Speech recognition (browser)", "Recurring", "None; runs in the client"],
             ["LLM inference (gateway)", "Recurring", "Modest, usage-based; capped per request"],
             ["Hosting (optional)", "Recurring", "Not required for local demonstration"]],
            widths=[2.4, 1.2, 2.2])
    R.p("Because the maximum number of generated tokens per request is capped and retrieval is performed "
        "locally, the marginal cost of each interaction is small and predictable. For the volume of "
        "requests issued during development and evaluation, the total inference cost remained negligible, "
        "confirming the economic feasibility established earlier.")
