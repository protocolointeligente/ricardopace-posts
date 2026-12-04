"""Exemplo aprovado (Cardio em jejum: voz à parte sobre cenas da esteira, fala 1.5x). Gera spec.json na pasta atual; depois: python3 tools/reels-reais/build.py spec.json
Vídeos brutos em $RAW (padrão: ./brutos/), com os nomes do iPhone.
"""
import json, os
U = os.environ.get("RAW", "brutos") + "/"
segs=[{"src":U+"IMG_1700.mov","start":0.0,"end":4.60,"zooms":[[0,1.0],[2.3,1.15]]},
 {"src":U+"IMG_1701.mov","start":0.0,"end":6.95,"zooms":[[0,1.0],[3.3,1.15]]},
 {"src":U+"IMG_1700.mov","start":4.60,"end":7.50,"zooms":[[0,1.2]]},
 {"bg":"0x141210","start":0,"end":17.55},
 {"src":U+"IMG_1700.mov","start":0,"end":5.85,"speed":0.855,"zooms":[[0,1.1]],"_s":7.5},
 {"src":U+"IMG_1701.mov","start":6.95,"end":16.85,"zooms":[[0,1.0],[7.1,1.15]]}]
# segmento com speed: start real = 7.5, duração de saída 5.85
segs[4]={"src":U+"IMG_1700.mov","start":7.5,"end":7.5+5.85,"speed":0.855,"zooms":[[0,1.1]]}
T=sum(s["end"]-s["start"] for s in segs)
ph=[(2.98,4.41,"porém só durante o *treino*"),(4.75,7.61,"o exercício aeróbico em jejum ele realmente"),
 (8.39,11.35,"mobiliza mais *gordura* para fornecer energia"),(11.69,14.23,"porém esse déficit ele é *compensado* ao longo do dia"),
 (14.57,17.37,"diversos estudos já fizeram essa comparação"),(17.71,18.52,"dois grupos"),(18.77,20.23,"um grupo treinando em *jejum*"),
 (20.42,23.29,"outro grupo treinando *sem* *estar* *em* *jejum*"),(23.63,24.93,"e ambos os grupos"),
 (25.17,28.26,"com a *mesma* dieta com a *mesma* quantidade calórica"),(28.6,29.5,"qual foi o resultado?"),
 (29.84,31.76,"o déficit é *praticamente* o *mesmo*"),(32.1,34.08,"se você se sente bem treinando em jejum"),(34.35,34.75,"tudo *bem*"),
 (35.11,36.55,"se sente *fraco*, *tonto*?"),(36.77,37.62,"*come* *antes*"),
 (37.96,44.65,"quer um cardio certinho ajustado pra sua realidade pra sua necessidade e a forma como você se sente melhor?"),
 (44.99,46.34,"manda *treino* no direct")]
cues=[]
for a,b,txt in ph:
    w=txt.split(); blocks=[w[i:i+3] for i in range(0,len(w),3)]
    if len(blocks)>1 and len(blocks[-1])==1:
        last=blocks.pop(); blocks[-1]+=last
    L=[sum(len(x.strip('*'))+1 for x in bl) for bl in blocks]; tot=sum(L); t=a
    for bl,l in zip(blocks,L):
        d=(b-a)*l/tot; cues.append({"t":round(t,2),"end":round(t+d+0.12,2),"text":" ".join(bl)}); t+=d
for i in range(len(cues)-1):  # sem sobreposição
    cues[i]["end"]=min(cues[i]["end"],cues[i+1]["t"])
