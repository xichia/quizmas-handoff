# Quizmas at the Elford | Start here

**Host only.** This repository contains questions, answers and scoring notes. Do not send it to teams or display the editor or notes on the projector.

1. Open [Quizmas-Elford.pptx](show/Quizmas-Elford.pptx) in desktop PowerPoint. It works from local files and has editable question/answer text; title art and backgrounds are images. No Canva account or internet connection is needed for the deck. If animation is distracting or fails, open [the still-only PowerPoint](show/Quizmas-Elford-static.pptx) instead.
2. Read [Operator quickstart](OPERATOR-QUICKSTART.md) and keep the [host script and scoring key](HOST-SCRIPT.md) off team screens. The latest deck and script both use the triangle count (13) at R2.1 and the circled patent device (computer mouse) at R2.5.
3. Print [the original eight-line A4 answer sheet](show/Quizmas-answer-sheet-A4.pdf) at actual size, one per team per round plus spares. Use [the scores CSV](team-scores.csv) or your own scoring sheet.
4. Bring your own authorised music files; they aren't embedded. Prepare the eight excerpts in the host script. Run a real screen/sound check before the event. PowerPoint playback and Elford projection have not been independently tested in this handoff.

## What's in the repository

- A verified slot map for the 40 scored questions and reveals, plus two hidden tiebreakers. The sheet-collection and reveal screens are separate. The two PowerPoint files have 107 normal slides and 5 hidden pages (tiebreak prompts/answers and picture credits).
- The selected 4K masters are optional; they are included under [finalised-slides](show/finalised-slides/). [Mini Bag's 12 GIFs and transparent stills](../design/mini-bag/README.md) are reusable. The latest main PowerPoint loops its embedded GIFs while their slides are on screen. The standalone GIFs are one-shot source files; the fallback deck uses stills.
- The 903-question reviewed bank, workflow and review logs. `curation/` is the historical selection from the exactly **890** accepted cards (source ID `b9d9bce`), with the medium–hard revision (source ID `10c99ae`); the later show overrides are in the host script, not a rewrite of the frozen bank.
- The older HTML kit and Canva drafts are prototypes or earlier design references, not the current show. The print PDF is included; there is no full-show projector PDF in this archive. If you need one, export the still-only PowerPoint in desktop PowerPoint after checking slide layouts; keep answers and notes private.

## Verify a clone or source ZIP

Clone the repository if you need Git history, or download and extract the source ZIP if you only need the files. Both include the frozen 890-card curation input. No sign-in is needed to download either. If you cloned, use `git status --short --branch` to confirm your checkout is clean before you edit. From the project root of either download, run these checks with Python 3.9 or newer and `shasum`.

```sh
python3 tools/check_pool.py
python3 curation/verify.py
python3 handoff/verify-show.py
python3 -m unittest discover -s tools -v
shasum -a 256 -c handoff/show/ASSETS.sha256
shasum -a 256 -c handoff/show/OPTIONAL-4K.sha256
```

These checks run offline using the Python standard library. They inspect the bank, frozen curation, show wording and scoring, operator navigation, score formulas, deck package integrity, and media. Follow the [operator quickstart](OPERATOR-QUICKSTART.md) separately for PowerPoint playback and room checks.

For an explicitly requested edit, see [the maintenance steps](../PROJECT-WORKFLOW.md#maintain-the-handoff) and [the agent starter](CHATGPT-START.txt).
