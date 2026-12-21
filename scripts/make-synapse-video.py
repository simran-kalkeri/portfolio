# 30-second Synapse AI Tutor explainer. Facts come from the code and README of the synapse-ai-tutor repository (checked 2026-12-21).
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-synapse-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("AI / ML")  # pale pink accents, like the AI / ML pages

TITLE = "Synapse AI Tutor"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(230 - 30 * (1 - k))
    text(d, (W // 2, y), "Synapse", PIX(64), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, y + 74), "AI TUTOR", PIX(28), mix(INK, ACC(), k), "mm")
    d.rectangle([W // 2 - 250, y + 106, W // 2 - 250 + int(500 * prog(t, 0.5, 0.6)), y + 112], fill=RED)
    text(d, (W // 2, y + 160), typed("Explains machine learning at your level.", t, 0.9, 45), VT(44), ACC(), "mm")
    chips(d, ["Neural Networks", "Transformers", "LLMs", "GANs", "Diffusion", "RAG"], y + 220, t, 2.0, filled=True)
    text(d, (W // 2, y + 310), "10 ML and generative AI topics", VT(32), mix(INK, NOTE, prog(t, 2.8, 0.4)), "mm")

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("Online learning is one size fits all.", t, 0.2, 50), VT(48), CREAM)
    text(d, (64, 180), typed("Same content, whatever your pace or missing prerequisites.", t, 1.0, 50), VT(34), ACC())
    who = [("Just starting", "needs analogies"), ("Knows the basics", "needs code"), ("Going deep", "needs the maths")]
    for i, (a, b) in enumerate(who):
        k = prog(t, 0.6 + i * 0.35, 0.4)
        if k <= 0: continue
        x = 64 + i * 392; y = 260
        box(d, x, y, 360, 130, fill=mix(INK, ACC(), k), outline=INK)
        text(d, (x + 20, y + 22), a, PIX(16), INK)
        text(d, (x + 20, y + 72), b, VT(32), FRAME)
        d.line([x + 180, y + 140, x + 180, y + 200], fill=mix(INK, GREY, k), width=3)
    k = prog(t, 2.0, 0.4)
    if k > 0:
        box(d, 64, 470, W - 128, 90, fill=mix(INK, PANEL, k), outline=mix(INK, RED, k))
        text(d, (W // 2, 515), "...but everyone gets the same page.", VT(40), mix(INK, CREAM, k), "mm")
    text(d, (64, 620), typed("Synapse finds your level first, then teaches to it.", t, 3.0, 55), VT(34), MINT)

def s_diagnostic(d, t):
    header(d, TITLE, "1  DIAGNOSTIC", t)
    text(d, (64, 120), "A 15-question quiz sets your level", VT(40), ACC())
    rows = [("5 easy", "1 point each", 5), ("5 intermediate", "2 points each", 10), ("5 hard", "3 points each", 15)]
    for i, (a, b, pts) in enumerate(rows):
        k = prog(t, 0.3 + i * 0.3, 0.4)
        if k <= 0: continue
        x = 64 + i * 392; y = 190
        box(d, x, y, 360, 110, fill=mix(INK, ACC(), k), outline=INK)
        text(d, (x + 20, y + 20), a, PIX(16), INK)
        text(d, (x + 20, y + 62), b, VT(32), FRAME)
        for q in range(5):
            d.rectangle([x + 230 + q * 22, y + 68, x + 246 + q * 22, y + 84], fill=mix(ACC(), INK, prog(t, 0.6 + i * 0.3 + q * 0.06, 0.2)))
    text(d, (64, 360), "Score out of 30", VT(34), NOTE)
    bands = [("Beginner", 0, 12, SKY), ("Intermediate", 13, 22, BLUSH), ("Advanced", 23, 30, MINT)]
    x0, x1, y = 64, W - 64, 410; scale = (x1 - x0) / 30
    for i, (name, lo, hi, col) in enumerate(bands):
        k = prog(t, 1.6 + i * 0.4, 0.4)
        if k <= 0: continue
        a = x0 + int(lo * scale); b = x0 + int((hi + 1) * scale) if hi < 30 else x1
        d.rectangle([a, y, a + int((b - a) * k) - 4, y + 60], fill=mix(INK, col, k))
        text(d, ((a + b) // 2, y + 30), name, PIX(16), INK, "mm")
        text(d, (a, y + 76), f"{lo}-{hi}", VT(30), mix(INK, GREY, k))
    lines = ["Beginner: everyday words, analogies, small steps", "Intermediate: technical terms and code examples", "Advanced: derivations, research and trade-offs"]
    for i, s in enumerate(lines):
        text(d, (64, 540 + i * 40), typed(s, t, 3.0 + i * 0.6, 60), VT(32), CREAM)

def s_graphrag(d, t):
    header(d, TITLE, "2  GRAPHRAG", t)
    text(d, (64, 120), "Answers are grounded in textbook passages", VT(40), ACC())
    nodes = [("Your question", 200, 330, ACC()), ("Concept", 470, 230, SKY), ("Prerequisites", 470, 430, MINT), ("Related topics", 740, 330, YELLOW)]
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    for i, (a, b) in enumerate(edges):
        k = prog(t, 0.6 + i * 0.25, 0.3)
        if k > 0:
            ax, ay = nodes[a][1], nodes[a][2]; bx, by = nodes[b][1], nodes[b][2]
            d.line([ax, ay, ax + (bx - ax) * k, ay + (by - ay) * k], fill=RED, width=4)
    for i, (name, x, y, col) in enumerate(nodes):
        k = prog(t, 0.3 + i * 0.25, 0.3)
        if k <= 0: continue
        w = len(name) * 15 + 40
        first = i == 0
        box(d, x - w // 2, y - 28, w, 56, fill=mix(INK, ACC() if first else FRAME, k), outline=INK if first else mix(INK, col, k), shadow=first)
        text(d, (x, y), name, VT(32), INK if first else mix(INK, col, k), "mm")
    steps = ["Add up to 8 of the nearest concepts", "Search the textbook index (FAISS)", "Boost passages that mention them", "Keep the top 5, with book and page"]
    for i, s in enumerate(steps):
        k = prog(t, 2.2 + i * 0.7, 0.35)
        if k <= 0: continue
        y = 200 + i * 90
        box(d, 900, y, 316, 70, fill=mix(INK, PANEL, k), outline=mix(INK, CREAM, k), shadow=False, border=2)
        words = s.split(); half = (len(words) + 1) // 2
        text(d, (916, y + 10), " ".join(words[:half]), VT(28), mix(INK, CREAM, k))
        text(d, (916, y + 38), " ".join(words[half:]), VT(28), mix(INK, CREAM, k))
    text(d, (64, 620), "Concept graph in NetworkX + vector search over PDF textbooks", VT(30), GREY)

ARRAY = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
SEARCH = [(0, 9, 4), (5, 9, 7), (5, 6, 5), (6, 6, 6)]  # (left, right, mid) while finding 13

def s_answer(d, t):
    header(d, TITLE, "3  THE ANSWER", t)
    text(d, (64, 120), "Every answer has four parts", VT(40), ACC())
    parts = ["Explanation", "Analogy", "Worked example", "Practice questions"]
    for i, p in enumerate(parts):
        k = prog(t, 0.3 + i * 0.4, 0.35)
        if k <= 0: continue
        y = 190 + i * 86
        box(d, 64, y, 470, 66, fill=mix(INK, ACC(), k), outline=INK)
        d.rectangle([80, y + 20, 104, y + 44], fill=[SKY, MINT, YELLOW, RED][i], outline=INK, width=2)
        text(d, (124, y + 33), p, PIX(16), INK, "lm")
    text(d, (64, 545), typed("Streams word by word, with sources.", t, 1.6, 55), VT(32), NOTE)
    text(d, (64, 583), typed("Picks a model to suit each question.", t, 2.3, 55), VT(32), NOTE)
    text(d, (64, 621), typed("Can read answers aloud, too.", t, 3.0, 55), VT(32), NOTE)
    # The visual engine's binary search: find 13 in 1, 3, ..., 19.
    x0, y0 = 600, 190
    box(d, x0, y0, 616, 380, fill=PANEL, outline=CREAM)
    text(d, (x0 + 20, y0 + 22), "Visual engine: binary search", PIX(14), ACC())
    step = min(len(SEARCH) - 1, int(max(0, t - 1.0) / 0.8))
    lo, hi, mid = SEARCH[step]
    cw = 54
    for i, v in enumerate(ARRAY):
        x = x0 + 34 + i * cw; y = y0 + 150
        inside = lo <= i <= hi
        col = ACC() if i == mid else (FRAME if inside else (30, 29, 26))
        d.rectangle([x, y, x + cw - 8, y + 56], fill=col, outline=CREAM if inside else (60, 58, 52), width=2)
        text(d, (x + (cw - 8) // 2, y + 28), str(v), VT(32), INK if i == mid else (CREAM if inside else GREY), "mm")
    text(d, (x0 + 20, y0 + 80), "Find 13 in a sorted list", VT(34), CREAM)
    labels = {}
    for label, i in (("L", lo), ("M", mid), ("R", hi)): labels.setdefault(i, []).append(label)
    for i, ls in labels.items():
        x = x0 + 34 + i * cw + (cw - 8) // 2
        for row, label in enumerate(ls):
            text(d, (x, y0 + 236 + row * 22), label, PIX(14), ACC() if label == "M" else CREAM, "mm")
    done = step == len(SEARCH) - 1 and t > 1.0 + 3 * 0.8 + 0.3
    caption = "Found 13!" if done else f"Check the middle: {ARRAY[mid]}"
    text(d, (x0 + 308, y0 + 320), caption, VT(36), MINT if done else CREAM, "mm")

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 220), "Synapse AI Tutor", PIX(44), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 300), "React · FastAPI · FAISS · NetworkX · Groq", VT(38), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 760; x = W // 2 - bw // 2
        box(d, x, 370, bw, 70, fill=mix(INK, ACC(), kb), outline=INK)
        text(d, (W // 2, 405), "simran-kalkeri.github.io/synapse-ai-tutor", VT(38), INK, "mm")
    text(d, (W // 2, 510), "A team project for Gen AI Hackathon 2026", VT(34), mix(INK, NOTE, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 560), "Simran Kalkeri", PIX(16), mix(INK, ACC(), prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.0, s_problem), (9.0, 15.5, s_diagnostic), (15.5, 21.5, s_graphrag), (21.5, 27.0, s_answer), (27.0, 30.0, s_end)])
