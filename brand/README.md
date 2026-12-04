# Identidade visual — @personal.ricardopace

Brandbook **RP / Personal Trainer**, adotado pelo Ricardo em 04/12/2026. Substitui o logo empilhado "RICARDO / barra / PACE" em Anton e a série "Ciência e Treinamento".

Todo gerador do repositório (carrossel, stories, gfx dos Reels, capas, legendas) lê a identidade daqui. Para mudar uma cor ou fonte, mude **aqui** e renderize de novo os assets de marca (`python3 tools/finaliza_reel.py --assets`).

| Arquivo | Para quê |
|---|---|
| `tokens.json` | Cores, fontes, assinatura, regras e formatos. Fonte única |
| `brand.css` | `@font-face` + variáveis CSS (`--rp-laranja` etc.) para as páginas HTML |
| `brand.py` | Mesmos tokens para os scripts Python (`ass()` para libass, `rgb()` para PIL) |
| `fonts/` | Open Sans Condensed Bold (títulos) e Liberation Sans 400/700 (texto), em TTF. Licenças em `LICENCAS-FONTES.md` (fora de `fonts/`, porque o libass tenta abrir tudo o que está na pasta) |
| `kit/Brandbook_Personal_Ricardo_Pace.pdf` | Manual de aplicação (10 páginas) |
| `kit/logos/` | Assinatura horizontal, vertical (empilhada) e só RP, nas versões escura, clara e uma cor (SVG) |
| `kit/png/` | Os mesmos logos em PNG e o avatar 1080 px para a foto de perfil |
| `kit/modelos/` | Modelos SVG de capa de Reel, slide de conteúdo, capa com retrato e avatar |
| `kit/paginas/` | Cada página do brandbook em SVG |

## Resumo das regras

- **Cores:** preto `#141210`, laranja `#FF650F`, branco quente `#F7F4EE`.
- **Fontes:** títulos Open Sans Condensed Bold em caixa alta; texto Liberation Sans.
- **Laranja:** uma palavra-chave, linha ou chamada por bloco.
- **Logo:** deixe ¼ da altura do RP livre em volta. Mínimos: assinatura 220 px (50 mm), RP isolado 48 px (18 mm). Não estique, gire nem aplique brilho. Em foto cheia, use base sólida. Fundo laranja: versão uma cor.
- **Formatos:** Reels 1080×1920 (título no centro, margem para a interface), carrossel 1080×1350, avatar RP centralizado no círculo.
- **Foto:** roupa preta, fundo escuro, luz separando o rosto do fundo.
- **Tom:** abrir com uma dúvida comum, responder com orientação prática e contexto, sem prometer resultado. Estudo: autor, ano e fonte na legenda.
- **Com a assessoria de corrida:** as duas assinaturas com o mesmo peso visual.

## Correção nos logos do kit (04/12/2026)

Os SVGs de logo entregues com o brandbook tinham dois defeitos, que aparecem também na página 03 do PDF:
- **Horizontal:** o texto passava da área do arquivo e saía cortado ("RICARDO PAC").
- **Empilhada:** o nome estava 52 px deslocado para a direita em relação ao RP.

Os arquivos em `kit/logos/` e `kit/png/` já estão corrigidos (área ajustada ao desenho e nome centralizado sob o RP). O desenho das letras não mudou. O PDF e `kit/paginas/` continuam como vieram: peça ao designer para corrigir a página 03 na próxima versão.
