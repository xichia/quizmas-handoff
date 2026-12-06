"use strict";

const {steps, reserves} = window.QUIZMAS_HOST;
const element = id => document.getElementById(id);
const privatePanel = element("private");
const mediaPanel = element("media");
const clip = new Audio();
const motion = element("motion");
const bag = element("bag");
const go = element("jump");
const reserveControls = new Map();
const localFiles = new Map();
const collected = new Set();
const projectedRounds = new Set();
const byId = new Map(steps.map((step, index) => [step.screen.id, index]));
const cueNames = {cover: "Nudge the title", collect: "Drop the sheet", winner: "Stamp the result"};
let index = 0;
let audience;
let audioUrl;
let previewUrl;
let result;

function asText(markdown) {
  return (markdown || "").replace(/\[([^\]]+)\]\([^)]+\)/g, "$1").replace(/\*\*/g, "");
}

function selectedStep() {
  const step = steps[index];
  const slot = step.questionId || step.screen.id;
  const reserve = reserveControls.get(slot)?.checked ? reserves[slot] : undefined;
  if (!reserve) return step;
  const screen = {...step.screen};
  const isReveal = screen.kind === "reveal";
  screen.text = isReveal ? reserve.answer : reserve.prompt;
  if (isReveal) screen.detail = reserve.credit || "";
  else {
    screen.target = reserve.target;
    screen.image = reserve.image;
  }
  return {...step, screen, card: reserve, label: step.label + " · reserve"};
}

function projectedState() {
  const step = selectedStep();
  return step.screen.id === "scores" && result ? result : step.screen;
}

function project(character = false) {
  const state = projectedState();
  const step = selectedStep();
  if (state.kind === "picture" || state.kind === "audio") {
    const round = state.kind === "picture" ? "r2" : "r4";
    if (audience && !audience.closed) {
      projectedRounds.add(round);
      for (const [slot, control] of reserveControls) {
        if (slot.startsWith(round)) control.disabled = true;
      }
    }
  }
  if (!audience || audience.closed) return;
  const file = state.kind === "picture" ? localFiles.get(step.card.id) : undefined;
  const media = file?.slice(0, file.size, file.type);
  audience.postMessage({type:"quizmas-state", state, media, character, motion:character && motion.checked}, "*");
}

function loadCue(step) {
  clip.pause();
  clip.removeAttribute("src");
  if (audioUrl) URL.revokeObjectURL(audioUrl);
  if (previewUrl) URL.revokeObjectURL(previewUrl);
  audioUrl = undefined;
  previewUrl = undefined;
  const picture = step.screen.kind === "picture";
  const music = step.screen.kind === "audio";
  mediaPanel.hidden = !(picture || music);
  element("pictures").hidden = !picture;
  element("music").hidden = !music;
  element("picture").value = "";
  element("audio").value = "";
  element("cue").textContent = asText(step.card?.cue);
  element("mediaStatus").textContent = "";
  if (!picture && !music) return;
  const file = localFiles.get(step.card.id);
  if (picture) {
    const preview = element("preview");
    previewUrl = file ? URL.createObjectURL(file) : undefined;
    const src = previewUrl || step.screen.image;
    preview.hidden = !src;
    if (src) preview.src = src;
    else preview.removeAttribute("src");
    element("mediaStatus").textContent = src ? "Local picture ready for display check." : "Hold this cue until the exact picture is loaded.";
  } else {
    if (file) {
      audioUrl = URL.createObjectURL(file);
      clip.src = audioUrl;
    }
    element("play").disabled = !file;
    element("stop").disabled = !file;
    element("mediaStatus").textContent = file ? "Clip loaded privately. Playback is manual." : "Hold this cue until the prepared clip is loaded.";
  }
}

function nextIndex() {
  const id = steps[index].screen.id;
  if (id === "r5q8-answer" || /tie[12]-answer/.test(id)) return byId.get("scores");
  if (id === "scores") return index;
  return Math.min(index + 1, steps.length - 1);
}

