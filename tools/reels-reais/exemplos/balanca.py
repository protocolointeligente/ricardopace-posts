"""Exemplo (29/11/2026): "A balança mente". Voz gravada à parte (1.5x) sobre o vídeo da balança (visor
subindo de 0 a 78,85 no gancho), cenas gráficas da marca e cenas da esteira. Gera spec.json; depois: build.py spec.json.
Voz: python3 tools/reels-reais/voz.py balanca-trechos.json voz.wav 1.3   (1.5x ficou rápido demais nesse áudio)
Os cortes de cena saem das pausas da voz (voz.json), então mudar o tempo da fala não desalinha nada.
(Sem vídeo, foto vira clipe com zoom lento: python3 tools/reels-reais/kb.py foto.jpg foto.mp4 2.6 1.25 1.6 0.53 0.62, com "sdr": true.)
"""
import json, os
U = os.environ.get("RAW", "brutos") + "/"
V = json.load(open("voz.json"))
P = {p["id"]: (p["t"], p["end"]) for p in V["pieces"]}
mid = lambda a, b: round((P[a][1] + P[b][0]) / 2, 3)  # corte de cena na pausa entre dois trechos
B1, B2, B3, B4, B5 = mid("c02", "c03"), mid("c03", "c04"), mid("c04", "c05"), mid("c06", "c07"), mid("c10", "c11")
TT = round(V["total"] + 1.0, 3)  # CTA fica ~1 s na tela depois da fala
# o visor fica acima da faixa de legenda (y 1300): zoom + foco embaixo sobem o número no quadro
segs = [{"src": U + "IMG_1690.mov", "start": 0.0, "end": B1, "zooms": [[0, 1.0]], "yfocus": 0.5},
        {"src": U + "IMG_1690.mov", "start": B1, "end": B2, "zooms": [[0, 1.6]], "yfocus": 1.0},
        {"bg": "0x141210", "start": 0, "end": B3 - B2},
        {"src": U + "IMG_1701.mov", "start": 10.0, "end": 10.0 + B4 - B3, "zooms": [[0, 1.0], [(B4 - B3) / 2, 1.15]]},
        {"src": U + "IMG_1700.mov", "start": 3.0, "end": 3.0 + B5 - B4, "zooms": [[0, 1.12]]},
        {"src": U + "IMG_1690.mov", "start": 3.0, "end": 3.0 + TT - B5, "zooms": [[0, 1.6]], "yfocus": 1.0, "dim": 0.4}]
T = sum(s["end"] - s["start"] for s in segs)
TXT = {"c01": "se você pesa todo dia", "c02": "para de confiar nesse *número*",
       "c03": "seu peso pode variar até *2* *kg* de um dia pro outro",
       "c04": "água carboidrato do dia anterior ciclo menstrual tudo isso pode estar influenciando no peso da balança",
       "c05": "e se você treina você pode estar ganhando *músculo* e perdendo *gordura*",
       "c06": "e a balança mantendo o *mesmo* *peso*", "c07": "por isso acompanho meus alunos pela",
       "c08": "*cintura*", "c09": "*fotos*", "c10": "e a média de peso perdido semanalmente",
       }  # c11-c12 (CTA): sem legenda embaixo; o texto grande do CTA já está na tela
cues = []
for k, txt in TXT.items():
    a, b = P[k]; w = txt.split(); blocks = [w[i:i + 3] for i in range(0, len(w), 3)]
    if len(blocks) > 1 and len(blocks[-1]) == 1:
        last = blocks.pop(); blocks[-1] += last
    L = [sum(len(x.strip("*")) + 1 for x in bl) for bl in blocks]; t = a
    for bl, l in zip(blocks, L):
        d = (b - a) * l / sum(L); cues.append({"t": round(t, 2), "end": round(t + d + 0.1, 2), "text": " ".join(bl)}); t += d
for i in range(len(cues) - 1):
    cues[i]["end"] = min(cues[i]["end"], cues[i + 1]["t"])
