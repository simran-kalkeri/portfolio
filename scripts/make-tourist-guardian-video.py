# 30-second TouristGuardian explainer. Facts come from knowledge/tourist-guardian.md.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-tourist-guardian-video.py out.mp4  |  --frames dir
import math
import random
from video_kit import *
set_tone("Software")  # cream, like the Software pages

TITLE = "TouristGuardian"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(190 - 30 * (1 - k))
    text(d, (W // 2, y), "TouristGuardian", PIX(52), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 300, y + 50, W // 2 - 300 + int(600 * prog(t, 0.5, 0.6)), y + 56], fill=RED)
    text(d, (W // 2, y + 112), typed("Raises the alarm when someone doesn't come back", t, 0.9, 40), VT(44), YELLOW, "mm")
    text(d, (W // 2, y + 160), "First built by a team for Smart India Hackathon 2025", VT(32), mix(INK, CREAM, prog(t, 1.9, 0.4)), "mm")
    chips(d, ["React", "React Native", "LightGBM", "Solidity"], y + 220, t, 2.4, size=32, filled=True, colors=[SKY, MINT, YELLOW, BLUSH])

WRONG = [("Gets lost", SKY), ("Gets hurt", MINT), ("Is taken away", YELLOW), ("Goes quiet", BLUSH)]

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("Out in the hills, a traveller...", t, 0.1, 55), VT(42), CREAM)
    for i, (a, col) in enumerate(WRONG):
        k = prog(t, 0.6 + i * 0.3, 0.35)
        if k <= 0: continue
        x = 64 + i * 291; y = 200
        box(d, x, y, 272, 110, fill=mix(INK, CREAM, k), outline=INK)
        d.rectangle([x + 20, y + 41, x + 48, y + 69], fill=col, outline=INK, width=2)
        text(d, (x + 64, y + 55), a, VT(32), INK, "lm")
    k = prog(t, 2.0, 0.4)
    if k > 0:
        box(d, 64, 390, W - 128, 110, fill=mix(INK, FRAME, k), outline=mix(INK, CREAM, k))
        text(d, (W // 2, 428), "Who would notice?", VT(40), mix(INK, YELLOW, k), "mm")
        text(d, (W // 2, 468), "TouristGuardian follows the trip and compares it with the plan.", VT(36), mix(INK, CREAM, k), "mm")
    text(d, (64, 590), typed("Set in North-East India: Tawang, Majuli, Kohima, Gangtok", t, 2.5, 60), VT(30), MINT)

PLAN = [(110, 560), (240, 500), (360, 450), (500, 400), (640, 300), (735, 235)]
WALK = [(110, 560), (240, 500), (360, 450), (450, 470), (520, 530), (600, 555)]
ZONE = (330, 460, 62)

def _along(path, p):
    segs = [math.dist(path[i], path[i + 1]) for i in range(len(path) - 1)]
    s = p * sum(segs)
    for i, L in enumerate(segs):
        if s <= L:
            f = s / L; (x1, y1), (x2, y2) = path[i], path[i + 1]
            return x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
        s -= L
    return path[-1]

def s_map(d, t):
    header(d, TITLE, "1  FOLLOW", t)
    text(d, (64, 120), "The phone shares its position once a minute", VT(40), YELLOW)
    d.rectangle([64, 180, 780, 610], fill=PANEL, outline=GREY, width=2)
    for gx in range(64, 780, 60): d.line([gx, 180, gx, 610], fill=FRAME)
    for gy in range(180, 610, 60): d.line([64, gy, 780, gy], fill=FRAME)
    for q in range(0, 60, 2):  # the planned route, dashed
        d.line([_along(PLAN, q / 60), _along(PLAN, (q + 1) / 60)], fill=NOTE, width=3)
    for n, (px, py) in (("start", PLAN[0]), ("planned stop", PLAN[-1])):
        d.rectangle([px - 6, py - 6, px + 6, py + 6], fill=CREAM)
        text(d, (px if n == "start" else px - 14, py + (24 if n == "start" else -22)), n, VT(24), CREAM, "mm" if n == "start" else "rm")
    cx, cy, r = ZONE
    p = min(1, max(0, t - 0.2) / 3.4)
    x, y = _along(WALK, p)
    inside = math.dist((x, y), (cx, cy)) < r
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RED if not inside or int(t * 4) % 2 == 0 else CREAM, width=4)
    text(d, (cx, cy - r - 16), "risk zone", VT(26), BLUSH, "mm")
    d.line([_along(WALK, q / 60 * p) for q in range(61)], fill=MINT, width=4)
    d.rectangle([x - 10, y - 10, x + 10, y + 10], fill=YELLOW, outline=INK, width=2)
    side = [("Enters a risk zone", "phone and control room warned", SKY, p > 0.32), ("Leaves the route", "further off every minute", YELLOW, p > 0.72),
            ("ALARM", "with the reason, in words", RED, t > 3.9)]
    for i, (a, b, col, on) in enumerate(side):
        if not on: continue
        yy = 190 + i * 142
        hot = col == RED
        box(d, 820, yy, 396, 116, fill=CREAM if hot else FRAME, outline=INK if hot else col)
        text(d, (844, yy + 38), a, PIX(17), RED if hot else col, "lm")
        text(d, (844, yy + 80), b, VT(30), INK if hot else CREAM, "lm")
    text(d, (64, 644), "An example trip", VT(26), NOTE)

def _dots(d, x0, y0, share, on, col):
    # one square for every 10 simulated travellers
    rnd = random.Random(7); order = list(range(60)); rnd.shuffle(order)
    lit = set(order[:round(share * 60 * on)])
    for i in range(60):
        x = x0 + i % 20 * 25; y = y0 + i // 20 * 25
        d.rectangle([x, y, x + 17, y + 17], fill=col if i in lit else FRAME)

def s_detector(d, t):
    header(d, TITLE, "2  NOTICE", t)
    text(d, (64, 120), "600 simulated travellers in trouble. Who was noticed?", VT(40), YELLOW)
    rows = [("Trained detector", 561, "24 min", MINT), ("Fixed limits", 470, "55 min", BLUSH)]
    for i, (name, n, wait, col) in enumerate(rows):
        x = 64 + i * 590
        box(d, x, 180, 562, 270, fill=PANEL, outline=col)
        text(d, (x + 26, 214), name, PIX(16), col, "lm")
        on = prog(t, 0.4 + i * 0.3, 1.5)
        _dots(d, x + 28, 244, n / 600, on, col)
        text(d, (x + 26, 366), f"{round(n * on)} of 600", PIX(24), CREAM, "lm")
        if t > 2.0: text(d, (x + 26, 416), f"typically within {wait}", VT(32), CREAM, "lm")
    k = prog(t, 2.8, 0.4)
    if k > 0:
        box(d, 64, 482, W - 128, 78, fill=CREAM, outline=INK)
        text(d, (W // 2, 521), "False alarms on 600 calm trips:  24, not 388", VT(38), INK, "mm")
    text(d, (64, 600), "Tested in places the model had never seen. Computer-made trips, not real ones.", VT(28), NOTE)

def s_sos(d, t):
    header(d, TITLE, "3  GET HELP", t)
    text(d, (64, 120), "No signal? The SOS waits, then goes first", VT(40), YELLOW)
    back = t > 2.0
    box(d, 110, 190, 210, 340, fill=PANEL, outline=CREAM)
    d.ellipse([145, 270, 285, 410], fill=RED, outline=CREAM, width=4)
    text(d, (215, 340), "SOS", PIX(26), CREAM, "mm")
    text(d, (215, 226), "signal" if back else "no signal", VT(28), MINT if back else GREY, "mm")
    text(d, (215, 470), "sent" if t > 2.9 else "kept safe", VT(30), CREAM, "mm")
    for i in range(4): d.rectangle([590 + i * 22, 420 - i * 28, 604 + i * 22, 440], fill=MINT if back else FRAME)
    text(d, (630, 480), "phone mast", VT(28), NOTE, "mm")
    d.line([350, 360, 560, 360], fill=FRAME, width=3); d.line([710, 360, 870, 360], fill=FRAME, width=3)
    if back:
        px = 350 + min(1, (t - 2.0) / 0.9) * 520
        if t < 2.9: d.rectangle([px - 14, 346, px + 14, 374], fill=RED, outline=CREAM, width=3)
    box(d, 890, 190, 300, 340, fill=PANEL, outline=CREAM)
    text(d, (1040, 226), "control room", VT(30), CREAM, "mm")
    if t > 2.9:
        box(d, 912, 260, 256, 110, fill=RED if int(t * 4) % 2 else CREAM, outline=INK, shadow=False)
        text(d, (1040, 298), "SOS", PIX(24), CREAM if int(t * 4) % 2 else RED, "mm")
        text(d, (1040, 340), "on top of the list", VT(28), CREAM if int(t * 4) % 2 else INK, "mm")
        text(d, (1040, 420), "last position", VT(28), CREAM, "mm")
        text(d, (1040, 456), "nearest police station", VT(28), CREAM, "mm")
    text(d, (64, 600), typed("A phone app for Android, iOS and the web, in eight languages", t, 0.5, 60), VT(30), MINT)

def s_chain(d, t):
    header(d, TITLE, "4  KEEP IT HONEST", t)
    text(d, (64, 120), "Nobody can quietly rewrite a report", VT(40), YELLOW)
    edited = t > 1.7
    box(d, 64, 190, 540, 220, fill=CREAM, outline=INK)
    text(d, (92, 228), "Example report", PIX(15), INK, "lm")
    text(d, (92, 282), "Found two kilometres", VT(34), INK, "lm")
    text(d, (92, 322), "below the pass.", VT(34), INK, "lm")
    text(d, (92, 372), "Not hurt." if edited else "Cold, not hurt.", VT(34), RED if edited else INK, "lm")
    if t > 0.7:
        box(d, 676, 190, 540, 220, fill=PANEL, outline=RED if edited else MINT)
        text(d, (704, 228), "Fingerprint on a blockchain", VT(32), CREAM, "lm")
        cells = random.Random(3 if edited else 5)
        for i in range(48):
            x = 704 + i % 16 * 30; y = 262 + i // 16 * 26
            d.rectangle([x, y, x + 22, y + 18], fill=(RED if edited else MINT) if cells.random() > .5 else FRAME)
        text(d, (704, 376), "does not match any more" if edited else "matches", PIX(17), BLUSH if edited else MINT, "lm")
    k = prog(t, 2.3, 0.4)
    if k > 0:
        box(d, 64, 450, W - 128, 110, fill=FRAME, outline=CREAM)
        text(d, (W // 2, 486), "No names, ID numbers or positions go on the chain.", VT(34), CREAM, "mm")
        text(d, (W // 2, 526), "When the trip ends, the track and emergency contact are deleted.", VT(34), CREAM, "mm")

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 170), "TouristGuardian", PIX(44), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 240), "Try it: help find somebody who is lost", VT(36), mix(INK, YELLOW, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.7, 0.5)
    if kb > 0:
        bw = 820; x = W // 2 - bw // 2
        box(d, x, 300, bw, 70, fill=CREAM, outline=INK)
        text(d, (W // 2, 335), "simran-kalkeri.github.io/tourist-guardian", VT(36), INK, "mm")
        text(d, (W // 2, 405), "github.com/simran-kalkeri/tourist-guardian", VT(30), NOTE, "mm")
    text(d, (W // 2, 480), "Our team qualified in Smart India Hackathon 2025", VT(32), mix(INK, MINT, prog(t, 1.0, 0.5)), "mm")
    text(d, (W // 2, 550), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.2, 0.5)), "mm")

main([(0.0, 3.8, s_title), (3.8, 8.0, s_problem), (8.0, 13.2, s_map), (13.2, 18.4, s_detector),
      (18.4, 22.9, s_sos), (22.9, 27.0, s_chain), (27.0, 30.0, s_end)])
