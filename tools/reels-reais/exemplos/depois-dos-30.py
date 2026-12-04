"""Exemplo aprovado (Depois dos 30: fala para a câmera, tempo 1.5). Gera spec.json na pasta atual; depois: python3 tools/reels-reais/build.py spec.json
Vídeos brutos em $RAW (padrão: ./brutos/), com os nomes do iPhone.
"""
import json, os
U = os.environ.get("RAW", "brutos") + "/"
H0,H1=0.25,4.70; B0,B1=1.30,17.75; C0,C1=0.55,8.05
hd=H1-H0; bd=B1-B0
h=lambda s: s-H0                 # hook src->final
b=lambda s: hd+(s-B0)            # body
c=lambda s: hd+bd+(s-C0)         # cta
T=hd+bd+(C1-C0)
segs=[{"src":U+"IMG_1692.mov","start":H0,"end":H1,"zooms":[[0,1.0],[h(2.6),1.14]]},
      {"src":U+"IMG_1694.mov","start":B0,"end":B1,"zooms":[[0,1.0],[3.75-B0,1.15],[7.85-B0,1.0],[11.4-B0,1.12],[15.75-B0,1.22]]},
      {"src":U+"IMG_1696.mov","start":C0,"end":C1,"zooms":[[0,1.0],[5.0-C0,1.15]]}]
cues=[(h(2.6),h(3.35),"todo ano"),(h(3.45),hd,"mesmo sem *perceber*"),
 (b(1.35),b(2.85),"a perda média de massa muscular"),(b(3.6),b(5.0),"é de *3 a 8%*"),(b(5.0),b(5.9),"por *década*"),
 (b(6.15),b(7.3),"e menos músculo"),(b(7.8),b(8.4),"significa"),(b(8.4),b(9.4),"menor capacidade"),(b(9.4),b(10.6),"de gastar *energia*"),
 (b(11.55),b(12.4),"menor capacidade"),(b(12.4),b(13.7),"de síntese *proteica*"),(b(13.85),b(14.8),"menor capacidade"),(b(14.8),b(15.7),"de produzir *força*"),
 (b(15.75),b(16.6),"mas fica calmo"),(b(16.7),hd+bd,"isso dá pra *reverter*"),
 (c(0.65),c(2.0),"passou dos *30*"),(c(2.0),c(3.0),"e quer começar"),(c(3.0),c(4.6),"do *jeito certo*?"),
 (c(5.0),c(5.9),"envia a palavra"),(c(5.9),c(7.0),"*treino* no direct"),(c(7.0),T,"que eu te respondo")]
O="\\c&H000F65FF&"; W="\\c&H00FFFFFF&"
POPB="\\fscx50\\fscy50\\t(0,150,\\fscx108\\fscy108)\\t(150,230,\\fscx100\\fscy100)"
box=lambda y,hh: "{\\an7\\pos(80,%d)\\p1\\fad(120,120)}m 0 0 l 920 0 920 %d 0 %d{\\p0}"%(y,hh,hh)
item=lambda y,txt: "{\\an7\\pos(130,%d)\\fs100\\fad(80,0)}{\\fnDejaVu Sans%s}↓ {\\fnOpen Sans Condensed%s}%s"%(y,O,W,txt)
ov=[(0.12,hd,"{\\an8\\pos(540,300)%s}DEPOIS DOS {%s}30"%(POPB,O),2,"Big"),
 (h(1.45),hd,"{\\an8\\pos(540,470)\\fs125%s}VOCÊ PERDE {%s}MÚSCULO"%(POPB,O),2,"Big"),
 (b(3.55),b(7.3),box(280,450),1,"Box"),
 (b(3.6),b(7.3),"{\\an8\\pos(540,290)\\fs250%s\\fad(0,120)}{%s}3–8%%"%(POPB,O),2,"Big"),
 (b(5.0),b(7.3),"{\\an8\\pos(540,570)\\fs82\\fad(100,120)}MENOS MÚSCULO POR DÉCADA",2,"Big"),
 (b(5.0),b(7.3),"{\\an8\\pos(540,675)\\fs34\\c&H00CCCCCC&\\fad(100,120)}Volpi et al., 2004 · Curr Opin Clin Nutr Metab Care",2,"Small"),
 (b(9.4),b(15.75),box(280,420),1,"Box"),
 (b(9.4),b(15.75),item(310,"GASTO DE ENERGIA"),2,"Big"),
 (b(12.4),b(15.75),item(435,"SÍNTESE PROTEICA"),2,"Big"),
 (b(14.8),b(15.75),item(560,"FORÇA"),2,"Big"),
 (b(16.7),hd+bd,"{\\an8\\pos(540,330)\\fs145\\frz-4\\fscx40\\fscy40\\t(0,150,\\fscx112\\fscy112)\\t(150,230,\\fscx100\\fscy100)}DÁ PRA {%s}REVERTER"%O,2,"Big"),
 (c(5.9),T,"{\\an8\\pos(540,290)\\fs120}MANDA",2,"Big"),
 (c(5.9),T,"{\\an8\\pos(540,430)\\fs220%s\\t(0,250,\\fscx115\\fscy115)\\t(250,500,\\fscx100\\fscy100)\\t(500,750,\\fscx112\\fscy112)\\t(750,1000,\\fscx100\\fscy100)\\t(1000,1250,\\fscx112\\fscy112)\\t(1250,1500,\\fscx100\\fscy100)}TREINO"%O,2,"Big"),
 (c(5.9),T,"{\\an8\\pos(540,690)\\fs95}NO DIRECT",2,"Big")]
json.dump({"name":"reel-depois-dos-30",
 "segments":segs,"cues":[{"t":round(a,2),"end":round(e,2),"text":t} for a,e,t in cues],
 "overlays":[{"t":round(a,2),"end":round(e,2),"ass":s,"layer":l,"style":st} for a,e,s,l,st in ov]},open("spec.json","w"),ensure_ascii=False,indent=1)
print("T",T)

d=json.load(open("spec.json")); d["tempo"]=1.5; json.dump(d,open("spec.json","w"),ensure_ascii=False,indent=1)
