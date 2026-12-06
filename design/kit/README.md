# Quizmas at the Elford · Risograph Zine kit

This offline kit uses the 40-question candidate in curation commit `2b12646`, with its two tiebreakers and four reserve options. The welcome uses the original poster artwork, fitted to 16:9 without stretching. The five player sheets use the original monochrome masthead and label artwork, with clean writing rules. See [artwork provenance](ARTWORK.md) for the source and replacement slots.

| File | Use |
| --- | --- |
| [Operator deck](operator.html) | Host and operator only. Opens and controls a separate projector window. |
| [Question-only projector deck](audience.html) | Standalone, static fallback. Move with Left and Right, jump with Home and End, and press F for full screen. |
| [Player answer sheets](answer-sheets.pdf) | Print A4 at actual size, one copy of the five-page set per team. Eight write-in lines per round. |
| [Host and scorer pack](host-scorer.pdf) | Private run of show, prompts, accepted variants, tally sheet, reserves and tiebreakers. |
| [Media cue sheet](operator-cues.pdf) | Private cue-by-cue guidance, including the local-media checks and holds. |
| [Image credits](MEDIA.md) | Sources, licences and crop notes for the operator. |

## Using the deck

1. Open `operator.html` in Chrome from this folder. Keep `design/kit` and `design/assets` beside each other so the projector and print pages can load their local artwork. Use an extended display, open the projector window from the operator page, move that second window to the projector, then press F in it. Keep the operator window on the host display.
2. Use the round menu and Next or Back. When all sheets are in, confirm collection and then advance to the answers. After Round 5 the normal flow goes to Scores. If there is a tie, choose the primary tiebreaker under Jump to, collect guesses, and then reveal. Choose the spare from the same menu if needed.
3. The Bag can nudge the welcome title, drop the last answer sheet and stamp the winner. Each is a manual, silent button. Clear **Allow Bag motion** and use **Show The Bag still** for a static cue. The audience window also respects the operating system’s reduced-motion setting.
4. Prepare all files before opening the projector window. Pick any reserve in Media setup first, then visit each question to load its local picture or trimmed audio file. Use Play clip and Stop clip from the operator view only. Going to a different cue stops the audio. Local overrides and reserve selections are session-only. Refreshing the operator page clears them.
5. Use the printed host pack with the question-only deck if the two-window flow fails. Player materials are the answer sheets. Keep the full folder with the operator because it also contains the answer data.

## Media status

The eight main picture assets and the peaches reserve are local and provisional. The Horizontal Falls reserve is on hold. The linked image shows a single gap at water level, while the approved prompt needs an aerial view with both gaps. The operator deck keeps it as a flagged option with a blank hold state until a suitable exact image is loaded.

The eight music prompts and both reserve cues are ready for locally prepared excerpts. The operator loads the recordings separately. Confirm the named versions, start and end points, volume and that none of the three title excerpts gives the answer away in its lyrics. The WACA prompt, the Great Wave's small mountain and the axolotl's gills warrant a back-row readability check.

## Verification

The package was checked in Chrome at 1600 × 900 and letterboxed at 1280 × 800. All 40 visible prompts matched the candidate word for word and fitted within the stage, as did their 40 collected-sheet reveals. Checked the eight local main images, standalone question browsing, both tiebreak gates, the winner state, manual Bag motion, the motion switch and OS reduced motion. An offline reload verified that local poster and deck assets do not depend on a connection. A silent local audio file verified the playback controls. The real tracks and venue hardware still need their display and sound checks.

All three print exports are A4. The five monochrome player pages have eight numbered write-in lines each. The host pack is eight pages and the cue sheet three. The HTML print sources are included. From the checkout run `python3 design/kit/build.py` to rebuild the question data and print HTML from the curated source. Use Chrome with A4, no margins and headers and footers off to regenerate the PDFs. The player masthead and numbers are image elements and print with optional background graphics off.

The original host candidate, its manifest, the question bank and event lineup are unchanged.
