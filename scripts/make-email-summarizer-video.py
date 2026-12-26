# 30-second Email Summarizer explainer. Facts come from knowledge/email-summarizer.md, and the letters
# from the made-up sample inbox in the project's repository.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-email-summarizer-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("AI / ML")  # pale pink, like the AI / ML pages

TITLE = "Email Summarizer"
AIR = [RED, CREAM, SKY, CREAM]

def airmail(d, x, y, w, h=10):
    for i in range(w // 16 + 1):
        a = x + i * 16
        if a < x + w: d.rectangle([a, y, min(a + 15, x + w), y + h], fill=AIR[i % 4])

def letter(d, x, y, w, h, sender, subject, stamp=None, stripe=True):
    box(d, x, y, w, h, fill=CREAM, outline=INK)
    if stripe: airmail(d, x + 3, y + 3, w - 6, 7)
    text(d, (x + 18, y + 34), sender, VT(30), INK, "lm")
    text(d, (x + 18, y + 64), subject, VT(25), (90, 84, 74), "lm")
    if stamp:
        label, col = stamp; tw = len(label) * 12 + 22
        d.rectangle([x + w - tw - 12, y + 20, x + w - 12, y + 48], fill=col, outline=INK, width=2)
        text(d, (x + w - tw // 2 - 12, y + 34), label, PIX(10), INK, "mm")

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(190 - 30 * (1 - k))
    text(d, (W // 2, y), "Email Summarizer", PIX(48), mix(INK, CREAM, k), "mm")
    airmail(d, W // 2 - 384, y + 48, int(768 * prog(t, 0.5, 0.6)))
    text(d, (W // 2, y + 112), typed("Reads your inbox, then checks its own work", t, 0.9, 40), VT(44), BLUSH, "mm")
    text(d, (W // 2, y + 160), "First built for a workshop at Agent AI Hack Ignitrix", VT(32), mix(INK, CREAM, prog(t, 1.9, 0.4)), "mm")
    chips(d, ["Python", "Streamlit", "Gmail API", "Groq"], y + 220, t, 2.3, size=32, filled=True, colors=[SKY, MINT, YELLOW, BLUSH])

INBOX = [("TrailKart", "URGENT: your 70% OFF expires", 0), ("Exam Cell", "Last date for semester fee", 1),
         ("StreamBox", "Your receipt", 0), ("SkyHop Airlines", "Your flight time has changed", 1),
         ("Lotto International", "You have WON 2 crore rupees", 0), ("Arjun Rao", "can you send the slides?", 1)]

def s_inbox(d, t):
    header(d, TITLE, "1  SORT", t)
    sort = t > 2.3
    text(d, (64, 122), "Which of these really matter?" if not sort else "Urgent words don't make an advert important", VT(42), CREAM if not sort else BLUSH)
    for i, (a, b, imp) in enumerate(INBOX):
        k = prog(t, 0.2 + i * 0.22, 0.3)
        if k <= 0: continue
        x = 64 + i % 2 * 588; y = 190 + i // 2 * 122 + int(30 * (1 - k))
        stamp = (("IMPORTANT", YELLOW) if imp else ("NORMAL", NOTE)) if t > 2.3 + i * 0.2 else None
        letter(d, x, y, 564, 96, a, b, stamp)
    text(d, (64, 600), "Gmail access is read-only. Letters here are from the made-up sample inbox.", VT(28), NOTE)

def fee_mail(d):
    box(d, 64, 190, 500, 330, fill=BLUSH, outline=INK); airmail(d, 67, 193, 494)
    text(d, (92, 234), "Exam Cell", PIX(16), INK, "lm")
    for i, s in enumerate(["The semester fee of Rs 48,500", "must be paid by 22 December 2026.", "A late fine of Rs 100 per day", "applies after that. Students with", "unpaid fees will not receive", "a hall ticket."]):
        text(d, (92, 280 + i * 38), s, VT(31), INK, "lm")

def s_draft(d, t):
    header(d, TITLE, "2  SUMMARISE", t)
    text(d, (64, 122), "What do I have to do, and by when?", VT(42), BLUSH)
    fee_mail(d)
    d.polygon([(590, 340), (618, 356), (590, 372)], fill=RED)
    rows = [("Priority", "Important", YELLOW, 0.6), ("What", "Semester fee, Rs 48,500", CREAM, 1.2), ("To do", "Pay on the student portal", MINT, 1.9), ("By", "22 December 2026", SKY, 2.5)]
    for i, (a, b, col, s) in enumerate(rows):
        k = prog(t, s, 0.3)
        if k <= 0: continue
        y = 190 + i * 84
        box(d, 644, y, 572, 68, fill=FRAME, outline=col)
        text(d, (666, y + 34), a, VT(28), NOTE, "lm"); text(d, (780, y + 34), typed(b, t, s, 50), VT(36), col, "lm")
    text(d, (64, 600), "A language model writes the draft. But can you trust it?", VT(34), CREAM)

def s_check(d, t):
    header(d, TITLE, "3  CHECK", t)
    text(d, (64, 122), "Every figure and date must be in the email", VT(42), BLUSH)
    fee_mail(d)
    fixed = t > 3.6
    d.rectangle([324, 262, 460, 297], outline=RED, width=3) if t > 1.0 else None
    box(d, 644, 190, 572, 130, fill=PANEL, outline=MINT if fixed else CREAM)
    text(d, (668, 222), "Second try" if fixed else "First try", VT(28), NOTE, "lm")
    text(d, (668, 274), "Pay Rs", VT(38), CREAM, "lm")
    text(d, (772, 274), "48,500" if fixed else "45,800", VT(38), MINT if fixed else (255, 128, 98) if t > 1.0 else CREAM, "lm")
    text(d, (876, 274), "by 22 December.", VT(38), CREAM, "lm")
    if 1.3 < t < 3.6 or t > 4.1:
        ok = t > 4.1; col = GREEN if ok else RED
        d.rectangle([1040, 200, 1204, 240], fill=PANEL, outline=col, width=4)
        text(d, (1122, 221), "PASSED" if ok else "REJECTED", PIX(14 if ok else 13), col, "mm")
    if t > 1.7:
        box(d, 644, 346, 572, 82, fill=FRAME, outline=YELLOW)
        text(d, (668, 387), "“45,800 is not in the email.”", VT(34), YELLOW, "lm")
    if t > 2.6:
        text(d, (668, 462), "The reason goes back with the retry.", VT(32), CREAM, "lm")
        text(d, (668, 500), "Up to three tries, then it says so.", VT(32), CREAM, "lm")
    k = prog(t, 4.4, 0.3)
    text(d, (64, 580), "Plain code does this check, not the AI.", VT(38), MINT)
    if k > 0: text(d, (64, 624), "Then the model gives a second opinion on the meaning.  (The wrong amount is an example.)", VT(28), NOTE)

ASKED = [("Exam Cell", "Rs 48,500", "by 22 December"), ("Cloudnest Billing", "Rs 2,360", "by 24 December"), ("StreamBox", "Rs 199", "already charged")]

def s_ask(d, t):
    header(d, TITLE, "4  ASK", t)
    text(d, (64, 122), "Then ask your mail anything", VT(42), BLUSH)
    box(d, 64, 180, W - 128, 74, fill=CREAM, outline=INK)
    text(d, (92, 217), typed("What do I have to pay?", t, 0.2, 30), VT(42), INK, "lm")
    for i, (a, amt, by) in enumerate(ASKED):
        k = prog(t, 1.2 + i * 0.3, 0.3)
        if k <= 0: continue
        x = 64 + i * 392; y = 300 + int(50 * (1 - k))
        box(d, x, y, 368, 170, fill=CREAM, outline=INK); airmail(d, x + 3, y + 3, 362, 8)
        text(d, (x + 22, y + 46), a, VT(32), INK, "lm")
        text(d, (x + 22, y + 92), amt, PIX(20), RED, "lm")
        text(d, (x + 22, y + 138), by, VT(30), INK, "lm")
    text(d, (64, 535), "It searches by meaning, and shows which emails it used.", VT(34), CREAM)
    text(d, (64, 590), typed("Use a local model and no email leaves your computer.", t, 2.4, 50), VT(34), MINT)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 180), "Email Summarizer", PIX(40), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 250), "Try to sneak a lie past it:", VT(38), mix(INK, BLUSH, prog(t, 0.3, 0.5)), "mm")
    if t > 0.6:
        bw = 900; x = W // 2 - bw // 2
        box(d, x, 300, bw, 74, fill=CREAM, outline=INK); airmail(d, x + 3, 303, bw - 6, 7)
        text(d, (W // 2, 341), "simran-kalkeri.github.io/email_summarizer_agent", VT(36), INK, "mm")
        text(d, (W // 2, 412), "github.com/simran-kalkeri/email_summarizer_agent", VT(30), NOTE, "mm")
    text(d, (W // 2, 510), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.0, 0.5)), "mm")

main([(0.0, 3.8, s_title), (3.8, 8.6, s_inbox), (8.6, 13.0, s_draft), (13.0, 19.4, s_check), (19.4, 24.0 + 2.6, s_ask), (26.6, 30.0, s_end)])
