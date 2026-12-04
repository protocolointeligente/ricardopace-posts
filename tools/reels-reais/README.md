# Reels com gravação real (@personal.ricardopace)

Reel com o Ricardo de verdade: fala para a câmera, voz gravada à parte sobre cenas de academia, ou os dois.
Vídeo com gente real retém mais do que motion puro no nicho 30+. O motion (legendas, cartões, carimbos)
entra como camada por cima da gravação.

Estrutura igual à dos outros Reels: **gancho → conteúdo → CTA → vinheta**.

## Arquivos

| Arquivo | Papel |
|---|---|
| `build.py` | Monta o Reel a partir de um `spec.json`: cortes, zoom alternado, conversão HDR→SDR, legendas e overlays ASS, barra de progresso, vinheta, versões com e sem trilha em −14 LUFS |
| `voz.py` | Enxuga uma fala gravada à parte: junta os trechos escolhidos com pausas curtas e acelera (ex.: 1.5x) |
| `asr.py` | Transcrição local (Whisper small, sherpa-onnx) para achar takes, cortes e tempos de legenda |
| `capa.py` | Capa 1080×1920 no padrão Pace, com texto dentro do recorte 3:4 da grade (frame de vídeo ou foto; título embaixo ou no alto) |
| `kb.py` | Foto -> clipe com zoom lento (Ken Burns), para quando não há vídeo da cena |
| `trilha.py` | Trilha sintetizada (sem direitos de terceiros) para a versão com trilha |
| `../../brand/` | Identidade do brandbook (cores, Open Sans Condensed Bold e Liberation Sans em TTF), lida pelo libass e pela capa via `brand.py` |
| `exemplos/` | Os dois primeiros Reels aprovados (29/11/2026), reproduzíveis |

## Instalação

```bash
pip install --break-system-packages sherpa-onnx pillow numpy soundfile
mkdir -p /home/claude/asr && curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C /home/claude/asr
# vinheta: tools/gfx/vinheta.mp4 (a mesma dos outros Reels); o modelo do Whisper fica fora do repo
```

FFmpeg precisa ter `zscale` e `libass`. A fonte DejaVu Sans (setas ↓ e ✓ ✗) vem do sistema.

## Fluxo

1. **Mapear os takes.** Extraia o áudio (`ffmpeg -i IMG.mov -map 0:a:0 -ac 1 -ar 16000 a.wav`) e rode
   `asr.py texto *.wav`. Classifique cada take: gancho, fala, CTA, cena de apoio, descarte.
2. **Conferir o conteúdo antes de editar.** Erro factual na fala sai do vídeo (ex.: "3 a 8% **ao ano**"
   em vez de "por década"; "se você **não** se sente fraco, come antes"). Avise o Ricardo do que foi cortado.
3. **Tempos.** Áudio de academia tem música ao fundo e não tem pausa detectável: use `asr.py progressivo`
   (a palavra aparece quando termina). Voz gravada à parte (áudio limpo): `asr.py pausas`.
4. **Voz à parte:** escreva os trechos em JSON e rode `voz.py trechos.json voz15.wav 1.5`.
   O `voz15.json` traz o início e o fim de cada trecho no tempo final.
5. **Spec:** copie um script de `exemplos/` e troque takes, legendas e overlays.
6. **Render:** `python3 tools/reels-reais/build.py spec.json` (rode numa pasta de trabalho fora do repo:
   os brutos e os intermediários não são versionados).
7. **Capa:** `python3 tools/reels-reais/capa.py capa.json` e confira o `-grade.jpg`.
8. **Conferência:** transcreva cada corte (nenhuma palavra comida), olhe frames do MP4 final e meça
   o loudness (I entre −15 e −13 LUFS).

## Regras aprendidas

- **HDR do iPhone.** Os vídeos vêm em HLG/BT.2020. Sem conversão, o arquivo final sai marcado como HDR,
  o celular satura tudo e o **laranja vira vermelho**. O `build.py` converte para SDR BT.709 (tonemap
  mobius) e marca as saídas como BT.709.
- **Fala em 1.5x.** O Ricardo fala devagar; 1.5x é o padrão aprovado. Com voz à parte, só a voz acelera
  (as cenas seguem em velocidade normal); com fala para a câmera, use `"tempo": 1.5` no spec, que acelera
  vídeo e áudio juntos. 2x fica rápido demais para português.
- **Sem deriva de A/V.** Cada corte é feito em número exato de frames; cortes contínuos do mesmo take
  servem só para trocar o zoom.
- **Pausas dentro da frase.** Com música ao fundo, cortar pausas internas come palavras ("é **de** 3 a 8%").
  Corte só nas pontas, ou confirme transcrevendo.
- **Repetição.** Se o gancho e a fala começam com a mesma frase, corte a da fala.
- **Legendas:** Open Sans Condensed Bold caixa alta (brandbook), até 3 palavras por bloco, destaque `*palavra*` em laranja, faixa de
  y 1300–1470. Overlays na faixa de y 280–720. Referência curta na tela quando citar estudo.
- **CTA:** "MANDA TREINO NO DIRECT" pulsando no fim; a vinheta fecha.
- **Entrega:** versão sem trilha (para música do Instagram) e com trilha sintetizada, capa PNG e legenda do post.

## Publicação (igual aos outros posts)

1. Pasta do post `AAAA-MM-DD-slug/` com `reel.mp4` (a versão **com trilha**: pela API não dá para pôr
   música do Instagram) e `capa.jpg`.
2. Registro na fila do Airtable (base "Instagram @personal.ricardopace — Fila de posts", tabela Posts):
   Formato Reel, URLs da mídia e Capa (URL) no GitHub Pages
   (`https://protocolointeligente.github.io/ricardopace-posts/<pasta>/reel.mp4`), legenda com a referência.
3. Status **Para aprovar**. Só o Ricardo passa para Aprovado; aí o Windsor publica na data/hora.
