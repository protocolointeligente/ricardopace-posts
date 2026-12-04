// Carrossel 13/12/2026 18:45 — Máquina ou peso livre? (node carrossel.mjs > build/carrossel.json)
import { TOKENS as T, middle, slide, tag, title, text, rule, swipe, kicker, stamp, zones, compare, rows, checklist, ctaBox, shareLine, coverPhoto, ctaPhoto } from "../tools/carrossel/design.mjs";

const FOTOS = new URL("../fotos/", import.meta.url).pathname;
const total = 7;
const R = { h23: "Haugen et al. BMC Sports Sci Med Rehabil, 2023. doi:10.1186/s13102-023-00713-4" };
const W = (s) => `<b style="color:${T.white};">${s}</b>`;

const slides = [
  slide({
    theme: "dark", n: 1, total, behind: coverPhoto(`file://${FOTOS}foto-04.jpg`),
    refs: ["Haugen et al. 2023 (DOI nos slides 3 e 4)"],
    content:
      tag("HIPERTROFIA") +
      title(`Máquina <span class="o">ou</span> peso livre?`, { size: 124, mt: 40, maxWidth: 560 }) +
      rule() +
      text("A briga da academia tem resposta. E ela é <b>mais simples</b> do que parece.", { mt: 0, maxWidth: 540 }) +
      swipe(),
  }),
  slide({
    theme: "dark", n: 2, total,
    content:
      middle(
      kicker("O QUE SE OUVE NA ACADEMIA", { mt: 0 }) +
      title(`“Máquina <span class="o">não dá músculo</span>”`, { size: 116, mt: 36 }) +
      stamp("MITO") +
      text(`O músculo não sabe se está empurrando uma barra ou uma alavanca. <b>Ele sente esforço.</b>`, { size: 46, mt: 64, maxWidth: 900 })),
  }),
  slide({
    theme: "dark", n: 3, total, refs: [R.h23],
    content:
      middle(
      title(`<span class="o">13 estudos</span>, 1.016 pessoas`, { size: 124, mt: 0 }) +
      text(`Adultos de 18 a 60 anos, ${W("no mínimo 6 semanas")} de treino.`, { size: 40, mt: 30, color: T.muted }) +
      zones([
        { size: 84, label: "MÚSCULO", text: "Sem diferença no ganho entre máquina e peso livre.", highlight: true },
        { size: 84, label: "FORÇA", text: "Sem diferença quando comparadas lado a lado." },
      ], { cols: "1fr 1fr", minHeight: 400, mt: 40 }) +
      text(`Músculo foi medido em 5 desses estudos. ${W("Ainda dá pra aprender mais.")}`, { size: 34, mt: 36, color: T.muted })),
  }),
  slide({
    theme: "light", n: 4, total, refs: [R.h23],
    content:
      middle(
      title(`A diferença está <span class="o">no teste</span>`, { size: 116, mt: 0 }) +
      text("Você fica melhor <b>naquilo que treina</b>:", { size: 40, mt: 30 }) +
      compare([
        { label: "BARRA", text: "Quem treinou com peso livre foi melhor nos testes com peso livre." },
        { label: "MÁQUINA", text: "Quem treinou na máquina tendeu a ir melhor na máquina." },
      ])),
  }),
  slide({
    theme: "light", n: 5, total,
    content:
      middle(
      title(`Quando <span class="o">cada um</span> ajuda`, { size: 124, mt: 0 }) +
      rows([
        { name: "Máquina", detail: "Começando, voltando de dor, indo perto da falha", value: "✓" },
        { name: "Peso livre", detail: "Quer força no agachamento, supino e terra", value: "✓" },
        { name: "Os dois", detail: "A maioria das fichas bem montadas", value: "✓" },
      ], { valueSize: 76, mt: 56 })),
  }),
  slide({
    theme: "accent", n: 6, total,
    content:
      middle(
      tag("SALVE PARA O PRÓXIMO TREINO", { mt: 0, dark: true }) +
      title("Como<br>escolher", { size: 150, mt: 40, color: T.ink }) +
      checklist([
        "Objetivo é músculo? <b>Os dois servem.</b>",
        "Quer força na barra? <b>Treine com barra.</b>",
        "Escolha onde dá pra <b>subir carga</b>.",
        "O melhor é o que você faz <b>com técnica</b>.",
      ], { size: 42, mt: 64 })),
  }),
  slide({
    theme: "dark", n: 7, total, behind: ctaPhoto(`file://${FOTOS}foto-05.jpg`),
    content:
      title(`O músculo <span class="o">não lê a etiqueta</span>`, { size: 116, mt: 70, maxWidth: 760 }) +
      rule() +
      text("Ele responde a <b>esforço e progressão</b>.", { size: 36, mt: 0, maxWidth: 640 }) +
      ctaBox("Quer uma ficha que usa os dois do jeito certo?", "TREINO") +
      shareLine(`Manda pro amigo que diz que ${W("máquina é coisa de iniciante")}.`),
  }),
];

process.stdout.write(JSON.stringify({ slides: slides.map((html, i) => ({ html, order: i })) }));
