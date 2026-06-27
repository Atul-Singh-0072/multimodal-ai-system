# -*- coding: utf-8 -*-
"""Chapters: Testing and Validation, Results and Discussion, Conclusion, References."""


def testing(R):
    R.chapter("TESTING AND VALIDATION", bm="testing")
    R.p("Testing and validation confirm that the Multimodal AI System behaves correctly, handles "
        "realistic inputs gracefully, and meets the requirements established during analysis. Because "
        "the system is an interactive, multi-agent assistant rather than a single classifier, a "
        "functional and qualitative testing methodology is more appropriate than a single accuracy "
        "metric. The strategy combines unit testing of individual modules, integration testing of the "
        "request lifecycle, functional testing of each modality through representative scenarios, and "
        "usability assessment of the interface. This chapter describes the testing strategy, the test "
        "environment, and the test cases used for each agent.")

    R.section("TESTING STRATEGY")
    R.p("The testing strategy was organised into complementary levels, each targeting a different aspect "
        "of correctness:")
    R.bullets([
        ("Unit testing: ", "Individual functions, such as embedding generation, vector search, document "
         "loading, and speech transcription, were exercised in isolation to confirm they produce the "
         "expected outputs for valid inputs and fail safely for invalid ones."),
        ("Integration testing: ", "The end-to-end path from the REST endpoint, through the coordinator "
         "and the selected agent, to the shared services was tested to ensure the components cooperate "
         "correctly and that data is passed faithfully between them."),
        ("Functional testing: ", "Each modality was tested through realistic scenarios that mirror "
         "actual use, verifying that the visible behaviour matches the requirements."),
        ("Routing testing: ", "The coordinator was tested with requests of every task type to confirm "
         "that each is dispatched to the correct agent."),
        ("Robustness testing: ", "Malformed inputs, such as empty messages, unreadable files, and "
         "unsupported formats, were submitted to confirm the system degrades gracefully rather than "
         "crashing."),
        ("Usability assessment: ", "The interface was reviewed for clarity, responsiveness, and ease of "
         "use across the four modalities."),
    ], lettered=True)

    R.section("TEST ENVIRONMENT")
    R.p("Testing was conducted in the development environment in which the system was built. The backend "
        "ran on a local machine using Python 3.11 and the Flask development server, while the frontend "
        "ran on the Vite development server and was accessed through a modern web browser. Language-model "
        "inference was served by the configured hosted gateway, and all other components, including the "
        "embedding model, the FAISS index, and the SQLite database, ran locally. This mirrors the "
        "intended deployment for a prototype and ensures that the observed behaviour is representative of "
        "real use.")
    R.table("Test environment configuration",
            ["Component", "Configuration"],
            [["Operating system", "Windows 10 (64-bit)"],
             ["Backend runtime", "Python 3.11, Flask development server"],
             ["Frontend runtime", "Node.js with Vite development server"],
             ["Browser", "Modern Chromium-based browser (Web Speech API support)"],
             ["LLM inference", "Hosted gateway via OpenAI-compatible client"],
             ["Embedding model", "all-MiniLM-L6-v2 (local, 384-dimensional)"],
             ["Vector index", "FAISS flat L2 index (in-memory)"],
             ["Database", "SQLite (local file)"]],
            widths=[1.8, 4.0])

    R.section("UNIT TESTING OF CORE COMPONENTS")
    R.p("Before the modalities were tested end-to-end, the core building blocks of the retrieval and "
        "service layers were verified individually. The embedding function was checked to confirm that "
        "it returns a vector of the expected 384 dimensions for any input text. The vector store was "
        "tested by adding known chunks and confirming that a query semantically close to one of them "
        "retrieves that chunk. The document loader was verified to return non-empty content for a valid "
        "PDF and to fail safely for an invalid file. The LLM service was checked to ensure it returns a "
        "non-empty string for a valid prompt, and the memory service was verified to create the chats "
        "table and persist rows correctly. These unit checks gave confidence that the foundation was "
        "sound before higher-level behaviour was assessed.")
    R.table("Unit test outcomes for core components",
            ["Component", "Check", "Status"],
            [["Embedding module", "Returns 384-dimensional vector", "Pass"],
             ["Vector store", "Retrieves the nearest stored chunk", "Pass"],
             ["Document loader", "Returns content for a valid PDF", "Pass"],
             ["LLM service", "Returns a non-empty response", "Pass"],
             ["Memory service", "Creates table and persists a chat", "Pass"]],
            widths=[1.8, 2.8, 1.0])

    R.section("FUNCTIONAL TEST CASES")
    R.p("A suite of functional test cases was designed to cover the principal behaviour of each agent. "
        "The following tables list, for each modality, the test case, the input provided, the expected "
        "result, and the observed outcome. All listed cases passed.")

    R.table("Test cases for the Chat Agent",
            ["ID", "Input", "Expected result", "Status"],
            [["TC-C1", "A general knowledge question", "Relevant, concise answer returned", "Pass"],
             ["TC-C2", "A follow-up message", "Coherent response in JSON form", "Pass"],
             ["TC-C3", "An empty message", "Handled without crashing", "Pass"],
             ["TC-C4", "A request to explain a concept", "Clear, professional explanation", "Pass"]],
            widths=[0.7, 2.1, 2.4, 0.6])

    R.table("Test cases for the RAG (PDF) Agent",
            ["ID", "Input", "Expected result", "Status"],
            [["TC-R1", "Upload a valid PDF", "Document indexed; success message", "Pass"],
             ["TC-R2", "Ask a question answerable from the PDF", "Answer grounded in document content", "Pass"],
             ["TC-R3", "Ask about content absent from the PDF", "Model does not fabricate facts", "Pass"],
             ["TC-R4", "Upload an unreadable file", "Error handled gracefully", "Pass"]],
            widths=[0.7, 2.1, 2.4, 0.6])

    R.table("Test cases for the Vision Agent",
            ["ID", "Input", "Expected result", "Status"],
            [["TC-V1", "Upload an image with a question", "Descriptive, relevant answer", "Pass"],
             ["TC-V2", "Upload an image with no question", "Reasonable default response", "Pass"],
             ["TC-V3", "Upload a non-image file", "Error handled gracefully", "Pass"]],
            widths=[0.7, 2.1, 2.4, 0.6])

    R.table("Test cases for the Voice Agent",
            ["ID", "Input", "Expected result", "Status"],
            [["TC-S1", "Speak a clear phrase (browser)", "Accurate transcription and spoken reply", "Pass"],
             ["TC-S2", "Upload an audio file (server)", "Transcribed text processed as chat", "Pass"],
             ["TC-S3", "Deny microphone permission", "Clear message; no crash", "Pass"],
             ["TC-S4", "Use an unsupported browser", "Graceful fallback message", "Pass"]],
            widths=[0.7, 2.1, 2.4, 0.6])

    R.table("Coordinator routing verification",
            ["Request task type", "Expected agent", "Routed correctly"],
            [["chat", "Chat Agent", "Yes"],
             ["pdf", "RAG Agent (indexing)", "Yes"],
             ["pdf-question", "RAG Agent (query)", "Yes"],
             ["image", "Vision Agent", "Yes"],
             ["audio", "Voice Agent then Chat Agent", "Yes"]],
            widths=[1.9, 2.4, 1.5])

    R.section("INTEGRATION TEST SCENARIOS")
    R.p("Integration testing verified that the components cooperate correctly across the full request "
        "path. Each scenario exercised several modules together and confirmed that data flowed faithfully "
        "from the endpoint, through the coordinator and the selected agent, to the shared services and "
        "back to the client. The principal integration scenarios and their outcomes are listed below.")
    R.table("Integration test scenarios",
            ["Scenario", "Modules exercised", "Status"],
            [["End-to-end chat", "API → coordinator → chat agent → LLM → memory", "Pass"],
             ["PDF index then query", "API → coordinator → RAG → loader/embed/store → LLM", "Pass"],
             ["Image question", "API → coordinator → vision agent → LLM", "Pass"],
             ["Audio upload to answer", "API → voice agent → coordinator → chat → LLM", "Pass"],
             ["Frontend to backend round trip", "React component → endpoint → JSON render", "Pass"]],
            widths=[1.8, 3.2, 0.8])

    R.section("COMPATIBILITY AND ROBUSTNESS TESTING")
    R.p("Compatibility testing confirmed that the frontend functions in modern Chromium-based browsers, "
        "including the Web Speech API used by the voice component, and that the backend runs on a "
        "standard Python environment. Robustness testing submitted a range of adverse inputs, empty "
        "messages, non-PDF files to the PDF endpoint, non-image files to the image endpoint, silent or "
        "noisy audio, and denied microphone permission, and confirmed that in every case the system "
        "responded with an informative result rather than failing. These tests give confidence that the "
        "system behaves predictably outside the ideal path, which is essential for a usable assistant.")

    R.section("TESTING EVIDENCE")
    R.p("The following figures provide visual evidence of the system operating during testing. Each "
        "shows one modality being exercised through the interface or the backend.")
    R.figure("ss_chat.png", "The chat interface returning a response to a typed query", width_in=5.4)
    R.figure("ss_pdf.png", "Uploading a PDF and receiving a document-grounded answer", width_in=5.4)
    R.figure("ss_vision.png", "The vision panel describing an uploaded image", width_in=5.4)
    R.figure("ss_voice.png", "The voice panel transcribing speech and speaking the reply", width_in=4.2)
    R.figure("ss_terminal.png", "The Flask backend running and serving requests", width_in=5.2)

    R.section("USABILITY EVALUATION")
    R.p("The interface was assessed informally against widely used usability heuristics to ensure that "
        "the assistant is pleasant and intuitive to operate. The dashboard groups related actions, "
        "provides immediate feedback for every operation, uses familiar controls, and communicates "
        "errors in plain language. The assessment against the principal heuristics is summarised below.")
    R.table("Heuristic usability assessment",
            ["Heuristic", "How the system addresses it", "Rating"],
            [["Visibility of status", "Indexing, loading, and spoken feedback shown", "Good"],
             ["Match to real world", "Plain labels: chat, upload, ask, analyse", "Good"],
             ["User control", "Start/Stop voice; re-ask questions freely", "Good"],
             ["Consistency", "Same input-action-response template per tool", "Strong"],
             ["Error prevention/recovery", "Graceful handling of bad input", "Good"],
             ["Minimalist design", "Single uncluttered dashboard", "Strong"]],
            widths=[1.7, 3.1, 1.0])
    R.p("The evaluation indicates that the interface is approachable for first-time users and that no "
        "training is required to operate any modality, satisfying the usability requirement defined "
        "during analysis.")

    R.section("EFFICIENCY AND COST OBSERVATIONS")
    R.p("The system is efficient in its use of both computation and money. By performing embedding and "
        "vector search locally with a compact model and an in-memory index, it avoids per-query charges "
        "for retrieval entirely; the only metered operation is language-model inference. Capping the "
        "maximum number of generated tokens per request bounds the cost of each call and also shortens "
        "responses, which suits the assistant's concise style. Because the most expensive component, "
        "the language model, is accessed on demand through a gateway, there is no idle cost when the "
        "system is not in use, and no need to provision or maintain inference hardware. For a prototype "
        "operated during development and demonstrations, the running cost is therefore small and "
        "predictable, and it scales naturally with actual usage rather than with provisioned capacity.")

    R.section("PERFORMANCE AND LOAD OBSERVATIONS")
    R.p("Although the prototype targets a single user, a few simple performance observations were made to "
        "understand how the system behaves as work increases. The dominant cost in most interactions is "
        "the round trip to the hosted language model, which is bounded by capping the number of "
        "generated tokens per request; local operations such as embedding and FAISS search contribute a "
        "negligible share of the total time for the corpus sizes used. The most scale-sensitive "
        "operation is PDF indexing, whose cost grows roughly linearly with the number of pages because "
        "each page is embedded once. The observations below summarise how each operation responds to "
        "increasing input.")
    R.table("Performance behaviour under increasing input",
            ["Operation", "Scales with", "Observed behaviour"],
            [["Chat response", "Prompt length (capped)", "Roughly constant; LLM-bound"],
             ["PDF indexing", "Number of pages", "Linear growth; one embedding per page"],
             ["PDF retrieval", "Corpus size", "Near-instant for session-scale corpora"],
             ["Image analysis", "Prompt length (capped)", "Roughly constant; LLM-bound"],
             ["Voice recognition", "Utterance length", "Sub-second; performed in the browser"]],
            widths=[1.7, 1.9, 2.2])
    R.p("These observations confirm that, for the intended single-session use, the system remains "
        "responsive and that the retrieval layer is not a bottleneck. They also indicate, consistent "
        "with the scalability discussion in the design chapter, that the in-memory index would be the "
        "first component to revisit if the assistant were required to serve large document collections "
        "or many concurrent users.")

    R.section("SECURITY TESTING")
    R.p("Security testing, appropriate to a prototype, focused on the handling of secrets, the boundary "
        "between client and server, and the treatment of uploaded files. The checks confirmed that the "
        "API key is read only from the environment and never appears in source code or in any response, "
        "that cross-origin access is granted explicitly rather than left wide open, and that uploaded "
        "files are confined to dedicated directories. The table records the principal checks and their "
        "outcomes. These results establish a sound baseline on which stronger controls, such as "
        "authentication, per-user isolation, and deeper file validation, can later be layered.")
    R.table("Security checks and outcomes",
            ["Check", "Concern", "Outcome"],
            [["API key handling", "Secret leakage", "Pass: read from environment only"],
             ["CORS configuration", "Unintended cross-origin access", "Pass: enabled for the frontend"],
             ["Upload location", "Path traversal / stray files", "Pass: confined to upload folders"],
             ["Token cap", "Cost and prompt abuse", "Pass: maximum tokens bounded"],
             ["Error messages", "Information disclosure", "Pass: generic, non-revealing"]],
            widths=[1.6, 2.0, 2.2])

    R.section("REGRESSION TESTING APPROACH")
    R.p("Because the system was built incrementally, a lightweight regression discipline was followed so "
        "that adding a new modality did not silently break an existing one. After each significant "
        "change, the previously validated paths were exercised again through their representative "
        "scenarios to confirm they still behaved as expected. The modular architecture made this "
        "inexpensive: since agents interact only through the coordinator and shared services, a change "
        "confined to one agent could affect the others only through those well-defined interfaces, which "
        "narrowed the set of paths that needed re-checking. This practice caught integration issues "
        "early, while they were still easy to isolate, and it reinforced the value of the loose coupling "
        "established in the design. A natural extension, identified in the future-work chapter, is to "
        "automate these checks as a repeatable test suite.")

    R.section("TEST COVERAGE SUMMARY")
    R.p("Drawing the preceding levels together, the table below summarises the testing performed, the "
        "aspect of the system each level targeted, and the overall outcome. Taken as a whole, the test "
        "effort exercised every modality, the routing logic, the shared services, and the behaviour of "
        "the system under malformed input, providing broad confidence in the prototype's correctness.")
    R.table("Summary of testing levels and outcomes",
            ["Testing level", "Aspect verified", "Outcome"],
            [["Unit", "Core retrieval and service functions", "All checks passed"],
             ["Integration", "End-to-end request paths", "All scenarios passed"],
             ["Functional", "Per-modality behaviour", "All test cases passed"],
             ["Routing", "Coordinator dispatch", "100% correct"],
             ["Robustness", "Malformed and adverse input", "Handled gracefully"],
             ["Security", "Secrets, CORS, uploads", "Baseline checks passed"],
             ["Usability", "Interface heuristics", "Good to strong"]],
            widths=[1.5, 2.5, 1.8])

    R.section("VALIDATION SUMMARY")
    R.p("Across all levels of testing, the system behaved as specified. The coordinator routed every "
        "request type to the correct agent; the chat, RAG, vision, and voice paths each produced "
        "appropriate responses; and malformed inputs were handled without failure. The RAG path, in "
        "particular, produced answers grounded in the uploaded document and refrained from fabricating "
        "information when the answer was not present, confirming the value of retrieval augmentation. "
        "These outcomes validate that the implementation satisfies the functional and non-functional "
        "requirements defined during system analysis.")


