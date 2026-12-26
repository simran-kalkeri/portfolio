# 30-second Smart Helmet System explainer. Facts and results come from the README of the smart-helmet-system repository (checked 2026-12-21).
# The sensor trace in the detection scene is a drawn illustration, and is labelled as one.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-smart-helmet-video.py out.mp4  |  --frames dir
import math
from video_kit import *
set_tone("Hardware")  # red: the Hardware page grey would vanish on the dark video background

TITLE = "Smart Helmet System"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(190 - 30 * (1 - k))
    text(d, (W // 2, y), "Smart Helmet", PIX(56), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 280, y + 50, W // 2 - 280 + int(560 * prog(t, 0.5, 0.6)), y + 56], fill=RED)
    text(d, (W // 2, y + 112), typed("Detects a crash. Gets help there fast.", t, 0.9, 40), VT(44), YELLOW, "mm")
    text(d, (W // 2, y + 160), "An IoT course project, from sensor to emergency email", VT(32), mix(INK, CREAM, prog(t, 1.9, 0.4)), "mm")
    chips(d, ["ESP32", "MPU6050", "TFLite Micro", "MQTT"], y + 220, t, 2.4, size=32, filled=True, colors=[RED, SKY, MINT, YELLOW])

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("After a crash, a hurt rider may not be able to call.", t, 0.2, 55), VT(42), CREAM)
    text(d, (64, 180), typed("But bumps, potholes and hard braking look like impacts too.", t, 1.2, 60), VT(34), NOTE)
    for i, (a, b, col) in enumerate([("Too sensitive", "false alarms", YELLOW), ("Too strict", "missed crashes", SKY)]):
        k = prog(t, 2.2 + i * 0.4, 0.35)
        if k <= 0: continue
        x = 64 + i * 584; y = 240
        box(d, x, y, 552, 100, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        text(d, (x + 28, y + 50), a, PIX(18), mix(INK, col, k), "lm")
        text(d, (x + 524, y + 50), "-> " + b, VT(32), mix(INK, CREAM, k), "rm")
    k = prog(t, 3.2, 0.4)
    if k > 0:
        box(d, 64, 400, W - 128, 120, fill=mix(INK, RED, k), outline=INK)
        text(d, (W // 2, 440), "A detector that tells real impacts apart,", VT(38), CREAM, "mm")
        text(d, (W // 2, 484), "plus a 10-second window to cancel.", VT(38), CREAM, "mm")

def _trace(i):
    # Illustrative acceleration trace: riding noise, then one sharp impact.
    base = 0.25 * math.sin(i * 0.35) + 0.15 * math.sin(i * 1.3 + 1)
    return base + (3.2 * math.exp(-((i - 70) / 3.0) ** 2))

def s_detect(d, t):
    header(d, TITLE, "1  ON-DEVICE DETECTION", t)
    text(d, (64, 120), "A tiny neural network runs on the ESP32 itself", VT(38), YELLOW)
    x0, y0, w, h = 64, 180, 700, 260
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=PANEL, outline=GREY, width=2)
    text(d, (x0 + 12, y0 + 18), "MPU6050 · 50 Hz · 2-second window (100 samples)", VT(24), NOTE)
    n = int(100 * prog(t, 0.3, 2.6))
    pts = [(x0 + 10 + i * (w - 20) / 99, y0 + h - 60 - _trace(i) * 45) for i in range(max(n, 2))]
    d.line(pts, fill=SKY, width=3)
    if n > 72:
        px, py = pts[70]
        d.rectangle([px - 22, y0 + 40, px + 22, y0 + h - 20], outline=RED, width=3)
        text(d, (px, y0 + h - 8), "impact", VT(22), RED, "mm")
    text(d, (x0, y0 + h + 22), "Illustration: riding noise, then one sharp impact", VT(24), NOTE)
    rules = [("Model runs every 100 ms", SKY), ("Crash probability >= 0.80", YELLOW),
             ("Two times in a row", MINT), ("And a real impact spike", RED)]
    for i, (a, col) in enumerate(rules):
        k = prog(t, 1.2 + i * 0.7, 0.35)
        if k <= 0: continue
        y = 180 + i * 66
        box(d, 800, y, 416, 50, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        d.rectangle([816, y + 15, 836, y + 35], fill=mix(INK, col, k))
        text(d, (852, y + 25), a, VT(30), mix(INK, CREAM, k), "lm")
    text(d, (64, 520), typed("If the model can't load, a threshold detector takes over.", t, 3.4, 60), VT(30), MINT)
    text(d, (64, 570), typed("The model is about 16 KB, converted to float32 so TFLite Micro can run it.", t, 4.2, 80), VT(28), NOTE)

def s_cancel(d, t):
    header(d, TITLE, "2  THE CANCEL WINDOW", t)
    text(d, (64, 120), "The rider stays in control", VT(40), YELLOW)
    cx, cy, r = 250, 360, 130
    left = max(0.0, 10 - t * 2.2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=FRAME, width=16)
    if left > 0:
        d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * left / 10, fill=RED, width=16)
    text(d, (cx, cy - 10), f"{math.ceil(left)}" if left > 0 else "0", PIX(48), CREAM, "mm")
    text(d, (cx, cy + 50), "seconds to cancel", VT(26), NOTE, "mm")
    on = int(t * 4) % 2 == 0
    d.rectangle([cx - 14, cy - r - 52, cx + 14, cy - r - 24], fill=RED if on else FRAME, outline=INK, width=2)
    text(d, (cx + 26, cy - r - 38), "LED on · PENDING", VT(24), RED, "lm")
    paths = [("Button pressed", "CRASH_CANCELLED · logged as low severity", MINT, 0.6),
             ("Nobody cancels", "CRASH_CONFIRMED · high severity", RED, 1.4),
             ("Emergency email", "with the phone's GPS location", YELLOW, 2.2)]
    for i, (a, b, col, st) in enumerate(paths):
        k = prog(t, st, 0.4)
        if k <= 0: continue
        y = 200 + i * 130
        box(d, 470, y, 746, 104, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        d.rectangle([490, y + 22, 518, y + 50], fill=mix(INK, col, k))
        text(d, (536, y + 36), a, PIX(16), mix(INK, CREAM, k), "lm")
        text(d, (490, y + 76), b, VT(30), mix(INK, col, k), "lm")
    text(d, (64, 640), "False alarms stay visible in the log instead of being hidden.", VT(28), NOTE)

PARTS = [("ESP32 helmet", "detects, runs the timer", RED, 240, 240), ("Phone app", "adds GPS, can sense too", SKY, 1040, 240),
         ("Node server", "logs, sends the email", MINT, 240, 540), ("Web dashboard", "alerts, history, map", YELLOW, 1040, 540)]

def s_system(d, t):
    header(d, TITLE, "3  THE WHOLE SYSTEM", t)
    text(d, (64, 120), "Everything talks over one MQTT topic", VT(40), YELLOW)
    for i, (a, b, col, x, y) in enumerate(PARTS):
        k = prog(t, 0.7 + i * 0.4, 0.4)
        if k <= 0: continue
        d.line([x, y, W // 2, 395], fill=mix(INK, col, k), width=3)
        box(d, x - 150, y - 50, 300, 100, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        text(d, (x, y - 16), a, PIX(15), mix(INK, col, k), "mm")
        text(d, (x, y + 22), b, VT(26), mix(INK, CREAM, k), "mm")
    k0 = prog(t, 0.2, 0.4)
    box(d, W // 2 - 200, 340, 400, 110, fill=mix(INK, RED, k0), outline=INK)
    text(d, (W // 2, 378), "MQTT · HiveMQ", PIX(16), CREAM, "mm")
    text(d, (W // 2, 418), "helmet/H001/event", VT(32), CREAM, "mm")
    text(d, (64, 640), "Every event goes to a JSON log; MongoDB is optional, so the demo needs no database.", VT(26), NOTE)

TESTS = [("27 / 27", "crash replays raised an alarm", MINT), ("1 a minute", "false alarms, down from 4.2 with the simple rule", YELLOW),
         ("79 ms", "for each run of the model on the ESP32", SKY), ("0.2 s", "from the helmet's message to the dashboard", RED)]

def s_tests(d, t):
    header(d, TITLE, "4  MEASURED", t)
    text(d, (64, 116), "Tested on recordings the model never trained on", VT(40), YELLOW)
    for i, (a, b, col) in enumerate(TESTS):
        k = prog(t, 0.3 + i * 0.4, 0.4)
        if k <= 0: continue
        y = 184 + i * 102
        box(d, 64, y, W - 128, 82, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        text(d, (92, y + 42), a, PIX(26), mix(INK, col, k), "lm")
        text(d, (430, y + 42), b, VT(36), mix(INK, CREAM, k), "lm")
    text(d, (64, 620), "A lab test: the helmet was hit and shaken by hand. These were not real crashes.", VT(30), NOTE)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 170), "Smart Helmet System", PIX(40), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 230), "ESP32 · TFLite Micro · MQTT · Node.js · Expo · Next.js", VT(34), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 860; x = W // 2 - bw // 2
        box(d, x, 300, bw, 70, fill=mix(INK, RED, kb), outline=INK)
        text(d, (W // 2, 335), "simran-kalkeri.github.io/smart-helmet-system", VT(36), CREAM, "mm")
    text(d, (W // 2, 440), "An IoT course project", VT(32), mix(INK, MINT, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 510), "Built by Simran Kalkeri", PIX(16), mix(INK, YELLOW, prog(t, 1.3, 0.5)), "mm")

main([(0.0, 3.6, s_title), (3.6, 7.8, s_problem), (7.8, 13.8, s_detect), (13.8, 18.8, s_cancel), (18.8, 22.6, s_system), (22.6, 27.2, s_tests), (27.2, 30.0, s_end)])
