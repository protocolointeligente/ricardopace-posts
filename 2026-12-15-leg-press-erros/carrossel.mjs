// Carrossel 15/12/2026 18:45 — 5 erros do leg press (node carrossel.mjs > build/carrossel.json)
// Técnica pura, sem afirmação científica: por isso sem referência (como o Reel da barra fixa de 18/12).
import { TOKENS as T, middle, slide, tag, title, text, rule, swipe, kicker, stamp, zones, compare, numbered, checklist, ctaBox, shareLine, coverPhoto, ctaPhoto } from "../tools/carrossel/design.mjs";

const FOTOS = new URL("../fotos/", import.meta.url).pathname;
const total = 7;
const W = (s) => `<b style="color:${T.white};">${s}</b>`;

const slides = [
  slide({
    theme: "dark", n: 1, total, behind: coverPhoto(`file://${FOTOS}foto-04.jpg`),
    content:
      tag("LEG PRESS") +
      title(`5 erros que você <span class="o">vê todo dia</span>`, { size: 124, mt: 40, maxWidth: 560 }) +
      rule() +
      text("Confere o seu e <b>manda pro parceiro</b> de treino.", { mt: 0, maxWidth: 520 }) +
      swipe(),
  }),
  slide({
    theme: "dark", n: 2, total,
    content:
      middle(
      kicker("O QUE SE OUVE NA ACADEMIA", { mt: 0 }) +
      title(`“Coloca mais <span class="o">placa</span>”`, { size: 124, mt: 36 }) +
      stamp("CALMA") +
      text(`Carga que tira a lombar do banco e encurta a descida ${W("não treina mais a perna.")} Só aumenta o risco.`, { size: 44, mt: 64, maxWidth: 900, color: T.muted })),
  }),
  slide({
    theme: "dark", n: 3, total,
    content:
      middle(
      title(`Os <span class="o">3 mais comuns</span>`, { size: 116, mt: 0 }) +
      numbered([
        `<b>Lombar descolando</b> do banco no fim da descida. Desce só até onde o quadril fica apoiado.`,
        `<b>Joelho caindo pra dentro</b> na subida. Joelho acompanha a ponta do pé.`,
        `<b>Trancar o joelho</b> lá em cima com carga. Estende quase todo e já volta.`,
      ], { mt: 60, gap: 60, size: 42 })),
  }),
  slide({
    theme: "light", n: 4, total,
    content:
      middle(
      title(`Erro 4: <span class="o">pé no lugar errado</span>`, { size: 108, mt: 0 }) +
      text("Pé tão baixo que o calcanhar sai da plataforma. <b>Empurra com o pé inteiro.</b> E escolha a altura pelo objetivo:", { size: 36, mt: 30 }) +
      compare([
        { label: "PÉ ALTO", text: "O quadril dobra mais. Mais glúteo e posterior no movimento." },
        { label: "PÉ MAIS BAIXO", text: "O joelho dobra mais. Mais coxa da frente.", highlight: true },
      ]) +
      text("Na dúvida: <b>pé no meio</b> da plataforma, na largura do quadril.", { size: 36, mt: 44 })),
  }),
  slide({
    theme: "dark", n: 5, total,
    content:
      middle(
      title(`Erro 5: <span class="o">quicar</span> lá embaixo`, { size: 116, mt: 0 }) +
      zones([
        { size: 76, label: "COMO É", text: "Desce solto, bate no fundo e usa o rebote pra subir." },
        { size: 76, label: "COMO FAZ", text: "Desce controlando, para um instante e sobe firme.", highlight: true },
      ], { cols: "1fr 1fr", minHeight: 380, mt: 50 })),
  }),
  slide({
    theme: "accent", n: 6, total,
    content:
      middle(
      tag("SALVE PARA O PRÓXIMO TREINO", { mt: 0, dark: true }) +
      title("Checklist<br>do leg press", { size: 132, mt: 40, color: T.ink }) +
      checklist([
        "Lombar e quadril <b>colados no banco</b>.",
        "Joelho <b>na linha do pé</b>.",
        "Pé inteiro <b>apoiado</b>.",
        "Desce <b>controlando</b>, sem quicar.",
        "Lá em cima, <b>sem trancar</b> o joelho.",
      ], { size: 40, mt: 56 })),
  }),
  slide({
    theme: "dark", n: 7, total, behind: ctaPhoto(`file://${FOTOS}foto-05.jpg`),
    content:
      title(`Carga boa é a que você <span class="o">controla</span>`, { size: 116, mt: 70, maxWidth: 760 }) +
      rule() +
      text("Primeiro a execução. <b>Depois a placa.</b>", { size: 36, mt: 0, maxWidth: 640 }) +
      ctaBox("Quer sua ficha de perna montada?", "TREINO") +
      shareLine(`Manda pro parceiro que ${W("tranca o joelho")} no leg press.`),
  }),
];

process.stdout.write(JSON.stringify({ slides: slides.map((html, i) => ({ html, order: i })) }));
