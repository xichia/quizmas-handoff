# Luna pilot and pool expansion

The target is 1,000 distinct questions that meet the Elford’s review criteria. This was a four-batch pilot of 25 new drafts apiece. Four Luna authors drafted independently. A different Luna agent reviewed each batch. Final synthesis checked the new work against the existing pool, resolved selected source and wording issues, and held back weaker or overlapping candidates.

## Pilot results

| Brief | Drafted | Added to pool | Held back |
| --- | ---: | ---: | ---: |
| Perth, WA and Australia | 25 | 19 | 6 |
| Engineering, design, modelling, philosophy and science | 25 | 10 | 15 |
| Music, film, television and books | 25 | 22 | 3 |
| Christmas, food, geography and nature | 25 | 18 | 7 |
| **Total** | **100** | **69** | **31** |

The pilot added 54 spoken questions, 5 picture questions and 10 music questions. The 66 earlier entries were audited separately. Of those, 63 count toward the target. The zip drawing and ice-cream scoop stay in reserve, and the Canada capital question needs a source. At the end of the pilot, the pool contained **132 eligible questions**.

For the 69 additions, synthesis or the second reader opened a source for 35. The other 34 relied on a source checked by the original author and assessed from the citation and evidence note by the second reader. The [pilot decisions](luna-pilot.csv) record which is which. Use `python3 tools/check_pool.py` to check local links, required fields and duplicate fact keys. Opening clips, testing image crops and calibrating difficulty with players are still part of event prep.

## Learnings to carry forward

- **Ask for the answer the source actually supports.** A draft ten-dollar note question placed both portraits on one side. The Reserve Bank shows them on opposite sides. The Anzac biscuit draft kept the eggless recipe question after removing an uncertain wartime shipping claim.
- **Check for a route and a reveal.** Several modelling drafts asked for a broad NASA glossary definition or repeated part of the answer in the question. Use a scale conversion, an assumption that changes an outcome, or a real experiment teams can reason through.
- **Check the image early.** Five of 15 picture drafts made it through. A generic gallery link, an unresolved reuse credit or a printed answer is enough to hold a candidate. [The Great Wave](../picture/great-wave-mount-fuji-hidden.md) shows how a recognisable image can contain a separate clue.
- **Treat alternative phrasings as one question.** A second Monte Carlo item repeated the same identification task. [Little Richard](../music/music-tutti-frutti.md) and [Florence + the Machine](../music/music-indie-pop-dog-days.md) add different recordings and musical eras. Keep common artists or franchises apart when composing a specific round.
- **Retain the requested strands.** Perth and Christmas sit alongside engineering and design, philosophy, several kinds of modelling, indie pop and rock ’n’ roll. [Velcro’s origin](../spoken/velcro-burr-inspiration.md) and the [Chinese Room](../spoken/chinese-room-philosopher.md) give the engineering and philosophy briefs concrete scenarios. General trivia supplies most of the variety.

## First expansion checkpoint

| Stage | Drafts reviewed | Added to pool | Held back |
| --- | ---: | ---: | ---: |
| Pilot | 100 | 69 | 31 |
| First expansion | 413 | 238 | 175 |
| **Total new work** | **513** | **307** | **206** |

Including 63 eligible earlier questions, this checkpoint brought the bank to **370 of 1,000**. The [expansion review log](luna-expansion.csv) records the decisions and the path of each admitted question. Of the 238 expansion admissions, 87 came with a source opened during cross-review or synthesis. The other 151 relied on the author’s source check, reviewed through the citation and evidence note.

| Format | Eligible questions |
| --- | ---: |
| Spoken, including tiebreakers | 285 |
| Picture | 28 |
| Music | 57 |

The pool includes 32 Perth-tagged questions and 33 Christmas questions. The newer strands include 17 Engineering, 13 Design, 22 Philosophy, 10 Modelling, 4 Indie pop and 8 Rock ’n’ roll tags. Tags can overlap. The modelling set includes a [physical scale conversion](../spoken/pluto-model-distance.md) and a [computer crash-simulation question](../spoken/crash-simulation-finite-elements.md). The philosophy set includes the [prisoner’s dilemma](../spoken/phil-prisoners-dilemma.md).

The second-reader pass caught weak wording even on familiar topics. A trivia item about the first Sherlock Holmes *short story* had called it the first published adventure. The revision distinguishes short stories from the novels that preceded it. For music, reviewers also caught title lyrics in proposed clips and ties between a singer’s name and the name of the credited act.

There are two useful kinds of overlap. Alternate pictures of Fremantle Prison both asking for the prison’s name count once. Questions about Venus’s rotation and its surface temperature are separate facts. Screen for repeated answers, landmarks and artists when selecting a lineup, even when both questions are worth retaining in the bank.

The strongest candidates went through source checks and editorial review. Some sources were reopened or independently confirmed in review. Other entries use the author’s checked source and evidence note, so the review CSV distinguishes those cases. The code checks file consistency and exact duplicate keys or prompts. Semantic duplicate detection is an editorial check and can still miss a near match.

### Recommendations for future waves

1. **Freeze the author batch before sending it out.** Match reviews against the exact IDs and prompt version. In the pilot, one file changed during review, so the reviewer had to reconcile two versions.
2. **Keep the source briefs narrow and varied.** Give each author a different set of objects, events, artists or ideas. In technical batches, require a different operation as well as a different subject. Use different kinds of modelling alongside one good scale calculation.
3. **Keep the first screen concrete.** Require one answer target, defensible evidence, a route in and a payoff. Hold ambiguous image rights, uncertain sources and cues that merely name the answer. Check the actual crop or clip before choosing a candidate for the Elford.
4. **Use theme and format gaps to choose the next batch.** Keep Perth and Christmas prominently represented without making the pool all local or festive. Seek more image-dependent questions, straightforward philosophy examples and non-astronomy modelling. Spread music across acts, eras and styles.
5. **Track counts at the admission step.** Record outcome, reason, review score and evidence type for every draft. Advance the total only when a question has a unique fact or task, the needed fields and a passing editorial review.

## Distance to the target

Each remaining wave includes an [online question-bank pass](method.md#source-from-online-question-banks) alongside original drafting. Log the bank provenance and independent evidence, and report how many bank candidates survive review.

The [first](online-bank-wave-01.md) and [second online-bank passes](online-bank-wave-02.md) brought the bank to 411. See the [hourly run log](hourly-runs.md) for the current count. The first expansion admitted about 58% of reviewed drafts, down from 69% in the pilot. Recalculate the expected number of drafts using admitted questions after each wave. Increase the briefs that produce distinct, playable candidates and change the source or clue approach where the yield falls.

A counted candidate can still have `Status: draft`. `Pool review: accepted` records admission to the reusable bank. Image crops, audio playback and audience difficulty get checked when candidates are selected for the event.
