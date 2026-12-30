"""Shubh Milan: NYOTLY's original music for Nyota Wedding, composed and synthesised entirely in code (no samples, no recordings).
A soft six-beat (dadra) melody in D major: bansuri with real slides, santoor, tanpura, warm strings, a light tabla and one temple bell.
It begins from quiet and ends in quiet, so repeating never sounds cut.  See docs/MUSIC_LICENCE.md.
Usage:  python3 scripts/music/nyota_wedding.py out.wav      then encode with:
  ffmpeg -i out.wav -af loudnorm=I=-20:TP=-2:LRA=11 -ar 44100 -c:a aac -b:a 80k shubh-milan.v1.m4a     (and -ar 48000 -c:a libopus -b:a 64k .webm)
"""
import sys
import numpy as np
from compose import SR, midi, write
rng = np.random.default_rng(2901)
E8 = .405; BAR = 6 * E8; BARS = 32; TAIL = 7.0
N = int((BARS * BAR + TAIL) * SR)
buses = {k: np.zeros((N + SR * 8, 2)) for k in ('dry', 'hall')}

def add(sig, at, gain, pan=0., wet=.3):
    at += rng.uniform(-.006, .006)                                     # hands, not a machine
    i = max(0, int(at * SR)); st = np.stack([sig * np.cos((pan + 1) * np.pi / 4), sig * np.sin((pan + 1) * np.pi / 4)], 1) * gain
    buses['dry'][i:i + len(sig)] += st; buses['hall'][i:i + len(sig)] += st * wet
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / np.sqrt(1 + (f / hi) ** 4) / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 4), len(x))
def smooth(x, sec):
    k = max(3, int(sec * SR)); w = np.hanning(k); w /= w.sum(); p = np.pad(x, k, mode='edge'); L = len(p) + k; M = 1 << int(np.ceil(np.log2(L)))
    return np.fft.irfft(np.fft.rfft(p, M) * np.fft.rfft(w, M), M)[k + k // 2:k + k // 2 + len(x)]

def line(notes, voice, at, gain, pan, wet, shift=0):
    """One breath: the pitch glides from note to note (meend) and each note swells and settles."""
    total = sum(d for _, d in notes) * E8; n = int((total + .5) * SR); t = np.arange(n) / SR
    pitch = np.zeros(n); amp = np.zeros(n); vib = np.zeros(n); p = 0.
    for k, (m, d) in enumerate(notes):
        a, b = int(p * SR), int((p + d * E8) * SR); L = b - a; x = np.linspace(0, 1, L)
        pitch[a:b] = m + shift
        if k and d >= 3: pitch[a:a + int(.07 * SR)] += 1.6 if notes[k - 1][0] <= m else -1.4     # a grace touch before long notes
        amp[a:b] = (.72 + .28 * np.sin(np.pi * np.minimum(1, x * 1.15)) ** .8) * (1 - .35 * x ** 3)
        vib[a:b] = np.clip((x * d * E8 - .35) / .6, 0, 1)
        p += d * E8
    pitch[int(p * SR):] = notes[-1][0] + shift; amp[int(p * SR):] = 0
    pitch = smooth(pitch, .085 if voice == 'flute' else .12); amp = smooth(amp, .10 if voice == 'flute' else .2); vib = smooth(vib, .2)
    wob = smooth(rng.normal(0, 1, n), .25); wob /= np.abs(wob).max()
    f = midi(pitch + vib * (.13 if voice == 'flute' else .17) * np.sin(2 * np.pi * (4.7 * t + .25 * wob)) + .05 * wob); ph = 2 * np.pi * np.cumsum(f) / SR
    if voice == 'flute':
        s = np.sin(ph) + (.30 * amp) * np.sin(2 * ph + .4) + (.13 * amp ** 2) * np.sin(3 * ph + 1.1) + .035 * amp ** 3 * np.sin(4 * ph)
        air = band(rng.normal(0, 1, n), 500, 2600); air /= air.std(); s = s * amp * (1 + .05 * wob) + air * amp * .022
    else:                                                              # a small string section, bowed softly
        s = np.zeros(n)
        for det in (-.07, -.025, .03, .075):
            q = ph * 2 ** (det / 12) + rng.uniform(0, 6.28)
            for h in range(1, 9): s += np.sin(h * q + h * det * 9) * np.exp(-.42 * (h - 1)) / h ** .6 / 4
        s *= amp
    add(s, at, gain, pan, wet)

def santoor(m, at, gain, pan=0., dur=3.2):
    n = int(dur * SR); t = np.arange(n) / SR; f = midi(m); s = np.zeros(n)
    for det in (-.018, .02):                                          # two strings to a note give the shimmer
        for h in range(1, 10):
            fh = f * 2 ** (det / 12) * h * np.sqrt(1 + .00022 * h * h)
            if fh < 9000: s += np.sin(2 * np.pi * fh * t + rng.uniform(0, 6.28)) * np.exp(-t * (1.1 + .75 * h)) * abs(np.sin(np.pi * h * .13)) / h ** .55
    s *= np.minimum(1, t / .003) * np.minimum(1, (dur - t) / .3); add(s, at, gain, pan, .42)
def tanpura(m, at, gain, pan):
    n = int(5.5 * SR); t = np.arange(n) / SR; f = midi(m); s = np.zeros(n)
    for h in range(1, 18):                                            # the bloom moves up through the harmonics, as on a real one
        s += np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6.28)) * np.exp(-t * (.45 + .05 * h)) * (.35 + np.exp(-((t - .10 * h) / .5) ** 2)) / h ** .75
    add(s * np.minimum(1, t / .03) * np.minimum(1, (5.5 - t) / .8), at, gain, pan, .3)
