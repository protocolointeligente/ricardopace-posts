"""Reel com gravação real: cortes + zoom alternado + legendas (Open Sans Condensed, brandbook) + barra de progresso + vinheta no fim.

Uso: python3 tools/reels-reais/build.py spec.json   (gera <name>-sem-trilha.mp4 e <name>-com-trilha.mp4 ao lado do spec)

spec.json:
  name        nome dos arquivos de saída
  segments    [{src, start, end, zooms:[[t_rel, z], ...], speed?, dim?, sdr?}]  (sdr: true = fonte já em SDR, ex. foto) ou {bg:"0x141210", start:0, end:dur} (cena gráfica)
  cues        [{t, end, text}] legendas no tempo final; *palavra* = destaque laranja
  overlays    [{t, end, ass, layer?, style?}] eventos ASS crus (Big, Small, Box)
  voice       (opcional) WAV de voz gravada à parte; o áudio dos clipes é descartado
  tempo       (opcional) acelera vídeo + fala do corpo (ex.: 1.5); só para quem aparece falando
  vinheta     (opcional) padrão: tools/gfx/vinheta.mp4 (a vinheta oficial, 3,6 s, sempre no fim)
  music       (opcional, padrão true) também gera a versão com trilha sintetizada (trilha.py) com ducking

Vídeo do iPhone vem em HDR (HLG/BT.2020): todo clipe é convertido para SDR BT.709 e marcado como tal.
Sem isso o celular lê o arquivo como HDR, satura as cores e o laranja da marca vira vermelho.
"""
import json, subprocess, sys, os, re

S = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, 30
OUT = os.path.dirname(os.path.abspath(sys.argv[1]))
TMP = os.path.join(OUT, "tmp_" + S["name"]); os.makedirs(TMP, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))          # tools/reels-reais
TOOLS = os.path.dirname(HERE)                               # tools
sys.path.insert(0, os.path.join(os.path.dirname(TOOLS), "brand"))
import brand                                                # identidade: brand/tokens.json (Brandbook RP / Personal Trainer)
FONTS = brand.FONTS_DIR                                     # Open Sans Condensed Bold + Liberation Sans (SIL OFL), em TTF para o libass
ORANGE = brand.ass(brand.COR["laranja"])                    # #FF650F em BGR do ASS
TIT, TXT = brand.FAMILIA_TITULO, brand.FAMILIA_TEXTO
TM = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"  # iPhone HDR (HLG/BT.2020) -> SDR BT.709
TAGS = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); sys.exit(1)
    return r.stdout


