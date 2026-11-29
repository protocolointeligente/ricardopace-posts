"""Enxuga uma fala gravada à parte: junta só os trechos escolhidos, com pausas curtas, e opcionalmente acelera.

Uso: python3 tools/reels-reais/voz.py trechos.json saida.wav [tempo]
  trechos.json: {"src": "audio.m4a", "pieces": [[ini, fim, "id"], ...], "gaps": {"id": pausa_antes_s}}
  tempo (opcional, ex.: 1.5): acelera a fala sem mudar o tom (atempo).

Grava também saida.json com o início/fim de cada trecho no tempo final (já divididos pelo tempo),
para posicionar legendas e overlays. Para achar os trechos, use asr.py (pausas + transcrição).
Tropeço no meio da frase ("se você não se… se sente") sai cortando o trecho em dois pedaços;
confira sempre transcrevendo o resultado.
"""
import json, subprocess, sys

cfg = json.load(open(sys.argv[1]))
out = sys.argv[2]
tempo = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
PAD, GAP = 0.06, 0.22  # respiro antes/depois de cada trecho e pausa padrão entre trechos

f, labels, tl, t = [], [], [], 0.0
for i, (a, b, n) in enumerate(cfg["pieces"]):
    g = 0.0 if i == 0 else cfg.get("gaps", {}).get(n, GAP)
    a2, b2 = a - PAD, b + PAD
    if n in cfg.get("tight", []):  # corte de tropeço: sem respiro na emenda
        a2 = a
    f.append(f"[0:a]atrim={a2}:{b2},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,"
             f"afade=t=out:st={b2 - a2 - 0.02}:d=0.02[s{i}];aevalsrc=0:d={g}:s=48000[g{i}];")
    labels.append(f"[g{i}][s{i}]")
    t += g
    tl.append({"id": n, "src": [a, b], "t": round((t + a - a2) / tempo, 3), "end": round((t + a - a2 + b - a) / tempo, 3)})
    t += b2 - a2
chain = f"concat=n={2 * len(cfg['pieces'])}:v=0:a=1,aresample=48000"
if tempo != 1.0:
    chain += f",atempo={tempo}"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", cfg["src"], "-filter_complex",
                "".join(f) + "".join(labels) + chain + "[o]", "-map", "[o]", "-ac", "2", out], check=True)
json.dump({"total": round(t / tempo, 3), "tempo": tempo, "pieces": tl}, open(out.rsplit(".", 1)[0] + ".json", "w"), indent=1)
print(f"ok -> {out} ({t / tempo:.2f} s)")
