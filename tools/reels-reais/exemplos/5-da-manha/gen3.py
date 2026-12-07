import os
import json
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cuts.py")).read())
segs=[];bounds=[];t=0
for i,(c,a,d,k) in enumerate(CUTS):
    z=[[0,1.0]] if i%2==0 else [[0,1.06]]
    segs.append({"src":f"cuts/f{i}.mp4","start":0.0,"end":d,"zooms":z,"sdr":True}); bounds.append((t,t+d,k)); t+=d
T=t
ph=[(0.05,1.10,"5 da manhã,"),(1.10,2.25,"a casa toda dormindo"),(2.43,3.42,"e você ali treinando"),
(3.78,5.02,"não é porque sobra tempo,"),(5.23,7.53,"é porque é o único horário que é somente seu"),
(7.93,9.31,"ninguém vê esse esforço"),(9.59,10.52,"não tem aplauso,"),(10.73,11.56,"não tem foto"),
(11.82,14.05,"tem você, que escolheu você"),(14.22,15.72,"antes de cuidar de todo mundo"),
(16.18,17.08,"isso não é vaidade,"),(17.39,19.77,"é a disciplina mais silenciosa que existe"),
(20.38,21.70,"e é essa disciplina"),(21.97,23.38,"que constrói o resultado que dura"),
(23.96,24.73,"se isso é você,"),(24.93,25.66,"salva esse vídeo"),(25.83,27.0,"e manda pra aquela amiga guerreira"),
(27.0,28.1,"que também acorda no escuro"),(28.1,29.32,"pra não desistir de si mesma")]
def kind(tm):
    for a,b,k in bounds:
        if a<=tm<b: return k
    return "L"
cues=[]
for i,(a,b,txt) in enumerate(ph):
    end=b+0.15
    if i+1<len(ph) and ph[i+1][0]-b<0.45: end=ph[i+1][0]
    fs=84 if i==0 else (64 if kind((a+b)/2)=="L" else 54)
    cues.append({"t":a,"end":round(end,2),"text":txt,"fs":fs})
cues[-1]["end"]=round(T,2)
ov=[]
# nome (lower third), estilo da referência, uma vez só
ov.append({"t":3.75,"end":6.3,"layer":3,"style":"Big","ass":"{\\an1\\pos(90,1250)\\fs78\\bord0\\shad2\\4a&H50&\\blur0.6\\fad(200,250)}RICARDO PACE"})
ov.append({"t":3.95,"end":6.3,"layer":3,"style":"Small","ass":"{\\an1\\pos(94,1300)\\fs30\\bord0\\shad2\\4a&H50&\\fsp6\\c&H000F65FF&\\fad(200,250)}PERSONAL TRAINER"})
json.dump({"name":"reel-5-da-manha-v3","voice":"voz13.wav","capstyle":"clean","capmargin":440,"segments":segs,"cues":cues,"overlays":ov},open("spec2.json","w"),ensure_ascii=False,indent=1)
print(T)
