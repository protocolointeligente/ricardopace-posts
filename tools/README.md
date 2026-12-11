# Identidade visual (04/12/2026)

Tudo segue o **Brandbook RP / Personal Trainer** em [`brand/`](../brand/README.md): preto `#141210`, laranja `#FF650F`, branco quente `#F7F4EE`, títulos Open Sans Condensed Bold, texto Liberation Sans, assinatura RP + "RICARDO PACE / PERSONAL TRAINER". Cores e fontes vêm de `brand/tokens.json`, `brand/brand.css` e `brand/brand.py`; não copie hex nem fonte para dentro dos geradores. Mudou a marca? Mude em `brand/` e rode `python3 tools/finaliza_reel.py --assets` (selo e vinheta).

Fora da migração, por serem legado: `reel_v2.py` (clipes 3D, abandonado em 24/11) e `desafio21/` (entregue) ainda carregam Anton/Inter.

# Formato v2 (decisão do Ricardo, 02/11/2026)

Menos aula, mais linguagem que as pessoas entendem e curtem: fala de academia, em "você", frases curtas, situações do dia a dia. Ciência obrigatória por trás, mas estudo/autor/DOI ficam na LEGENDA do post e no rodapé — no vídeo, no máximo "não é achismo" + um número-chave.

## Reels — `reel_v2.py` (35–45 s, 1080×1920)
- **SEM foto do Ricardo no Reel** (decisão dele em 09/11/2026, até existir o avatar de IA). Foto dele só nos carrosséis.
- Modelo de referência: Reel da puxada ajoelhado (07/11) — movimento na tela desde o 1º segundo, legenda grande, destaque laranja no músculo.
- **Regra do gancho (decisão do Ricardo em 21/11/2026, a partir dos Insights):** Reel técnico abre no clipe 3D/real mostrando o ERRO (✗) já no 1º quadro, com movimento; nunca abrir em tela gráfica ou preta. Tema preferido: "[músculo] não cresce? O erro está no [exercício]", com certo × errado no meio. Base: "Costas não crescem? O erro está na remada" (16/11) teve 1.066 de alcance, 39% de pulo, 15,8 s assistidos e 6 salvos; "Sem tempo? 40 min" (19/11), que abria em tela gráfica, teve 71 de alcance, 69% de pulo e 5,5 s.
- Gancho (1ª cena): clipe 3D/real do exercício (regra acima), COM legenda (sem `nocap`). Cena gráfica de gancho (`gfx/gancho-sono.html`, `gfx/gancho-bf.html`) só quando não existir clipe nenhum do tema, e nesse caso com movimento desde o 1º quadro (nada de fundo vazio enquanto o texto entra).
- CTA (última cena): cena gráfica de CTA (`gfx/cta-sono.html`, `gfx/cta-bf.html`: frase de compartilhamento + caixa "TREINO" + "Segue @personal.ricardopace"), COM legenda. `window.A0` = momento em que a caixa entra.
- Capa (decisão do Ricardo em 14/11/2026): imagem própria, SEM foto dele, tipografia gigante no modelo `gfx/capa.html` (tag + 3 linhas com a do meio em laranja + faixa curta), com o frame do exercício escurecido ao fundo. Nunca um frame do vídeo com legenda pela metade. Texto curto e completo, que funcione sozinho no grid do perfil (recorte 3:4 central).
- Marca (decisão do Ricardo em 14/11/2026): selo `gfx/selo.png` entrando JUNTO com o gancho (0,15–3,5 s, no topo) e vinheta `gfx/vinheta.mp4` (3,6 s) no FINAL. A vinheta nunca abre o Reel: atrasaria o gancho e derrubaria a retenção dos 3 primeiros segundos.
- **Vídeos do próprio Ricardo (decisão dele em 21/11/2026):** os vídeos de execução que ele grava (terra e outros exercícios) ficam na pasta do Drive 1JgjpPFcKakVvFt-SuQ3LhpRI8efVN40N. Use-os antes dos clipes 3D quando houver o exercício do tema. Os arquivos .MOV do iPhone passam de 10 MB e o conector do Drive não baixa; se não der para baixar, peça a ele no chat uma versão menor ou o envio direto. Vídeos que ele mandou direto no chat ficam em `materiais/videos-ricardo/` (23/11: `terra-convencional-IMG_1508-1080p.mov`, 1080×1920, 29 s, terra convencional em 2 ângulos; usado na Imagem de 23/11). Nesse vídeo aparecem outras pessoas ao fundo nos primeiros segundos: use trechos/frames em que só ele aparece.
- **Confira o exercício de cada clipe antes de usar (erro corrigido pelo Ricardo em 23/11/2026):** os arquivos se chamam só "Treinos (N).mp4". Abra os frames e confirme que é o mesmo exercício e o mesmo músculo do tema. Já identificados: 273 = tríceps na polia (tela dividida ✗/✓, NÃO é rosca); 621 = rosca Scott (✗ punho dobrado 0–2 s, cotovelo aberto 9,5–11 s, cotovelo travado embaixo 13,5–15 s; propaganda a partir de ~21 s); 278 = pegada do supino; 1 = agachamento sumô (posição dos pés).
- Meio: clipes 3D da biblioteca do Drive (pasta 16974Jnc9--LIYPpe42KhqMWtn4KBHoVC; são de outros criadores: cortar marca d'água e propaganda final; o conector só baixa arquivos < ~2 MB) e cenas gráficas animadas de `gfx/` (contador, gráfico de barras esquemático sem números inventados, checklist).
- Cena gráfica: copie/adapte um HTML de `gfx/`, renderize com `node gfx/render.js pagina.html <duração> 0.12 saida.mp4` (duração = 0.12 + duração do áudio da cena + 0.38) e use no roteiro como `clip` com `"ss": 0, "nocap": true`.
- Legenda grande 2–3 palavras, palavra-chave em laranja com `*palavra*`.
- Passos: `python3 tts.py roteiro.json audio pm_alex 1.12` (skill reels-ricardo-pace) → renderizar gfx → `NODE_MODS=<pasta com puppeteer e @fontsource> python3 reel_v2.py <pasta>` → `python3 mix.py video-mudo.mp4 timeline.json audio reel.mp4 trilha.wav 0.20` → escreva `capa.json` na pasta do post → `python3 finaliza_reel.py <pasta-do-post>` (selo + vinheta + capa.jpg + conferência de formato e −14 LUFS; guarda o original em `reel-base.mp4`). Exemplo completo: `exemplo-roteiro.json`.

## Carrosséis
Skill carrossel-ricardo-pace, texto curto e conversado: título-pergunta do dia a dia, 1 ideia por slide, no máx. 2–3 frases, referências só no rodapé. Capa `fotos/foto-04.jpg`, CTA `fotos/foto-05.jpg`.

## Stories — `stories/` (1080×1920 JPEG)
Sequências no estilo dos "Modelos Stories" do Notion (gancho → identificação → autoridade → oferta → "Responde X aqui"). A API não coloca figurinhas (enquete, caixinha, link): o CTA é sempre "responde aqui", porque resposta de story chega no direct.

## Fotos
Editadas por IA, aprovadas pelo Ricardo. Fotos com outras pessoas (01, 02, 03) são só ilustração; nunca prova/resultado de aluno.

## Notion (Academia de Posts / RICARDO PACE OS) — curadoria feita em 02/11/2026
USAR (adaptando ao tom e com fonte quando houver dado):
- Hooks "Para quem…" e "Dicotomia" (A ou B?) — base principal de temas.
- Hooks "Erros e Correções" e "Como…" — só a estrutura; tirar os "90%/97%" e números sem fonte.
- Modelos Stories — só a estrutura (dor → identificação → autoridade → oferta → "responde PALAVRA").
- Script de Conversão no Direct (7 passos) — descoberta → recomendação → prova REAL → oferta → alternativa.
- Reels Virais — só os FORMATOS (Certo x Errado, Múltiplos exercícios, Casa x Academia, "Se quer isso, faça isso", Sem falar nada); nunca repostar os vídeos.
- Modelos Carrosséis — só os temas de mito (agachamento estraga joelho? abdominal engrossa cintura? jejum destrói metabolismo?) para DESMENTIR com estudo.
- Contraintuitivos/Curiosidades — só os que têm evidência (ex.: dor muscular não mede hipertrofia; força ajuda composição corporal; compostos economizam tempo).
NÃO USAR:
- Hooks "Estatísticas Impactantes" (todos os % são inventados), "Transformações Temporais", "Storytelling" (histórias e resultados inventados), "Métodos" (siglas e promessas tipo "triplicar testosterona"), "Polêmicos" (atacam colegas — vedado pelo Código de Ética do CONFEF — e têm afirmações falsas).
- Legendas de "Posts Estáticos" (números e depoimentos inventados), Swipe File de CTAs com escassez falsa/ofensa ("últimas 10 vagas", "tá gordo… acorda", "10 kg em 8 semanas"), Gerador de Bio Z4 (promessa de kg em X dias).
- Afirmações falsas presentes no material: cafeína "esgota adrenais", proteína "destrói rins", whey "bloqueia lipólise", água gelada atrapalha digestão, treino de perna "libera hormônio" que cresce braço, cardio "inflama o coração", queimar gordura localizada.
Prova social, antes/depois e depoimentos: só reais, com autorização escrita.

## Atualização de 24/11/2026 (decisão do Ricardo)
- **Sem clipe 3D de terceiros** (risco de direito autoral; nunca cortar marca d'água). Reels passam a ser 100% animação própria: `python3 tools/reel_anim.py <pasta>` (lê `reel.json`; `PREVIEW=1` gera só a folha de contato em `build/preview.jpg`) → `capa.json` → `python3 tools/finaliza_reel.py <pasta>`. Tipos de cena: gancho, frase, numero, versus, lista, cta. Vídeos reais do Ricardo continuam valendo quando ele mandar.
- Vídeo real do Ricardo dentro do Reel animado (11/12/2026): qualquer cena do `reel.json` aceita `"video": {"src", "ss", "dur", "speed", "dim"}` (fundo escurecido com o mesmo tratamento de cor dos Reels reais; `dur` impede que o trecho invada o corte seguinte). Exemplos: `2026-12-14-peito-inclinado/` e `2026-12-17-consultoria/`, com `materiais/videos-ricardo/video-1-montagem-2026-12-06.mp4`.
- Narração Kokoro em `/home/claude/tts` (modelos do GitHub do kokoro-onnx). Puppeteer: `cd tools/carrossel && PUPPETEER_SKIP_DOWNLOAD=1 npm i --no-save puppeteer` (o `gfx/render.js` e o `stories/render.js` procuram lá, ou em `NODE_MODS`).
- Estático "Imagem": `tools/carrossel/imagem.mjs specs.json` + `tools/carrossel/render.mjs` (design system do carrossel). Specs de 26/11–07/12 em `tools/carrossel/imagens-2026-11-26-a-12-07.json`.
- Meta de volume (24/11): todo dia Reel 11:45 + estático 18:45 + 2 stories (pergunta 11:45, chamada do post 18:45).

## Atualização de 29/11/2026 (decisão do Ricardo): Reels com gravação real
- O Ricardo passou a gravar as falas na academia. **A regra "sem foto do Ricardo no Reel" está revogada para esses vídeos**: gente real retém mais do que animação pura no nicho 30+.
- Pipeline em `tools/reels-reais/` ([README](reels-reais/README.md)): conversão do HDR do iPhone para SDR (sem ela o laranja vira vermelho no celular), fala em 1.5x, legendas na fonte de título do brandbook, overlays, vinheta `gfx/vinheta.mp4` e capa própria (`capa.py`) com o frame dele, aprovada em 29/11.
- Primeiros aprovados: "Depois dos 30 você perde músculo" e "Cardio em jejum".

## Ferramentas externas adotadas (01/12/2026)

### Humanizer — tirar a "cara de IA" de legendas, carrosséis e roteiros
- Onde está: `.claude/skills/humanizer/` (cópia do oficial, licença MIT; origem em `ORIGEM.md`).
- Quando usar: em toda legenda, texto de carrossel e roteiro antes de mandar para aprovação.
- Regras do Ricardo por cima da skill: português do Brasil, tom direto e técnico, nenhum travessão,
  nada de frase de efeito no fim do parágrafo, números em algarismo, sem mudar fato, número, nome ou referência.
- Não serve para enganar detector de IA (o próprio README avisa); é para o leitor.

### yt-dlp — baixar vídeo
- Instalar: `python3 -m pip install -U --break-system-packages "yt-dlp[default]"` (precisa de FFmpeg).
- Listar formatos sem baixar: `yt-dlp -F "LINK"`. Baixar em MP4 na melhor qualidade: `yt-dlp -t mp4 "LINK"`.
  Só o áudio: `yt-dlp -t mp3 "LINK"`. Legenda: `--write-subs --sub-langs pt`.
- Só em vídeo do próprio Ricardo, de licença aberta ou com permissão escrita: os termos do YouTube e do
  TikTok proíbem baixar conteúdo de terceiros. Referência de concorrente se analisa assistindo, não baixando.
- Uso típico aqui: backup dos Reels publicados, recuperar um vídeo dele que só está no Instagram para reeditar.

### Superpowers — não usar aqui
- Só no desenvolvimento do Enky, em feature grande: consome muito token.
