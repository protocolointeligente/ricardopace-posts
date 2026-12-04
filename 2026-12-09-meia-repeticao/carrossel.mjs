// Carrossel 09/12/2026 18:45 — Meia repetição faz crescer? (node carrossel.mjs > build/carrossel.json)
import { TOKENS as T, middle, slide, tag, title, text, rule, swipe, kicker, stamp, numbered, compare, checklist, ctaBox, shareLine, coverPhoto, ctaPhoto } from "../tools/carrossel/design.mjs";

const FOTOS = new URL("../fotos/", import.meta.url).pathname;
const total = 7;
const R = { sg: "Schoenfeld & Grgic. SAGE Open Med, 2020. doi:10.1177/2050312120901559" };
const W = (s) => `<b style="color:${T.white};">${s}</b>`;

const slides = [
  slide({
    theme: "dark", n: 1, total, behind: coverPhoto(`file://${FOTOS}foto-04.jpg`),
    refs: ["Schoenfeld & Grgic 2020 (DOI no slide 3)"],
    content:
      tag("TÉCNICA") +
      title(`Meia repetição <span class="o">faz crescer</span>?`, { size: 124, mt: 40, maxWidth: 560 }) +
      rule() +
      text("Pra perna, a ciência já tem <b>uma resposta clara</b>.", { mt: 0, maxWidth: 540 }) +
      swipe(),
  }),
  slide({
    theme: "dark", n: 2, total,
    content:
      middle(
      kicker("VOCÊ JÁ VIU ISSO", { mt: 0 }) +
      title(`Carga lá em cima, <span class="o">descida pela metade</span>`, { size: 124, mt: 36 }) +
      stamp("CUIDADO") +
      text(`Põe mais peso e desce menos. Parece mais treino. <b>Pra perna, costuma ser menos.</b>`, { size: 46, mt: 64, maxWidth: 900 })),
  }),
  slide({
    theme: "dark", n: 3, total, refs: [R.sg],
    content:
      middle(
      title(`O que <span class="o">6 estudos</span> mostram`, { size: 124, mt: 0 }) +
      numbered([
        `Perna: amplitude completa ${W("deu mais músculo")} que a parcial.`,
        `Braço: poucos estudos e ${W("resultados que se contradizem")}.`,
        `Abdômen e tronco: ${W("nenhum estudo")} ainda.`,
      ], { mt: 60, gap: 64, size: 44 })),
  }),
  slide({
    theme: "light", n: 4, total,
    content:
      middle(
      title(`Perna na <span class="o">prática</span>`, { size: 124, mt: 0 }) +
      compare([
        { label: "PARCIAL", text: "Agachamento até a metade. Leg press de 4 dedos." },
        { label: "COMPLETA", text: "Desce até onde você controla, sem perder a postura.", highlight: true },
      ]) +
      text("Amplitude completa é <b>a sua</b>: a maior que você faz com controle e sem dor.", { size: 40, mt: 40 })),
  }),
  slide({
    theme: "dark", n: 5, total,
    content:
      middle(
      title(`Teste na <span class="o">próxima série</span>`, { size: 124, mt: 0 }) +
      numbered([
        "Tire um pouco de carga.",
        `Desça devagar, ${W("2 a 3 segundos")}.`,
        "Pare onde a postura começa a se perder.",
        `Suba a carga ${W("só quando fizer tudo assim")}.`,
      ], { mt: 56, gap: 56, size: 44 })),
  }),
  slide({
    theme: "accent", n: 6, total,
    content:
      middle(
      tag("SALVE PARA O PRÓXIMO TREINO", { mt: 0, dark: true }) +
      title("Checklist da<br>repetição", { size: 150, mt: 40, color: T.ink }) +
      checklist([
        "Desce até onde <b>controla</b>.",
        "Carga que <b>cabe na amplitude</b>.",
        "Sem <b>quicar</b> lá embaixo.",
        "Doeu a articulação? <b>Ajuste o exercício.</b>",
      ], { size: 42, mt: 64 })),
  }),
  slide({
    theme: "dark", n: 7, total, behind: ctaPhoto(`file://${FOTOS}foto-05.jpg`),
    content:
      title(`Peso bonito <span class="o">não é músculo</span>`, { size: 116, mt: 70, maxWidth: 760 }) +
      rule() +
      text("Amplitude com controle vale mais que <b>a anilha extra</b>.", { size: 36, mt: 0, maxWidth: 640 }) +
      ctaBox("Quer que eu ajuste a sua ficha?", "TREINO") +
      shareLine(`Manda pro amigo do ${W("leg press de 4 dedos")}.`),
  }),
];

process.stdout.write(JSON.stringify({ slides: slides.map((html, i) => ({ html, order: i })) }));
