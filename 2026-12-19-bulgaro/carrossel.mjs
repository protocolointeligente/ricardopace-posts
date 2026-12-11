// Carrossel 19/12/2026 18:45 — Afundo búlgaro: 5 ajustes (node carrossel.mjs > build/carrossel.json)
import { TOKENS as T, middle, slide, tag, title, text, rule, swipe, kicker, stamp, zones, compare, numbered, rows, checklist, ctaBox, shareLine, coverPhoto, ctaPhoto } from "../tools/carrossel/design.mjs";

const FOTOS = new URL("../fotos/", import.meta.url).pathname;
const total = 8;
const R = { s16: "Speirs et al. J Strength Cond Res, 2016. doi:10.1519/JSC.0000000000001096" };
const W = (s) => `<b style="color:${T.white};">${s}</b>`;

const slides = [
  slide({
    theme: "dark", n: 1, total, behind: coverPhoto(`file://${FOTOS}foto-04.jpg`),
    refs: ["Speirs et al. 2016 (DOI no slide 6)"],
    content:
      tag("PERNA E GLÚTEO") +
      title(`Odeia o <span class="o">búlgaro?</span>`, { size: 124, mt: 40, maxWidth: 560 }) +
      rule() +
      text("Talvez o problema seja a posição. <b>5 ajustes</b> que mudam tudo.", { mt: 0, maxWidth: 540 }) +
      swipe(),
  }),
  slide({
    theme: "dark", n: 2, total,
    content:
      middle(
      kicker("O QUE SE OUVE NA ACADEMIA", { mt: 0 }) +
      title(`“Búlgaro é <span class="o">desequilíbrio</span> puro”`, { size: 116, mt: 36 }) +
      stamp("MEIA VERDADE") +
      text(`O desequilíbrio quase sempre vem do ${W("pé no lugar errado")}, não da sua perna.`, { size: 44, mt: 64, maxWidth: 900, color: T.muted })),
  }),
  slide({
    theme: "dark", n: 3, total,
    content:
      middle(
      title(`Ajeita <span class="o">antes de descer</span>`, { size: 116, mt: 0 }) +
      numbered([
        `<b>Distância:</b> desça e olhe. O joelho da frente fica mais ou menos em cima do pé.`,
        `<b>Largura:</b> pés em trilhos separados, na largura do quadril. Nunca um atrás do outro.`,
        `<b>Pé de trás:</b> só o peito do pé no banco. Ele apoia, não empurra.`,
      ], { mt: 60, gap: 60, size: 42 })),
  }),
  slide({
    theme: "light", n: 4, total,
    content:
      middle(
      title(`4. O tronco <span class="o">muda o foco</span>`, { size: 112, mt: 0 }) +
      compare([
        { label: "MAIS RETO", text: "O joelho dobra mais. Mais coxa da frente." },
        { label: "UM POUCO À FRENTE", text: "O quadril dobra mais e o glúteo trabalha mais alongado.", highlight: true },
      ]) +
      text("Começa mais reto. <b>Inclina quando estiver firme.</b>", { size: 38, mt: 44 })),
  }),
  slide({
    theme: "dark", n: 5, total,
    content:
      middle(
      title(`5. Desce <span class="o">reto pra baixo</span>`, { size: 116, mt: 0 }) +
      zones([
        { size: 72, label: "ERRADO", text: "Jogar o corpo pra frente, como se fosse dar um passo." },
        { size: 72, label: "CERTO", text: "Elevador: desce e sobe na mesma linha, controlando.", highlight: true },
      ], { cols: "1fr 1fr", minHeight: 380, mt: 50 })),
  }),
  slide({
    theme: "light", n: 6, total, refs: [R.s16],
    content:
      middle(
      title(`E ele <span class="o">funciona?</span>`, { size: 124, mt: 0 }) +
      compare([
        { label: "5 SEMANAS", text: "Búlgaro x agachamento livre: a força nas pernas subiu parecido nos dois grupos.", highlight: true },
        { label: "CUIDADO", text: "Foram 18 jogadores de rugby de 18 anos. Estudo pequeno não vira regra." },
      ]) +
      text("Resumo: é uma ótima opção pra perna, <b>não a única</b>.", { size: 38, mt: 44 })),
  }),
  slide({
    theme: "accent", n: 7, total,
    content:
      middle(
      tag("SALVE PARA O PRÓXIMO TREINO", { mt: 0, dark: true }) +
      title("Checklist<br>do búlgaro", { size: 132, mt: 40, color: T.ink }) +
      checklist([
        "Joelho da frente <b>em cima do pé</b>.",
        "Pés em <b>trilhos separados</b>.",
        "Pé de trás <b>só apoiado</b>.",
        "Tronco <b>um pouco à frente</b> pro glúteo.",
        "Desce <b>reto</b>, sem jogar o corpo.",
      ], { size: 40, mt: 56 })),
  }),
  slide({
    theme: "dark", n: 8, total, behind: ctaPhoto(`file://${FOTOS}foto-05.jpg`),
    content:
      title(`Equilíbrio <span class="o">se treina</span>`, { size: 116, mt: 70, maxWidth: 760 }) +
      rule() +
      text("Começa sem carga, segurando em algo, e <b>evolui</b>.", { size: 36, mt: 0, maxWidth: 640 }) +
      ctaBox("Quer sua ficha de perna com progressão?", "TREINO") +
      shareLine(`Manda pra quem ${W("foge do búlgaro")} toda semana.`),
  }),
];

process.stdout.write(JSON.stringify({ slides: slides.map((html, i) => ({ html, order: i })) }));
