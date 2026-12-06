import tempfile
import unittest
from pathlib import Path

from check_pool import FORMATS, check, read_card
from pool_brief import Overlaps, next_experiment, render

CARD = """# Candidate

- Difficulty: medium
- Role: standard
- Pool review: {status}
- Fact key: {key}

## Prompt

{prompt}

## Answer

{answer}

## Scoring

Accept the answer.

## Source

Verified fixture.

## Media cue

Fixture cue.
"""


class PoolBriefTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "README.md").touch()

    def card(self, name, key, prompt, answer, status="accepted"):
        p = self.root / "questions" / name
        p.parent.mkdir(exist_ok=True, parents=True)
        p.write_text(CARD.format(key=key, prompt=prompt, answer=answer, status=status), encoding="utf-8")
        return read_card(p)

    def test_exact_key_is_flagged_across_formats_but_not_self(self):
        a = self.card("spoken/a.md", "one-fact", "Question A", "Red")
        b = self.card("picture/b.md", "one-fact", "Question B", "Scarlet", "draft")
        self.assertEqual([(a, "same fact key")],
                         [(card, why) for _, card, why in Overlaps([a,b]).matches(b)])
        self.assertTrue(check(self.root, [a, b], show_summary=False))

    def test_related_fact_with_different_key_or_answer_is_flagged(self):
        a = self.card("spoken/a.md", "david-warren-flight-recorder",
                      "David Warren invented a flight recorder nicknamed what?", "Black box")
        b = self.card("picture/b.md", "david-warren-comet-crashes",
                      "David Warren's flight recorder followed crashes of which aircraft?", "Comet", "draft")
        m = Overlaps([a]).matches(b)
        self.assertEqual(m[0][1], a)
        self.assertIn("shared cues", m[0][2])

    def test_brief_counts_only_accepted_and_reports_candidate_pairs(self):
        a = self.card("spoken/a.md", "one-fact", "One question", "Red")
        b = self.card("spoken/b.md", "another-fact", "Another question", "Green", "draft")
        c = self.card("picture/c.md", "third-fact", "A picture question", "Green", "draft")
        out = render(self.root, [a,b,c], [b,c], FORMATS)
        self.assertIn("1/888 accepted; 887 to milestone", out)
        self.assertIn("questions/picture/c.md (same answer)", out)
        self.assertIn("advisory only", out)

    def test_latest_experiment_cannot_leak_from_older_run(self):
        p = self.root / "run.md"
        p.write_text("## Run 01\n**Next run.** Old idea.\n\n## Run 02\n"
                     "**Next run.** New idea.\n\n**Measurement.** Excluded.\n", encoding="utf-8")
        self.assertEqual(next_experiment(p), "Run 02: New idea.")
        p.write_text(p.read_text() + "\n## Run 03\nStill in progress.\n", encoding="utf-8")
        self.assertIn("no explicit next experiment", next_experiment(p))


if __name__ == "__main__":
    unittest.main()
