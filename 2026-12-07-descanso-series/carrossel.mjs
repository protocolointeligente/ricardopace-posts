// Carrossel 07/12/2026 18:45 — Quanto descansar entre as séries? (node carrossel.mjs > build/carrossel.json)
import { TOKENS as T, middle, slide, tag, title, text, rule, swipe, kicker, stamp, zones, compare, rows, checklist, ctaBox, shareLine, coverPhoto, ctaPhoto } from "../tools/carrossel/design.mjs";

const FOTOS = new URL("../fotos/", import.meta.url).pathname;
const total = 7;
const R = {
  s16: "Schoenfeld et al. J Strength Cond Res, 2016. doi:10.1519/JSC.0000000000001272",
  s24: "Singer et al. Front Sports Act Living, 2024. doi:10.3389/fspor.2024.1429789",
};
const W = (s) => `<b style="color:${T.white};">${s}</b>`;

const slides = [
  slide({
    theme: "dark", n: 1, total, behind: coverPhoto(`file://${FOTOS}foto-04.jpg`),
    refs: ["Schoenfeld 2016 · Singer 2024 (DOIs nos slides 3 e 4)"],
    content:
      tag("HIPERTROFIA") +
      title(`Descansa <span class="o">1 minuto</span> e já volta?`, { size: 124, mt: 40, maxWidth: 560 }) +
      rule() +
      text("Pode estar <b>deixando músculo na mesa</b>. Veja quanto descansar.", { mt: 0, maxWidth: 540 }) +
      swipe(),
  }),
  slide({
    theme: "dark", n: 2, total,
    content:
      middle(
      kicker("O QUE SE OUVE NA ACADEMIA", { mt: 0 }) +
      title(`“Descanso curto faz <span class="o">crescer mais</span>”`, { size: 124, mt: 36 }) +
      stamp("MITO") +
      text(`Voltou cedo demais? A próxima série sai com <b>menos repetições</b>. Menos trabalho, menos estímulo.`, { size: 46, mt: 64, maxWidth: 900 })),
  }),
  slide({
    theme: "dark", n: 3, total, refs: [R.s16],
    content:
      middle(
      title(`<span class="o">1 min</span> × <span class="o">3 min</span>`, { size: 132, mt: 0 }) +
      text(`21 homens que já treinavam, 8 semanas, ${W("mesmo treino")}. Só mudou o descanso.`, { size: 40, mt: 34, color: T.muted }) +
      zones([
        { size: 96, label: "1 MIN", text: "Ganhou menos força e menos coxa." },
        { size: 96, label: "3 MIN", text: "Mais força no supino e no agachamento. A coxa cresceu mais.", highlight: true },
      ], { cols: "1fr 1fr", minHeight: 400, mt: 40 }) +
      text(`Um estudo, com jovens. ${W("Sozinho não vira regra.")}`, { size: 34, mt: 36, color: T.muted })),
  }),
  slide({
    theme: "light", n: 4, total, refs: [R.s24],
    content:
      middle(
      title(`E juntando <span class="o">os estudos</span>?`, { size: 124, mt: 0 }) +
      text("Revisão de 2024 com 9 estudos sobre descanso e hipertrofia:", { size: 40, mt: 30 }) +
      compare([
        { label: "ATÉ 60 S", text: "Pequena desvantagem para crescer." },
        { label: "+ DE 90 S", text: "Daí pra cima, a diferença praticamente some.", highlight: true },
      ]) +
      text("Não precisa ficar 5 minutos sentado. Precisa <b>não voltar antes da hora</b>.", { size: 40, mt: 40 })),
  }),
  slide({
    theme: "light", n: 5, total,
    content:
      middle(
      title(`E na <span class="o">prática</span>?`, { size: 124, mt: 0 }) +
      rows([
        { name: "Exercício pesado", detail: "Agachamento, supino, remada, terra", value: "2–3 MIN" },
        { name: "Exercício isolado", detail: "Rosca, tríceps, elevação lateral, extensora", value: "1–2 MIN" },
        { name: "Pouco tempo?", detail: "No descanso, faça outro músculo (supino + remada)", value: "ALTERNE" },
      ], { valueSize: 76, mt: 56 })),
  }),
  slide({
    theme: "accent", n: 6, total,
    content:
      middle(
      tag("SALVE PARA O PRÓXIMO TREINO", { mt: 0, dark: true }) +
      title("Ficha do<br>descanso", { size: 150, mt: 40, color: T.ink }) +
      checklist([
        "Pesado e multiarticular: <b>2 a 3 min</b>.",
        "Isolado: <b>1 a 2 min</b>.",
        "Perdeu muitas reps? <b>Descanse mais.</b>",
        "Celular é <b>cronômetro</b>, não rede social.",
      ], { size: 42, mt: 64 })),
  }),
  slide({
    theme: "dark", n: 7, total, behind: ctaPhoto(`file://${FOTOS}foto-05.jpg`),
    content:
      title(`Descanso também <span class="o">é treino</span>`, { size: 116, mt: 70, maxWidth: 760 }) +
      rule() +
      text("Quanto você descansa muda <b>quanto você levanta</b>.", { size: 36, mt: 0, maxWidth: 640 }) +
      ctaBox("Quer seu treino com séries, cargas e descanso certos?", "TREINO") +
      shareLine(`Manda pro parceiro que volta pra série ${W("em 40 segundos")}.`),
  }),
];

process.stdout.write(JSON.stringify({ slides: slides.map((html, i) => ({ html, order: i })) }));
