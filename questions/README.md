# Quizmas question pool

This closed release contains 903 reviewed question cards. The bank records candidate wording, accepted variants, media cues and sources. The [released show handoff](../handoff/START-HERE.md) and [host script](../handoff/HOST-SCRIPT.md) give the on-the-night order, wording and scoring.

| Folder | What goes there |
| --- | --- |
| `spoken/` | Questions read aloud, including general knowledge and tiebreakers |
| `picture/` | Questions that depend on an image |
| `music/` | Questions that depend on an audio clip |

Run `python3 tools/check_pool.py` from the project root to verify the bank. The [host draft](../event/host-draft.md) and [event review](../event/review.md) document earlier lineup decisions.

## How the bank was written and reviewed

- Each standard question had one scoring target worth one point. The host materials recorded accepted variants and scoring edge cases.
- The target for eight questions was three easy, four medium and one hard, including one deliberate easy opener in the picture round.
- Theme tags helped find candidates. The [event brief](../event/brief.md) records the themes.
- Questions started as drafts. Review covered reading aloud, plausible alternative answers and sources. Picture readability and music cue playback had venue checks of their own.
- Closest-number tiebreakers specified the units, relevant date and exact answer. The show retained one spare.

Each admitted candidate had a `Fact key` for the underlying fact. Alternate wording shared the same key. `Pool review: accepted` counted a card toward the bank, and a card could retain `Status: draft` while its live wording, crop or playback cue needed a check. The [card template](template.md) shows the Markdown structure used for each question card.

## Historical batches and workflow

These records describe the completed build. Scheduled work has ended.

- [Batch 01](reviews/batch-01.md) has 15 drafts for feedback.
- [Batch 02](reviews/batch-02.md) has 39 drafts from the online pool pass, with a first shortlist.
- [Luna pilot and pool expansion](reviews/luna-pilot.md) reports the pilot, expansion results and progress toward 1,000.
- [Online question-bank pass 01](reviews/online-bank-wave-01.md) lists 21 adapted questions and their sources.
- [Online question-bank pass 02](reviews/online-bank-wave-02.md) adds 20 more, including five tiebreakers.
- [Hourly run log](reviews/hourly-runs.md) records counts, admissions and decisions from past runs.

1. The batches targeted gaps by topic, difficulty and question style, with Perth and Christmas where they suited the question.
2. Drafts paired original writing with [question-bank adaptations](reviews/method.md#source-from-online-question-banks), using the [compact batch briefing and candidate screening](reviews/method.md#compact-batch-briefing).
3. Reviewers assessed frozen drafts, checked for repeated facts or tasks across the pool, and logged what to keep, rework or drop.
4. Curation chose cards for difficulty and pacing across five rounds, removed repetitions and cross-question giveaways, and specified the scoring, media cues and material for each audience.

See the [source shortlist and review rubric](reviews/method.md) for the full historical process.
