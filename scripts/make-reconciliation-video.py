# 30-second Payment Reconciliation Engine explainer. Facts come from knowledge/payment-reconciliation.md.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-reconciliation-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("Data")  # butter yellow, like the Data pages

TITLE = "Payment Reconciliation"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(200 - 30 * (1 - k))
    text(d, (W // 2, y), "Payment", PIX(56), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, y + 70), "RECONCILIATION ENGINE", PIX(26), mix(INK, ACC(), k), "mm")
    d.rectangle([W // 2 - 300, y + 104, W // 2 - 300 + int(600 * prog(t, 0.5, 0.6)), y + 110], fill=RED)
    text(d, (W // 2, y + 160), typed("Which settlement pays which ledger entry?", t, 0.9, 45), VT(44), ACC(), "mm")
    chips(d, ["Python", "PostgreSQL", "RapidFuzz", "Decimal money"], y + 220, t, 2.2, size=32, filled=True, colors=[ACC(), SKY, MINT, BLUSH])
    text(d, (W // 2, y + 320), "Ledger vs bank and UPI settlements · all data synthetic", VT(30), mix(INK, GREY, prog(t, 2.9, 0.4)), "mm")

MESS = [("Late", ("arrive days", "later"), SKY), ("Twice", ("same one sent", "again"), MINT),
        ("Fees", ("net differs", "from gross"), BLUSH), ("Dates", ("in mixed", "formats"), ACC()), ("Typos", ("mistyped", "references"), RED)]

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("Expected money and settled money rarely line up.", t, 0.2, 50), VT(46), CREAM)
    for i, (a, b, col) in enumerate(MESS):
        k = prog(t, 0.6 + i * 0.3, 0.35)
        if k <= 0: continue
        x = 64 + i * 232; y = 210
        box(d, x, y, 212, 150, fill=mix(INK, FRAME, k), outline=mix(INK, CREAM, k))
        d.rectangle([x + 3, y + 3, x + 209, y + 14], fill=mix(INK, col, k))
        text(d, (x + 18, y + 44), a, PIX(18), mix(INK, col, k))
        text(d, (x + 18, y + 86), b[0], VT(29), mix(INK, CREAM, k))
        text(d, (x + 18, y + 114), b[1], VT(29), mix(INK, CREAM, k))
    k = prog(t, 2.4, 0.4)
    if k > 0:
        box(d, 64, 430, W - 128, 120, fill=mix(INK, ACC(), k), outline=INK)
        text(d, (W // 2, 470), "A wrong link is worse than a missed one.", VT(44), INK, "mm")
        text(d, (W // 2, 515), "It hides a missing payment and an unexpected one.", VT(32), FRAME, "mm")
    text(d, (64, 620), typed("Goal: high recall, zero false links.", t, 3.4, 50), VT(34), MINT)

PASSES = [("1", "Exact", "same reference, same gross amount", SKY),
          ("2", "Diagnostic", "same reference, different gross: amount mismatch", MINT),
          ("3", "Fuzzy", "equal gross, reference score 80+, leads by 6, both sides agree", BLUSH)]

def s_match(d, t):
    header(d, TITLE, "THREE PASSES", t)
    text(d, (64, 120), "Exact evidence first, fuzzy last", VT(40), ACC())
    for i, (n, name, desc, col) in enumerate(PASSES):
        k = prog(t, 0.4 + i * 0.9, 0.4)
        if k <= 0: continue
        y = 190 + i * 110
        box(d, 64, y, 300, 84, fill=mix(INK, ACC(), k), outline=INK)
        d.rectangle([80, y + 22, 120, y + 62], fill=col, outline=INK, width=2)
        text(d, (100, y + 42), n, PIX(18), INK, "mm")
        text(d, (138, y + 42), name, PIX(18), INK, "lm")
        d.polygon([(380, y + 30), (406, y + 42), (380, y + 54)], fill=mix(INK, RED, k))
        text(d, (420, y + 42), desc, VT(30), mix(INK, CREAM, k), "lm")
    k = prog(t, 3.3, 0.4)
    if k > 0:
        box(d, 64, 540, W - 128, 80, fill=mix(INK, PANEL, k), outline=mix(INK, MINT, k))
        text(d, (88, 580), "Anything uncertain goes to a human review workbench, not a guess.", VT(34), mix(INK, MINT, k), "lm")

SAFE = [("Exact money", "Decimal, stored as whole paise", ACC()), ("Crash-safe", "a worker crash rolls back its batch", SKY),
        ("Safe replays", "same files, no duplicate records", MINT), ("Audit history", "review decisions can't be edited", BLUSH)]

def s_safe(d, t):
    header(d, TITLE, "CORRECTNESS FIRST", t)
    text(d, (64, 120), "Built so a re-run or a crash never changes the answer", VT(38), ACC())
    for i, (a, b, col) in enumerate(SAFE):
        k = prog(t, 0.4 + i * 0.5, 0.4)
        if k <= 0: continue
        cx, cy = i % 2, i // 2
        x = 64 + cx * 584; y = 190 + cy * 180
        box(d, x, y, 552, 150, fill=mix(INK, FRAME, k), outline=mix(INK, col, k))
        d.rectangle([x + 20, y + 24, x + 52, y + 56], fill=mix(INK, col, k))
        text(d, (x + 70, y + 40), a, PIX(18), mix(INK, CREAM, k), "lm")
        text(d, (x + 22, y + 104), b, VT(32), mix(INK, col, k), "lm")
    text(d, (64, 590), typed("Replaying all four files: 24,844 rows, identical counts, same result hash.", t, 2.6, 60), VT(30), NOTE)

ROWS = [("Duplicate settlement", 100.0), ("Amount mismatch", 100.0), ("Late settlement", 100.0), ("Missing settlement", 92.11), ("Reference mismatch", 92.64)]

def s_results(d, t):
    header(d, TITLE, "HELD-OUT RESULTS", t)
    k = prog(t, 0.2, 0.4)
    box(d, 64, 110, 552, 130, fill=mix(INK, ACC(), k), outline=INK)
    text(d, (88, 150), "12,248 / 12,260", PIX(28), INK, "lm")
    text(d, (88, 206), "true links found", VT(32), FRAME, "lm")
    k2 = prog(t, 0.6, 0.4)
    box(d, 648, 110, 568, 130, fill=mix(INK, FRAME, k2), outline=mix(INK, MINT, k2))
    text(d, (672, 150), "0", PIX(36), mix(INK, MINT, k2), "lm")
    text(d, (672, 206), "false links, in every pass", VT(32), mix(INK, CREAM, k2), "lm")
    text(d, (64, 288), "Recall by exception type (precision 100% in all)", VT(32), NOTE)
    for i, (name, r) in enumerate(ROWS):
        kk = prog(t, 1.0 + i * 0.25, 0.8)
        y = 330 + i * 52
        text(d, (64, y + 16), name, VT(30), CREAM, "lm")
        x0, full = 380, 660
        col = MINT if r == 100 else SKY
        d.rectangle([x0, y, x0 + full, y + 32], fill=PANEL)
        d.rectangle([x0, y, x0 + int(full * r / 100 * kk), y + 32], fill=col)
        text(d, (x0 + full + 16, y + 16), f"{r * kk:.2f}%" if r < 100 else f"{r * kk:.0f}%", VT(30), col, "lm")
    text(d, (64, 620), typed("The 12 misses were deliberately ambiguous pairs, held for review.", t, 3.2, 55), VT(30), BLUSH)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 190), "Payment Reconciliation", PIX(40), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 240), "ENGINE", PIX(24), mix(INK, ACC(), k), "mm")
    text(d, (W // 2, 310), "Python · PostgreSQL 17 · RapidFuzz · Typer · Docker", VT(36), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 940; x = W // 2 - bw // 2
        box(d, x, 370, bw, 70, fill=mix(INK, ACC(), kb), outline=INK)
        text(d, (W // 2, 405), "github.com/simran-kalkeri/payment-reconciliation-engine", VT(36), INK, "mm")
    text(d, (W // 2, 510), "32 passing tests · all data synthetic", VT(32), mix(INK, NOTE, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 560), "Built by Simran Kalkeri", PIX(16), mix(INK, ACC(), prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.0, s_problem), (9.0, 15.0, s_match), (15.0, 20.0, s_safe), (20.0, 27.0, s_results), (27.0, 30.0, s_end)])
