# Reels com gravação real (@personal.ricardopace)

Reel com o Ricardo de verdade: fala para a câmera, voz gravada à parte sobre cenas de academia, ou os dois.
Vídeo com gente real retém mais do que motion puro no nicho 30+. O motion (legendas, cartões, carimbos)
entra como camada por cima da gravação.

Estrutura igual à dos outros Reels: **gancho → conteúdo → CTA → vinheta**.

## Padrão aprovado (07/12/2026) — vale para todo Reel com vídeo dele

Referência: Reel do Danielson Ferreira (personal) que o Ricardo mandou. Exemplo reproduzível: `exemplos/5-da-manha/`.

- **Exposição da imagem:** vídeo em tela cheia o tempo todo. **Sem** palavras grandes, rótulos de exercício, gráficos
  ou estudos por cima do vídeo (ciência, se houver, só na legenda do post).
- **Abre com a capa por cima:** os primeiros ~2,3 s mostram a capa (etiqueta laranja + título grande Open Sans
  Condensed, 1ª linha laranja) sobre a 1ª cena (`"intro": {"png", "dur"}` no spec; PNG de `capa.py` com
  `"transparente": true`). Reenquadre a 1ª cena (zoom 1.2, `yfocus` 1.0) para o rosto ficar acima da etiqueta.
  A legenda só começa depois da capa. A capa PNG do post é a mesma arte, sobre um frame do vídeo.
- **Legenda "clean"** (`"capstyle": "clean"`): frase inteira em minúsculas, branca, Liberation Sans Bold, sombra suave
  (sem contorno duro, sem caixa alta, sem pulo, sem destaque colorido), até 2 linhas, `capmargin` 440.
  **Tamanho pela distância:** cena aberta (corpo inteiro) `fs` 64; close 54; abertura até 84.
- **Assinatura uma vez:** "RICARDO PACE" + "PERSONAL TRAINER" em laranja, canto inferior esquerdo, ~2,5 s no início.
- **Cor:** mesmo tratamento em todos os clipes (`eq` contraste 1.07/saturação 1.1 + `colorbalance` quente + vinheta),
  aplicado ao gerar os cortes.
- **Ritmo:** cortes de ~1,5–2,5 s, alternando cena aberta e close; zoom leve alternado (1.0/1.06).
- **Fundo NÃO é desfocado** (testado e reprovado). Só o **rosto de terceiros** é borrado: `rostos.py` (YuNet + SFace)
  reconhece o rosto dele por `refs.npy` (`rosto_ref.py`) e trata o maior rosto da cena como dele.
- **Voz à parte:** 1.3x em fala motivacional/emocional; 1.5x em fala explicativa.
- **Entrega:** com e sem trilha, capa PNG, legenda do post.

## Arquivos

| Arquivo | Papel |
|---|---|
| `build.py` | Monta o Reel a partir de um `spec.json`: cortes, zoom alternado, conversão HDR→SDR, legendas e overlays ASS, barra de progresso, vinheta, versões com e sem trilha em −14 LUFS |
| `voz.py` | Enxuga uma fala gravada à parte: junta os trechos escolhidos com pausas curtas e acelera (ex.: 1.5x) |
| `asr.py` | Transcrição local (Whisper small, sherpa-onnx) para achar takes, cortes e tempos de legenda |
| `capa.py` | Capa 1080×1920 no padrão Pace, com texto dentro do recorte 3:4 da grade (frame de vídeo ou foto; título embaixo ou no alto) |
| `kb.py` | Foto -> clipe com zoom lento (Ken Burns), para quando não há vídeo da cena |
| `rostos.py` | Borra só o rosto de terceiros (quem passa ou treina atrás); o dele fica intacto |
| `rosto_ref.py` | Gera `refs.npy` (assinatura do rosto dele) a partir de 4–8 frames de frente |
| `trilha.py` | Trilha sintetizada (sem direitos de terceiros) para a versão com trilha |
| `../../brand/` | Identidade do brandbook (cores, Open Sans Condensed Bold e Liberation Sans em TTF), lida pelo libass e pela capa via `brand.py` |
| `exemplos/` | Os dois primeiros Reels aprovados (29/11/2026), reproduzíveis |

## Instalação

```bash
pip install --break-system-packages sherpa-onnx pillow numpy soundfile
mkdir -p /home/claude/asr && curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C /home/claude/asr
# vinheta: tools/gfx/vinheta.mp4 (a mesma dos outros Reels); o modelo do Whisper fica fora do repo

# rostos (borrar terceiros): modelos do opencv_zoo, fora do repo
mkdir -p /home/claude/modelos && cd /home/claude/modelos
curl -sLO https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx && mv face_detection_yunet_2023mar.onnx yunet.onnx
curl -sLO https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_recognition_sface/face_recognition_sface_2021dec.onnx && mv face_recognition_sface_2021dec.onnx sface.onnx
pip install --break-system-packages opencv-python-headless
```

Vídeo 4K HEVC do iPhone é lento de processar: gere antes um proxy SDR por clipe
(`scale=1242:2208` + o mesmo tonemap do `build.py`) e marque os segmentos com `"sdr": true`.
O conector do Drive só baixa até 10 MB: os brutos chegam anexados no chat.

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
