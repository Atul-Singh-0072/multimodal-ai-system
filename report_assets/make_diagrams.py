"""Generate clean block diagrams for the Multimodal AI System project report."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os

OUT = os.path.dirname(__file__)
FONT = "DejaVu Sans"

def box(ax, x, y, w, h, text, fc="white", ec="black", fs=9, bold=False, sub=None):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                       linewidth=1.2, edgecolor=ec, facecolor=fc, zorder=2)
    ax.add_patch(p)
    if sub:
        ax.text(x + w/2, y + h*0.62, text, ha="center", va="center",
                fontsize=fs, fontweight="bold" if bold else "normal", zorder=3, family=FONT)
        ax.text(x + w/2, y + h*0.28, sub, ha="center", va="center",
                fontsize=fs-1.5, style="italic", color="#333333", zorder=3, family=FONT)
    else:
        ax.text(x + w/2, y + h/2, text, ha="center", va="center",
                fontsize=fs, fontweight="bold" if bold else "normal", zorder=3, family=FONT,
                wrap=True)
    return (x, y, w, h)

def arrow(ax, p1, p2, style="-|>", color="black", ls="-", lw=1.2, rad=0.0):
    a = FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=12,
                        color=color, lw=lw, linestyle=ls,
                        connectionstyle=f"arc3,rad={rad}", zorder=1)
    ax.add_patch(a)

def cx(b): return (b[0]+b[2]/2, b[1]+b[3]/2)
def top(b): return (b[0]+b[2]/2, b[1]+b[3])
def bot(b): return (b[0]+b[2]/2, b[1])
def left(b): return (b[0], b[1]+b[3]/2)
def right(b): return (b[0]+b[2], b[1]+b[3]/2)

# ------------------------------------------------------------------ #
# Figure 1 : System Architecture
# ------------------------------------------------------------------ #
def architecture():
    fig, ax = plt.subplots(figsize=(8.2, 9.6))
    ax.set_xlim(0, 12); ax.set_ylim(0, 15); ax.axis("off")

    box(ax, 1.0, 13.7, 4.5, 0.9, "User (Browser)", fc="#eef3fb", bold=True)
    box(ax, 6.5, 13.7, 4.5, 0.9, "React + Vite Frontend", fc="#eef3fb", bold=True,
        sub="ChatBox / UploadPDF / UploadImage / VoiceInput")

    # API layer
    box(ax, 2.0, 11.9, 8.0, 1.0, "Flask REST API  (app.py + Flask-CORS)", fc="#dfeaf7", bold=True,
        sub="/chat  /upload-pdf  /ask-pdf  /upload-image  /upload-audio")

    # coordinator
    coord = box(ax, 3.6, 10.2, 4.8, 1.0, "Coordinator Agent", fc="#cfe0f3", bold=True,
        sub="Task router (chat | pdf | image | voice)")

    # agents row
    y=8.2
    a_chat = box(ax, 0.4, y, 2.6, 1.2, "Chat Agent", fc="#f3f6fb", sub="conversational")
    a_rag  = box(ax, 3.3, y, 2.6, 1.2, "RAG Agent", fc="#f3f6fb", sub="PDF Q&A")
    a_vis  = box(ax, 6.2, y, 2.6, 1.2, "Vision Agent", fc="#f3f6fb", sub="image + prompt")
    a_voi  = box(ax, 9.1, y, 2.6, 1.2, "Voice Agent", fc="#f3f6fb", sub="speech-to-text")

    # future agents
    box(ax, 1.8, 6.7, 3.6, 0.8, "Coding Agent (planned)", fc="#fbfbf0", fs=8)
    box(ax, 6.6, 6.7, 3.6, 0.8, "Web Search Agent (planned)", fc="#fbfbf0", fs=8)

    # services
    box(ax, 0.4, 4.7, 3.3, 1.2, "LLM Service", fc="#e9f7ee", bold=True,
        sub="OpenAI-compatible\nOpenRouter client")
    rag_pipe = box(ax, 4.0, 4.7, 4.0, 1.2, "RAG Pipeline", fc="#e9f7ee", bold=True,
        sub="loader / embeddings / store")
    box(ax, 8.3, 4.7, 3.3, 1.2, "Memory Service", fc="#e9f7ee", bold=True,
        sub="chat persistence")

    # bottom infra
    box(ax, 0.4, 2.7, 2.7, 1.1, "LLM (OpenRouter)", fc="#fdeaea", sub="text generation")
    box(ax, 3.4, 2.7, 2.5, 1.1, "SentenceTransformers", fc="#fdeaea", sub="all-MiniLM-L6-v2")
    box(ax, 6.2, 2.7, 2.3, 1.1, "FAISS Index", fc="#fdeaea", sub="IndexFlatL2 (384-d)")
    box(ax, 8.8, 2.7, 2.8, 1.1, "SQLite (memory.db)", fc="#fdeaea", sub="chats table")

    box(ax, 3.0, 0.8, 6.0, 1.0, "LangGraph Workflow (StateGraph)", fc="#f0eafb", bold=True,
        sub="orchestration scaffold for multi-agent flows")

    # arrows
    arrow(ax, bot((1.0,13.7,4.5,0.9)), (3.25,13.0), rad=0)
    arrow(ax, (8.75,13.7), (8.0,12.9))
    arrow(ax, bot((6.5,13.7,4.5,0.9)), top((2.0,11.9,8.0,1.0)))
    arrow(ax, bot((2.0,11.9,8.0,1.0)), top(coord))
    for a in [a_chat,a_rag,a_vis,a_voi]:
        arrow(ax, bot(coord), top(a), rad=0.0)
    arrow(ax, bot(a_chat), top((0.4,4.7,3.3,1.2)))
    arrow(ax, bot(a_rag), top(rag_pipe))
    arrow(ax, bot(a_vis), top((0.4,4.7,3.3,1.2)), rad=-0.25, color="#666")
    arrow(ax, bot(a_voi), top((8.3,4.7,3.3,1.2)), rad=0.15, color="#666")
    arrow(ax, bot((0.4,4.7,3.3,1.2)), top((0.4,2.7,2.7,1.1)))
    arrow(ax, bot(rag_pipe), top((3.4,2.7,2.5,1.1)), rad=0.0)
    arrow(ax, bot(rag_pipe), top((6.2,2.7,2.3,1.1)), rad=0.0)
    arrow(ax, bot((8.3,4.7,3.3,1.2)), top((8.8,2.7,2.8,1.1)))

    plt.tight_layout()
    fig.savefig(os.path.join(OUT,"fig_architecture.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)

# ------------------------------------------------------------------ #
# Figure 2 : Data Flow Diagram (Level 1)
# ------------------------------------------------------------------ #
def dfd():
    fig, ax = plt.subplots(figsize=(8.2, 9.0))
    ax.set_xlim(0, 12); ax.set_ylim(0, 14); ax.axis("off")

    ext1 = box(ax, 0.5, 12.4, 3.2, 1.0, "User", fc="#eef3fb", bold=True)
    ext2 = box(ax, 8.3, 12.4, 3.2, 1.0, "External LLM /\nKnowledge Sources", fc="#eef3fb", bold=True)

    p1 = box(ax, 4.2, 12.4, 3.6, 1.0, "1.0 Input Capture", fc="#dfeaf7",
             sub="text / pdf / image / audio")
    p2 = box(ax, 4.2, 10.6, 3.6, 1.0, "2.0 Task Routing", fc="#dfeaf7", sub="Coordinator")
    p3 = box(ax, 0.6, 8.7, 3.2, 1.0, "3.0 Modality Processing", fc="#dfeaf7",
             sub="vision / voice / chat")
    p4 = box(ax, 4.3, 8.7, 3.4, 1.0, "4.0 RAG Indexing & Retrieval", fc="#dfeaf7",
             sub="chunk / embed / search")
    p5 = box(ax, 8.2, 8.7, 3.2, 1.0, "5.0 LLM Inference", fc="#dfeaf7",
             sub="prompt + context")
    p6 = box(ax, 4.2, 6.8, 3.6, 1.0, "6.0 Response Assembly", fc="#dfeaf7")
    p7 = box(ax, 4.2, 5.0, 3.6, 1.0, "7.0 Persistence", fc="#dfeaf7", sub="save chat")

    d1 = box(ax, 0.8, 3.2, 3.2, 0.9, "D1  Vector Store (FAISS)", fc="#fff7e6")
    d2 = box(ax, 4.4, 3.2, 3.2, 0.9, "D2  Chat History (SQLite)", fc="#fff7e6")
    d3 = box(ax, 8.0, 3.2, 3.4, 0.9, "D3  Uploaded Files", fc="#fff7e6")

    arrow(ax, right(ext1), left(p1), rad=0)
    arrow(ax, bot(p1), top(p2))
    arrow(ax, left(p2), top(p3), rad=0.1)
    arrow(ax, bot(p2), top(p4))
    arrow(ax, right(p2), top(p5), rad=-0.1)
    arrow(ax, bot(p3), (5.0,7.8), rad=0.0)
    arrow(ax, bot(p4), top(p6))
    arrow(ax, bot(p5), (7.0,7.8), rad=0.0)
    arrow(ax, bot(p6), top(p7))
    arrow(ax, right(p4), left(p5), rad=0.0, ls="--")
    arrow(ax, bot(p7), top(d2))
    arrow(ax, left(p4), top(d1), rad=0.1, ls="--")
    arrow(ax, right(p5), top(ext2), rad=-0.2, ls="--", color="#555")
    arrow(ax, bot(p1), top(d3), rad=0.0) if False else None
    arrow(ax, (8.5,9.7), top(d3), rad=0.0, ls="--", color="#555")
    arrow(ax, top(p6), (5.0,7.8)) if False else None
    # response back to user
    ax.plot([left(p6)[0], 0.2],[left(p6)[1], left(p6)[1]], color="black", lw=1.2, zorder=1)
    ax.plot([0.2,0.2],[left(p6)[1], 12.9], color="black", lw=1.2, zorder=1)
    arrow(ax, (0.2,12.6), bot(ext1), rad=0.0)
    ax.text(0.32, 9.8, "response", rotation=90, fontsize=7, va="center", family=FONT)

    plt.tight_layout()
    fig.savefig(os.path.join(OUT,"fig_dfd.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)

# ------------------------------------------------------------------ #
# Figure 3 : ERD
# ------------------------------------------------------------------ #
def erd():
    fig, ax = plt.subplots(figsize=(8.2, 6.6))
    ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")

    def entity(x, y, title, attrs, w=3.4):
        h = 0.7 + 0.42*len(attrs)
        ax.add_patch(FancyBboxPatch((x,y), w, h, boxstyle="square,pad=0.0",
                     lw=1.3, edgecolor="black", facecolor="#eef3fb", zorder=2))
        ax.add_patch(plt.Rectangle((x, y+h-0.6), w, 0.6, facecolor="#cfe0f3",
                     edgecolor="black", lw=1.3, zorder=3))
        ax.text(x+w/2, y+h-0.3, title, ha="center", va="center", fontweight="bold",
                fontsize=9.5, zorder=4, family=FONT)
        for i,a in enumerate(attrs):
            ax.text(x+0.15, y+h-0.85-0.4*i, a, ha="left", va="center",
                    fontsize=8, zorder=4, family=FONT)
        return (x,y,w,h)

    sess = entity(0.5, 5.6, "Session", ["PK session_id","started_at","modality"])
    chat = entity(4.4, 5.4, "Chat", ["PK id","FK session_id","user_message","ai_response"])
    doc  = entity(8.3, 5.6, "Document", ["PK doc_id","filename","upload_time","type"])
    chunk= entity(8.3, 1.4, "Chunk", ["PK chunk_id","FK doc_id","text","vector_id"])
    vec  = entity(4.4, 1.4, "VectorEntry", ["PK vector_id","embedding(384)","index_pos"])
    upl  = entity(0.5, 1.6, "Upload", ["PK file_id","path","mime","size"])

    def rel(b1,b2,label,rad=0):
        arrow(ax, right(b1), left(b2), style="-", rad=rad)
        mx=(right(b1)[0]+left(b2)[0])/2; my=(right(b1)[1]+left(b2)[1])/2
        ax.text(mx,my+0.15,label,fontsize=7.5,ha="center",family=FONT)
    rel(sess, chat, "1 : N")
    arrow(ax, bot(doc), top(chunk), style="-")
    ax.text(10.2,4.0,"1 : N",fontsize=7.5,family=FONT)
    arrow(ax, left(chunk), right(vec), style="-")
    ax.text(7.6,1.9,"1 : 1",fontsize=7.5,family=FONT)
    arrow(ax, left(vec), right(upl), style="-")
    ax.text(3.9,1.9,"uses",fontsize=7.5,family=FONT)

    plt.tight_layout()
    fig.savefig(os.path.join(OUT,"fig_erd.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)

# ------------------------------------------------------------------ #
# Figure 4 : Request lifecycle / LangGraph workflow
# ------------------------------------------------------------------ #
def workflow():
    fig, ax = plt.subplots(figsize=(8.0, 4.2))
    ax.set_xlim(0, 16); ax.set_ylim(0, 5); ax.axis("off")
    steps = ["Request\nreceived","Coordinator\nclassifies","Agent\nselected",
             "Pre-process\nmodality","Build prompt\n(+context)","LLM\ninference",
             "Persist &\nreturn"]
    x=0.3
    prev=None
    for i,s in enumerate(steps):
        b=box(ax, x, 1.8, 1.9, 1.3, s, fc="#dfeaf7", bold=False, fs=8.2)
        if prev: arrow(ax, right(prev), left(b))
        prev=b; x+=2.2
    plt.tight_layout()
    fig.savefig(os.path.join(OUT,"fig_workflow.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    architecture(); dfd(); erd(); workflow()
    print("diagrams written to", OUT)
