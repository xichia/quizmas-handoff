# Role-specific evidence packets

## 3 December 2026 pre-reset checkpoint, Perth

The pool validated at **767 of 888 accepted questions**, with zero validation issues. Net admissions were **zero**. The measurement ran from 2:54:26 pm to 2:55:04 pm Perth time, 38 seconds. No other Quizmas run or project lock was observed at the start or end of that measurement. Other activity on the shared Codex account was unknown.

| Reading | Five-hour used | Weekly used |
| --- | ---: | ---: |
| 2:54:26 pm | 92% | 60% |
| 2:55:04 pm | 93% | 61% |

Both readings reported the same resets. The five-hour window resets at 3:24:11 pm Perth on 3 December 2026 (Unix 1796282651). The weekly window resets at 1:29:39 pm Perth on 9 December 2026 (Unix 1796794179). The available main-chat snapshot at 2:54:56 pm recorded 4,227 uncached input and 1,432 output tokens, with no subagents dispatched. Later counters and checkpoint writing fall outside that snapshot. The rounded shared usage readings cannot isolate this task’s consumption.

The sprint stopped after measurement. Eight percentage points of five-hour headroom at the outset did not leave a reliable allowance for drafting, independent review, a blind check, possible re-review and final validation. Recent batches used materially more account headroom. There is no recent separately metered single-question workflow to show that the full gate would fit.

## What the counters cover

The table reuses the completed [run log](hourly-runs.md) snapshots for Runs 133–138. This includes all three compact-briefing trial batches and three subsequent batches. For each recorded session, uncached input is total input minus cached input. Output is the recorded total, with no separate addition for reasoning.

| Role | Sessions | Uncached input | Output |
| --- | ---: | ---: | ---: |
| Adaptation drafting | 6 | 324,287 | 10,753 |
| Independent batch review | 6 | 215,688 | 10,514 |
| Original drafting | 6 | 168,667 | 10,931 |
| Main chat | 6 | 68,732 | 26,746 |
| Material re-review | 3 | 74,925 | 2,367 |
| Blind check | 6 | 47,809 | 2,735 |
| **Total** | **33** | **900,108** | **64,046** |

Adaptation drafting accounted for 35% of recorded input plus output, while consolidated review accounted for 23%. These counters include tool and web traffic as recorded. They cannot identify how much of each role’s usage came from files, searches or instructions.

## Candidate packet for a later test

A local reconstruction using Run 138’s four frozen cards and candidate checker output took 6,920 UTF-8 bytes as a combined evidence packet. Keeping all four cards and the per-candidate overlap section while removing the repeated pool briefing reduced it to 5,242 bytes, about 24%. This was a file-size measurement. No live drafting or reviewer quality result was measured with the smaller packet.

- Give original drafters the topic gaps, experiment and relevant pool matches. Give the adaptation drafter the bank item, comparator, reuse terms and independent evidence links as they become available. Each can still search the full bank and published questions.
- Give the independent reviewer the frozen cards, cited evidence, candidate-specific overlap leads, rubric and calibration examples with earlier verdicts hidden. Keep full source and pool access and verify independently.
- Give the revision reviewer only the relevant changes, complete revised card and evidence. Give the blind reviewer only the selected card and sources, with earlier verdicts and overlap flags hidden.
- Compare against the existing compact briefing on like-for-like batches. Record per-role uncached input and output, wall time, net admissions, holds and blind-check defects. Keep the evidence, scoring, originality and re-review gates intact.
