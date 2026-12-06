# Synthesised soundtrack for the "it was always in there" films. No samples: everything is noise and sine.
# Usage: python3 -I fall_sound.py <events.json> <out.wav>
import json, sys, wave
import numpy as np

SR = 44100
ev = json.load(open(sys.argv[1]))
dur = max(ev['card'] + 2.4, ev['keys'][-1] + 8)
N = int(dur * SR)
L = np.zeros(N); Rr = np.zeros(N)
rng = np.random.default_rng(7)


def put(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i < 0: return
    sig = sig[:N - i]
    L[i:i + len(sig)] += sig * gain * (1 - max(0, pan))
    Rr[i:i + len(sig)] += sig * gain * (1 + min(0, pan))


def lowpass(x, a):
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc); y[i] = acc
    return y


def click(pitch=1.0, length=0.05):
    n = int(length * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n) * np.exp(-t * 190)
    noise = noise - lowpass(noise, 0.25)                       # keep the bright part: a plastic key
    body = np.sin(2 * np.pi * 210 * pitch * t) * np.exp(-t * 75) * 0.55
    tick = np.sin(2 * np.pi * 2600 * pitch * t) * np.exp(-t * 420) * 0.3
    return noise * 0.6 + body + tick


def clack(strength):
    n = int(0.07 * SR); t = np.arange(n) / SR
    f = 320 + rng.random() * 520
    noise = lowpass(rng.standard_normal(n), 0.35) * np.exp(-t * 110)
    tone = np.sin(2 * np.pi * f * t) * np.exp(-t * 95)
    return (noise * 0.7 + tone * 0.5) * (0.25 + 0.75 * strength)


def thump(f0=70, f1=34, length=0.9, drive=1.0):
    n = int(length * SR); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 16)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 5.5)
    snap = lowpass(rng.standard_normal(n), 0.5) * np.exp(-t * 70) * 0.5
    return np.tanh((s + snap) * drive)


def swish(length, up=True):
    n = int(length * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    a = np.linspace(0.02, 0.35, n) if up else np.linspace(0.35, 0.02, n)
    y = np.empty(n); acc = 0.0
    for i in range(n):
        acc += a[i] * (x[i] - acc); y[i] = acc
    env = np.sin(np.pi * t / length) ** 2
    return y * env


def tone(f, length, decay=2.2):
    n = int(length * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2 * t) + 0.12 * np.sin(2 * np.pi * f * 3 * t)
    return s * np.exp(-t * decay) * np.minimum(1, t / 0.012)


# typing: one click per key, slightly detuned, alternating a little left and right
for k, t in enumerate(ev['keys']):
    put(click(0.9 + 0.25 * rng.random()), t, 0.34 + 0.1 * rng.random(), pan=(rng.random() - .5) * .5)
# the square locks in: a short low tick
put(tone(196, 0.5, 9), ev['lock'], 0.28)
put(click(0.7, 0.07), ev['lock'], 0.45)
# everything lets go
put(thump(), ev['drop'], 0.95)
# clatter: every recorded collision, capped so a 150-letter pile does not turn into white noise
hits = sorted(ev['hits'])
last = -1.0; kept = 0
for t, sgain in hits:
    if t - last < 0.011: continue
    last = t; kept += 1
    put(clack(sgain), t, 0.2 + 0.25 * sgain, pan=(rng.random() - .5) * 1.2)
# the full stop slides home
if ev.get('slide'):
    put(swish(0.42, True), ev['slide'], 0.5)
    put(click(1.3, 0.05), ev['slide'] + 0.42, 0.5)
# the pair grows to full size while the pile drops out of frame
put(swish(0.85, True), ev['grow'], 0.7)
put(thump(58, 30, 1.3, 1.2), ev['grow'] + 0.8, 0.9)
# end card: two soft notes, a fifth apart
put(tone(146.83, 2.2, 1.6), ev['card'], 0.22)
put(tone(220.0, 2.2, 1.6), ev['card'] + 0.08, 0.16)

mix = np.stack([L, Rr], 1)
mix = np.tanh(mix * 0.9)
peak = np.abs(mix).max()
mix = mix / peak * 0.89
fade = int(0.4 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype('<i2').tobytes()); w.close()
print('wav', round(dur, 2), 's', 'keys', len(ev['keys']), 'hits used', kept, 'of', len(hits))