def strings(ms, at, dur, gain):
    n = int((dur + 1.4) * SR); t = np.arange(n) / SR; env = np.minimum(1, t / 1.0) * np.clip((dur + 1.4 - t) / 1.5, 0, 1); env = env * env * (3 - 2 * env)
    for j, m in enumerate(ms):
        for side in (-1, 1):
            s = np.zeros(n)
            for det in (.05, .11):
                ph = 2 * np.pi * midi(m + side * det) * t + rng.uniform(0, 6.28) + .25 * np.sin(2 * np.pi * rng.uniform(.2, .5) * t)
                for h in range(1, 7): s += np.sin(h * ph) * np.exp(-.62 * (h - 1)) / 2
            add(s * env, at, gain, side * (.35 + .12 * j), .45)
def tabla(kind, at, gain):
    n = int(.9 * SR); t = np.arange(n) / SR
    if kind == 'ge': s = np.sin(2 * np.pi * np.cumsum(88 + 26 * np.exp(-t * 9) + 10 * np.clip(t * 5, 0, 1)) / SR) * np.exp(-t * 6.5) + .25 * np.sin(2 * np.pi * 176 * t) * np.exp(-t * 14)
    else:
        f = 293.66; s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, .5, 9), (2, .55, 11), (3, .3, 16), (4.02, .12, 24)))
    s += band(rng.normal(0, 1, n), 700, 3000) * np.exp(-t * 90) * .12
    add(s * np.minimum(1, t / .002), at, gain, -.12 if kind == 'ge' else .16, .28)
def bell(m, at, gain, pan):
    n = int(6 * SR); t = np.arange(n) / SR; f = midi(m)
    s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((.5, .25, .6), (1, 1, .9), (1.19, .35, 1.4), (2.0, .4, 1.8), (2.74, .22, 2.8), (3.8, .1, 4)))
    add(s * np.minimum(1, t / .004) * np.minimum(1, (6 - t) / 1), at, gain, pan, .6)