O, W = "\\c&H000F65FF&", "\\c&H00FFFFFF&"
POP = "\\fscx50\\fscy50\\t(0,130,\\fscx108\\fscy108)\\t(130,200,\\fscx100\\fscy100)"
t8 = lambda x, y, fs, txt, e="": "{\\an8\\pos(%d,%d)\\fs%d%s}%s" % (x, y, fs, e, txt)
box = lambda x, y, w, h, extra="": "{\\an7\\pos(%d,%d)\\p1%s\\fad(100,100)}m 0 0 l %d 0 %d %d 0 %d{\\p0}" % (x, y, extra, w, w, h, h)
item = lambda y, mark, cor, txt: "{\\an7\\pos(140,%d)\\fs96\\fad(80,0)}{\\fnDejaVu Sans\\b1%s}%s {\\fnOpen Sans Condensed\\b0%s}%s" % (y, cor, mark, W, txt)
ov = []
A = lambda a, b, s, l=2, st="Big": ov.append({"t": round(a, 2), "end": round(b, 2), "ass": s, "layer": l, "style": st})
# gancho: foto da balança
A(0.05, B1, t8(540, 900, 160, "SE PESA {%s}TODO DIA?" % O, POP))
A(P["c02"][0], B1, t8(540, 1080, 96, "PARA DE CONFIAR NESSE NÚMERO", "\\fad(60,0)"))
A(B1, B2, t8(540, 300, 230, "{%s}ATÉ 2 KG" % O, POP))
A(B1 + 0.5, B2, t8(540, 540, 90, "DE UM DIA PRO OUTRO", "\\fad(80,0)"))
# por que varia (cena gráfica)
a4, b4 = P["c04"]; dur4 = b4 - a4
A(B2, B3, t8(540, 330, 110, "O QUE MEXE NA {%s}BALANÇA" % O, POP))
A(B2 + 0.02, B3, box(80, 520, 920, 430, "\\1c&H171A1C&\\1a&H00&\\bord4\\3c&H000F65FF&"), 1, "Box")
A(a4 + 0.05, B3, item(550, "•", O, "ÁGUA"))
A(a4 + dur4 * 0.08, B3, item(680, "•", O, "CARBOIDRATO DE ONTEM"))
A(a4 + dur4 * 0.30, B3, item(810, "•", O, "CICLO MENSTRUAL"))
A(a4 + dur4 * 0.62, B3, t8(540, 1010, 120, "{%s}NÃO É GORDURA" % O, "\\frz-4" + POP))
# recomposição (esteira)
a5, b5 = P["c05"]
A(a5 + (b5 - a5) * 0.55, B4, box(80, 280, 920, 420), 1, "Box")
A(a5 + (b5 - a5) * 0.55, B4, item(305, "+", O, "MÚSCULO"))
A(a5 + (b5 - a5) * 0.85, B4, item(430, "−", O, "GORDURA"))
A(P["c06"][0] + 0.3, B4, item(555, "=", O, "MESMO PESO"))
# como acompanha (esteira)
A(P["c07"][0], B5, box(80, 280, 920, 420), 1, "Box")
A(P["c07"][0], B5, t8(540, 300, 80, "O QUE EU {%s}ACOMPANHO" % O, "\\fad(80,0)"))
A(P["c08"][0], B5, item(410, "✓", O, "CINTURA"))
A(P["c09"][0], B5, item(520, "✓", O, "FOTOS"))
A(P["c10"][0], B5, item(630, "✓", O, "MÉDIA DA SEMANA"))
# CTA (cena gráfica)
A(B5, T, t8(540, 300, 100, "ACOMPANHAMENTO QUE", "\\fad(80,0)"))
A(B5 + 0.1, T, t8(540, 420, 120, "OLHA O QUE {%s}IMPORTA" % O, POP))
A(P["c12"][0] + 0.25, T, t8(540, 1120, 110, "MANDA"))
A(P["c12"][0] + 0.25, T, t8(540, 1240, 230, "{%s}TREINO" % O, "\\t(0,250,\\fscx115\\fscy115)\\t(250,500,\\fscx100\\fscy100)\\t(500,750,\\fscx112\\fscy112)\\t(750,1000,\\fscx100\\fscy100)"))
A(P["c12"][0] + 0.25, T, t8(540, 1510, 95, "NO DIRECT"))
json.dump({"name": "reel-balanca", "voice": "voz.wav", "segments": segs, "cues": cues, "overlays": ov},
          open("spec.json", "w"), ensure_ascii=False, indent=1)
print("T", round(T, 2), "voz", V["total"], len(cues))