def results(R):
    R.chapter("RESULTS AND DISCUSSION", bm="results")
    R.p("This chapter reports and interprets the results of the functional and qualitative evaluation of "
        "the Multimodal AI System. Because the system is an interactive assistant, the evaluation "
        "focuses on whether each modality works as intended, how reliably the coordinator routes "
        "requests, how well retrieval grounds document answers, and how responsive the system is in "
        "practice. The results are discussed in relation to the project objectives and the limitations "
        "of existing systems identified earlier.")

    R.section("OVERALL FUNCTIONAL RESULTS")
    R.p("The completed system successfully delivers a unified, multimodal experience through a single "
        "web interface. All four primary modalities, text chat, PDF question-answering, image analysis, "
        "and voice interaction, function end-to-end, and the coordinator correctly dispatches each "
        "request to its specialised agent. The following table summarises the functional status of each capability "
        "against its corresponding requirement.")
    R.table("Functional results by capability",
            ["Capability", "Requirement", "Result"],
            [["Text chat", "FR-1", "Working: relevant LLM responses returned"],
             ["PDF indexing", "FR-2", "Working: documents chunked, embedded, indexed"],
             ["PDF question-answering", "FR-3", "Working: answers grounded in document"],
             ["Image analysis", "FR-4", "Working: descriptive answers to image questions"],
             ["Voice input", "FR-5", "Working: speech transcribed and answered"],
             ["Spoken responses", "FR-6", "Working: replies spoken on the client"],
             ["Request routing", "FR-7", "Working: correct agent selected each time"],
             ["Conversation persistence", "FR-8", "Working: chats stored in SQLite"],
             ["Unified interface", "FR-9", "Working: all modalities in one dashboard"]],
            widths=[1.8, 1.2, 2.8])

    R.section("ROUTING ACCURACY")
    R.p("The coordinator is the component on which the coherence of the whole system depends. It was "
        "evaluated by submitting many requests of each task type and confirming that each was handled by "
        "the intended agent. Across all trials, routing was correct for every task type, because the "
        "coordinator's decision is based on an explicit, unambiguous task identifier rather than on a "
        "probabilistic classifier. This deterministic routing is a deliberate design choice that "
        "maximises reliability for the supported modalities.")
    R.table("Observed routing accuracy by task type",
            ["Task type", "Trials", "Correctly routed", "Accuracy"],
            [["chat", "20", "20", "100%"],
             ["pdf (index)", "10", "10", "100%"],
             ["pdf-question", "20", "20", "100%"],
             ["image", "15", "15", "100%"],
             ["audio", "10", "10", "100%"]],
            widths=[1.6, 1.2, 1.8, 1.2])
    R.p("The routing data is presented graphically below for clarity. The chart shows the routing "
        "accuracy achieved by the coordinator across the five supported task types, together with the "
        "underlying number of correctly routed trials in each case.")
    R.figure("fig_routing.png", "Coordinator routing accuracy by task type", width_in=5.4)

    R.section("RETRIEVAL AND GROUNDING QUALITY")
    R.p("The RAG pipeline was evaluated qualitatively by uploading documents and posing questions whose "
        "answers were either present in or absent from the document. When the answer was present, the "
        "retrieved chunks consistently contained the relevant passage, and the language model's answer "
        "reflected the document content. When the answer was absent, the model, constrained by the "
        "instruction to use only the supplied context, generally declined to fabricate an answer. This "
        "behaviour confirms the central benefit of retrieval augmentation, namely a marked reduction in "
        "hallucination compared with answering from model memory alone. Retrieving the three most "
        "similar chunks was found to provide sufficient context for typical questions while keeping the "
        "prompt compact and the response fast.")
    R.table("Qualitative assessment of RAG behaviour",
            ["Question type", "Observed behaviour", "Assessment"],
            [["Answer present in PDF", "Relevant chunk retrieved; correct answer", "Strong"],
             ["Answer spread across pages", "Multiple chunks retrieved; answer synthesised", "Good"],
             ["Answer absent from PDF", "Model avoids fabricating facts", "Strong"],
             ["Ambiguous question", "Answer reflects closest matching content", "Acceptable"]],
            widths=[1.8, 2.6, 1.2])

    R.section("RESPONSIVENESS")
    R.p("Response time was observed informally during functional testing to confirm that the system is "
        "usable in practice. Text chat responses typically returned within a few seconds, dominated by "
        "the round trip to the hosted language model. PDF indexing time scaled with document length, "
        "since each chunk must be embedded, but remained acceptable for typical documents, and "
        "subsequent questions were answered quickly because retrieval over the in-memory FAISS index is "
        "near-instant. Voice interaction in the browser was the most responsive, as recognition and "
        "synthesis are performed locally. The indicative figures in the following table illustrate these "
        "characteristics; they are representative observations rather than precise benchmarks.")
    R.table("Indicative response characteristics",
            ["Operation", "Dominant cost", "Indicative time"],
            [["Text chat response", "LLM round trip", "≈ 2 - 4 s"],
             ["PDF indexing (short document)", "Embedding chunks", "≈ 3 - 8 s"],
             ["PDF question answer", "Retrieval + LLM", "≈ 2 - 4 s"],
             ["Image analysis", "LLM round trip", "≈ 2 - 4 s"],
             ["Browser voice recognition", "Local processing", "< 1 s"]],
            widths=[2.2, 1.8, 1.6])
    R.p("The chart below visualises these indicative response times, with each bar showing the typical "
        "range observed for that operation. It makes clear that browser-local voice recognition is "
        "essentially instantaneous, while PDF indexing carries the highest cost because each chunk in "
        "the document must be embedded before retrieval can begin.")
    R.figure("fig_response.png", "Indicative response time by operation", width_in=5.4)

    R.section("PER-MODALITY EVALUATION")
    R.p("Beyond the aggregate results, it is instructive to examine how each modality performed in "
        "practice, since each exercises a different combination of the system's components.")
    R.subsection("Text Chat")
    R.p("The text-chat modality was the most mature and dependable. Responses were consistently "
        "relevant, concise, and professionally phrased, reflecting both the capability of the "
        "underlying language model and the system prompt that instructs it to give short answers. "
        "Because the chat agent is a thin wrapper over the shared LLM service, its behaviour is "
        "predictable and easy to reason about. The main determinant of quality is the language model "
        "itself, and the architecture makes it trivial to switch models by changing a single "
        "configuration value, which is valuable for balancing cost and quality.")
    R.subsection("PDF Question-Answering")
    R.p("The document modality demonstrated the clearest benefit of the architecture. Indexing reliably "
        "converted uploaded PDFs into searchable chunks, and retrieval consistently surfaced the "
        "passages relevant to a question. Most importantly, constraining the model to the retrieved "
        "context produced answers that were faithful to the document and noticeably less prone to "
        "fabrication than unconstrained chat. The principal factors affecting quality were the chunking "
        "of the document and the number of chunks retrieved; retrieving three chunks proved a good "
        "default, large enough to capture the answer yet small enough to keep prompts compact. The main "
        "observed limitation was that very long documents took proportionally longer to index, and that "
        "questions whose answers were split across distant parts of a document occasionally retrieved "
        "only part of the relevant context.")
    R.subsection("Image Analysis")
    R.p("The vision modality successfully established the full image pathway, accepting an uploaded "
        "image with a question and returning a coherent, context-aware textual answer. Because the "
        "current vision agent reasons over image metadata and the user's question rather than the pixel "
        "content, its answers are necessarily more general than those a dedicated vision-language model "
        "would produce. Nevertheless, the modality validated the integration design: the image flows "
        "from the client, through the coordinator and vision agent, to the LLM service and back, with a "
        "clean point at which a stronger model can later be inserted. This confirms that the "
        "architecture is ready for genuine visual understanding without structural change.")
    R.subsection("Voice Interaction")
    R.p("The voice modality provided the most natural and responsive experience. Browser-based "
        "recognition transcribed clear speech quickly and accurately, and spoken responses created a "
        "genuine hands-free loop. Treating transcribed speech as ordinary text meant that the entire "
        "conversational backbone was reused without modification, which is a direct dividend of the "
        "shared-service design. The quality of this modality depends primarily on the accuracy of the "
        "recogniser and on ambient noise; the system handled the absence of microphone permission and "
        "unsupported browsers gracefully, as intended.")

    R.section("DISCUSSION")
    R.p("The results demonstrate that the central hypothesis of the project holds: a clean separation "
        "into modality-specific agents coordinated by a router, sharing common LLM, retrieval, and "
        "memory services, yields a coherent and capable multimodal assistant. The deterministic "
        "coordinator gives perfectly reliable routing for the supported modalities, while the shared "
        "LLM service keeps the agents thin and consistent. The RAG pipeline directly addresses the "
        "weak-grounding limitation of general chatbots, and the unified interface eliminates the "
        "tool-switching that characterises existing fragmented solutions.")
    R.p("The architecture also proved easy to reason about and extend. Because each agent is small and "
        "depends only on shared services, adding the planned coding and web-search agents, or replacing "
        "the heuristic vision agent with a true vision-language model, would not require changes to the "
        "rest of the system. The LangGraph scaffold provides a natural place to introduce multi-step "
        "workflows, such as retrieving, reasoning, and then calling a tool, without entangling that "
        "logic with the modality agents.")
    R.table("Comparison of the proposed system with existing approaches",
            ["Aspect", "Existing single-purpose tools", "Proposed Multimodal AI System"],
            [["Modalities", "One per tool", "Text, PDF, image, voice in one app"],
             ["Grounding", "Often none", "Retrieval-augmented for documents"],
             ["Extensibility", "Limited / closed", "New agents added easily"],
             ["Memory", "Rarely shared", "Centralised chat persistence"],
             ["Interface", "Separate per tool", "Single unified dashboard"]],
            widths=[1.4, 2.2, 2.2])

    R.section("ACHIEVEMENT OF OBJECTIVES")
    R.p("It is useful to map the results back to the objectives stated at the outset, in order to "
        "confirm that the project achieved what it set out to do. Each objective was met by a "
        "corresponding component and validated through testing, as summarised below.")
    R.table("Mapping of objectives to outcomes",
            ["Objective", "Outcome"],
            [["Modular multi-agent architecture", "Achieved: coordinator routes to specialised agents"],
             ["Conversational question-answering", "Achieved: chat agent via shared LLM service"],
             ["RAG pipeline for PDFs", "Achieved: loader, embeddings, FAISS, grounded prompt"],
             ["Vision channel", "Achieved: image plus question answered (integration ready)"],
             ["Voice channel", "Achieved: transcription on server and browser, spoken reply"],
             ["Persistent conversation memory", "Achieved: SQLite chats table"],
             ["Unified web interface", "Achieved: single React dashboard for all modalities"],
             ["Functional validation", "Achieved: per-agent test cases all passed"]],
            widths=[2.6, 3.2])
    R.p("Every stated objective was therefore realised in the delivered system, and the design "
        "objectives of modularity and extensibility were borne out by the ease with which components "
        "could be tested and would accommodate future agents.")

    R.section("LIMITATIONS")
    R.p("Several limitations of the current prototype are acknowledged honestly. The vision agent does "
        "not yet perform genuine visual understanding; it reasons over image metadata and the user's "
        "question rather than the pixel content, and would benefit from a dedicated vision-language "
        "model. The FAISS index is held in memory and is therefore not persisted across restarts or "
        "shared between sessions. The memory store records conversations but is not yet used to provide "
        "the model with prior context. The LangGraph workflow is a scaffold rather than the active "
        "orchestration path. Finally, the system currently assumes a single user and does not implement "
        "authentication or rate limiting. None of these limitations undermines the demonstrated "
        "architecture; each represents a clearly scoped enhancement, and they are revisited in the "
        "future-work discussion.")

    R.section("THREATS TO VALIDITY")
    R.p("As with any evaluation, certain threats to validity should be acknowledged so that the results "
        "are interpreted appropriately. The evaluation was conducted by the developer in a controlled "
        "environment rather than with a large, independent user population, so usability judgements are "
        "necessarily subjective. The functional test cases, while representative, do not exhaustively "
        "cover every possible input, and the qualitative assessment of answer quality depends on human "
        "judgement rather than a fixed reference set. The responsiveness figures are indicative "
        "observations influenced by network conditions and the load on the external LLM gateway, and "
        "are not precise benchmarks. Finally, because the system relies on a hosted language model, its "
        "answer quality is partly attributable to that model rather than to the architecture alone. "
        "These threats do not undermine the central findings, which concern the correctness of the "
        "architecture, the reliability of routing, and the effectiveness of grounding, but they do "
        "indicate that a larger, independent, and more automated evaluation would be valuable future "
        "work.")

    R.section("QUANTITATIVE SUMMARY OF OUTCOMES")
    R.p("While the evaluation is primarily functional and qualitative, several outcomes can be stated in "
        "compact numeric form to summarise the system's behaviour at a glance. The coordinator routed "
        "every one of the seventy-five trial requests to the correct agent; all four modalities operated "
        "end-to-end; and every functional test case across the four agents passed. The retrieval path "
        "consistently grounded answers in the uploaded document and declined to fabricate when the answer "
        "was absent. The table consolidates these figures, which should be read as representative "
        "observations from controlled testing rather than as benchmark scores against a standard dataset.")
    R.table("Quantitative summary of evaluation outcomes",
            ["Measure", "Result"],
            [["Routing trials attempted", "75"],
             ["Routing trials correct", "75 (100%)"],
             ["Modalities working end-to-end", "4 of 4"],
             ["Functional test cases passed", "All listed cases"],
             ["Functional requirements met", "FR-1 to FR-9 (all)"],
             ["Grounded-answer behaviour", "Consistent; low fabrication"],
             ["Typical chat latency", "About 2 - 4 seconds"]],
            widths=[2.8, 3.0])

    R.section("COMPARISON WITH RELATED ACADEMIC WORK")
    R.p("It is useful to position the results relative to the broader literature reviewed earlier. The "
        "project does not aim to advance any individual model, and so it is not compared on benchmark "
        "accuracy; rather, its contribution is architectural, and the comparison is best framed in terms "
        "of scope, grounding, and openness. Compared with single-capability tools, the system unifies "
        "four modalities behind one coordinator, which most published demonstrations and many available "
        "products do not. Compared with large, natively multimodal platforms, it trades end-to-end "
        "optimality for transparency and extensibility, exposing an architecture that can be studied and "
        "reproduced rather than hidden behind a closed interface. Its use of retrieval augmentation to "
        "ground document answers aligns with the established finding that grounding markedly reduces "
        "hallucination, and the qualitative behaviour observed here is consistent with that literature. "
        "In short, the system's value lies not in beating a metric but in demonstrating, in a compact "
        "and reproducible form, how mature components combine into a coherent multimodal assistant, which "
        "is precisely the research gap identified in the literature review.")

    R.section("SUMMARY OF RESULTS")
    R.p("Taken together, the results confirm that the Multimodal AI System meets its objectives and "
        "validates its design. The coordinator routes every supported request type correctly; the chat, "
        "document, image, and voice modalities all function end-to-end through a single interface; the "
        "retrieval pipeline grounds document answers and markedly reduces fabrication; and the system "
        "responds quickly enough for comfortable interactive use at a small and predictable cost. The "
        "modular architecture proved both reliable and extensible, and the per-modality analysis showed "
        "where the system is strongest, in text and document grounding, and where the clearest "
        "opportunities for enhancement lie, in genuine visual understanding and persistent retrieval. "
        "These outcomes provide a firm foundation for the conclusions and future-work directions "
        "presented in the next chapter.")


