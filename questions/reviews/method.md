# Sources and question review

| Source | Use |
| --- | --- |
| [Open Trivia DB](https://opentdb.com/) · [API and licence](https://opentdb.com/api_config.php/) | Find broadly accessible candidates by topic. Convert multiple-choice prompts to spoken questions only when they still give teams a fair route to the answer. Record the original item and changes for reuse under CC BY-SA 4.0. Verify answers independently. |
| [The Guardian Saturday quiz](https://www.theguardian.com/lifeandstyle/2026/nov/28/troops-returning-from-which-war-helped-introduce-cigarettes-to-britain-the-saturday-quiz) | Benchmark concise clue writing and topic variety. Find facts worth verifying and write fresh prompts. Its UK references may play differently at the Elford. |
| [The Guardian Christmas quiz](https://www.theguardian.com/lifeandstyle/2017/dec/23/christmas-quiz-general-knowledge-thomas-eaton) | Look for ways to approach Christmas through different topics. Use this deliberately difficult set as a benchmark for stretch questions. |
| [FunTrivia’s Interesting Facts about Perth](https://www.funtrivia.com/trivia-quiz/Geography/Interesting-Facts-about-Perth-343507.html) | Find local topics. Verify current wording, place names and sporting history with WA sources. |
| [Australia Your Way’s Australian Pub Trivia Questions](https://australiayourway.com/australian-trivia-questions/) | Find Australian sports, culture and geography candidates. Read and verify each answer before adapting the prompt. |
| [PubTrivia’s question archive](https://pub-trivia.app/quiz-questions) | Draw from topic banks and compare like-for-like difficulty. The site explicitly permits print and quiz-pack reuse. |
| [ABC News’ festive music quiz](https://www.abc.net.au/news/2025-12-24/christmas-songs-quiz/106133752) | Find music ideas that already appear in an Australian Christmas context. Choose and audition the specific recording for a clip question. |

## Source from online question banks

Include a bank-sourcing pass before each remaining wave goes to review. Pick banks that address gaps in the current pool, alongside the briefs for original drafts.

1. **Screen the underlying fact or task.** Skip a question if the same fact is already in the pool, even with a different answer target or format.
2. **Adapt for the room.** Write a fresh prompt for the Bag. Replace multiple-choice scaffolding with a fair clue where possible, narrow ambiguous answers and check whether an image or clip helps teams reason. Track any cue that needs testing.
3. **Keep provenance and evidence.** Link the original bank item or closest identifiable section. Record the creator and licence when applicable. Check the adapted answer and any new premise against independent evidence or a reproducible derivation.
4. **Use the regular review gate.** Freeze the draft, review it against the same rubric as original questions, and count it only after source and duplicate checks. Track bank adaptations in the wave log so we can compare their yield and flag weak banks or question types.

## Compact batch briefing

1. Run `python3 tools/check_pool.py --brief`. Use sparse format/difficulty cells
   and theme counts as signals, not quotas. Open the referenced experiment and
   calibration cards; use a recent held candidate as a borderline example and
   hide its earlier verdict. Give drafters only the relevant examples and sources.
2. Once wording, answer and scoring are frozen, run the same command with one
   `--candidate FILE` per draft. It compares fact keys, answers and weighted
   shared wording across the pool and across drafts. Flags are leads, not
   decisions. Check exact facts, alternate wording, cross-format reuse and
   reversed puzzle tasks yourself; absence of a flag does not establish
   novelty. Check adaptations against the original bank as before.
3. Keep independent fact verification, editorial scoring, media checks and
   material re-review unchanged. Escalate uncertain source claims or competing
   answers; hold anything unresolved. Automation does not mark cards accepted.
4. For the next three comparable four-draft batches, keep the model, cadence
   and lane mix fixed. Log wall time, available uncached input plus output
   tokens (including retries when available), net admissions, holds and
   measurement gaps. After each batch, have a fresh reviewer blind-check an
   admitted item against the existing rubric, without earlier verdicts or tool
   flags. Record material defects and return affected cards to draft until an
   independent re-review clears them. Compare with recent like-for-like
   batches; keep the briefing only if it saves effort without an observed
   quality regression. A three-batch sample is directional, not proof.

The [three-batch trial](hourly-runs.md#run-135--3-december-2026-perth)
is complete. Keep the compact briefing and use its overlap flags as prompts
for independent checks. The three blind spot checks found no material defects
in the sampled admissions. Review scores, trial timing and measured tokens
per net addition are recorded in the run log.

## Review a question

### What makes a good Elford question

| Component | Review test |
| --- | --- |
| Clear ask | Can teams say what goes on the answer sheet after hearing the prompt once? |
| Defensible answer | Can the scorer verify the answer and handle likely variants without inventing a rule on the night? |
| Fair way in | Could someone on a mixed team recall, recognise or work out the answer? An opener can be quick. A stretch question should give teams something to work with. |
| Satisfying reveal | Is there a fact, scene, deduction or recognition moment worth sharing with the room? |
| Effective format | Does the image or clip give teams something to work with at room distance and volume? Check the actual crop or cue for answer-bearing labels and other giveaways. |
| Role in the round | Does the question give this round a useful quick win, discussion moment or stretch? Check that the topic and route to the answer add variety. |

Darts works through recall or arithmetic. The Mars question gives teams two routes. The *Elf* prompt asks teams to remember what Buddy pours, with the syrup revealed at scoring. The mouse patent needs a drawing-only crop so teams can infer the device from its design.

Check accuracy, one defensible scoring target and any required media before approving a question. An unresolved issue keeps it in draft. For a desk review, score each dimension below 0 (weak), 1 (adequate) or 2 (strong). Track difficulty separately.

| Dimension | What earns 2 |
| --- | --- |
| Delivery | Easy to follow on one hearing or one look. |
| Fairness | The intended audience has a credible route to the answer at the stated difficulty. Easy recognition counts. |
| Payoff | A satisfying deduction, memorable reveal or enjoyable recognition moment. |
| Room fit | A good match for mixed Elford teams and the format. Perth and Christmas earn no automatic points. |

Use 7–8 to shortlist, 5–6 to revise or reserve, and 0–4 to drop or rethink. These are editorial scores. Compare by format and intended difficulty, and check lineup variety separately.

For the next calibration, blind-mix six pool questions with six public benchmarks of comparable difficulty. Have teams answer in the intended format, then ask which they enjoyed and which wording confused them. Record correct teams out of total teams, recurring wrong answers and scorer disputes. Use the results to adjust difficulty and wording. Treat a small trial as directional.

## Batch 01 desk review

Scores run in order of delivery, fairness, payoff and room fit. Media questions need a playback or projection check.

| Batch ID | Score | Note |
| --- | --- | --- |
| 1 | 2/2/1/2 = 7 | Local opener with a brief reveal. |
| 2 | 2/2/2/2 = 8 | Recognisable film with a fun casting contrast. Alternate with the Dickens question. |
| 3 | 2/2/1/2 = 7 | Useful confidence-builder. |
| 4 | 2/2/1/2 = 7 | Short, appropriate bar question. |
| 5 | 2/2/2/2 = 8 | Familiar word with a surprising reveal. |
| 6 | 2/2/2/2 = 8 | Symbol and filament offer two routes. |
| 7 | 2/2/1/2 = 7 | Z gives a helpful anchor. |
| 8 | 2/2/2/2 = 8 | Teams can reason it out. |
| 9 | 2/2/1/2 = 7 | Clear guessing scale for a tiebreaker. |
| 10 | 2/2/1/2 = 7 | Recognisable local visual. |
| 11 | 2/1/2/2 = 7 | Check that the gills read at screen distance. |
| 12 | 2/1/1/1 = 5 | Try asking for the title if the artist prompt stalls the room. |
| 13 | 2/2/2/2 = 8 | Strong recognition pick if the first vocal lands. |
| 14 | 2/2/2/2 = 8 | Local clue helps. Check the clip starts recognisably. |
| 15 | 2/1/1/2 = 6 | Compare the title prompt with an artist prompt using the chorus. |

## Named events in spoken questions

When an event-type prompt would admit several general descriptions, test a version that asks for the event name and gives two independently verified clues. [Run 03](hourly-runs.md) tested this on the Avon Descent. Independent desk reviews held the event-type version and accepted the named-event version.

## Recognition clues for hard music recall

When a title question depends on recalling a music milestone, try a second route through a verified performer clue. Keep the title as the single scoring target and check whether the extra clue practically gives it away. In [Run 04](hourly-runs.md), an independent desk reviewer raised the MTV question’s fairness score from 1/2 to 2/2 with the performer clue. Player testing is still pending.

## Objects and actions in music production

If a studio detail is the reveal, make the documented object or action the scoring target and give the familiar recording in the prompt. Check the exact target against existing quizzes. [Run 174](hourly-runs.md#run-174--5-december-2026-perth) held a title question despite its high editorial score because another quiz already scored the title. Independent re-review cleared the rewrite that asked what animal the producer’s shaker depicted.

## Historical firsts

Check a plausible competing claimant and distinguish related milestones such as attending classes, formal admission and graduation. If the national ranking remains ambiguous, ask about a specific institution or dated milestone supported by the source. [Run 05](hourly-runs.md) applied this to Adelaide’s 1881 equal-admission milestone.

## Historical features and current fixtures

Check whether a material, fixture or artwork is still in its original place before using present tense. If the evidence only verifies an opening or earlier installation, anchor the question to that documented event. In [Run 168](hourly-runs.md#run-168--4-december-2026-perth), Council House’s Waterloo Bridge granite passed independent re-review once the wording specified the opening. [Run 170](hourly-runs.md#run-170--4-december-2026-perth) independently verified the original unveiling of Unfolding Lives and its later rededication.

## Recognition clues for local place names

For a hard local place-name question, test whether a verified physical feature gives a second way to recognise the place. Compare both versions on a single hearing and keep one answer target. In [Run 06](hourly-runs.md), adding the Point Walter sandbar raised fairness from 1/2 to 2/2 in independent desk review. Player testing is pending.

## Modelling questions on a single hearing

If the task is to apply a model, give listeners its governing relationship and describe exactly what they are measuring. In [Run 07](hourly-runs.md), stating the square-root relationship and asking about a complete pendulum cycle raised the independent fairness score from 1/2 to 2/2. The total desk score stayed at 7/8 because payoff fell by one point.

For spoken arrangement questions, sketch a second layout that fits the wording before freezing. Name the shape or alignment when the two layouts give different answers. In [Run 126](hourly-runs.md), the pub-table seating draft moved from a 7/8 hold to an 8/8 admission when “two rows of three” became “a two-by-three rectangle”. Offset rows gave a different seat count.

For a wheel or pulley, name the diameter or radius when it governs the result. In [Run 182](hourly-runs.md#run-182--5-december-2026-perth), an independent reviewer could read “twice as wide” as a change in thickness. Specifying twice the diameter made the rope-length model determinate and cleared independent re-review.

## Engineering features and their effects

When asking teams to name a feature from its shape, try adding a verified effect that makes the feature easier to recognise. Keep the shape cue if the effect could describe several designs. [Run 08](hourly-runs.md) compared two winglet prompts. Adding the drag clue raised the independent desk score from 6/8 to 8/8. Player testing is pending.

## Questions about the kind of thing

Name the property the answer must identify when the same object can be described by its source, temperature, material or composition. In [Run 152](hourly-runs.md#run-152--4-december-2026-perth), a blind reviewer found that “what kind of water?” allowed both artesian and mineral water. The revised Perth Zoo question gives the source and temperature cues and asks about dissolved substances. Independent re-review confirmed the scoring target.

Search trade practice questions for the exact mechanism and consequence. In [Run 185](hourly-runs.md#run-185--5-december-2026-perth), a blind search found a scored window-installer practice question about sealant blocking drainage slots. Changing the blockage to paint leaves the same consequence and was held.

## Comparing two outcomes

When only one input is meant to change, state which other inputs stay the same. In [Run 153](hourly-runs.md#run-153--4-december-2026-perth), putting Scrabble tiles on the same squares still allowed a second blank. Specifying identical tiles everywhere except the centre square restored one answer. Independent re-review confirmed it.

For rules-based comparisons, check what the rules count as the starting and ending events. In [Run 158](hourly-runs.md#run-158--4-december-2026-perth), a netball pass could be touched en route or count from an earlier catch in a different third. Stipulating the grounded starting catch, direct passes and a legal catch in the destination third restored one answer on independent re-review.

## Picture clues and alternate answers

Read the prompt against every accepted answer and inspect the exact artwork by itself. Hide any answer-bearing title or filename. The [Run 10 Penrose triangle review](hourly-runs.md) accepted a neutral prompt after the original wording gave away an accepted alternative. Verify projection at the venue before using the cue.

For a diagram puzzle, compare the actual scored operation against public examples with equivalent representations. In [Run 183](hourly-runs.md#run-183--5-december-2026-perth), row and column height labels express the same constraints as front and side silhouettes. The maximum-build question was held. A question about removing whole stacks while preserving the recorded heights cleared independent re-review.

## Giveaways in accepted variants

Check clues for words from an accepted expanded name as well as the short answer. If a slogan gives away part of a brand name, try a verified clue about where and when the custom took hold. The [Run 18](hourly-runs.md) KFC rewrite rose from 6/8 to 8/8 in independent desk reviews.

## Everyday design: appearance and purpose

When naming a visible feature depends on specialist vocabulary, test whether asking about its original purpose provides a fairer route. [Run 19](hourly-runs.md) compared two prompts about grooved coin edges. The terminology version scored 6/8, and the purpose version scored 8/8 in independent desk review.

## Geographic rankings and measurement

Match the evidence to the quantity asked, and state the geographic scope or dataset threshold when it affects the result. The [Run 20](hourly-runs.md) lake-count rewrite passed after it identified the HydroLAKES inventory and minimum lake size. The earlier area comparison could not verify a count.

## Fixed choices for precise historical recall

If a well-sourced historical detail offers little route as an open question, test a short, verbally distinct set of choices. The [Run 23](hourly-runs.md) Round House signal moved from 6/8 to 8/8 in independent desk review after adding three time options. Venue difficulty remains untested.

## Observable clues in natural history

Test an observable trait before adding the technical mechanism to a spoken identification question. Put the verified mechanism in the reveal when it makes the clue harder to follow. The [Run 26](hourly-runs.md) wombat comparison scored 8/8 with the observable clue and 5/8 with the technical wording.

## Hints for visual counting

When overlooked orientations or sizes cause teams to miss part of a visual count, compare a plain prompt against a hint that names the categories without giving the answer. The [Run 36](hourly-runs.md) triangular lattice rose from 7/8 to 8/8 in independent desk review. Projection remains provisional.

## Observable clues for holiday customs

When a holiday-custom question depends on firsthand familiarity, test the same scoring target with a verified detail teams can picture. Give the listener a fixed orientation when the detail is a shape. [Run 129](hourly-runs.md) moved the Lucia bun question from 6/8 to 7/8 in independent desk reviews by describing a vertical rope of dough with opposite curls. Player testing is pending.
