# 30-second Cobot explainer. Facts come from knowledge/cobot.md.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-cobot-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("Software")  # cream, like the Software pages

TITLE = "Cobot"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(200 - 30 * (1 - k))
    text(d, (W // 2, y), "Cobot", PIX(64), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 220, y + 50, W // 2 - 220 + int(440 * prog(t, 0.5, 0.6)), y + 56], fill=RED)
    text(d, (W // 2, y + 110), typed("Collaborative Project Assessment Bot", t, 0.9, 40), VT(44), YELLOW, "mm")
    text(d, (W // 2, y + 160), "Does each student understand the project their team built?", VT(32), mix(INK, CREAM, prog(t, 1.9, 0.4)), "mm")
    chips(d, ["Next.js", "FastAPI", "Ollama", "SQLite"], y + 220, t, 2.4, size=32, filled=True, colors=[CREAM, SKY, MINT, BLUSH])
    text(d, (W // 2, y + 320), "Already tested with real students", VT(30), mix(INK, MINT, prog(t, 3.0, 0.4)), "mm")

PROBS = [("Team marks", ("hide who knows", "what"), SKY), ("Reading repos", ("by hand doesn't", "scale"), YELLOW),
         ("LLM grading", ("can invent facts", "or change keys"), BLUSH), ("A crash", ("can lose a", "student's mark"), RED)]

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("A team ships a project. Who actually understands it?", t, 0.2, 50), VT(42), CREAM)
    for i, (a, b, col) in enumerate(PROBS):
        k = prog(t, 0.7 + i * 0.35, 0.35)
        if k <= 0: continue
        x = 64 + i * 290; y = 210
        box(d, x, y, 268, 150, fill=mix(INK, FRAME, k), outline=mix(INK, CREAM, k))
        d.rectangle([x + 3, y + 3, x + 265, y + 14], fill=mix(INK, col, k))
        text(d, (x + 18, y + 46), a, PIX(16), mix(INK, col, k))
        text(d, (x + 18, y + 88), b[0], VT(29), mix(INK, CREAM, k))
        text(d, (x + 18, y + 116), b[1], VT(29), mix(INK, CREAM, k))
    k = prog(t, 2.4, 0.4)
    if k > 0:
        box(d, 64, 430, W - 128, 120, fill=mix(INK, CREAM, k), outline=INK)
        text(d, (W // 2, 470), "Code decides. The LLM only helps.", VT(44), INK, "mm")
        text(d, (W // 2, 515), "Permissions, answer keys, scoring and publishing stay in code.", VT(30), FRAME, "mm")
    text(d, (64, 620), typed("Faculty stay in control of every result.", t, 3.4, 50), VT(34), MINT)

FLOW = [("Repo", "static analysis at an exact commit", SKY), ("Freeze", "faculty approve what was built", YELLOW),
        ("Paper", "5, 7 or 10 questions, ready first", MINT), ("Attempt", "fullscreen, autosave, submit once", BLUSH),
        ("Review", "faculty approve and publish", RED)]

def s_flow(d, t):
    header(d, TITLE, "HOW IT WORKS", t)
    text(d, (64, 120), "From a team's repository to a published mark", VT(40), YELLOW)
    for i, (a, b, col) in enumerate(FLOW):
        k = prog(t, 0.4 + i * 0.6, 0.4)
        if k <= 0: continue
        y = 180 + i * 84
        box(d, 64, y, 250, 64, fill=mix(INK, CREAM, k), outline=INK)
        d.rectangle([78, y + 18, 106, y + 46], fill=col, outline=INK, width=2)
        text(d, (92, y + 32), str(i + 1), PIX(14), INK, "mm")
        text(d, (122, y + 32), a, PIX(16), INK, "lm")
        d.polygon([(330, y + 22), (354, y + 32), (330, y + 42)], fill=mix(INK, col, k))
        text(d, (372, y + 32), b, VT(32), mix(INK, CREAM, k), "lm")
    text(d, (64, 630), typed("Student code is never run: it only reads files and Git history.", t, 3.6, 55), VT(30), SKY)

def s_marks(d, t):
    header(d, TITLE, "FAIR MARKS", t)
    text(d, (64, 120), "Out of 100, and faculty make the final call", VT(40), YELLOW)
    k = prog(t, 0.3, 0.5)
    x0, y0, full = 64, 180, W - 128
    d.rectangle([x0, y0, x0 + full, y0 + 70], fill=PANEL)
    w80 = int(full * 0.8 * k)
    d.rectangle([x0, y0, x0 + w80, y0 + 70], fill=SKY)
    if k > 0.5: text(d, (x0 + 24, y0 + 35), "Multiple choice: 80, scored in code", VT(32), INK, "lm")
    k2 = prog(t, 1.0, 0.4)
    d.rectangle([x0 + int(full * 0.8), y0, x0 + int(full * 0.8) + int(full * 0.2 * k2), y0 + 70], fill=BLUSH)
    if k2 > 0.5: text(d, (x0 + int(full * 0.9), y0 + 35), "Written: 20", VT(32), INK, "mm")
    RULES = [("Official answer keys", "carried through unchanged", MINT),
             ("Submission saved first", "before any AI marking starts", SKY),
             ("Missing is not zero", "a failed marking stays pending", YELLOW),
             ("Quotes must be real", "every mark cites the student's words", BLUSH)]
    for i, (a, b, col) in enumerate(RULES):
        kk = prog(t, 1.5 + i * 0.4, 0.4)
        if kk <= 0: continue
        cx, cy = i % 2, i // 2
        x = 64 + cx * 584; y = 300 + cy * 140
        box(d, x, y, 552, 116, fill=mix(INK, FRAME, kk), outline=mix(INK, col, kk))
        d.rectangle([x + 20, y + 22, x + 48, y + 50], fill=mix(INK, col, kk))
        text(d, (x + 64, y + 36), a, PIX(15), mix(INK, CREAM, kk), "lm")
        text(d, (x + 22, y + 84), b, VT(30), mix(INK, col, kk), "lm")
    text(d, (64, 620), typed("A local model (qwen3:30b on Ollama) keeps data on campus.", t, 4.2, 55), VT(30), NOTE)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 190), "Cobot", PIX(48), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 250), "Collaborative Project Assessment Bot", VT(38), mix(INK, YELLOW, k), "mm")
    text(d, (W // 2, 310), "Next.js · FastAPI · SQLAlchemy · Ollama · SQLite", VT(34), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 760; x = W // 2 - bw // 2
        box(d, x, 370, bw, 70, fill=mix(INK, CREAM, kb), outline=INK)
        text(d, (W // 2, 405), "Tested with real students · still being built", VT(34), INK, "mm")
    text(d, (W // 2, 500), "A team project · about 41 backend test files", VT(32), mix(INK, MINT, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 560), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.5, s_problem), (9.5, 16.0, s_flow), (16.0, 27.0, s_marks), (27.0, 30.0, s_end)])