function refresh() {
  const step = selectedStep();
  const screen = projectedState();
  const following = steps[nextIndex()];
  const needsCollection = Boolean(following.gate && !collected.has(following.gate));
  element("label").textContent = step.label;
  element("prompt").textContent = screen.text;
  element("intro").textContent = step.intro || "";
  privatePanel.hidden = !step.card;
  element("answer").textContent = step.card?.answer || "";
  element("notes").textContent = asText(step.card?.notes).replace(/ ?Bank card and sources\.?$/, "");
  const source = element("source");
  source.hidden = !step.card?.path;
  if (step.card?.path) source.href = "../../" + step.card.path;
  element("collect").hidden = !needsCollection;
  element("collect").textContent = following.gate?.startsWith("tie") ? "Confirm guesses collected" : "Confirm sheets collected";
  element("next").disabled = needsCollection || nextIndex() === index;
  element("back").disabled = index === 0;
  element("winner").hidden = step.screen.id !== "scores";
  bag.hidden = !cueNames[screen.kind] || (/^collect[1-4]$/.test(screen.id));
  bag.textContent = motion.checked ? cueNames[screen.kind] || "" : "Show The Bag still";
  for (const [slot, control] of reserveControls) control.disabled = projectedRounds.has(slot.slice(0, 2));
  const option = Array.from(go.options).find(item => item.value === step.screen.id);
  go.value = option ? option.value : "";
  loadCue(step);
  project();
}

function navigate(target) {
  if (steps[target]?.gate && !collected.has(steps[target].gate)) return;
  if (!steps[target] || target === index) return;
  if (steps[target].screen.kind === "tie") collected.delete(steps[target].screen.id);
  index = target;
  refresh();
}

const defaultOption = new Option("Choose a section", "");
defaultOption.disabled = true;
go.append(defaultOption);
for (const step of steps) {
  if (/^(welcome|round[1-5]|break[24]|tie[12]|scores)$/.test(step.screen.id)) {
    go.append(new Option(step.label, step.screen.id));
  }
}
for (const [slot, reserve] of Object.entries(reserves)) {
  const control = document.createElement("input");
  control.type = "checkbox";
  const label = document.createElement("label");
  label.append(control, " " + slot.replace(/^r(\d)q(\d)$/, "R$1 Q$2") + " · " + reserve.answer);
  reserveControls.set(slot, control);
  element("reserves").append(label);
  control.addEventListener("change", refresh);
}

element("open").addEventListener("click", () => {
  audience = window.open("audience.html", "quizmasAudience", "popup,width=1280,height=720");
  element("projection").textContent = audience ? "Opening projector window" : "Allow this window to open a popup.";
});
window.addEventListener("message", event => {
  if (!audience || event.source !== audience || event.data?.type !== "quizmas-audience-ready") return;
  element("projection").textContent = "Projector window connected";
  refresh();
});
go.addEventListener("change", () => navigate(byId.get(go.value)));
element("next").addEventListener("click", () => navigate(nextIndex()));
element("back").addEventListener("click", () => {
  const id = steps[index].screen.id;
  const target = /^tie[12]$/.test(id) ? byId.get("scores")
    : id === "scores" ? byId.get("r5q8-answer") : index - 1;
  navigate(target);
});
element("collect").addEventListener("click", () => {
  const gate = steps[nextIndex()].gate;
  if (!gate) return;
  collected.add(gate);
  refresh();
});
motion.addEventListener("change", () => {
  bag.textContent = motion.checked ? cueNames[projectedState().kind] || "" : "Show The Bag still";
  if (!motion.checked) project();
});
bag.addEventListener("click", () => project(true));
for (const id of ["picture", "audio"]) {
  element(id).addEventListener("change", event => {
    const file = event.target.files[0];
    if (!file) return;
    localFiles.set(selectedStep().card.id, file);
    refresh();
  });
}
element("play").addEventListener("click", () => clip.play().catch(() => {
  element("mediaStatus").textContent = "Could not play this local clip. Check the file and format.";
}));
element("stop").addEventListener("click", () => {
  clip.pause();
  clip.currentTime = 0;
});
element("winner").addEventListener("submit", event => {
  event.preventDefault();
  const form = new FormData(event.target);
  const team = form.get("team").trim();
  if (!team) return;
  result = {id:"winner", kind:"winner", text:team, meta:"Quizmas", label:"Winner", detail:form.get("score") + " / 40"};
  refresh();
});
window.addEventListener("keydown", event => {
  if (event.target.matches("button, input, select, summary, a") || event.altKey || event.metaKey || event.ctrlKey) return;
  if (event.key === "ArrowRight") element("next").click();
  else if (event.key === "ArrowLeft") element("back").click();
  else return;
  event.preventDefault();
});
refresh();
