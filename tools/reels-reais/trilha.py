"""Trilha de fundo sintetizada (sem direitos de terceiros): batida eletrônica discreta.

Uso: python3 music.py saida.wav duracao_s [bpm]
"""
import sys

import numpy as np
import soundfile as sf

out, dur = sys.argv[1], float(sys.argv[2])
bpm = float(sys.argv[3]) if len(sys.argv) > 3 else 100
SR = 44100
rng = np.random.default_rng(7)
n = int(dur * SR)
mix = np.zeros(n)
beat = 60 / bpm


def place(sig, t, gain=1.0):
    i = int(t * SR)
    if i >= n:
        return
    j = min(n, i + len(sig))
    mix[i:j] += sig[: j - i] * gain


def lowpass(x, a):
    y = np.empty_like(x)
    acc = 0.0
    for k, v in enumerate(x):
        acc += a * (v - acc)
        y[k] = acc
    return y


t_k = np.arange(int(0.35 * SR)) / SR
kick = np.sin(2 * np.pi * (45 * t_k + 90 * (1 - np.exp(-t_k * 30)) / 30)) * np.exp(-t_k * 9)
t_h = np.arange(int(0.06 * SR)) / SR
hat_noise = rng.standard_normal(len(t_h))
hat = (hat_noise - lowpass(hat_noise, 0.35)) * np.exp(-t_h * 70)
t_c = np.arange(int(0.18 * SR)) / SR
clap_noise = rng.standard_normal(len(t_c))
clap = (clap_noise - lowpass(clap_noise, 0.08)) * np.exp(-t_c * 22)


def note(freq, length, wave="saw"):
    t = np.arange(int(length * SR)) / SR
    if wave == "sine":
        s = np.sin(2 * np.pi * freq * t)
    else:
        s = 2 * ((t * freq) % 1) - 1
    env = np.minimum(1, t / 0.01) * np.exp(-t * 2.5)
    return s * env


prog = [(110.0, [220.0, 261.63, 329.63]), (87.31, [174.61, 220.0, 261.63]),
        (130.81, [261.63, 329.63, 392.0]), (98.0, [196.0, 246.94, 293.66])]
bar = 4 * beat
nbars = int(np.ceil(dur / bar))
for b in range(nbars):
    root, chord = prog[b % 4]
    t0 = b * bar
    for q in range(4):
        place(kick, t0 + q * beat, 0.9)
        place(hat, t0 + q * beat + beat / 2, 0.25)
        if q in (1, 3):
            place(clap, t0 + q * beat, 0.22)
    for e in range(8):
        place(lowpass(note(root, beat / 2 * 0.9), 0.08), t0 + e * beat / 2, 0.55)
    tp = np.arange(int(bar * SR)) / SR
    pad = sum(2 * ((tp * f * d) % 1) - 1 for f in chord for d in (0.997, 1.003))
    pad = lowpass(pad, 0.02) * np.minimum(1, tp / 0.6) * np.minimum(1, (bar - tp) / 0.3)
    place(pad, t0, 0.08)

mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.8
fade = int(1.2 * SR)
mix[:fade] *= np.linspace(0, 1, fade)
mix[-fade:] *= np.linspace(1, 0, fade)
sf.write(out, np.stack([mix, mix], axis=1), SR)
print(f"trilha {dur:.1f}s @ {bpm:.0f} BPM -> {out}")
