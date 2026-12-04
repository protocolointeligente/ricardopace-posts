"""Identidade @personal.ricardopace para os scripts Python (capa, legendas libass).
Lê brand/tokens.json, a mesma fonte do brand.css."""
import json, os

DIR = os.path.dirname(os.path.abspath(__file__))
TOKENS = json.load(open(os.path.join(DIR, "tokens.json"), encoding="utf-8"))
COR = TOKENS["cores"]
FONTS_DIR = os.path.join(DIR, "fonts")
FONTE_TITULO = os.path.join(DIR, TOKENS["fontes"]["titulo"]["arquivo"])
FONTE_TEXTO = os.path.join(DIR, TOKENS["fontes"]["texto"]["pesos"]["400"])
FONTE_TEXTO_BOLD = os.path.join(DIR, TOKENS["fontes"]["texto"]["pesos"]["700"])
FAMILIA_TITULO = TOKENS["fontes"]["titulo"]["familia"]
FAMILIA_TEXTO = TOKENS["fontes"]["texto"]["familia"]
LOGOS = os.path.join(DIR, "kit", "logos")


def rgb(hexcor):
    h = hexcor.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ass(hexcor, alpha=0):
    """Cor no formato do libass (&HAABBGGRR&)."""
    r, g, b = rgb(hexcor)
    return f"&H{alpha:02X}{b:02X}{g:02X}{r:02X}&"


def ffmpeg(hexcor):
    return "0x" + hexcor.lstrip("#")
