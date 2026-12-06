# Quizmas question pool

Keep one Markdown file per question so it can move between rounds. File questions by how the Bag presents them.

| Folder | What goes there |
| --- | --- |
| `spoken/` | Questions read aloud, including general knowledge and tiebreakers |
| `picture/` | Questions that depend on an image |
| `music/` | Questions that depend on an audio clip |

Use a short, descriptive filename such as `cottesloe-ocean.md`. Copy [the template](template.md) for new entries. The [host draft](../event/host-draft.md) owns the running order and on-the-night wording and scoring. Its pool links lead to sources and candidate versions. Record lineup decisions in the [event review](../event/review.md).

## Writing and reviewing

- Give each standard question one scoring target worth one point. Put accepted variants and any scoring edge cases on the host side.
- Estimate difficulty for a room of general punters. Use three easy, four medium and one hard as a starting point for eight questions. The picture round uses one deliberate easy opener based on review feedback.
- Use optional theme tags where they help find candidates. See the [event brief](../event/brief.md) for the current themes. Leave general questions untagged.
- Mark new questions as drafts. Before marking one ready, read it aloud, check for plausible alternative answers, and record a reliable source where the answer could be disputed. For picture and music questions, confirm the asset and playback cue work at the venue.
- For a closest-number tiebreaker, specify the units, reference date if relevant, and exact answer. Keep a spare in case teams are equally close.

For bulk intake, assign each admitted candidate a `Fact key` that describes the underlying subject and fact. Use the same key for alternate wording. `Pool review: accepted` counts the question toward the bank. `Status: draft` still applies while the live wording, crop or playback cue needs a check. Run `python3 tools/check_pool.py` from the project root to check the local files.

## Building the pool

- [Batch 01](reviews/batch-01.md) has 15 drafts for feedback.
- [Batch 02](reviews/batch-02.md) has 39 drafts from the online pool pass, with a first shortlist.
- [Luna pilot and pool expansion](reviews/luna-pilot.md) reports the pilot, expansion results and progress toward 1,000.
- [Online question-bank pass 01](reviews/online-bank-wave-01.md) lists 21 adapted questions and their sources.
- [Online question-bank pass 02](reviews/online-bank-wave-02.md) adds 20 more, including five tiebreakers.
- [Hourly run log](reviews/hourly-runs.md) tracks the current count, admissions and changes for the next run.

1. Pick gaps by topic, difficulty and question style. Use Perth and Christmas where they make for good trivia.
2. Use the compact batch briefing and candidate screening described in the [review method](reviews/method.md#compact-batch-briefing), alongside an [online question-bank pass](reviews/method.md#source-from-online-question-banks) alongside original drafting in every wave toward the 888 milestone and beyond. Adapt promising facts for the Elford and record both the bank item and supporting evidence.
3. Freeze and review the batch. Mark questions to keep, rework or drop. Check new candidates against the whole pool by fact or task and carry recurring feedback into the next wave.
4. Build the running sheet from the strongest combination. Check difficulty and pacing across the five rounds, remove repeated topics and questions that give away other answers, and read the full lineup aloud.
5. Verify the selected answers, settle scoring and accepted variants, and check the picture and music cues. Use the reviewed running sheet to prepare the host copy, slides and paper answer sheets.

See the [source shortlist and review rubric](reviews/method.md) for candidate sourcing and question scoring.