O="\\c&H000F65FF&"; W="\\c&H00FFFFFF&"
POP="\\fscx50\\fscy50\\t(0,150,\\fscx108\\fscy108)\\t(150,230,\\fscx100\\fscy100)"
def t8(x,y,fs,txt,extra=""): return "{\\an8\\pos(%d,%d)\\fs%d%s}%s"%(x,y,fs,extra,txt)
box=lambda x,y,w,h: "{\\an7\\pos(%d,%d)\\p1\\fad(120,120)}m 0 0 l %d 0 %d %d 0 %d{\\p0}"%(x,y,w,w,h,h)
ov=[]
A=lambda a,b,s,l=2,st="Big": ov.append({"t":round(a,2),"end":round(b,2),"ass":s,"layer":l,"style":st})
# gancho
A(0.08,2.30,t8(540,300,150,"CARDIO EM JEJUM",POP))
A(0.80,2.30,t8(540,470,120,"QUEIMA MAIS {%s}GORDURA?"%O,POP))
A(2.32,4.60,t8(540,320,190,"{%s}QUEIMA…"%O,"\\frz-5"+POP))
A(2.98,4.60,t8(540,560,100,"SÓ DURANTE O TREINO","\\fad(80,0)"))
# fisiologia
A(8.35,11.55,box(80,280,920,430),1,"Box")
A(8.39,11.55,t8(540,295,190,"{%s}+ GORDURA"%O,POP+"\\fad(0,100)"))
A(9.2,11.55,t8(540,520,86,"COMO COMBUSTÍVEL","\\fad(80,100)"))
A(9.2,11.55,t8(540,625,40,"durante o exercício","\\c&H00CCCCCC&\\fad(80,100)"),2,"Small")
A(11.69,14.45,t8(540,320,160,"{%s}COMPENSADO"%O,POP))
A(12.4,14.45,t8(540,510,96,"AO LONGO DO DIA","\\fad(80,0)"))
# cena gráfica dos estudos
A(14.57,17.6,t8(540,520,140,"DIVERSOS {%s}ESTUDOS"%O,POP))
A(15.6,17.6,t8(540,700,70,"COMPARARAM","\\fad(100,0)"))
A(17.71,28.55,t8(540,330,110,"{%s}2{%s} GRUPOS"%(O,W),POP))
A(18.70,28.55,box(70,520,450,330).replace("\\p1","\\p1\\1c&H171A1C&\\1a&H00&\\bord4\\3c&H000F65FF&"),1,"Box")
A(18.77,28.55,t8(295,560,110,"JEJUM",POP))
A(19.4,28.55,t8(295,720,40,"cardio sem comer","\\c&H00CCCCCC&\\fad(80,0)"),2,"Small")
A(20.35,28.55,box(560,520,450,330).replace("\\p1","\\p1\\1c&H171A1C&\\1a&H00&\\bord4\\3c&H00FFFFFF&"),1,"Box")
A(20.42,28.55,t8(785,560,95,"ALIMENTADO",POP))
A(21.1,28.55,t8(785,720,40,"comeu antes","\\c&H00CCCCCC&\\fad(80,0)"),2,"Small")
A(25.17,28.55,t8(540,930,78,"{%s}MESMA{%s} DIETA · {%s}MESMAS{%s} CALORIAS"%(O,W,O,W),"\\fad(100,0)"))
A(28.6,29.84,t8(540,560,170,"RESULTADO?",POP))
A(29.84,32.0,t8(540,420,250,"{%s}EMPATE"%O,"\\frz-6"+POP))
A(30.3,32.0,t8(540,760,72,"PERDA DE GORDURA PRATICAMENTE IGUAL","\\fad(100,0)"))
A(30.3,32.0,t8(540,880,36,"Schoenfeld et al., 2014 · J Int Soc Sports Nutr · doi 10.1186/s12970-014-0054-7","\\c&H00BBBBBB&\\fad(100,0)"),2,"Small")
# prática
A(32.05,37.85,box(80,280,920,300),1,"Box")
A(32.1,37.85,"{\\an7\\pos(120,305)\\fs88\\fad(80,0)}{\\fnDejaVu Sans\\b1\\c&H00FFFFFF&}✓ {\\fnOpen Sans Condensed\\b0}BEM EM JEJUM? {%s}OK"%O)
A(35.11,37.85,"{\\an7\\pos(120,430)\\fs88\\fad(80,0)}{\\fnDejaVu Sans\\b1%s}✗ {\\fnOpen Sans Condensed\\b0%s}FRACO? {%s}COME ANTES"%(O,W,O))
# CTA
A(37.96,44.95,t8(540,320,130,"CARDIO {%s}AJUSTADO"%O,POP))
A(38.8,44.95,t8(540,480,96,"PRA SUA REALIDADE","\\fad(80,0)"))
A(44.99,T,t8(540,290,120,"MANDA"))
A(44.99,T,t8(540,430,220,"{%s}TREINO"%O,"\\t(0,250,\\fscx115\\fscy115)\\t(250,500,\\fscx100\\fscy100)\\t(500,750,\\fscx112\\fscy112)\\t(750,1000,\\fscx100\\fscy100)\\t(1000,1250,\\fscx112\\fscy112)\\t(1250,1500,\\fscx100\\fscy100)"))
A(44.99,T,t8(540,690,95,"NO DIRECT"))
json.dump({"name":"reel-cardio-em-jejum","voice":"voz.wav",
 "segments":segs,"cues":cues,"overlays":ov},open("spec.json","w"),ensure_ascii=False,indent=1)
print("T",T,len(cues))
# --- fala 1.5x: voz acelerada e todos os tempos divididos por K; imagens seguem em velocidade normal
K=1.5
d=json.load(open("spec.json"))
d["voice"]="voz15.wav"
for c in d["cues"]+d["overlays"]:
    c["t"]=round(c["t"]/K,3); c["end"]=round(c["end"]/K,3)
for sg in d["segments"]:
    dur=(sg["end"]-sg["start"])/K
    if sg.get("speed"): sg["speed"]=1.0; dur=(sg["end"]-sg["start"])/K
    sg["end"]=round(sg["start"]+dur,3)
    if "zooms" in sg: sg["zooms"]=[[round(a/K,3),z] for a,z in sg["zooms"]]
json.dump(d,open("spec.json","w"),ensure_ascii=False,indent=1)
print("T1.5", sum(s["end"]-s["start"] for s in d["segments"]))
