# -*- coding: utf-8 -*-
"""Build a 24-slide PPTX for the Multimodal AI System project.
Style inspired by a clean academic deck: section slides with a coloured side
panel, content slides with a top title bar, image slides with caption, and
table slides. Reuses the diagrams / screenshots / charts in report_assets/.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from PIL import Image

ASSETS = os.path.join(os.path.dirname(__file__), "report_assets")

# ---- theme ----
PRIMARY = RGBColor(0x1F, 0x4E, 0x79)   # deep blue
ACCENT  = RGBColor(0x2E, 0x75, 0xB6)   # lighter blue
DARK    = RGBColor(0x22, 0x22, 0x22)
GREY    = RGBColor(0x59, 0x59, 0x59)
WHITE   = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT   = RGBColor(0xEA, 0xF1, 0xFB)   # light blue fill
FONT = "Calibri"

EMU = 914400
SW, SH = 13.333, 7.5

prs = Presentation()
prs.slide_width = Inches(SW)
prs.slide_height = Inches(SH)
BLANK = prs.slide_layouts[6]


def _set(run, size, bold=False, color=DARK, italic=False, font=FONT):
    run.font.size = Pt(size); run.font.bold = bold; run.font.italic = italic
    run.font.name = font; run.font.color.rgb = color


def _r(p, text):
    run = p.add_run(); run.text = text; return run


def _box(slide, x, y, w, h):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tb.text_frame.word_wrap = True
    return tb


def _rect(slide, x, y, w, h, fill):
    sp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sp.fill.solid(); sp.fill.fore_color.rgb = fill
    sp.line.fill.background()
    sp.shadow.inherit = False
    return sp


def _pageno(slide, n=None):
    # auto-number from live slide count so inserting a slide renumbers the rest
    n = len(prs.slides._sldIdLst)
    tb = _box(slide, SW-1.0, SH-0.5, 0.8, 0.35)
    p = tb.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    _set(_r(p, str(n)), 11, color=GREY)


def _logo(slide, x, y, h):
    logo = os.path.join(ASSETS, "p0_x9.png")
    if os.path.exists(logo):
        slide.shapes.add_picture(logo, Inches(x), Inches(y), height=Inches(h))


def title_bar(slide, title):
    _rect(slide, 0, 0, SW, 1.05, PRIMARY)
    tb = _box(slide, 0.6, 0.12, SW-1.2, 0.8)
    tf = tb.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    _set(_r(p, title), 30, bold=True, color=WHITE)


def bullets(slide, items, x, y, w, h, size=18, color=DARK):
    tb = _box(slide, x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    first = True
    for it in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(10); p.line_spacing = 1.1
        r = p.add_run(); r.text = "•  " + it
        _set(r, size, color=color)


# ---------------------------------------------------------------- slides
def slide_title():
    s = prs.slides.add_slide(BLANK)
    tb = _box(s, 1.0, 0.7, SW-2.0, 0.9)
    p = tb.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    _set(_r(p, "A Project Report on"), 22, italic=True, color=GREY)
    # title
    tb = _box(s, 0.8, 1.7, SW-1.6, 1.7)
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    _set(_r(p, "MULTIMODAL AI SYSTEM"), 44, bold=True, color=PRIMARY)
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER; p2.space_before = Pt(8)
    _set(_r(p2, "A Unified Multi-Agent Assistant for Text, Document, "
                    "Vision and Voice Interaction"), 18, italic=True, color=GREY)
    _logo(s, SW/2-0.85, 3.7, 1.5)
    # supervisor + submitted by
    tb = _box(s, 0.8, 5.4, SW-1.6, 1.6)
    tf = tb.text_frame
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    _set(_r(p, "Under the supervision of"), 16, italic=True, color=GREY)
    p = tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
    _set(_r(p, "Mr. Aaditya Rathi"), 20, bold=True, color=DARK)
    p = tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER; p.space_before = Pt(14)
    _set(_r(p, "Submitted By:"), 16, bold=True, color=DARK)
    p = tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
    _set(_r(p, "Atul Singh   |   220060101038"), 16, color=DARK)
    _pageno(s, 1)


def slide_section(name, items, n):
    s = prs.slides.add_slide(BLANK)
    _rect(s, 0, 0, 4.5, SH, PRIMARY)
    # section name on panel
    tb = _box(s, 0.4, 0, 3.7, SH)
    tf = tb.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    _set(_r(p, name), 36, bold=True, color=WHITE)
    bullets(s, items, 4.9, 0.7, SW-5.3, SH-1.2, size=18)
    _pageno(s, n)


def slide_content(title, items, n, size=18):
    s = prs.slides.add_slide(BLANK)
    title_bar(s, title)
    bullets(s, items, 0.8, 1.35, SW-1.6, SH-1.8, size=size)
    _pageno(s, n)


def slide_image(title, img, caption, n, maxw=8.6, maxh=4.9, top=1.35):
    s = prs.slides.add_slide(BLANK)
    title_bar(s, title)
    path = os.path.join(ASSETS, img)
    iw, ih = Image.open(path).size
    ar = iw/ih
    w = maxw; h = w/ar
    if h > maxh:
        h = maxh; w = h*ar
    x = (SW - w)/2
    s.shapes.add_picture(path, Inches(x), Inches(top), Inches(w), Inches(h))
    # caption
    cy = top + h + 0.12
    tb = _box(s, 0.6, cy, SW-1.2, 0.7)
    p = tb.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = caption
    _set(r, 15, bold=True, color=ACCENT)
    _pageno(s, n)


def slide_table(title, caption, headers, rows, n, col_w=None, fsize=14):
    s = prs.slides.add_slide(BLANK)
    title_bar(s, title)
    # caption
    tb = _box(s, 0.6, 1.2, SW-1.2, 0.5)
    p = tb.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    _set(_r(p, caption), 15, bold=True, color=GREY)
    nrows = len(rows)+1; ncols = len(headers)
    tw = SW-1.6; th = min(0.55*nrows+0.2, SH-2.3)
    gx = 0.8; gy = 1.8
    gf = s.shapes.add_table(nrows, ncols, Inches(gx), Inches(gy), Inches(tw), Inches(th))
    tbl = gf.table
    if col_w:
        for i,c in enumerate(col_w):
            tbl.columns[i].width = Inches(c)
    # header
    for j,htext in enumerate(headers):
        cell = tbl.cell(0,j); cell.fill.solid(); cell.fill.fore_color.rgb = PRIMARY
        tf = cell.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
        _set(_r(p, htext), fsize, bold=True, color=WHITE)
    # body
    for i,row in enumerate(rows, start=1):
        for j,val in enumerate(row):
            cell = tbl.cell(i,j)
            cell.fill.solid(); cell.fill.fore_color.rgb = LIGHT if i%2 else WHITE
            tf = cell.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            _set(_r(p, str(val)), fsize, color=DARK)
    _pageno(s, n)


def slide_thankyou(n):
    s = prs.slides.add_slide(BLANK)
    _rect(s, 0, 0, SW, SH, PRIMARY)
    tb = _box(s, 1, 2.7, SW-2, 2)
    tf = tb.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    _set(_r(p, "THANK YOU!"), 54, bold=True, color=WHITE)
    _pageno(s, n)


# ================================================================ build
slide_title()

slide_section("ABSTRACT", [
    "Most AI assistants handle only text — they cannot read documents, see images, or listen to voice.",
    "This project builds one unified web assistant for text, PDF, image, and voice.",
    "A central Coordinator sends each request to the right specialised agent.",
    "All agents share a common LLM, retrieval (FAISS), and memory (SQLite).",
    "PDF answers use RAG, so replies stay grounded in the document and avoid hallucination.",
    "Built with Flask (backend) and React (frontend); the LLM is accessed through OpenRouter.",
    "Testing showed 100% correct routing and accurate, document-grounded answers.",
], 2)

slide_section("INTRODUCTION", [
    "People use many input types — text, documents, images, and voice — often in one task.",
    "Most assistants are good at only one of these, so users keep switching between tools.",
    "This project unifies all four modalities into a single, easy-to-use web dashboard.",
    "A coordinator automatically picks the correct agent for each type of input.",
    "All agents reuse a shared language model, retrieval, and memory backbone.",
    "Goal: a clean, modular, and easily extensible reference design for multimodal assistants.",
], 3)

slide_section("OBJECTIVES", [
    "Build one unified web assistant for text, PDF, image, and voice.",
    "Use a central coordinator to route each request to the right agent.",
    "Answer general questions through an LLM (OpenAI-compatible API).",
    "Build a RAG pipeline so PDF answers stay grounded in the document.",
    "Add a vision channel — answer questions about an uploaded image.",
    "Add a voice channel — speech-to-text in, and a spoken reply out.",
    "Save conversation history in a lightweight database (SQLite).",
    "Provide one responsive dashboard and validate it through testing.",
], 4)

slide_table("LITERATURE REVIEW",
    "Table 1: How different answer-generation strategies compare",
    ["Strategy", "Knowledge source", "Hallucination risk", "Best suited for"],
    [["Pure LLM prompting", "Model weights only", "High for private data", "General chat"],
     ["Fine-tuning", "Re-trained weights", "Medium; costly to update", "Static domains"],
     ["Retrieval-Augmented Generation", "Documents + LLM", "Low; answers grounded", "Document Q&A"]],
    4, col_w=[3.0, 3.0, 3.0, 2.7], fsize=15)

slide_table("LITERATURE REVIEW",
    "Table 2: Existing assistant categories vs the proposed system",
    ["Category", "Modalities", "Document grounding", "Open / extensible"],
    [["Text-only chatbots", "Text", "No", "Varies"],
     ["PDF Q&A tools", "Text + PDF", "Yes", "Limited"],
     ["Vision / OCR services", "Image", "No", "Limited"],
     ["Voice assistants", "Voice", "No", "Closed"],
     ["Proposed system", "Text, PDF, image, voice", "Yes", "Yes"]],
    5, col_w=[3.0, 3.2, 2.8, 2.7], fsize=15)

slide_content("SYSTEM ANALYSIS — Existing System", [
    "Each tool handles only one input type (text OR PDF OR image OR voice).",
    "General chatbots may make up answers (hallucinate) about private documents.",
    "Closed platforms are hard to extend with new features or knowledge.",
    "Conversation history is rarely shared across tools, so context is lost.",
    "Building one large monolithic app quickly becomes hard to test and maintain.",
], 6)

slide_content("SYSTEM ANALYSIS — Proposed System", [
    "One dashboard for chat, document Q&A, image analysis, and voice.",
    "A coordinator routes each request to the correct specialised agent.",
    "RAG grounds PDF answers strictly in the uploaded document.",
    "Shared LLM, retrieval, and memory services — no duplicated logic.",
    "Easy to add new agents; every conversation is saved for later review.",
], 7)

slide_image("SYSTEM DESIGN — Architecture", "fig_architecture.png",
            "Figure 1: System architecture of the Multimodal AI System", 8, maxh=5.2)
slide_image("SYSTEM DESIGN — Data Flow", "fig_dfd.png",
            "Figure 2: Level-1 Data Flow Diagram", 9, maxh=5.2)
slide_image("SYSTEM DESIGN — ER Diagram", "fig_erd.png",
            "Figure 3: Entity-Relationship Diagram", 10, maxh=5.2)
slide_image("SYSTEM DESIGN — Request Lifecycle", "fig_workflow.png",
            "Figure 4: Request lifecycle across the coordinator and agents", 11, maxh=4.6)

slide_table("TECHNOLOGY STACK",
    "Table 3: Tools and technologies used in the project",
    ["Layer", "Technology", "Purpose"],
    [["Frontend", "React, Vite", "Single-page dashboard UI"],
     ["Backend", "Python, Flask, Flask-CORS", "REST API + cross-origin support"],
     ["LLM access", "OpenAI-compatible client (OpenRouter)", "Chat-completion inference"],
     ["Orchestration", "LangChain, LangGraph", "Loaders + workflow scaffold"],
     ["Embeddings", "SentenceTransformers (all-MiniLM-L6-v2)", "384-dim text embeddings"],
     ["Vector search", "FAISS", "Fast similarity search"],
     ["Document parsing", "PyPDF", "Extract text from PDFs"],
     ["Speech", "SpeechRecognition, Web Speech API", "Voice input + spoken output"],
     ["Database", "SQLite", "Store conversation history"]],
    12, col_w=[2.4, 4.6, 4.7], fsize=14)

slide_content("IMPLEMENTATION — Main Modules", [
    "Coordinator Agent — routes each request to the right agent by task type.",
    "Chat Agent — answers conversational queries through the shared LLM service.",
    "RAG Agent — indexes the uploaded PDF and answers only from its content.",
    "Vision Agent — takes an image plus a question and returns a description.",
    "Voice Agent — converts speech to text, then sends it through the chat path.",
    "LLM Service + Memory Service — shared, reusable building blocks.",
], 13)

slide_image("TESTING & VALIDATION — Chat", "ss_chat.png",
            "Figure 5: The chat interface answering a typed query", 14)
slide_image("TESTING & VALIDATION — PDF Q&A", "ss_pdf.png",
            "Figure 6: Uploading a PDF and getting a document-grounded answer", 15)
slide_image("TESTING & VALIDATION — Vision", "ss_vision.png",
            "Figure 7: The vision panel describing an uploaded image", 16)
slide_image("TESTING & VALIDATION — Voice", "ss_voice.png",
            "Figure 8: The voice panel transcribing speech and speaking the reply", 17, maxw=5.2)
slide_image("TESTING & VALIDATION — Backend", "ss_terminal.png",
            "Figure 9: The Flask backend running and serving requests", 18)

# Results: routing chart + accuracy table side by side -> chart slide + table info
slide_image("RESULTS & DISCUSSION — Routing", "fig_routing.png",
            "Figure 10: Coordinator routed 100% of requests correctly (75/75 trials)", 19, maxh=4.8)
slide_image("RESULTS & DISCUSSION — Responsiveness", "fig_response.png",
            "Figure 11: Typical response time per operation (chat ~2-4 s, voice < 1 s)", 20, maxh=4.8)

slide_section("CONCLUSION", [
    "Built a unified, multimodal assistant for text, PDF, image, and voice.",
    "A coordinator with specialised agents kept the design modular and clean.",
    "RAG grounded document answers and clearly reduced hallucination.",
    "All four modalities worked end-to-end through a single web dashboard.",
    "Routing was 100% reliable and the system stayed fast and low-cost.",
    "The clean separation of concerns makes the system easy to extend.",
], 21)

slide_section("FUTURE SCOPE", [
    "Add a true vision-language model for real image understanding.",
    "Persist the FAISS index to disk for larger, multi-session document sets.",
    "Use LangGraph for deeper multi-step agent workflows.",
    "Feed stored chat history back to the model for real conversational memory.",
    "Add coding and web-search agents, plus streaming responses.",
    "Add multi-user login, security, and automated evaluation at scale.",
], 22)

slide_content("REFERENCES (Selected)", [
    "Vaswani et al., “Attention Is All You Need,” NeurIPS, 2017.",
    "Lewis et al., “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks,” NeurIPS, 2020.",
    "Reimers & Gurevych, “Sentence-BERT,” EMNLP-IJCNLP, 2019.",
    "Johnson et al., “Billion-scale similarity search with GPUs (FAISS),” IEEE T-BD, 2021.",
    "Radford et al., “Learning Transferable Visual Models (CLIP),” ICML, 2021.",
    "LangChain & LangGraph documentation; Flask, React, OpenRouter, SQLite docs.",
], 23, size=16)

slide_thankyou(24)

out = os.path.join(os.path.dirname(__file__), "Multimodal AI System - Presentation.pptx")
prs.save(out)
print("SAVED:", out, "| slides:", len(prs.slides._sldIdLst))
