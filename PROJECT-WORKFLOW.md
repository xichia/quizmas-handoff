# How Quizmas was run from a repository

The repository was the source of truth, not just a place to store the final deck. It held the brief, rules for contributors and agents, separate drafts, review evidence, release decisions, and the show files.

| Stage | What we did | Where to see it |
|---|---|---|
| Set the brief | Defined the Elford audience, constraints, pacing and scorekeeping. Set an explicit quality bar for humans and agents. | [Event brief](event/brief.md), [AGENTS.md](AGENTS.md) |
| Build in small batches | Stored one question per card, with stable fact keys, accepted variants, sources, media cues and review status. Used a short batch brief to avoid rereading the whole bank. | [Question bank](questions/README.md), [card template](questions/template.md), [brief generator](tools/pool_brief.py) |
| Review independently | Froze drafts before review. Checked sources and near-duplicates independently of the drafter. Logged rejected and held work rather than counting it towards the target. | [Review method](questions/reviews/method.md), [batch example](questions/reviews/batch-02.md), [run log](questions/reviews/hourly-runs.md) |
| Curate separately | Preserved the 890 accepted cards used for selection, then chose 40 for five rounds and a narrative arc. Rebalanced difficulty without changing the source bank. | [Curation notes](curation/curation-notes.md), [lineup](curation/lineup.tsv), [verifier](curation/verify.py) |
| Make a show, not a bank dump | Built host and projector material, kept prompts separate from reveals, and tested the order and embedded cues. Recorded two later picture-round edits in the show version rather than rewriting the frozen curation. | [Host script](handoff/HOST-SCRIPT.md), [operator page map](handoff/OPERATOR-QUICKSTART.md), [show verifier](handoff/verify-show.py) |
| Package for handover | Shipped the editable deck, a still-only fallback, original A4 sheet, authoring assets, and instructions. Verified the package from a clean extraction. | [Start here](handoff/START-HERE.md), [release decision log](PROJECT-DECISIONS.md) |

## Maintain the handoff

The project is closed. Work on a specific maintenance request from the owner. Clone the public snapshot and use a branch for the edit. If working with an agent, start with [AGENTS.md](AGENTS.md) and [the starter prompt](handoff/CHATGPT-START.txt).

1. Find the round and question in [the host script](handoff/HOST-SCRIPT.md) and look up its prompt and reveal in [the slide index](handoff/slide-index.csv). For a prompt wording edit, update the read-aloud line, the matching prompt slide and its private speaker notes in both PowerPoints. Keep the reveal and scoring key aligned with the prompt. Update the slide index and operator quickstart if navigation changes. Ask an independent reviewer to verify any factual or scoring change.
2. Record approved wording that differs from frozen curation in the `adjustments` map in [the show verifier](handoff/verify-show.py). For example, an approved wording edit to R1.1 uses the key `(1, 'question', 1)` and the new full prompt as its value. Preserve `curation/` as the record of the original selection.
3. Run the show verifier before refreshing hashes. When both decks pass, run the following from the project root and replace only the two corresponding entries in [the show asset manifest](handoff/show/ASSETS.sha256).

   ```sh
   shasum -a 256 handoff/show/Quizmas-Elford.pptx handoff/show/Quizmas-Elford-static.pptx
   ```

4. Run the full [release checks](handoff/START-HERE.md#verify-a-clone-or-source-zip), review the diff, and log what changed and which playback checks remain open in [the decision log](PROJECT-DECISIONS.md).

The historical project IDs in the curation notes identify the source material. The verifier uses the copy bundled in `curation/frozen-cards.zip`. The current bank has 903 reviewed questions.
