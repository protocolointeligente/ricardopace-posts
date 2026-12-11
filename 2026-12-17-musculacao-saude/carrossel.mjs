// Carrossel 17/12/2026 18:45 — Musculação não é só estética (node carrossel.mjs > build/carrossel.json)
import { TOKENS as T, middle, slide, tag, title, text, rule, swipe, kicker, stamp, zones, compare, rows, checklist, ctaBox, shareLine, coverPhoto, ctaPhoto } from "../tools/carrossel/design.mjs";

const FOTOS = new URL("../fotos/", import.meta.url).pathname;
const total = 8;
const R = { m22: "Momma et al. Br J Sports Med, 2022. doi:10.1136/bjsports-2021-105061" };
const W = (s) => `<b style="color:${T.white};">${s}</b>`;

const slides = [
  slide({
    theme: "dark", n: 1, total, behind: coverPhoto(`file://${FOTOS}foto-04.jpg`),
    refs: ["Momma et al. 2022 (DOI nos slides 3 a 5)"],
    content:
      tag("SAÚDE 30+") +
      title(`Musculação <span class="o">não é</span> só estética`, { size: 124, mt: 40, maxWidth: 560 }) +
      rule() +
      text("E o tempo que aparece nos estudos <b>cabe na sua semana</b>.", { mt: 0, maxWidth: 540 }) +
      swipe(),
  }),
  slide({
    theme: "dark", n: 2, total,
    content:
      middle(
      kicker("O QUE SE OUVE POR AÍ", { mt: 0 }) +
      title(`“Academia é <span class="o">vaidade</span>”`, { size: 124, mt: 36 }) +
      stamp("MITO") +
      text(`Músculo é o que te faz ${W("subir escada, carregar a mala e levantar do chão")} daqui a 20 anos.`, { size: 44, mt: 64, maxWidth: 900, color: T.muted })),
  }),
  slide({
    theme: "dark", n: 3, total, refs: [R.m22],
    content:
      middle(
      title(`<span class="o">16 estudos</span> acompanhando adultos`, { size: 112, mt: 0 }) +
      text(`Quem fazia musculação foi comparado com quem não fazia, ${W("descontando o aeróbico")}.`, { size: 38, mt: 30, color: T.muted }) +
      zones([
        { size: 96, label: "10 a 17%", text: "menos risco de morte, doença do coração, câncer e diabetes", highlight: true },
        { size: 64, label: "ATENÇÃO", text: "São estudos de observação: mostram ligação, não provam causa." },
      ], { cols: "1.25fr 1fr", minHeight: 400, mt: 40 })),
  }),
  slide({
    theme: "light", n: 4, total, refs: [R.m22],
    content:
      middle(
      title(`Quanto <span class="o">basta?</span>`, { size: 132, mt: 0 }) +
      text("O maior benefício apareceu com pouco tempo:", { size: 38, mt: 30 }) +
      compare([
        { label: "30 A 60 MIN", text: "por semana: onde a queda de risco foi maior.", highlight: true },
        { label: "MAIS QUE ISSO", text: "a curva não seguiu caindo. Ainda é incerto o porquê." },
      ]) +
      text("Na prática: <b>2 treinos de 30 minutos</b> por semana.", { size: 38, mt: 44 })),
  }),
  slide({
    theme: "dark", n: 5, total, refs: [R.m22],
    content:
      middle(
      title(`Com <span class="o">aeróbico</span> junto, melhor`, { size: 120, mt: 0 }) +
      text(`Musculação + aeróbico, comparado com nenhum dos dois: ${W("menor risco de morte")} por todas as causas, por doença do coração e por câncer.`, { size: 42, mt: 44, color: T.muted }) +
      text(`Não é musculação <b class="o">ou</b> caminhada. É os dois.`, { size: 42, mt: 44 })),
  }),
  slide({
    theme: "light", n: 6, total,
    content:
      middle(
      title(`Cabe na <span class="o">sua semana</span>`, { size: 124, mt: 0 }) +
      rows([
        { name: "2 treinos", detail: "de 30 minutos", value: "60 MIN" },
        { name: "3 treinos", detail: "de 20 minutos", value: "60 MIN" },
        { name: "Semana corrida", detail: "1 treino de 30 minutos", value: "30 MIN" },
      ], { valueSize: 68, mt: 56 })),
  }),
  slide({
    theme: "accent", n: 7, total,
    content:
      middle(
      tag("SALVE PARA O PRÓXIMO TREINO", { mt: 0, dark: true }) +
      title("Treino de<br>30 minutos", { size: 132, mt: 40, color: T.ink }) +
      checklist([
        "Agachamento ou leg press: <b>3 séries</b>",
        "Supino ou flexão: <b>3 séries</b>",
        "Remada ou puxada: <b>3 séries</b>",
        "Stiff ou elevação pélvica: <b>2 séries</b>",
        "8 a 12 repetições, <b>perto da falha</b>",
      ], { size: 38, mt: 56 })),
  }),
  slide({
    theme: "dark", n: 8, total, behind: ctaPhoto(`file://${FOTOS}foto-05.jpg`),
    content:
      title(`Músculo também é <span class="o">saúde</span>`, { size: 116, mt: 70, maxWidth: 760 }) +
      rule() +
      text("Começa com o que <b>cabe na agenda</b>.", { size: 36, mt: 0, maxWidth: 640 }) +
      ctaBox("Quer um plano que caiba na sua semana?", "TREINO") +
      shareLine(`Manda pra quem ${W("acha que academia é vaidade")}.`),
  }),
];

process.stdout.write(JSON.stringify({ slides: slides.map((html, i) => ({ html, order: i })) }));
