from rag.document_loader import load_pdf
from rag.embeddings import create_embedding
from rag.vector_store import add_vectors, search_vectors
from services.llm_service import ask_llm

# =========================
# PDF UPLOAD + INDEXING
# =========================

def rag_chat(filepath):

    docs = load_pdf(filepath)

    chunks = []
    vectors = []

    for doc in docs:

        text = doc.page_content

        chunks.append(text)

        embedding = create_embedding(text)

        vectors.append(embedding)

    add_vectors(vectors, chunks)

    return "PDF uploaded and indexed successfully"

# =========================
# ASK QUESTIONS FROM PDF
# =========================

def ask_pdf(question):

    question_embedding = create_embedding(question)

    results = search_vectors(question_embedding)

    context = "\n".join(results)

    prompt = f"""
You are a PDF assistant.

Answer ONLY from the PDF context below.

PDF Context:
{context}

Question:
{question}
"""

    response = ask_llm(prompt)

    return response