# Original, soft chiptune background track for the demo videos, synthesised from scratch (no samples).
# 96 BPM, 12 bars of C - Am - F - G = 30 seconds, ending on C. Pads open, then arpeggio, bass and a
# light hi-hat come in, with a bell melody in the middle and a fade at the end.
# Usage (needs numpy and imageio-ffmpeg):
#   python scripts/make-chiptune.py out.wav [video.mp4 video-with-music.mp4]
# With the two video paths it also muxes the track into the video (video stream copied, AAC audio).
import subprocess, sys, wave
import numpy as np

SR = 44100
BPM = 96
BEAT = 60 / BPM
BAR = 4 * BEAT
BARS = 12
DUR = BARS * BAR  # 30.0 s
N = int(DUR * SR)
rng = np.random.default_rng(7)

def hz(midi): return 440.0 * 2 ** ((midi - 69) / 12)

# Chords as MIDI notes (root, third, fifth), one per bar.
C, Am, F, G = [48, 52, 55], [45, 48, 52], [41, 45, 48], [43, 47, 50]
PROG = [C, Am, F, G] * 3
PROG[-1] = C  # resolve home on the last bar

left = np.zeros(N); right = np.zeros(N)

def add(sig, start, pan=0.0, gain=1.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if i >= N: return
    s = sig[: j - i] * gain
    left[i:j] += s * (1 - pan) / 2 * 2 ** 0.5 / 1.414
    right[i:j] += s * (1 + pan) / 2 * 2 ** 0.5 / 1.414

def t_axis(dur): return np.arange(int(dur * SR)) / SR

def env(n, attack, release, total):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(attack, 1e-4))
    tail = np.clip((total - t) / max(release, 1e-4), 0, 1)
    return e * tail

def triangle(f, t): return 2 * np.abs(2 * ((t * f) % 1) - 1) - 1
def pulse(f, t, duty=0.25): return np.where((t * f) % 1 < duty, 1.0, -1.0)

def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR); y = np.zeros_like(x); prev = 0.0
    for k in range(len(x)): prev = (1 - a) * x[k] + a * prev; y[k] = prev
    return y

for bar, chord in enumerate(PROG):
    start = bar * BAR
    # Pad: soft triangle chord, slow attack, the whole bar (plus a little overlap).
    t = t_axis(BAR + 0.3)
    pad = sum(triangle(hz(n + 12), t) for n in chord) / 3
    add(pad * env(len(t), 0.6, 0.5, BAR + 0.3), start, 0.0, 0.10)

    if bar >= 2:
        # Arpeggio: 8th notes of a soft 25% pulse, two octaves up, short decay, filtered.
        pattern = [0, 1, 2, 1, 0, 1, 2, 1] if bar % 2 == 0 else [0, 2, 1, 2, 0, 2, 1, 2]
        for k, idx in enumerate(pattern):
            note = chord[idx] + 24
            t = t_axis(BEAT / 2)
            s = pulse(hz(note), t) * np.exp(-t * 9)
            add(lowpass(s, 2600), start + k * BEAT / 2, 0.35, 0.055)

    if bar >= 4:
        # Bass: triangle root on beats 1 and 3.
        for k in (0, 2):
            t = t_axis(BEAT * 1.6)
            s = triangle(hz(chord[0] - 12), t) * env(len(t), 0.01, 0.4, BEAT * 1.6)
            add(s, start + k * BEAT, 0.0, 0.16)
        # Hi-hat: tiny filtered noise ticks on the off-beats.
        for k in range(4):
            t = t_axis(0.05)
            noise = rng.uniform(-1, 1, len(t))
            hp = noise - lowpass(noise, 5000)
            add(hp * np.exp(-t * 80), start + k * BEAT + BEAT / 2, -0.2, 0.05)

# Bell melody (sine with a soft overtone) over bars 5-10, one phrase per two bars.
MELODY = [  # (bar, beat, midi, beats)
    (4, 0, 76, 1), (4, 1, 79, 1), (4, 2, 81, 2), (5, 0, 79, 2), (5, 2, 76, 2),
    (6, 0, 77, 1), (6, 1, 76, 1), (6, 2, 74, 2), (7, 0, 74, 2), (7, 2, 71, 2),
    (8, 0, 76, 1), (8, 1, 79, 1), (8, 2, 84, 2), (9, 0, 83, 2), (9, 2, 79, 2),
    (10, 0, 77, 1), (10, 1, 76, 1), (10, 2, 74, 2), (11, 0, 72, 4),
]
for bar, beat, note, beats in MELODY:
    d = beats * BEAT + 0.4
    t = t_axis(d)
    f = hz(note)
    s = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 2.2) * env(len(t), 0.005, 0.3, d)
    add(s, bar * BAR + beat * BEAT, -0.3, 0.075)

mix = np.stack([left, right], axis=1)
# Fade in over 1 s and out over the last 2.5 s, then set a gentle peak level.
fade = np.ones(N)
fade[: SR] = np.linspace(0, 1, SR)
tail = int(2.5 * SR); fade[-tail:] = np.linspace(1, 0, tail) ** 1.5
mix *= fade[:, None]
mix *= 0.45 / np.max(np.abs(mix))

out = sys.argv[1]
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print("wrote", out, f"{DUR:.1f}s")

if len(sys.argv) >= 4:
    import imageio_ffmpeg
    video, result = sys.argv[2], sys.argv[3]
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", video, "-i", out,
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "96k",
                    "-shortest", "-movflags", "+faststart", result], check=True)
    print("wrote", result)
