"""Transcrição local (Whisper small via sherpa-onnx) para achar falas, cortes e tempos de legenda.

Instalação (uma vez): o modelo vem do GitHub porque o Hugging Face pode estar bloqueado.
  pip install --break-system-packages sherpa-onnx
  mkdir -p /home/claude/asr && curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C /home/claude/asr

Uso:
  python3 tools/reels-reais/asr.py texto a.wav [b.wav ...]       transcreve cada arquivo (16 kHz mono)
  python3 tools/reels-reais/asr.py progressivo a.wav [passo]     transcreve 0→t a cada passo: a palavra aparece
                                                            quando termina (dá o tempo aproximado de cada uma)
  python3 tools/reels-reais/asr.py pausas a.wav [limiar_db]      lista trechos de fala entre pausas (áudio limpo)

Gere o WAV com: ffmpeg -i video.mov -map 0:a:0 -ac 1 -ar 16000 a.wav
Áudio de academia (música ao fundo) não tem pausa detectável: use "progressivo".
"""
import os, subprocess, sys, wave
import numpy as np

MODEL = os.environ.get("ASR_MODEL", "/home/claude/asr/sherpa-onnx-whisper-small")  # fora do repo (640 MB)


def load(path):
    w = wave.open(path)
    return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


def recognizer():
    import sherpa_onnx
    return sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=f"{MODEL}/small-encoder.int8.onnx", decoder=f"{MODEL}/small-decoder.int8.onnx",
        tokens=f"{MODEL}/small-tokens.txt", language="pt", task="transcribe", num_threads=os.cpu_count() or 2)


def decode(r, a):
    out = []
    for i in range(0, len(a), 16000 * 25):  # Whisper lê janelas de até 30 s
        s = r.create_stream(); s.accept_waveform(16000, a[i:i + 16000 * 25]); r.decode_stream(s)
        out.append(s.result.text)
    return " ".join(out).strip()


mode = sys.argv[1]
if mode == "texto":
    r = recognizer()
    for p in sys.argv[2:]:
        a = load(p); print(f"{os.path.basename(p)} ({len(a) / 16000:.2f} s): {decode(r, a)}", flush=True)
elif mode == "progressivo":
    r, a = recognizer(), load(sys.argv[2])
    step, T, t = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3, len(a) / 16000, 0.0
    while t < T:
        t = min(T, t + step); print(f"{t:6.2f}  {decode(r, a[:int(t * 16000)])}", flush=True)
elif mode == "pausas":
    lim = sys.argv[3] if len(sys.argv) > 3 else "-45"
    log = subprocess.run(["ffmpeg", "-nostdin", "-i", sys.argv[2], "-af", f"silencedetect=n={lim}dB:d=0.15",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    import re
    sil_start = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    sil_end = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    T = len(load(sys.argv[2])) / 16000
    # fala = intervalo entre o fim de uma pausa e o início da próxima
    starts = ([0.0] if not sil_start or sil_start[0] > 0 else []) + sil_end
    ends = [s for s in sil_start if s > 0] + [T]
    for a, b in zip(starts, ends):
        if b - a > 0.2:
            print(f"{a:6.2f} {b:6.2f}")
