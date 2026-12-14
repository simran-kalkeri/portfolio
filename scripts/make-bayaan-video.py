# 30-second Bayaan explainer. Facts come from knowledge/bayaan.md.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-bayaan-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("AI / ML")  # pale pink accents, like the AI / ML pages

TITLE = "Bayaan"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(220 - 30 * (1 - k))
    text(d, (W // 2, y), "Bayaan", PIX(64), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 220, y + 52, W // 2 - 220 + int(440 * prog(t, 0.5, 0.6)), y + 58], fill=RED)
    text(d, (W // 2, y + 110), typed("“Aap boliye. Bayaan hum likhenge.”", t, 0.9, 40), VT(46), ACC(), "mm")
    text(d, (W // 2, y + 160), "You speak. We write the statement.", VT(34), mix(INK, NOTE, prog(t, 1.9, 0.5)), "mm")
    chips(d, ["Kannada", "Hindi", "English", "or a mix"], y + 220, t, 2.3, size=32, filled=True, colors=[SKY, MINT, YELLOW, BLUSH])
    text(d, (W // 2, y + 320), "A voice-first way to file a police complaint", VT(32), mix(INK, GREY, prog(t, 2.9, 0.4)), "mm")

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("Writing a formal police complaint is hard.", t, 0.2, 50), VT(48), CREAM)
    asks = [("What to include?", "the details that matter"), ("Which sections?", "which laws apply"), ("How to phrase it?", "in a language you rarely write")]
    for i, (a, b) in enumerate(asks):
        k = prog(t, 0.7 + i * 0.35, 0.4)
        if k <= 0: continue
        x = 64 + i * 392; y = 230
        box(d, x, y, 360, 140, fill=mix(INK, ACC(), k), outline=INK)
        text(d, (x + 20, y + 24), a, PIX(16), INK)
        text(d, (x + 20, y + 84), b, VT(27), FRAME)
    k = prog(t, 2.2, 0.4)
    if k > 0:
        box(d, 64, 440, W - 128, 110, fill=mix(INK, PANEL, k), outline=mix(INK, CREAM, k))
        text(d, (W // 2, 478), "With Bayaan you just talk.", VT(44), mix(INK, CREAM, k), "mm")
        text(d, (W // 2, 520), "It asks a few short spoken questions and writes the complaint.", VT(32), mix(INK, NOTE, k), "mm")
    text(d, (64, 620), typed("No language picker: it hears which language you speak.", t, 3.2, 55), VT(32), MINT)

STAGES = [(0.0, "You speak", "transcribed at each pause, while you talk"),
          (0.8, "Instant “okay”", "language voted; Sari / Theek hai / Okay"),
          (1.6, "Reply streams", "voice starts while facts still stream"),
          (2.4, "Draft begins", "starts during the last spoken line")]

def s_turn(d, t):
    header(d, TITLE, "ONE TURN, UNDER 3 SECONDS", t)
    text(d, (64, 120), "Every step overlaps, so replies feel like a conversation", VT(36), ACC())
    x0, x1, y = 96, W - 96, 210; scale = (x1 - x0) / 3.0
    d.rectangle([x0, y, x1, y + 16], fill=FRAME)
    p = clamp((t - 0.4) / 4.6) * 3.0
    d.rectangle([x0, y, x0 + int(p * scale), y + 16], fill=ACC())
    for s in range(4):
        x = x0 + int(s * scale)
        d.line([x, y - 10, x, y + 26], fill=GREY, width=2)
        text(d, (x, y + 46), f"{s}s", VT(30), GREY, "mm")
    text(d, (x1, y - 26), "3s target", VT(28), RED, "rm")
    for i, (at, name, desc) in enumerate(STAGES):
        k = prog(t, 0.4 + at / 3.0 * 4.6, 0.35)
        if k <= 0: continue
        yy = 300 + i * 88
        x = x0 + i * 60
        box(d, x, yy, 300, 70, fill=mix(INK, ACC(), k), outline=INK)
        d.rectangle([x + 3, yy + 3, x + 12, yy + 67], fill=[SKY, MINT, YELLOW, RED][i])
        text(d, (x + 18, yy + 35), name, PIX(15), INK, "lm")
        text(d, (x + 324, yy + 35), desc, VT(30), mix(INK, CREAM, k), "lm")

def s_results(d, t):
    header(d, TITLE, "MEASURED", t)
    text(d, (64, 120), "18 real turns of Kannada, Hindi and English speech", VT(38), ACC())
    stats = [("1.8s", "median time to the reply's voice"), ("2.6s", "slowest turn"),
             ("18 / 18", "turns under 3 seconds"), ("18 / 18", "languages detected correctly")]
    for i, (big, small) in enumerate(stats):
        k = prog(t, 0.4 + i * 0.45, 0.4)
        if k <= 0: continue
        col, row = i % 2, i // 2
        x = 64 + col * 584; y = 190 + row * 190
        box(d, x, y, 552, 160, fill=mix(INK, ACC(), k) if i == 0 else mix(INK, FRAME, k), outline=INK if i == 0 else mix(INK, CREAM, k))
        text(d, (x + 28, y + 52), big, PIX(36), INK if i == 0 else mix(INK, [None, SKY, MINT, YELLOW][i], k), "lm")
        text(d, (x + 28, y + 118), small, VT(30), FRAME if i == 0 else mix(INK, CREAM, k), "lm")
    text(d, (64, 620), "Measured on the production build, with language auto-detection on", VT(30), GREY)

AFTER = ["Read back, with spoken corrections", "The letter in English and your language", "BNS sections from a verified list",
         "What to say at the station (BNSS 173)", "Filed on a simulated e-FIR portal", "Status updates on Telegram"]

def s_after(d, t):
    header(d, TITLE, "AFTER THE CONVERSATION", t)
    text(d, (64, 120), "The complaint, ready to take to the station", VT(40), ACC())
    for i, s in enumerate(AFTER):
        k = prog(t, 0.3 + i * 0.5, 0.35)
        if k <= 0: continue
        col, row = i % 2, i // 2
        x = 64 + col * 584; y = 190 + row * 116
        box(d, x, y, 552, 90, fill=mix(INK, FRAME, k), outline=mix(INK, CREAM, k))
        d.rectangle([x + 18, y + 30, x + 48, y + 60], fill=mix(INK, [SKY, MINT, YELLOW, BLUSH, SKY, MINT][i], k))
        text(d, (x + 33, y + 45), str(i + 1), PIX(12), INK, "mm")
        text(d, (x + 68, y + 45), s, VT(31), mix(INK, CREAM, k), "lm")
    text(d, (64, 580), "Every service has a fallback: one job, one provider, one fallback.", VT(30), NOTE)
    text(d, (64, 620), "The e-FIR portal is a clearly labelled simulation; it is not legal advice.", VT(28), GREY)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 210), "Bayaan", PIX(56), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 290), "Next.js · Sarvam · Groq · SSE · Redis · Telegram", VT(36), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 600; x = W // 2 - bw // 2
        box(d, x, 360, bw, 70, fill=mix(INK, ACC(), kb), outline=INK)
        text(d, (W // 2, 395), "bayaan-v46e.onrender.com", VT(40), INK, "mm")
    text(d, (W // 2, 500), "India Runs on Voice challenge · Civic services track", VT(32), mix(INK, NOTE, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 550), "Simran Kalkeri", PIX(16), mix(INK, ACC(), prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.0, s_problem), (9.0, 15.5, s_turn), (15.5, 20.5, s_results), (20.5, 27.0, s_after), (27.0, 30.0, s_end)])