# 1) sub-clipes com zoom
parts, t_cursor = [], 0.0
for si, seg in enumerate(S["segments"]):
    zooms = seg.get("zooms") or [[0, 1.0]]
    dur = seg["end"] - seg["start"]
    bounds = [z[0] for z in zooms] + [dur]
    for zi, (t0, z) in enumerate(zooms):
        t1 = bounds[zi + 1]
        if t1 - t0 < 0.05:
            continue
        p = f"{TMP}/p{si:02d}_{zi:02d}.mp4"
        zw, zh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
        yoff = seg.get("yfocus", 0.42)  # foco vertical (rosto um pouco acima do centro)
        tm = "" if seg.get("sdr") else TM  # "sdr": true para fotos/clipes já em SDR (sem tonemap)
        vf = (f"{tm}scale={zw}:{zh}:flags=lanczos,crop={W}:{H}:(in_w-{W})/2:(in_h-{H})*{yoff},"
              f"fps={FPS},setsar=1,format=yuv420p")
        N = round((t1 - t0) * FPS); D = N / FPS  # duração exata em frames: sem deriva de A/V
        af = ("highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,aresample=48000,"
              f"apad=whole_dur={D:.4f},atrim=end={D:.4f}")
        sp = seg.get("speed", 1.0)
        if seg.get("bg"):  # cena gráfica: fundo da marca, sem vídeo
            src_in = ["-f", "lavfi", "-t", f"{D + 0.2:.3f}", "-i", f"color=c={seg['bg']}:s={W}x{H}:r={FPS}"]
            vf = "format=yuv420p,setsar=1"
        else:
            src_in = ["-ss", f"{seg['start'] + t0 * sp:.3f}", "-t", f"{(D + 0.2) * sp:.3f}", "-i", seg["src"]]
            if sp != 1.0:
                vf = f"setpts=PTS/{sp}," + vf
            if seg.get("dim"):
                vf += f",eq=brightness=-{seg['dim']}:saturation=0.6"
        if S.get("voice"):  # voz gravada à parte: o áudio do clipe é descartado
            src_in += ["-f", "lavfi", "-t", f"{D + 0.2:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
            amap, af = "1:a:0", f"atrim=end={D:.4f}"
        else:
            amap = "0:a:0"
        run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + src_in + ["-map", "0:v:0", "-map", amap, "-vf", vf, "-af", af, "-frames:v", str(N),
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", *TAGS, "-c:a", "pcm_s16le", "-ac", "2", p])
        parts.append(p)
lst = f"{TMP}/list.txt"
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
body = f"{TMP}/body.mkv"
run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", body])
T = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", body]))
if S.get("voice"):
    vb = f"{TMP}/body_voz.mkv"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", body, "-i", S["voice"], "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-af", f"aresample=48000,apad=whole_dur={T:.3f},atrim=end={T:.3f}", "-c:a", "pcm_s16le", vb])
    body = vb


# 2) legendas ASS
def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def hl(text, color=ORANGE, base="&H00FFFFFF&"):
    return re.sub(r"\*(.+?)\*", lambda m: "{\\c" + color + "}" + m.group(1) + "{\\c" + base + "}", text)


POP = "{\\fscx70\\fscy70\\t(0,110,\\fscx106\\fscy106)\\t(110,180,\\fscx100\\fscy100)}"
ev = []
CLEAN = S.get("capstyle") == "clean"  # estilo "clean" (aprovado em 07/12): frase em minúsculas, sem pop nem caixa alta, sombra suave
for c in S["cues"]:
    if CLEAN:
        fs = "{\\fs%d}" % c["fs"] if c.get("fs") else ""
        ev.append(f"Dialogue: 1,{ts(c['t'])},{ts(c['end'])},CapClean,,0,0,0,,{fs}{{\\fad(60,60)\\bord5\\3a&H60&\\blur7}}{hl(c['text'])}")
    else:
        ev.append(f"Dialogue: 1,{ts(c['t'])},{ts(c['end'])},Cap,,0,0,0,,{POP}{hl(c['text'].upper())}")
for o in S.get("overlays", []):
    ev.append(f"Dialogue: {o.get('layer', 2)},{ts(o['t'])},{ts(o['end'])},{o.get('style', 'Big')},,0,0,0,,{o['ass']}")
BOX = brand.ass(brand.COR["preto"], 0x40)
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{TIT},112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,7,3,2,90,90,460,1
Style: CapClean,{TXT},56,&H00FFFFFF,&H00FFFFFF,&H90000000,&H80000000,-1,0,0,0,100,100,0,0,1,2.5,2,2,140,140,{S.get("capmargin", 470)},1
Style: Big,{TIT},150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,8,4,8,80,80,330,1
Style: Small,{TXT},40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,3,2,8,80,80,330,1
Style: Box,{TIT},10,{BOX},{BOX},&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open(f"{TMP}/subs.ass", "w").write(ass)

# 3) queima legendas + barra de progresso (laranja, 10 px no topo)
burned = f"{TMP}/burned.mp4"
run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", body,
     "-f", "lavfi", "-i", f"color=c={brand.ffmpeg(brand.COR['laranja'])}:s={W}x10:r={FPS}",
     *(["-loop", "1", "-t", f"{T:.3f}", "-i", S["intro"]["png"]] if S.get("intro") else []),
     "-filter_complex",
     (f"[2:v]format=rgba,fade=t=out:st={S['intro']['dur'] - 0.25:.2f}:d=0.25:alpha=1[ip];[0:v][ip]overlay=0:0:enable='lt(t,{S['intro']['dur']:.2f})'[b0];"
      if S.get("intro") else "[0:v]null[b0];") +  # intro: capa (título grande) por cima dos primeiros segundos
     f"[b0]ass={TMP}/subs.ass:fontsdir={FONTS}[s];[s][1:v]overlay=x='-W+W*t/{T:.3f}':y=0:shortest=1[v]",
     "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", *TAGS, "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{T:.3f}", burned])


if S.get("tempo", 1.0) != 1.0:
    k = S["tempo"]; fast = f"{TMP}/burned_fast.mp4"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", burned, "-filter_complex",
         f"[0:v]setpts=PTS/{k},fps={FPS}[v];[0:a]atempo={k}[a]", "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", *TAGS, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", fast])
    burned = fast; T = T / k


# 4) versões: só voz e com trilha discreta (ducking), + vinheta, −14 LUFS
def final(src_audio_filter, out, extra_inputs):
    V = S.get("vinheta") or os.path.join(TOOLS, "gfx", "vinheta.mp4")
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", burned, "-i", V] + extra_inputs + [
        "-filter_complex",
        src_audio_filter +
        f"[1:v]fps={FPS},scale={W}:{H},setsar=1[v1];[0:v]setsar=1[v0];[1:a]aresample=48000[a1];"
        "[v0][va][v1][a1]concat=n=2:v=1:a=1[v][a];[a]loudnorm=I=-14:TP=-1.5:LRA=11[ao]",
        "-map", "[v]", "-map", "[ao]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", *TAGS, "-pix_fmt",
        "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out]
    run(cmd)
    print("ok", out)


final("[0:a]aresample=48000[va];", f"{OUT}/{S['name']}-sem-trilha.mp4", [])
if S.get("music", True):
    mus = f"{TMP}/trilha.wav"
    run(["python3", os.path.join(HERE, "trilha.py"), mus, f"{T + 0.5:.2f}", "100"])
    final("[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.18[m];[0:a]aresample=48000,asplit=2[vo][sc];"
          "[m][sc]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=350[md];"
          "[vo][md]amix=inputs=2:normalize=0:duration=first[va];",
          f"{OUT}/{S['name']}-com-trilha.mp4", ["-i", mus])
print("T", T)
