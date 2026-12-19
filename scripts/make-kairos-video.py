# 30-second Kairos explainer. Facts come from knowledge/kairos.md; the week is the sample week on the
# Kairos site (site/assets/data.js in the kairos repository), planned by the real engine.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-kairos-video.py out.mp4  |  --frames dir
import random
from video_kit import *
set_tone("Software")  # cream, like the Software pages

TITLE = "Kairos"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(190 - 30 * (1 - k))
    text(d, (W // 2, y), "Kairos", PIX(64), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 220, y + 52, W // 2 - 220 + int(440 * prog(t, 0.5, 0.6)), y + 58], fill=RED)
    text(d, (W // 2, y + 112), typed("A planner that learns how long your work really takes", t, 0.8, 45), VT(42), YELLOW, "mm")
    text(d, (W // 2, y + 160), "No LLM: statistics and scheduling you can check", VT(32), mix(INK, CREAM, prog(t, 2.0, 0.4)), "mm")
    chips(d, ["React", "Express", "MongoDB", "Docker"], y + 220, t, 2.4, size=32, filled=True, colors=[SKY, CREAM, MINT, BLUSH])

CATS = [("Assignment", 1.43, SKY), ("Coding", 1.25, MINT), ("Reading", 1.20, YELLOW), ("Lab", 1.01, BLUSH)]

def s_learn(d, t):
    header(d, TITLE, "1  LEARN YOUR PACE", t)
    text(d, (64, 120), typed("It times your work and learns how far off you are.", t, 0.2, 50), VT(40), CREAM)
    x0, unit = 300, 520  # 1.00x is 520 px wide
    for i, (name, m, col) in enumerate(CATS):
        k = prog(t, 0.9 + i * 0.35, 0.7)
        y = 196 + i * 72
        text(d, (64, y + 22), name, VT(34), CREAM, "lm")
        d.rectangle([x0, y, x0 + int(unit * m * k), y + 44], fill=col)
        if k > 0.05: text(d, (x0 + int(unit * m * k) + 16, y + 22), f"{m * k:.2f}x", VT(36), col, "lm")
    d.line([x0 + unit, 186, x0 + unit, 470], fill=RED, width=3)
    text(d, (x0 + unit, 486), "your estimate", VT(26), RED, "mm")
    k = prog(t, 2.9, 0.4)
    if k > 0:
        box(d, 64, 530, W - 128, 70, fill=mix(INK, CREAM, k), outline=INK)
        text(d, (W // 2, 565), "Each kind of work gets its own correction.", VT(36), INK, "mm")
    text(d, (64, 640), "Sample student, 28 finished tasks", VT(26), NOTE)

DAYS = ["Wed", "Thu", "Fri", "Sat", "Sun"]
FREE = [(0, 1080, 1260), (1, 1080, 1260), (2, 1080, 1260), (3, 600, 780), (3, 900, 1080), (4, 900, 1080)]
CAT = {"lab": BLUSH, "assignment": SKY, "reading": YELLOW, "coding": MINT, "admin": GREY}
TASK = {29: ("Lab readings", "lab"), 30: ("Lab record", "lab"), 31: ("Outline", "assignment"), 32: ("Mini-project report", "assignment"),
        33: ("Read chapter", "reading"), 34: ("Search filter", "coding"), 35: ("Plan next week", "admin")}
ESTIMATED = [(29, 0, 1080, 1125), (30, 0, 1125, 1185), (31, 0, 1185, 1225), (33, 0, 1225, 1260), (33, 1, 1080, 1095),
             (32, 1, 1095, 1245), (34, 2, 1080, 1170), (35, 2, 1170, 1225)]
LEARNED = [(29, 0, 1080, 1126), (30, 0, 1126, 1187), (33, 0, 1187, 1248), (31, 1, 1080, 1138), (32, 1, 1138, 1260),
           (32, 2, 1080, 1172), (34, 2, 1172, 1260), (34, 3, 600, 625), (35, 3, 625, 686)]
SWITCH = 3.6

def s_week(d, t):
    header(d, TITLE, "2  PLAN THE WEEK", t)
    real = t >= SWITCH
    text(d, (64, 104), "At their real pace" if real else "At their own estimates", VT(42), MINT if real else YELLOW)
    top, bot, left, right = 196, 590, 130, W - 64
    colw = (right - left) // 5
    ypos = lambda m: top + int((m - 600) / (1260 - 600) * (bot - top))
    for h in (10, 12, 14, 16, 18, 20):
        text(d, (left - 14, ypos(h * 60)), f"{h}:00", VT(24), GREY, "rm")
        d.line([left, ypos(h * 60), right, ypos(h * 60)], fill=FRAME)
    for i, name in enumerate(DAYS):
        text(d, (left + i * colw + colw // 2, top - 20), name, VT(30), CREAM, "mm")
    for day, a, b in FREE:
        x = left + day * colw
        d.rectangle([x + 6, ypos(a), x + colw - 6, ypos(b)], fill=PANEL, outline=GREY)
    blocks, t0 = (LEARNED, SWITCH) if real else (ESTIMATED, 0.4)
    for i, (tid, day, a, b) in enumerate(blocks):
        k = prog(t, t0 + i * 0.16, 0.25)
        if k <= 0: continue
        x = left + day * colw; name, cat = TASK[tid]
        y1, y2 = ypos(a), ypos(b)
        d.rectangle([x + 6, y1, x + colw - 6, y2], fill=mix(INK, CAT[cat], k), outline=INK, width=2)
        if y2 - y1 >= 20: text(d, (x + 16, (y1 + y2) // 2), name, VT(24), INK, "lm")
    for day, minute in ((2, 1260),):  # the mini-project report is due Fri 21:00
        x = left + day * colw
        d.line([x + 6, ypos(minute), x + colw - 6, ypos(minute)], fill=RED, width=4)
        text(d, (x + colw // 2, ypos(minute) + 16), "report due 21:00", VT(24), RED, "mm")
    if real: msg, col, st = "10 h 14 min of work. Runs until Saturday 11:26.", MINT, SWITCH + 1.5
    else: msg, col, st = "8 h 10 min of work. All done by Friday 20:25.", YELLOW, 1.5
    text(d, (64, 636), typed(msg, t, st, 50), VT(36), col)
    text(d, (right, 644), "Sample week", VT(24), NOTE, "ra")

_rng = random.Random(7)
# 2,000 simulated weeks as a grid: 8.8% (176 runs) miss the deadline, as the engine reports for this task.
_late = set(_rng.sample(range(2000), 176))
COLS = 80

def s_risk(d, t):
    header(d, TITLE, "3  PLAY IT 2,000 TIMES", t)
    text(d, (64, 110), "Will the mini-project report make its deadline?", VT(40), YELLOW)
    n = int(2000 * prog(t, 0.3, 1.8))
    for i in range(n):
        x = 64 + (i % COLS) * 9; y = 180 + (i // COLS) * 15
        d.rectangle([x, y, x + 6, y + 10], fill=RED if i in _late else MINT)
    text(d, (64, 572), "Each mark is one simulated week", VT(26), NOTE)
    for i, (big, small, col) in enumerate([("9%", "of weeks miss the deadline", RED), ("Fri 20:53", "done by then in 9 of 10 runs", MINT), ("Fri 21:00", "the deadline", CREAM)]):
        k = prog(t, 1.5 + i * 0.4, 0.35)
        if k <= 0: continue
        y = 180 + i * 128
        box(d, 820, y, 396, 106, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        text(d, (842, y + 36), big, PIX(22), mix(INK, CREAM, k), "lm")
        text(d, (842, y + 78), small, VT(29), mix(INK, CREAM if col == RED else col, k), "lm")
    text(d, (64, 630), typed("A warning while there is still time to act.", t, 2.4, 50), VT(34), CREAM)

ROWS = [("Deadline order alone", 91.9, GREY), ("Kairos, with local search", 99.7, MINT)]
ROWS2 = [("Raw estimates", 30.6, GREY), ("Kairos", 42.2, SKY)]

def _bars(d, t, y, rows, st):
    for i, (name, v, col) in enumerate(rows):
        k = prog(t, st + i * 0.3, 0.8); yy = y + i * 50
        text(d, (64, yy + 17), name, VT(30), CREAM, "lm")
        d.rectangle([420, yy, 1080, yy + 34], fill=PANEL)
        d.rectangle([420, yy, 420 + int(660 * v / 100 * k), yy + 34], fill=col)
        text(d, (1100, yy + 17), f"{v * k:.1f}%", VT(32), CREAM, "lm")

def s_results(d, t):
    header(d, TITLE, "CHECKED", t)
    text(d, (64, 110), "Plans that match the best possible order", VT(38), YELLOW)
    _bars(d, t, 168, ROWS, 0.4)
    text(d, (64, 278), "Against brute force on 297 random cases, no minimum block", VT(26), NOTE)
    text(d, (64, 336), "Predictions within 25% of the real time", VT(38), YELLOW)
    _bars(d, t, 394, ROWS2, 1.6)
    text(d, (64, 504), "18,000 predictions on simulated users, not real people", VT(26), NOTE)
    k = prog(t, 3.0, 0.4)
    if k > 0:
        box(d, 64, 556, W - 128, 76, fill=mix(INK, CREAM, k), outline=INK)
        text(d, (W // 2, 594), "79 tests, and CI re-checks the results on every change", VT(36), INK, "mm")

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 180), "Kairos", PIX(52), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 250), "Plan the week at the pace you actually work", VT(38), mix(INK, YELLOW, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 800; x = W // 2 - bw // 2
        box(d, x, 320, bw, 76, fill=mix(INK, CREAM, kb), outline=INK)
        text(d, (W // 2, 358), "simran-kalkeri.github.io/kairos/app", VT(40), INK, "mm")
    text(d, (W // 2, 450), "Try the live demo in your browser", VT(32), mix(INK, MINT, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 520), "Built by Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.0, s_learn), (9.0, 17.0, s_week), (17.0, 21.5, s_risk), (21.5, 27.0, s_results), (27.0, 30.0, s_end)])
