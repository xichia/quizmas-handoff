"use strict";

const surface = document.querySelector("#projector");
const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
let standaloneIndex = 0;
let receivedState;
let currentImage;
let objectUrl;

function node(tag, className, text) {
  const el = document.createElement(tag);
  if (className) el.className = className;
  if (text) el.textContent = text;
  return el;
}

const characterKinds = new Set(["cover", "collect", "winner"]);

function miniBag(kind) {
  const cue = node("div", "mini-bag");
  cue.setAttribute("aria-hidden", "true");
  const art = node("img");
  art.src = "../assets/mini-bag-reference.png";
  art.alt = "";
  cue.append(art);
  if (kind !== "cover") cue.append(node("span", "mini-bag-prop"));
  return cue;
}

function welcome(state, showCharacter) {
  const layout = node("article", "welcome");
  const heading = node("h1", "welcome-title");
  const poster = node("img");
  poster.src = "../assets/quizmas-original-poster.png";
  poster.alt = state.text + " at " + state.meta;
  heading.append(poster);
  layout.append(heading);
  if (showCharacter) layout.append(miniBag(state.kind));
  return layout;
}

function show(state, media, motion = false, character = false) {
  if (media !== currentImage) {
    if (objectUrl) URL.revokeObjectURL(objectUrl);
    objectUrl = media instanceof Blob ? URL.createObjectURL(media) : undefined;
    currentImage = media;
  }
  const showCharacter = character && characterKinds.has(state.kind);
  const useMotion = showCharacter && motion && !reducedMotion.matches;
  surface.className = ["stage", state.kind, showCharacter ? "character" : "", useMotion ? "motion" : ""].join(" ");
  if (state.kind === "cover") {
    surface.replaceChildren(welcome(state, showCharacter));
    return;
  }
  const layout = node("article", "sheet");
  const header = node("header", "mast");
  header.append(node("em", "", "Quizmas"), node("span", "", state.meta));
  const footer = node("footer", "foot");
  footer.append(node("span", "", state.footer), node("span", "", state.counter));
  let body = node("section", "center");

  if (state.kind === "picture") {
    body = node("section", "figure");
    const well = node("div", "image-well");
    const src = objectUrl || (typeof media === "string" ? media : undefined) || state.image;
    if (src) {
      const img = node("img");
      img.alt = "Picture clue";
      img.addEventListener("error", () => well.replaceChildren(node("p", "hold-note", "Picture cue on hold")));
      img.src = src;
      well.append(img);
    } else {
      well.append(node("p", "hold-note", "Picture cue on hold"));
    }
    body.append(node("h1", "prompt", state.text), well);
  } else if (state.kind === "question" || state.kind === "audio" || state.kind === "tie") {
    if (state.target) body.append(node("p", "target", state.target));
    const lengthClass = state.text.length > 172 ? " long" : state.text.length < 82 ? " short" : "";
    body.append(node("h1", "prompt" + lengthClass, state.text));
  } else if (state.kind === "reveal") {
    body.append(node("p", "target", state.target),
                node("h1", "answer" + (state.text.length > 35 ? " long" : ""), state.text));
    if (state.detail) body.append(node("p", "detail", state.detail));
  } else {
    body.classList.add("feature");
    if (state.label) body.append(node("p", "eyebrow", state.label));
    body.append(node("h1", state.text.length > 22 ? "long" : "", state.text));
    if (state.detail) body.append(node("p", "sub", state.detail));
  }

  layout.append(header, body, footer);
  if (showCharacter) layout.append(miniBag(state.kind));
  surface.replaceChildren(layout);
}

window.addEventListener("message", event => {
  if (!window.opener || event.source !== window.opener || event.data?.type !== "quizmas-state") return;
  const { state, media, motion, character } = event.data;
  if (!state || typeof state.text !== "string") return;
  receivedState = state;
  show(state, media, motion, character);
});

window.addEventListener("keydown", event => {
  if (event.key.toLowerCase() === "f") {
    if (document.fullscreenElement) document.exitFullscreen?.();
    else surface.requestFullscreen?.().catch(() => {});
  }
  if (window.opener || receivedState || !["ArrowRight", "ArrowLeft", "Home", "End"].includes(event.key)) return;
  event.preventDefault();
  const last = window.QUIZMAS_QUESTIONS.length - 1;
  if (event.key === "Home") standaloneIndex = 0;
  else if (event.key === "End") standaloneIndex = last;
  else standaloneIndex = Math.max(0, Math.min(last, standaloneIndex + (event.key === "ArrowRight" ? 1 : -1)));
  show(window.QUIZMAS_QUESTIONS[standaloneIndex]);
});

show(window.QUIZMAS_QUESTIONS[0]);
if (window.opener) window.opener.postMessage({ type: "quizmas-audience-ready" }, "*");