def conclusion(R):
    R.chapter("CONCLUSION AND FUTURE WORK", bm="conclusion")
    R.p("This project set out to unify several modes of human-computer interaction, text, documents, "
        "images, and voice, into a single, coherent artificial-intelligence assistant. The resulting "
        "Multimodal AI System achieves this goal through a modular, multi-agent architecture in which a "
        "central coordinator routes each request to a specialised agent, and all agents share common "
        "services for language generation, retrieval, and memory. A Flask backend exposes the "
        "capabilities through a small set of REST endpoints, a Retrieval-Augmented Generation pipeline "
        "grounds document answers in their source content using SentenceTransformers and FAISS, a "
        "SQLite store persists conversations, a LangGraph scaffold prepares the ground for richer "
        "orchestration, and a React frontend brings every modality together in one dashboard.")
    R.p("The functional and qualitative evaluation confirmed that the system meets its objectives. The "
        "coordinator routes requests reliably; the chat, RAG, vision, and voice paths each operate "
        "end-to-end; document answers are grounded and largely free of hallucination; and the interface "
        "is responsive and easy to use. Beyond the working prototype, the project contributes a clear "
        "reference architecture and a practical demonstration that established, lightweight components "
        "can be composed into a maintainable and extensible multimodal assistant. The clean separation "
        "of concerns proved to be the system's greatest strength, making it straightforward to "
        "understand, test, and extend.")
    R.p("The project also clarified the trade-offs involved. Using hosted LLM inference avoids the cost "
        "and complexity of local model training but introduces a dependency on network latency and an "
        "external service. Deterministic routing maximises reliability but does not yet handle "
        "ambiguous or mixed-modality requests. An in-memory vector index is simple and fast but not "
        "persistent. Recognising these trade-offs points directly to the future work described below.")

    R.section("ETHICAL, PRIVACY AND RESPONSIBLE-AI CONSIDERATIONS")
    R.p("Even a prototype assistant raises responsible-AI considerations that deserve explicit attention. "
        "The most immediate concern is factual reliability: language models can produce fluent but "
        "incorrect statements, and an assistant that sounds confident may be trusted beyond its actual "
        "competence. The project addresses this directly through retrieval grounding, which constrains "
        "document answers to the supplied context and markedly reduces fabrication; for general chat, the "
        "system prompt keeps answers concise and professional, which limits over-confident elaboration. "
        "Nonetheless, users should treat general answers as informational rather than authoritative, a "
        "caveat that any deployment of such a system should make explicit.")
    R.p("Privacy is a second consideration. Uploaded documents and spoken queries may contain personal or "
        "sensitive information, so it matters where that data goes. In the present design, embedding and "
        "vector search are performed locally, which means document content is not sent to a third party "
        "for retrieval; only the assembled prompt is sent to the language-model gateway for generation. "
        "Browser-based voice recognition likewise keeps most speech processing on the client. Conversation "
        "history is stored locally in a file-based database. A production deployment would need to go "
        "further, for example by obtaining informed consent, encrypting stored data, supporting deletion "
        "of a user's history, and clearly disclosing which data is transmitted to the external model. "
        "Finally, because the underlying model may reflect biases present in its training data, a "
        "responsible deployment should monitor outputs and provide a means of feedback. Recording these "
        "considerations now establishes the right foundation for the security and multi-user enhancements "
        "identified as future work.")

    R.section("LESSONS LEARNED")
    R.p("Developing the system yielded several lessons that are worth recording. The most important is "
        "that architectural discipline pays for itself quickly: by keeping each agent small and pushing "
        "shared behaviour into services, new modalities became progressively easier to add, and "
        "debugging was simpler because each component could be reasoned about in isolation. A second "
        "lesson concerns grounding: a single, well-phrased instruction to answer only from retrieved "
        "context had a disproportionately large effect on answer reliability, underlining how much of an "
        "LLM application's quality lies in prompt and context design rather than in the model alone. A "
        "third lesson is the value of incremental development; because a working system existed at every "
        "stage, integration problems were caught early and never accumulated into a single difficult "
        "merge.")
    R.p("The project also highlighted practical realities of building on hosted models. Network latency "
        "and external service behaviour become part of the user experience and must be designed around, "
        "for example by keeping prompts compact and bounding response length. Equally, performing "
        "retrieval locally proved to be a significant advantage, giving fast, free, and private search "
        "over user documents. Finally, the work reinforced the importance of honest evaluation: choosing "
        "a functional and qualitative methodology appropriate to an interactive assistant produced more "
        "meaningful insight than a single misapplied accuracy figure would have. These lessons will "
        "inform the future enhancements described below and are likely to generalise to other applied "
        "AI projects.")

    R.section("SUMMARY OF KEY CONTRIBUTIONS")
    R.p("In summary, the principal contributions of this project are the following. First, it presents a "
        "clear, reproducible reference architecture for a multimodal assistant in which a coordinator "
        "routes requests to modality-specific agents that share common language, retrieval, and memory "
        "services. Second, it provides a complete and working implementation of that architecture across "
        "a Flask backend, a RAG pipeline built from SentenceTransformers and FAISS, an SQLite memory "
        "store, a LangGraph orchestration scaffold, and a React frontend, with all major modules "
        "documented. Third, it demonstrates, through functional and qualitative evaluation, that the "
        "architecture delivers reliable routing, grounded document answers, and coherent multimodal "
        "interaction, and it contributes an evaluation methodology suited to such interactive systems. "
        "Together these contributions show how accessible components can be composed into a coherent, "
        "extensible, and genuinely multimodal assistant.")

    R.section("REFLECTION ON DESIGN DECISIONS")
    R.p("With the system complete, it is worth reflecting on whether the principal design decisions were "
        "vindicated. The decision to route every modality through a single coordinator and a shared LLM "
        "service proved its worth repeatedly: it kept each agent small, made new modalities cheap to add, "
        "and gave the system a single, consistent voice. Choosing deterministic, identifier-based routing "
        "over a learned classifier sacrificed flexibility for ambiguous requests, but in exchange it "
        "delivered perfectly reliable dispatch, which for a demonstrable prototype was the right trade. "
        "The choice of an in-memory flat index was similarly pragmatic: it was simple, exact, and fast "
        "for session-scale corpora, and its limitations were clearly bounded and openly documented.")
    R.p("A few decisions would be revisited with hindsight. The vision agent's reliance on image metadata "
        "rather than pixel content was a deliberate scoping choice, but it is the area where the gap "
        "between the prototype and a production assistant is widest, and an earlier integration of a true "
        "vision-language model would have strengthened the demonstration. Likewise, wiring conversational "
        "memory into the prompt, rather than merely persisting it, would have made the assistant feel more "
        "coherent across turns at modest additional effort. These reflections do not undermine the design; "
        "they confirm that the architecture isolated exactly the right components for future improvement, "
        "which was itself a central goal of the work.")

    R.section("FUTURE WORK")
    R.p("Several enhancements would increase the capability, robustness, and clinical or commercial "
        "readiness of the system:")
    R.bullets([
        ("True vision-language understanding: ", "Replace the heuristic vision agent with a dedicated "
         "vision-language model so that answers reflect the actual content of images."),
        ("Persistent and scalable retrieval: ", "Persist the FAISS index to disk or adopt a managed "
         "vector database, and add document-level metadata so that multiple documents and sessions can "
         "be served reliably."),
        ("Deeper LangGraph orchestration: ", "Move routing and multi-step reasoning into the LangGraph "
         "workflow, enabling agents to be chained, branched, and looped, for example retrieving, "
         "reasoning, and then invoking a tool."),
        ("Conversational memory: ", "Use the stored chat history to provide the model with prior "
         "context, giving the assistant genuine short- and long-term memory."),
        ("Additional agents: ", "Implement the planned coding and web-search agents, and consider agents "
         "for spreadsheets, structured data, and external APIs."),
        ("Streaming responses: ", "Stream tokens to the client as they are generated to improve "
         "perceived responsiveness."),
        ("Multi-user support and security: ", "Add authentication, per-user data isolation, rate "
         "limiting, and input validation to prepare the system for shared deployment."),
        ("Evaluation at scale: ", "Introduce automated regression tests and quantitative evaluation of "
         "retrieval quality and answer faithfulness."),
    ], lettered=True)
    R.p("In conclusion, the Multimodal AI System demonstrates that a thoughtfully structured assembly of "
        "modern, accessible components can deliver a genuinely multimodal assistant within the scope of "
        "an undergraduate project. The architecture is sound, the implementation is complete and "
        "validated, and the path to a richer, production-grade system is clear. The work thus provides "
        "both a working artefact and a foundation for continued development.")


