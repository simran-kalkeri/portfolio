# 30-second TouristGuardian explainer. Facts come from knowledge/tourist-guardian.md.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-tourist-guardian-video.py out.mp4  |  --frames dir
import math
from video_kit import *
set_tone("Software")  # cream, like the Software pages

TITLE = "TouristGuardian"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(190 - 30 * (1 - k))
    text(d, (W // 2, y), "TouristGuardian", PIX(52), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 300, y + 50, W // 2 - 300 + int(600 * prog(t, 0.5, 0.6)), y + 56], fill=RED)
    text(d, (W // 2, y + 112), typed("Keeping tourists safe in remote places", t, 0.9, 40), VT(44), YELLOW, "mm")
    text(d, (W // 2, y + 160), "Smart India Hackathon 2025 · tourism theme", VT(32), mix(INK, CREAM, prog(t, 1.9, 0.4)), "mm")
    chips(d, ["React", "React Native", "Solidity", "FastAPI"], y + 220, t, 2.4, size=32, filled=True, colors=[SKY, MINT, YELLOW, BLUSH])

LACK = [("A verified identity", SKY), ("A last known location", MINT), ("A fast way to get help", YELLOW)]

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("When a tourist goes missing, authorities often lack:", t, 0.2, 55), VT(42), CREAM)
    for i, (a, col) in enumerate(LACK):
        k = prog(t, 0.9 + i * 0.4, 0.35)
        if k <= 0: continue
        x = 64 + i * 390; y = 200
        box(d, x, y, 368, 110, fill=mix(INK, CREAM, k), outline=INK)
        d.rectangle([x + 20, y + 41, x + 48, y + 69], fill=col, outline=INK, width=2)
        text(d, (x + 64, y + 55), a, VT(30), INK, "lm")
    k = prog(t, 2.6, 0.4)
    if k > 0:
        box(d, 64, 380, W - 128, 110, fill=mix(INK, FRAME, k), outline=mix(INK, CREAM, k))
        text(d, (W // 2, 418), "One system for identity, live location,", VT(38), mix(INK, CREAM, k), "mm")
        text(d, (W // 2, 458), "risk zones, SOS and incident reports", VT(38), mix(INK, CREAM, k), "mm")
    text(d, (64, 580), typed("Seed locations in Northeast India: Kaziranga, Tawang, Kohima", t, 3.4, 55), VT(30), MINT)

STEPS = [("Register", ("trip details +", "face verification"), SKY), ("Hash", ("ID number and contact", "as SHA-256"), MINT),
         ("On-chain ID", ("TouristRegistry contract", "on a local Ganache chain"), YELLOW)]

def s_identity(d, t):
    header(d, TITLE, "1  IDENTITY", t)
    text(d, (64, 120), "Every tourist gets a tamper-evident on-chain ID", VT(40), YELLOW)
    for i, (a, b, col) in enumerate(STEPS):
        k = prog(t, 0.4 + i * 0.7, 0.4)
        if k <= 0: continue
        x = 64 + i * 400; y = 210
        box(d, x, y, 352, 170, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        d.rectangle([x + 3, y + 3, x + 349, y + 14], fill=mix(INK, col, k))
        text(d, (x + 24, y + 58), a, PIX(18), mix(INK, col, k), "lm")
        text(d, (x + 24, y + 108), b[0], VT(29), mix(INK, CREAM, k), "lm")
        text(d, (x + 24, y + 140), b[1], VT(29), mix(INK, CREAM, k), "lm")
        if i < 2 and k >= 1:
            d.polygon([(x + 364, y + 75), (x + 388, y + 85), (x + 364, y + 95)], fill=RED)
    k = prog(t, 2.8, 0.4)
    if k > 0:
        box(d, 64, 440, W - 128, 90, fill=mix(INK, CREAM, k), outline=INK)
        text(d, (W // 2, 485), "Only hashes go on chain. Locations and alerts stay in MongoDB.", VT(34), INK, "mm")
    text(d, (64, 600), typed("Registration is refused without face verification.", t, 3.4, 55), VT(30), NOTE)

PATH = [(110, 540), (220, 470), (330, 500), (430, 400), (540, 360), (640, 260), (720, 230)]
ZONE = (560, 330, 70)

def _along(p):
    segs = [math.dist(PATH[i], PATH[i + 1]) for i in range(len(PATH) - 1)]
    s = p * sum(segs)
    for i, L in enumerate(segs):
        if s <= L:
            f = s / L; (x1, y1), (x2, y2) = PATH[i], PATH[i + 1]
            return x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
        s -= L
    return PATH[-1]

ANOM = [("GPS dropouts", SKY), ("Long inactivity", MINT), ("Route deviation", YELLOW), ("Speed anomalies", BLUSH)]

def s_map(d, t):
    header(d, TITLE, "2  LIVE MAP", t)
    text(d, (64, 120), "Location every 5 seconds, checked against risk zones", VT(38), YELLOW)
    d.rectangle([64, 180, 780, 600], fill=PANEL, outline=GREY, width=2)
    for gx in range(64, 780, 60): d.line([gx, 180, gx, 600], fill=FRAME)
    for gy in range(180, 600, 60): d.line([64, gy, 780, gy], fill=FRAME)
    cx, cy, r = ZONE
    p = prog(t, 0.3, 5.0)
    x, y = _along(p)
    inside = math.dist((x, y), (cx, cy)) < r
    zc = RED if inside and int(t * 4) % 2 == 0 else mix(PANEL, RED, 0.55)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=zc, width=4)
    text(d, (cx, cy - r - 16), "high-risk zone", VT(24), RED, "mm")
    pts = [_along(q / 40 * p) for q in range(41)]
    d.line(pts, fill=MINT, width=3)
    for q in range(0, int(p * 6) + 1):
        px, py = _along(min(q / 6, p)); d.rectangle([px - 4, py - 4, px + 4, py + 4], fill=SKY)
    d.rectangle([x - 9, y - 9, x + 9, y + 9], fill=CREAM, outline=INK, width=2)
    if inside or p > 0.75:
        box(d, 420, 520, 340, 60, fill=YELLOW, outline=INK)
        text(d, (590, 550), "Geofence alert!", PIX(16), INK, "mm")
    text(d, (820, 200), "An anomaly detector flags:", VT(30), CREAM)
    for i, (a, col) in enumerate(ANOM):
        k = prog(t, 1.0 + i * 0.4, 0.3)
        if k <= 0: continue
        yy = 250 + i * 64
        box(d, 820, yy, 396, 48, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        d.rectangle([836, yy + 14, 856, yy + 34], fill=mix(INK, col, k))
        text(d, (872, yy + 24), a, VT(30), mix(INK, CREAM, k), "lm")
    text(d, (64, 640), "Movement comes from an IoT simulation; the mobile app can send locations too.", VT(26), NOTE)

def s_sos(d, t):
    header(d, TITLE, "3  SOS", t)
    text(d, (64, 120), "Raise an SOS three ways", VT(40), YELLOW)
    chips(d, ["From the app", "Through the API", "By voice"], 180, t, 0.3, size=34, center=False, filled=True, colors=[SKY, MINT, BLUSH])
    for i, w in enumerate(["“help”", "“emergency”", "“police”"]):
        k = prog(t, 1.0 + i * 0.3, 0.3)
        if k <= 0: continue
        x = 64 + i * 230
        box(d, x, 260, 200, 56, fill=mix(INK, FRAME, k), outline=mix(INK, BLUSH, k))
        text(d, (x + 100, 288), w, VT(32), mix(INK, BLUSH, k), "mm")
    k = prog(t, 2.0, 0.4)
    if k > 0:
        box(d, 64, 370, W - 128, 90, fill=mix(INK, CREAM, k), outline=INK)
        text(d, (W // 2, 415), "Alerts reach admin and police dashboards live, over WebSockets", VT(34), INK, "mm")
    k = prog(t, 2.8, 0.4)
    if k > 0:
        box(d, 64, 490, W - 128, 80, fill=mix(INK, FRAME, k), outline=mix(INK, YELLOW, k))
        text(d, (88, 530), "Police track electronic FIRs, from pending to closed", VT(32), mix(INK, YELLOW, k), "lm")

def s_ml(d, t):
    header(d, TITLE, "4  SAFETY SCORE", t)
    text(d, (64, 120), "A small ML service scores safety from 0 to 100", VT(40), YELLOW)
    stats = [("0.936", "R² on the test set", MINT), ("5.03", "RMSE", SKY), ("4.00", "MAE", BLUSH)]
    for i, (big, lab, col) in enumerate(stats):
        k = prog(t, 0.3 + i * 0.3, 0.4)
        if k <= 0: continue
        x = 64 + i * 390
        box(d, x, 190, 368, 140, fill=mix(INK, CREAM, k) if i == 0 else mix(INK, FRAME, k), outline=INK if i == 0 else mix(INK, col, k))
        text(d, (x + 26, 240), big, PIX(30), INK if i == 0 else mix(INK, col, k), "lm")
        text(d, (x + 26, 296), lab, VT(30), FRAME if i == 0 else mix(INK, CREAM, k), "lm")
    text(d, (64, 380), "LightGBM, on synthetic data", VT(30), NOTE)
    text(d, (64, 460), typed("Also in Hindi, Tamil, Punjabi, Telugu, Kannada and Assamese", t, 0.8, 70), VT(30), MINT)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 180), "TouristGuardian", PIX(44), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 250), "React · React Native · Express · MongoDB · Solidity · FastAPI", VT(32), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 820; x = W // 2 - bw // 2
        box(d, x, 320, bw, 70, fill=mix(INK, CREAM, kb), outline=INK)
        text(d, (W // 2, 355), "github.com/simran-kalkeri/tourist-guardian", VT(36), INK, "mm")
    text(d, (W // 2, 460), "A team project · the team qualified in SIH 2025", VT(32), mix(INK, MINT, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 530), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.0, s_problem), (9.0, 14.0, s_identity), (14.0, 20.5, s_map),
      (20.5, 24.5, s_sos), (24.5, 27.0, s_ml), (27.0, 30.0, s_end)])
