"""Generate the result charts (Fig 10 routing accuracy, Fig 11 response time)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

OUT = os.path.dirname(__file__)
FONT = "DejaVu Sans"


def routing_accuracy():
    labels = ["chat", "pdf\n(index)", "pdf-\nquestion", "image", "audio"]
    trials = [20, 10, 20, 15, 10]
    acc = [100, 100, 100, 100, 100]
    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    x = np.arange(len(labels))
    bars = ax.bar(x, acc, width=0.55, color="#1f6fe0", edgecolor="#16529e", zorder=3)
    ax.set_ylim(0, 112)
    ax.set_ylabel("Routing accuracy (%)", family=FONT, fontsize=10)
    ax.set_title("Coordinator Routing Accuracy by Task Type", family=FONT,
                 fontsize=12, fontweight="bold", pad=14)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, family=FONT, fontsize=9)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.grid(axis="y", linestyle=":", color="#bbbbbb", zorder=0)
    for i, b in enumerate(bars):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 2,
                f"100%\n({trials[i]}/{trials[i]})", ha="center", va="bottom",
                fontsize=8.5, family=FONT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    plt.tight_layout()
    fig.savefig(os.path.join(OUT, "fig_routing.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


def response_time():
    labels = ["Text chat\nresponse", "PDF indexing\n(short doc)", "PDF question\nanswer",
              "Image\nanalysis", "Browser voice\nrecognition"]
    low = [2, 3, 2, 2, 0.2]
    high = [4, 8, 4, 4, 1.0]
    mid = [(l + h) / 2 for l, h in zip(low, high)]
    err = [[m - l for m, l in zip(mid, low)], [h - m for h, m in zip(high, mid)]]
    txt = ["2-4 s", "3-8 s", "2-4 s", "2-4 s", "<1 s"]
    colors = ["#1f6fe0", "#7b3fe0", "#1f6fe0", "#1f9e8a", "#1f9e8a"]
    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    x = np.arange(len(labels))
    bars = ax.bar(x, mid, yerr=err, width=0.55, color=colors, edgecolor="#333333",
                  capsize=5, zorder=3)
    ax.set_ylim(0, 9.4)
    ax.set_ylabel("Response time (seconds)", family=FONT, fontsize=10)
    ax.set_title("Indicative Response Time by Operation", family=FONT,
                 fontsize=12, fontweight="bold", pad=14)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, family=FONT, fontsize=9)
    ax.grid(axis="y", linestyle=":", color="#bbbbbb", zorder=0)
    for i, b in enumerate(bars):
        ax.text(b.get_x() + b.get_width() / 2, high[i] + 0.2, txt[i],
                ha="center", va="bottom", fontsize=9, family=FONT)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    plt.tight_layout()
    fig.savefig(os.path.join(OUT, "fig_response.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    routing_accuracy()
    response_time()
    print("charts written to", OUT)