D, G, Bm, A, Fm, Em = [50, 57, 62, 66], [43, 55, 59, 62], [47, 54, 59, 62], [45, 57, 61, 64], [42, 57, 61, 66], [40, 55, 59, 64]
CH = [D, G, D, A] + [D, D, G, D, Bm, G, A, D] * 2 + [G, A, Fm, Bm, G, D, A, D] + [G, D, A, D]
VERSE = [[(78, 3), (76, 1), (74, 2), (69, 4), (71, 1), (74, 1)], [(79, 3), (78, 1), (76, 2), (78, 5)], [(81, 3), (78, 1), (76, 2), (74, 3), (71, 1), (74, 2)], [(76, 3), (78, 1), (76, 1), (73, 1), (74, 5)]]
LIFT = [[(83, 3), (81, 1), (79, 2), (81, 4), (79, 1), (76, 1)], [(78, 3), (81, 1), (78, 2), (74, 5)], [(79, 3), (78, 1), (76, 2), (78, 3), (74, 1), (69, 2)], [(71, 2), (74, 1), (76, 2), (73, 1), (74, 5)]]
for b, c in enumerate(CH):
    t0 = b * BAR; full = 12 <= b < 28; soft = .8 if b < 4 or b >= 28 else 1
    strings(c[1:], t0, BAR, .024 * soft * (1.2 if full else 1)); strings([c[0] + (12 if c[0] < 45 else 0)], t0, BAR, .034 * soft)
    for i, k in enumerate((0, 2, 3, 1, 3, 2)):                        # santoor: a slow rocking figure
        m = (c + [c[1] + 12])[k] + (12 if k else 0); santoor(m, t0 + i * E8, (.066 if i in (0, 3) else .042) * soft * (.8 if full else 1), -.4 + .13 * k)
    if b % 4 == 3: [santoor(m, t0 + (3 + j * .75) * E8, .038, .1 + .1 * j) for j, m in enumerate((81, 78, 76, 74))]
    if b % 2 == 0:
        for j, m in enumerate((45, 50, 50, 38)): tanpura(m, t0 + j * BAR / 2, .034, (-.3, -.1, .15, .3)[j])
    if full:
        for i, k, g in ((0, 'ge', .30), (2, 'na', .07), (3, 'na', .12), (4, 'ge', .14), (5, 'na', .06)): tabla(k, t0 + i * E8, g)
def sing(ph, bar, voice, gain, shift, pan, wet):
    for k, p in enumerate(ph): line(p, voice, (bar + 2 * k) * BAR, gain, pan, wet, shift)
sing(VERSE, 4, 'flute', .15, -12, .08, .5)
sing(VERSE, 12, 'flute', .105, 0, .12, .6); sing(VERSE, 12, 'bow', .12, -12, -.22, .5)
sing(LIFT, 20, 'bow', .25, -12, -.15, .5)
for bar, p in ((21, [(76, 2), (73, 1), (76, 2)]), (23, [(78, 1), (76, 1), (74, 3)]), (25, [(74, 1), (76, 1), (78, 3)])): line(p, 'flute', bar * BAR + E8, .07, .3, .8)   # the flute answers
line(LIFT[3], 'flute', 26 * BAR, .10, .12, .6)
line([(78, 3), (76, 1), (74, 2), (69, 5)], 'flute', 28 * BAR, .15, .08, .6, -12); line([(76, 2), (73, 1), (74, 8)], 'flute', 30 * BAR + 3 * E8, .14, .08, .65, -12)
bell(86, .15, .035, .3); bell(81, 12 * BAR, .022, -.35); bell(86, 20 * BAR, .022, .35); bell(74, 31 * BAR, .03, 0)
for j, m in enumerate((50, 57, 62, 66, 69, 74, 78)): santoor(m, 32 * BAR + j * .14, .06, -.35 + .1 * j, 4.5)   # the last chord opens like a hand

def hall(x):                                                          # a palace hall: early steps, then a dark smooth tail
    n = int(3.4 * SR); t = np.arange(n) / SR; out = np.zeros_like(x)
    for c in range(2):
        r = np.random.default_rng(40 + c); w = r.normal(0, 1, n); ir = band(w, 180, 5200) * np.exp(-t * 5.5) + band(w, 180, 1900) * np.exp(-t * 2.1)
        ir[:int(.022 * SR)] = 0; ir *= np.minimum(1, t / .06); ir /= np.sqrt((ir ** 2).sum()); M = 1 << int(np.ceil(np.log2(len(x) + n)))
        out[:, c] = np.fft.irfft(np.fft.rfft(x[:, c], M) * np.fft.rfft(ir, M), M)[:len(x)]
    return out
mix = (buses['dry'] + hall(buses['hall']) * .8)[:N]
mix = np.stack([band(mix[:, c], 55, 7500) for c in range(2)], 1)
t = np.arange(N) / SR; mix *= (np.minimum(1, t / .5) * np.clip((N / SR - t) / 6, 0, 1) ** 1.2)[:, None]
peak = np.abs(mix).max(); mix = np.tanh(mix / peak * 1.15) / np.tanh(1.15) * .85
if __name__ == '__main__': write(sys.argv[1], mix); print(round(N / SR, 1), 's  peak before', round(peak, 2))