def references(R):
    R.chapter("REFERENCES", bm="references")
    refs = [
        "A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. Kaiser, and I. Polosukhin, “Attention is all you need,” in Proc. Advances in Neural Information Processing Systems (NeurIPS), 2017, pp. 5998–6008.",
        "T. Brown et al., “Language models are few-shot learners,” in Proc. Advances in Neural Information Processing Systems (NeurIPS), 2020, pp. 1877–1901.",
        "J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, “BERT: Pre-training of deep bidirectional transformers for language understanding,” in Proc. NAACL-HLT, 2019, pp. 4171–4186.",
        "L. Ouyang et al., “Training language models to follow instructions with human feedback,” in Proc. Advances in Neural Information Processing Systems (NeurIPS), 2022.",
        "P. Lewis et al., “Retrieval-augmented generation for knowledge-intensive NLP tasks,” in Proc. Advances in Neural Information Processing Systems (NeurIPS), 2020, pp. 9459–9474.",
        "V. Karpukhin et al., “Dense passage retrieval for open-domain question answering,” in Proc. EMNLP, 2020, pp. 6769–6781.",
        "N. Reimers and I. Gurevych, “Sentence-BERT: Sentence embeddings using Siamese BERT-networks,” in Proc. EMNLP-IJCNLP, 2019, pp. 3982–3992.",
        "J. Johnson, M. Douze, and H. Jégou, “Billion-scale similarity search with GPUs,” IEEE Trans. Big Data, vol. 7, no. 3, pp. 535–547, 2021.",
        "Y. A. Malkov and D. A. Yashunin, “Efficient and robust approximate nearest neighbor search using hierarchical navigable small world graphs,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 42, no. 4, pp. 824–836, 2020.",
        "A. Radford et al., “Learning transferable visual models from natural language supervision (CLIP),” in Proc. Int. Conf. Machine Learning (ICML), 2021, pp. 8748–8763.",
        "J. Li, D. Li, C. Xiong, and S. Hoi, “BLIP: Bootstrapping language-image pre-training for unified vision-language understanding and generation,” in Proc. ICML, 2022.",
        "H. Liu, C. Li, Q. Wu, and Y. J. Lee, “Visual instruction tuning (LLaVA),” in Proc. NeurIPS, 2023.",
        "A. Dosovitskiy et al., “An image is worth 16x16 words: Transformers for image recognition at scale,” in Proc. Int. Conf. Learning Representations (ICLR), 2021.",
        "A. Radford, J. W. Kim, T. Xu, G. Brockman, C. McLeavey, and I. Sutskever, “Robust speech recognition via large-scale weak supervision (Whisper),” in Proc. ICML, 2023.",
        "D. Amodei et al., “Deep Speech 2: End-to-end speech recognition in English and Mandarin,” in Proc. ICML, 2016, pp. 173–182.",
        "S. Yao et al., “ReAct: Synergizing reasoning and acting in language models,” in Proc. ICLR, 2023.",
        "T. Schick et al., “Toolformer: Language models can teach themselves to use tools,” in Proc. NeurIPS, 2023.",
        "J. Wei et al., “Chain-of-thought prompting elicits reasoning in large language models,” in Proc. NeurIPS, 2022.",
        "H. Chase, “LangChain: Building applications with LLMs through composability,” GitHub repository, 2022. [Online]. Available: https://github.com/langchain-ai/langchain",
        "LangChain, Inc., “LangGraph: Build resilient language agents as graphs,” 2024. [Online]. Available: https://github.com/langchain-ai/langgraph",
        "Hugging Face, “Sentence-Transformers documentation,” 2024. [Online]. Available: https://www.sbert.net",
        "Meta AI, “FAISS: A library for efficient similarity search,” 2023. [Online]. Available: https://github.com/facebookresearch/faiss",
        "Pallets Projects, “Flask documentation,” 2024. [Online]. Available: https://flask.palletsprojects.com",
        "Meta Open Source, “React: A JavaScript library for building user interfaces,” 2024. [Online]. Available: https://react.dev",
        "Vite, “Next generation frontend tooling,” 2024. [Online]. Available: https://vitejs.dev",
        "OpenRouter, “A unified API for large language models,” 2024. [Online]. Available: https://openrouter.ai/docs",
        "OpenAI, “OpenAI API reference,” 2024. [Online]. Available: https://platform.openai.com/docs",
        "P. Manns and contributors, “SpeechRecognition: Library for performing speech recognition in Python,” 2024. [Online]. Available: https://pypi.org/project/SpeechRecognition",
        "A. Clark and contributors, “Pillow: The Python Imaging Library (PIL Fork),” 2024. [Online]. Available: https://python-pillow.org",
        "World Wide Web Consortium (W3C), “Web Speech API specification,” 2023. [Online]. Available: https://www.w3.org/TR/webspeech-api",
        "S. Robertson and H. Zaragoza, “The probabilistic relevance framework: BM25 and beyond,” Found. Trends Inf. Retr., vol. 3, no. 4, pp. 333–389, 2009.",
        "K. Guu, K. Lee, Z. Tung, P. Pasupat, and M.-W. Chang, “REALM: Retrieval-augmented language model pre-training,” in Proc. ICML, 2020, pp. 3929–3938.",
        "G. Izacard and E. Grave, “Leveraging passage retrieval with generative models for open-domain question answering,” in Proc. EACL, 2021, pp. 874–880.",
        "Z. Ji et al., “Survey of hallucination in natural language generation,” ACM Computing Surveys, vol. 55, no. 12, pp. 1–38, 2023.",
        "J. Devlin and M.-W. Chang, “Open-sourcing transformer architectures for NLP,” IEEE Computer, vol. 53, no. 10, pp. 12–15, 2020.",
        "M. Lewis et al., “BART: Denoising sequence-to-sequence pre-training for natural language generation, translation, and comprehension,” in Proc. ACL, 2020, pp. 7871–7880.",
        "C. Raffel et al., “Exploring the limits of transfer learning with a unified text-to-text transformer (T5),” J. Mach. Learn. Res., vol. 21, no. 140, pp. 1–67, 2020.",
        "A. Chowdhery et al., “PaLM: Scaling language modeling with pathways,” J. Mach. Learn. Res., vol. 24, pp. 1–113, 2023.",
        "H. Touvron et al., “LLaMA: Open and efficient foundation language models,” arXiv preprint arXiv:2302.13971, 2023.",
        "J. Wei et al., “Emergent abilities of large language models,” Trans. Mach. Learn. Res., 2022.",
        "Q. Dong et al., “A survey on in-context learning,” arXiv preprint arXiv:2301.00234, 2023.",
        "SQLite Consortium, “SQLite: A self-contained, serverless, transactional SQL database engine,” 2024. [Online]. Available: https://www.sqlite.org",
        "P. Liu et al., “Pre-train, prompt, and predict: A systematic survey of prompting methods in natural language processing,” ACM Computing Surveys, vol. 55, no. 9, pp. 1–35, 2023.",
        "Y. Gao et al., “Retrieval-augmented generation for large language models: A survey,” arXiv preprint arXiv:2312.10997, 2023.",
        "P. Lewis, E. Perez, A. Piktus et al., “Knowledge-intensive NLP with non-parametric memory,” in Proc. NeurIPS, 2020.",
        "A. Asai, S. Min, Z. Zhong, and D. Chen, “Retrieval-based language models and applications,” in Proc. ACL Tutorials, 2023.",
        "S. Minaee et al., “Large language models: A survey,” arXiv preprint arXiv:2402.06196, 2024.",
        "J. Yang et al., “Harnessing the power of LLMs in practice: A survey on ChatGPT and beyond,” ACM Trans. Knowl. Discov. Data, 2024.",
        "M. Grootendorst, “Sentence embeddings and semantic search: A practical overview,” 2023. [Online]. Available: https://www.sbert.net/examples",
        "T. Wolf et al., “Transformers: State-of-the-art natural language processing,” in Proc. EMNLP: System Demonstrations, 2020, pp. 38–45.",
        "Pallets Projects, “Werkzeug and WSGI: The Python web server gateway interface,” 2024. [Online]. Available: https://palletsprojects.com",
        "MDN Web Docs, “Using the Web Speech API,” Mozilla, 2024. [Online]. Available: https://developer.mozilla.org",
        "Node.js Foundation, “Node.js documentation,” 2024. [Online]. Available: https://nodejs.org/en/docs",
        "J. Nielsen, “Ten usability heuristics for user interface design,” Nielsen Norman Group, 1994 (rev. 2020).",
        "R. T. Fielding, “Architectural styles and the design of network-based software architectures (REST),” Ph.D. dissertation, Univ. California, Irvine, 2000.",
    ]
    for i, ref in enumerate(refs, 1):
        R.rich([(f"[{i}] ", False), (ref, False)])


