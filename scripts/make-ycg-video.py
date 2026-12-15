# 30-second Youth Competency Graph explainer. Facts come from knowledge/youth-competency-graph.md.
# The notes name no specific skills, so the graph scene uses placeholder skills and says so.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-ycg-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("Software")  # cream, like the Software pages

TITLE = "Youth Competency Graph"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(190 - 30 * (1 - k))
    text(d, (W // 2, y), "Youth Competency", PIX(46), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, y + 64), "GRAPH", PIX(30), mix(INK, YELLOW, k), "mm")
    d.rectangle([W // 2 - 260, y + 96, W // 2 - 260 + int(520 * prog(t, 0.5, 0.6)), y + 102], fill=RED)
    text(d, (W // 2, y + 156), typed("What should I learn next?", t, 0.9, 40), VT(46), YELLOW, "mm")
    text(d, (W // 2, y + 204), "Bridging the gap between education and employability", VT(32), mix(INK, CREAM, prog(t, 1.8, 0.4)), "mm")
    chips(d, ["MongoDB", "Express", "React", "Node.js"], y + 260, t, 2.4, size=32, filled=True, colors=[MINT, CREAM, SKY, BLUSH])

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("A flat list of skills hides two things.", t, 0.2, 50), VT(44), CREAM)
    k = prog(t, 0.8, 0.4)
    if k > 0:
        box(d, 64, 200, 552, 230, fill=mix(INK, FRAME, k), outline=mix(INK, CREAM, k))
        text(d, (88, 236), "A checklist", PIX(16), mix(INK, NOTE, k))
        for i in range(4):
            yy = 280 + i * 36
            d.rectangle([88, yy, 108, yy + 20], outline=mix(INK, NOTE, k), width=2)
            d.rectangle([124, yy + 6, 124 + [300, 220, 260, 180][i], yy + 14], fill=mix(INK, GREY, k))
    for i, (q, col) in enumerate([("Which skills depend on which?", SKY), ("How close am I to the role?", MINT)]):
        kk = prog(t, 1.6 + i * 0.6, 0.4)
        if kk <= 0: continue
        y = 200 + i * 125
        box(d, 648, y, 568, 105, fill=mix(INK, CREAM, kk), outline=INK)
        d.rectangle([668, y + 38, 696, y + 66], fill=col, outline=INK, width=2)
        text(d, (712, y + 52), q, VT(34), INK, "lm")
    text(d, (64, 520), typed("Mapping skills to a target role as a dependency graph", t, 3.0, 55), VT(36), YELLOW)
    text(d, (64, 566), typed("makes both visible.", t, 3.9, 55), VT(36), YELLOW)

# Placeholder graph: (label, x, y, colour). Edges point from prerequisite to dependant.
NODES = {"A": ("Skill A", 170, 250, SKY), "B": ("Skill B", 170, 450, SKY), "C": ("Skill C", 480, 230, MINT),
         "D": ("Skill D", 480, 430, MINT), "E": ("Skill E", 800, 330, YELLOW), "R": ("Target role", 1100, 330, BLUSH)}
EDGES = [("A", "C"), ("A", "D"), ("B", "D"), ("C", "E"), ("D", "E"), ("E", "R")]
ORDER = ["A", "B", "C", "D", "E", "R"]  # a topological order

def s_graph(d, t):
    header(d, TITLE, "THE SKILL GRAPH", t)
    text(d, (64, 120), "Skills as a DAG; a topological sort gives the path", VT(38), YELLOW)
    ke = prog(t, 0.6, 0.8)
    for a, b in EDGES:
        _, x1, y1, _ = NODES[a]; _, x2, y2, _ = NODES[b]
        x1 += 90; x2 -= 90
        xe = int(x1 + (x2 - x1) * ke); ye = int(y1 + (y2 - y1) * ke)
        if ke > 0: d.line([x1, y1, xe, ye], fill=RED, width=3)
        if ke >= 1: d.polygon([(x2, y2), (x2 - 12, y2 - 7), (x2 - 12, y2 + 7)], fill=RED)
    for i, key in enumerate(ORDER):
        label, x, y, col = NODES[key]
        k = prog(t, 0.2 + i * 0.12, 0.3)
        if k <= 0: continue
        box(d, x - 90, y - 32, 180, 64, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        text(d, (x, y), label, VT(30), mix(INK, CREAM, k), "mm")
        kn = prog(t, 2.4 + i * 0.45, 0.3)
        if kn > 0:
            d.rectangle([x - 90, y - 32, x + 90, y + 32], outline=col, width=4)
            bx, by = x - 104, y - 46
            d.rectangle([bx, by, bx + 30, by + 30], fill=col, outline=INK, width=2)
            text(d, (bx + 15, by + 15), str(i + 1), PIX(14), INK, "mm")
    text(d, (64, 560), typed("Prerequisites always come before the skills that need them.", t, 5.2, 55), VT(32), MINT)
    text(d, (64, 640), "Illustration with placeholder skills · drawn in the app with React Flow and Dagre.js", VT(26), NOTE)

def s_ready(d, t):
    header(d, TITLE, "READINESS", t)
    text(d, (64, 120), "A live readiness % for your target role", VT(40), YELLOW)
    have = sum(1 for i in range(5) if t > 0.6 + i * 0.55)
    for i in range(5):
        x = 64 + i * 232; y = 190
        on = i < have
        box(d, x, y, 212, 70, fill=CREAM if on else FRAME, outline=INK if on else GREY)
        text(d, (x + 106, y + 35), f"Skill {'ABCDE'[i]}" + ("  ✓" if False else ""), VT(30), INK if on else NOTE, "mm")
    x0, y0, full = 64, 300, W - 128
    d.rectangle([x0, y0, x0 + full, y0 + 50], fill=PANEL)
    d.rectangle([x0, y0, x0 + int(full * have / 5), y0 + 50], fill=MINT)
    text(d, (64, 390), "Grows as you acquire the skills the role needs (example)", VT(30), NOTE)
    k = prog(t, 3.4, 0.4)
    if k > 0:
        box(d, 64, 450, W - 128, 120, fill=mix(INK, FRAME, k), outline=mix(INK, SKY, k))
        d.rectangle([88, 478, 116, 506], fill=mix(INK, SKY, k))
        text(d, (134, 492), "Smart recommendations", PIX(16), mix(INK, CREAM, k), "lm")
        text(d, (88, 540), "learning resources suggested from each user's skill gaps", VT(32), mix(INK, SKY, k), "lm")

TESTS = [("Numerical", SKY), ("Verbal", MINT), ("Abstract", YELLOW), ("and more", BLUSH)]

def s_more(d, t):
    header(d, TITLE, "ALSO INSIDE", t)
    text(d, (64, 120), "A psychometric test suite for cognitive aptitude", VT(40), YELLOW)
    chips(d, [a for a, _ in TESTS], 180, t, 0.4, size=34, center=False, filled=True, colors=[c for _, c in TESTS])
    text(d, (64, 270), typed("with immediate graphical feedback on the dashboard", t, 1.2, 55), VT(32), CREAM)
    ITEMS = [("Dashboard", "aptitude scores, skill progress, career insights", CREAM),
             ("Sign-in", "JWT, bcrypt password hashing and email OTP", SKY)]
    for i, (a, b, col) in enumerate(ITEMS):
        k = prog(t, 2.0 + i * 0.6, 0.4)
        if k <= 0: continue
        y = 340 + i * 120
        box(d, 64, y, W - 128, 96, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        d.rectangle([88, y + 34, 116, y + 62], fill=mix(INK, col, k))
        text(d, (136, y + 48), a, PIX(16), mix(INK, CREAM, k), "lm")
        text(d, (420, y + 48), b, VT(32), mix(INK, col, k), "lm")

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 180), "Youth Competency Graph", PIX(38), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 250), "React · Redux Toolkit · React Flow · Express · MongoDB", VT(34), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 900; x = W // 2 - bw // 2
        box(d, x, 320, bw, 70, fill=mix(INK, CREAM, kb), outline=INK)
        text(d, (W // 2, 355), "github.com/simran-kalkeri/Youth-Competency-Graph", VT(34), INK, "mm")
    text(d, (W // 2, 460), "A team project that included Simran", VT(32), mix(INK, MINT, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 530), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.0, s_problem), (9.0, 17.0, s_graph), (17.0, 22.5, s_ready), (22.5, 27.0, s_more), (27.0, 30.0, s_end)])
