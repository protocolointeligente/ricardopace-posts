"""Capa chamativa do Reel (1080×1920) no padrão do brandbook (brand/): Open Sans Condensed Bold,
branco + laranja #FF650F, etiqueta de chamada em Liberation Sans Bold.

Uso: python3 tools/reels-reais/capa.py capa.json
  capa.json: {"frame": "video.mov", "at": 2.0, "out": "capa.png", "pill": "MITO OU VERDADE?",
              "lines": [["CARDIO EM JEJUM", "branco", 200], ["GORDURA?", "laranja", 240]],
              "zoom": 1.0, "yfocus": 0.0}
  zoom/yfocus: reenquadram o frame (ex.: zoom 1.2 + yfocus 0.85 sobe o rosto para cima do título).
  "frame" pode ser foto (.jpg/.png): entra direto, sem conversão de HDR.
  "topo": true põe o título no alto (y 420) e escurece de cima para baixo, para não cobrir o assunto
  que está na metade de baixo (ex.: o visor da balança).

Todo o texto fica entre y 240 e 1680, a área que aparece no recorte 3:4 da grade do perfil;
grava também <out>-grade.jpg com esse recorte para conferir.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "brand"))
import brand  # identidade: brand/tokens.json (Brandbook RP / Personal Trainer)
COR = {"branco": (255, 255, 255), "laranja": brand.rgb(brand.COR["laranja"])}
BK = brand.rgb(brand.COR["preto"])
TM = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920")  # mesmo HDR→SDR do build.py

C = json.load(open(sys.argv[1]))
titulo = lambda s: ImageFont.truetype(brand.FONTE_TITULO, s)
texto = lambda s: ImageFont.truetype(brand.FONTE_TEXTO_BOLD, s)

TRANSP = C.get("transparente", False)  # camada RGBA só com degradê + título, para abrir o Reel com a capa por cima do vídeo
if TRANSP:
    im = None
elif C["frame"].lower().endswith((".jpg", ".jpeg", ".png")):
    from PIL import ImageOps
    im = ImageOps.exif_transpose(Image.open(C["frame"])).convert("RGB")
    s = max(1080 / im.width, 1920 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - 1080) // 2, (im.height - 1920) // 2
    im = im.crop((x, y, x + 1080, y + 1920))
else:
    frame = C["out"] + ".frame.png"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(C.get("at", 1.0)), "-i", C["frame"],
                    "-frames:v", "1", "-vf", TM, frame], check=True)
    im = Image.open(frame).convert("RGB"); os.remove(frame)
z = C.get("zoom", 1.0)
if z != 1.0 and not TRANSP:
    im = im.resize((int(1080 * z), int(1920 * z)), Image.LANCZOS)
    x, y = (im.width - 1080) // 2, int((im.height - 1920) * C.get("yfocus", 0.0))
    im = im.crop((x, y, x + 1080, y + 1920))
if not TRANSP:
    im = ImageEnhance.Contrast(im).enhance(1.08)

# degradê escuro de baixo para cima: o texto fica legível sobre qualquer fundo
TOPO = C.get("topo", False)
g = Image.new("L", (1, 1920))
for y in range(1920):
    if TOPO:  # escuro em cima (título), assunto visível embaixo; rodapé escurece para o @
        a = max(0, min(235, int((1150 - y) / 800 * 235))) if y < 1150 else min(200, max(0, int((y - 1500) / 300 * 200)))
    else:
        a = 0 if y < 560 else min(240, int((y - 560) / 700 * 240))
    g.putpixel((0, y), a)
if TRANSP:
    im = Image.new("RGBA", (1080, 1920), BK + (0,)); im.putalpha(g.resize((1080, 1920)))
else:
    im = Image.composite(Image.new("RGB", (1080, 1920), BK), im, g.resize((1080, 1920)))
d = ImageDraw.Draw(im)
if not TRANSP:
    d.rectangle([0, 0, 1080, 14], fill=COR["laranja"])

# linhas empilhadas a partir de y 880, cada uma reduzida até caber em 960 px
y = 420 if TOPO else 880
d_pill = C.get("pill")
if d_pill:
    pf = texto(46); tw = d.textlength(d_pill, font=pf); px = (1080 - tw) / 2
    d.rounded_rectangle([px - 34, y - 120, px + tw + 34, y - 40], radius=40, fill=COR["laranja"])
    d.text((540, y - 80), d_pill, font=pf, fill=BK, anchor="mm")
for text, cor, size in C["lines"]:
    while d.textlength(text, font=titulo(size)) > 960:
        size -= 4
    f = titulo(size)
    sh = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((546, y + 8), text, font=f, fill=(0, 0, 0, 190), anchor="ma")
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    im = Image.alpha_composite(im, sh) if TRANSP else (im.paste(sh, (0, 0), sh) or im)
    d = ImageDraw.Draw(im)
    d.text((540, y), text, font=f, fill=COR[cor], anchor="ma", stroke_width=3, stroke_fill=BK)
    y += int(size * 1.13)
if y > 1600:
    print(f"aviso: o texto termina em y={y}, abaixo da área segura da grade (1600); reduza os tamanhos")
if not TRANSP:
    d.text((540, 1625), C.get("handle", "@personal.ricardopace"), font=texto(36), fill=(220, 220, 220), anchor="mm")
im.save(C["out"])
if TRANSP:
    print("ok ->", C["out"]); sys.exit(0)
im.crop((0, 240, 1080, 1680)).resize((360, 480)).save(C["out"].rsplit(".", 1)[0] + "-grade.jpg")
print("ok ->", C["out"])