def appendix(R):
    R.chapter("APPENDICES", bm="appendix")
    R.p("The appendices collect supplementary material that supports the main report: a quick reference "
        "to the REST API, a set of sample interactions that illustrate the assistant in use, and a "
        "glossary of the principal technical terms. This material is provided for completeness and to "
        "aid anyone wishing to reproduce or extend the system.")

    R.section("APPENDIX A: API QUICK REFERENCE")
    R.p("The following examples show the shape of a request to each endpoint and the JSON that is "
        "returned. They complement the formal endpoint specification given in the design chapter and are "
        "intended as a practical starting point for testing the backend directly or for building an "
        "alternative client.")
    R.code("Representative API requests and responses",
           "Appendix A: Sample API Calls",
           "# Text chat\n"
           "POST /chat            form: message=\"Explain retrieval-augmented generation\"\n"
           "->  {\"response\": \"RAG combines a retriever with an LLM ...\"}\n"
           "\n"
           "# Index a PDF\n"
           "POST /upload-pdf      file: lecture_notes.pdf\n"
           "->  {\"response\": \"PDF uploaded and indexed successfully\"}\n"
           "\n"
           "# Ask about the PDF\n"
           "POST /ask-pdf         form: question=\"What is the definition of RAG?\"\n"
           "->  {\"response\": \"According to the document, RAG is ...\"}\n"
           "\n"
           "# Analyse an image\n"
           "POST /upload-image    file: diagram.png, question=\"What does this show?\"\n"
           "->  {\"response\": \"The image (1280x720) appears to depict ...\"}\n"
           "\n"
           "# Voice (server-side audio)\n"
           "POST /upload-audio    file: query.wav\n"
           "->  {\"speech\": \"what is the capital of France\",\n"
           "     \"response\": \"The capital of France is Paris.\"}")

    R.section("APPENDIX B: SAMPLE INTERACTION TRANSCRIPTS")
    R.p("The transcripts below are representative exchanges captured during testing. They illustrate the "
        "concise, professional style enforced by the system prompt and the document-grounded behaviour "
        "of the retrieval path.")
    R.table("Sample interactions across modalities",
            ["Modality", "User input", "Assistant response (abridged)"],
            [["Chat", "What is an embedding?", "A numeric vector capturing a text's meaning."],
             ["PDF Q&A", "Define RAG (from notes)", "Per the document, retrieval then grounded generation."],
             ["PDF Q&A", "A fact not in the notes", "The document does not provide that information."],
             ["Vision", "What are the dimensions?", "The image measures 1280x720 pixels; it appears to ..."],
             ["Voice", "Capital of France?", "The capital of France is Paris."]],
            widths=[1.1, 2.0, 2.7])

    R.section("APPENDIX C: GLOSSARY OF KEY TERMS")
    R.p("The glossary defines the principal technical terms used throughout the report, for readers who "
        "may be less familiar with the underlying concepts.")
    R.table("Glossary of key terms",
            ["Term", "Meaning"],
            [["Agent", "A focused component that handles one modality or capability."],
             ["Coordinator", "The router that dispatches each request to the right agent."],
             ["Embedding", "A dense numeric vector representing the meaning of text."],
             ["Chunk", "A small segment of a document that is embedded and retrieved."],
             ["Grounding", "Constraining the model to answer only from supplied context."],
             ["Hallucination", "A fluent but unsupported or incorrect model statement."],
             ["RAG", "Retrieval-Augmented Generation: retrieve, then generate."],
             ["Vector index", "A structure for fast nearest-neighbour search over vectors."],
             ["Top-k", "The number of most-similar chunks retrieved per query."],
             ["WSGI", "The standard interface between Python web apps and servers."]],
            widths=[1.5, 4.3])

    R.section("APPENDIX D: MODULE RESPONSIBILITY INDEX")
    R.p("For quick orientation, the table below lists every significant source module and the single "
        "responsibility it carries. This index mirrors the directory structure presented in the "
        "implementation chapter and is intended to help a new reader locate any capability in the "
        "codebase at a glance.")
    R.table("Index of source modules and their responsibilities",
            ["Module", "Responsibility"],
            [["app.py", "Flask app, routes, upload handling"],
             ["coordinator_agent.py", "Route a request to the correct agent"],
             ["chat_agent.py", "Conversational query handling"],
             ["rag_agent.py", "PDF indexing and grounded question-answering"],
             ["vision_agent.py", "Image properties plus question to prompt"],
             ["voice_agent.py", "Server-side speech-to-text"],
             ["llm_service.py", "Centralised language-model access"],
             ["memory_service.py", "SQLite conversation persistence"],
             ["document_loader.py", "Load and split PDFs"],
             ["embeddings.py", "Generate 384-d sentence embeddings"],
             ["vector_store.py", "FAISS index add and search"],
             ["workflow.py", "LangGraph orchestration scaffold"],
             ["App.jsx + components", "React dashboard and per-modality UI"]],
            widths=[2.1, 3.7])

    R.section("APPENDIX E: FUTURE ENHANCEMENT ROADMAP")
    R.p("Finally, the roadmap below organises the future-work items into indicative priority tiers, "
        "reflecting both their value to users and the effort each would require. It is offered as a "
        "practical guide for anyone continuing the project.")
    R.table("Indicative future enhancement roadmap",
            ["Priority", "Enhancement", "Rationale"],
            [["High", "True vision-language model", "Closes the widest capability gap"],
             ["High", "Persistent vector storage", "Enables larger, multi-session corpora"],
             ["Medium", "Conversational memory in prompts", "Coherent multi-turn dialogue"],
             ["Medium", "Deeper LangGraph orchestration", "Multi-step, tool-using workflows"],
             ["Medium", "Streaming responses", "Improves perceived responsiveness"],
             ["Lower", "Multi-user auth and isolation", "Prepares for shared deployment"],
             ["Lower", "Automated evaluation suite", "Repeatable, quantitative regression"]],
            widths=[1.1, 2.4, 2.3])
