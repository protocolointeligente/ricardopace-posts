// Carrossel 11/12/2026 18:45 — Semana corrida ou férias: como não perder o que ganhou (node carrossel.mjs > build/carrossel.json)
import { TOKENS as T, middle, slide, tag, title, text, rule, swipe, kicker, stamp, zones, compare, numbered, checklist, ctaBox, shareLine, coverPhoto, ctaPhoto } from "../tools/carrossel/design.mjs";

const FOTOS = new URL("../fotos/", import.meta.url).pathname;
const total = 7;
const R = { sp: "Spiering et al. J Strength Cond Res, 2021. doi:10.1519/JSC.0000000000003964" };
const W = (s) => `<b style="color:${T.white};">${s}</b>`;

const slides = [
  slide({
    theme: "dark", n: 1, total, behind: coverPhoto(`file://${FOTOS}foto-04.jpg`),
    refs: ["Spiering et al. 2021 (DOI nos slides 3 e 4)"],
    content:
      tag("VIDA 30+") +
      title(`Dezembro corrido? <span class="o">Não perca</span> o que ganhou`, { size: 104, mt: 40, maxWidth: 580 }) +
      rule() +
      text("Quanto treino basta pra <b>manter</b> músculo e força.", { mt: 0, maxWidth: 540 }) +
      swipe(),
  }),
  slide({
    theme: "dark", n: 2, total,
    content:
      middle(
      kicker("O PENSAMENTO DE DEZEMBRO", { mt: 0 }) +
      title(`“Se não der pra treinar <span class="o">tudo</span>, nem vou”`, { size: 124, mt: 36 }) +
      stamp("ERRO") +
      text(`Manter custa bem menos que construir. <b>Pouco treino já segura muito.</b>`, { size: 46, mt: 64, maxWidth: 900 })),
  }),
  slide({
    theme: "dark", n: 3, total, refs: [R.sp],
    content:
      middle(
      title(`O mínimo que <span class="o">segura</span>`, { size: 120, mt: 0 }) +
      zones([
        { size: 80, label: "1X POR SEMANA", text: "Adultos jovens mantiveram força e músculo por até 32 semanas com 1 treino e 1 série por exercício." },
        { size: 80, label: "2X POR SEMANA", text: "Em pessoas mais velhas, pode precisar de 2 treinos e 2 a 3 séries por exercício.", highlight: true },
      ], { cols: "1fr", minHeight: 270, mt: 44 })),
  }),
  slide({
    theme: "light", n: 4, total, refs: [R.sp],
    content:
      middle(
      title(`O segredo: <span class="o">não alivie a carga</span>`, { size: 116, mt: 0 }) +
      compare([
        { label: "CORTA", text: "Número de séries e de dias na semana." },
        { label: "MANTÉM", text: "O peso de sempre e a série bem feita.", highlight: true },
      ]) +
      text("Na revisão, a <b>intensidade</b> foi o que mais pesou para manter.", { size: 40, mt: 40 })),
  }),
  slide({
    theme: "dark", n: 5, total,
    content:
      middle(
      title(`Semana caótica? <span class="o">Faça assim</span>`, { size: 120, mt: 0 }) +
      numbered([
        `1 treino de ${W("corpo todo")}, curto.`,
        `1 exercício por grupo grande.`,
        `Carga de sempre, ${W("perto do seu limite")}.`,
        `Sobrou um dia? ${W("Faça o 2º treino.")}`,
      ], { mt: 56, gap: 56, size: 44 })),
  }),
  slide({
    theme: "accent", n: 6, total,
    content:
      middle(
      tag("SALVE PARA DEZEMBRO", { mt: 0, dark: true }) +
      title("Treino de<br>emergência", { size: 150, mt: 40, color: T.ink }) +
      checklist([
        "Agachamento ou leg press: <b>2 séries</b>",
        "Supino ou flexão: <b>2 séries</b>",
        "Remada ou puxada: <b>2 séries</b>",
        "Stiff ou terra romeno: <b>2 séries</b>",
      ], { size: 42, mt: 64 })),
  }),
  slide({
    theme: "dark", n: 7, total, behind: ctaPhoto(`file://${FOTOS}foto-05.jpg`),
    content:
      title(`Dezembro <span class="o">não apaga</span> o seu ano`, { size: 116, mt: 70, maxWidth: 760 }) +
      rule() +
      text("Pouco e pesado segura <b>o que você construiu</b>.", { size: 36, mt: 0, maxWidth: 640 }) +
      ctaBox("Quer um plano que cabe na sua agenda?", "TREINO") +
      shareLine(`Manda pra quem ${W("vai viajar e largar tudo")}.`),
  }),
];

process.stdout.write(JSON.stringify({ slides: slides.map((html, i) => ({ html, order: i })) }));
