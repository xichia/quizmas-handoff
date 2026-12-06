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

## Continue from here

1. Clone the public snapshot (or extract its source ZIP) and open the folder in your agent, terminal or editor. Point the agent at [AGENTS.md](AGENTS.md) and [the starter prompt](handoff/CHATGPT-START.txt). No sign-in is required to download it.
2. Make one small branch per change. For a question edit, update the card and the evidence; for a show edit, update the matching prompt, reveal, host scoring, and page map together. Ask an independent reviewer to verify any factual or scoring change.
3. Run the bank and release checks listed in [Start here](handoff/START-HERE.md). Use `git diff` to review changes before committing. Document what changed, why, and what remains untested in the decision log.
4. Keep a clean release copy. The GitHub snapshot tracks both PowerPoints and the Mini Bag media, so a clone includes them. The 4K masters are tracked separately from the decks and are optional for playback. If you intentionally replace an asset, update the corresponding [show](handoff/show/ASSETS.sha256) or [4K](handoff/show/OPTIONAL-4K.sha256) checksum manifest.

This snapshot starts with one baseline commit. The old project IDs in curation notes are provenance, not dependencies. The exact historical card text needed by the curation verifier is bundled in `curation/frozen-cards.zip`. The current bank has 903 reviewed questions; it is closed to automatic expansion. Start a new batch only if you choose to reopen it.
