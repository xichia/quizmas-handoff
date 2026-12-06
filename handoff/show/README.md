# Quizmas show files

- **Quizmas-Elford.pptx**: original verified show file from the latest local build. It supersedes the earlier Canva proof. Run in desktop PowerPoint.
- **Quizmas-Elford-static.pptx**: same editability, wording, slide order, and notes; embedded GIFs replaced by their final frames. This is the reduced-motion fallback.
- **Quizmas-answer-sheet-A4.pdf**: exact original eight-line grayscale artwork fitted on A4. Print at actual size. Slightly rough 73 ppi look is intentional.
- **Optional 4K artwork**: the 11 selected 3840×2160 PNG masters are in [finalised-slides](finalised-slides/) and are not required by either PowerPoint. Verify them from the repo root with `shasum -a 256 -c handoff/show/OPTIONAL-4K.sha256`. The released PowerPoint has its own established treatments, including plain textured question backgrounds. Do not apply every source graphic over the finished deck. `Quizmas-cover-4K.png` in this subfolder is the generated recreation upscaled to 3840 × 2160.
- Picture credits appear in hidden slide 112. See [media sources](../../design/kit/MEDIA.md) for source links to the rest of the picture round, noting the show now uses the bank's [triangle grid](../../questions/picture/assets/triangle-grid.svg), not the Bell Tower, and the patent has a red circle added around the position indicator.
