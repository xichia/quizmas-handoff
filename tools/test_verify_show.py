"""Exercise handoff verification against disposable copies of the public files."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUTS = (
    'curation/host-candidate.md',
    'curation/lineup.tsv',
    'design/canva-content.py',
    'design/verify-canva-export.py',
    'handoff/HOST-SCRIPT.md',
    'handoff/OPERATOR-QUICKSTART.md',
    'handoff/show/Quizmas-Elford.pptx',
    'handoff/show/Quizmas-Elford-static.pptx',
    'handoff/slide-index.csv',
    'handoff/team-scores.csv',
    'handoff/verify-show.py',
)


class VerifyShowTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.checkout = Path(scratch.name)
        for file in INPUTS:
            destination = self.checkout / file
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / file, destination)

    def run_verifier(self, *options):
        return subprocess.run(
            [sys.executable, *options, 'handoff/verify-show.py'],
            cwd=self.checkout, capture_output=True, text=True, check=False,
        )

    def assert_drift_rejected(self, file, before, after, diagnostic):
        path = self.checkout / 'handoff' / file
        original = path.read_bytes()
        self.assertIn(before.encode(), original)
        path.write_bytes(original.replace(before.encode(), after.encode(), 1))
        result = self.run_verifier()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(diagnostic, result.stderr)

    def test_published_files_pass(self):
        result = self.run_verifier()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('score formulas verified', result.stdout)

    def test_prompt_drift_fails(self):
        self.assert_drift_rejected(
            'HOST-SCRIPT.md', 'What part of the building were they testing?',
            'What was the engine testing?', 'HOST-SCRIPT.md R1.1',
        )

    def test_primary_answer_drift_fails(self):
        self.assert_drift_rejected(
            'HOST-SCRIPT.md', '**13**. Accept 13 only.', '**14**. Accept 13 only.',
            'primary answer differs',
        )

    def test_scoring_drift_fails_with_correct_primary_answer(self):
        self.assert_drift_rejected(
            'HOST-SCRIPT.md', '**13**. Accept 13 only.', '**13**. Accept 14 only.',
            'full reveal or scoring guidance differs',
        )

    def test_index_drift_fails(self):
        self.assert_drift_rejected('slide-index.csv', '2,1,24,35', '2,1,25,35', 'slide-index.csv row 10 R2.1')

    def test_round_navigation_drift_fails(self):
        self.assert_drift_rejected(
            'OPERATOR-QUICKSTART.md', '24–31', '25–31', 'OPERATOR-QUICKSTART.md round 2',
        )

    def test_tiebreak_navigation_drift_fails(self):
        self.assert_drift_rejected(
            'OPERATOR-QUICKSTART.md', 'then reveal 109', 'then reveal 110',
            'OPERATOR-QUICKSTART.md first reveal',
        )

    def test_final_draw_excludes_eliminated_teams(self):
        self.assert_drift_rejected(
            'OPERATOR-QUICKSTART.md', 'draw one of the remaining teams at random',
            'draw one of the original tied teams at random', 'expected final tiebreak rule',
        )

    def test_final_draw_names_one_winner(self):
        self.assert_drift_rejected(
            'HOST-SCRIPT.md',
            'If still tied, draw one of the remaining teams at random '
            'and announce that team as the winner on slide 106.',
            'If still tied, announce joint winners on slide 106.',
            'HOST-SCRIPT.md spare reveal: expected final tiebreak rule',
        )

    def test_score_row_cannot_reference_another_team(self):
        self.assert_drift_rejected(
            'team-scores.csv', 'SUM(B4:F4)', 'SUM(B3:F3)', 'team-scores.csv row 4 column G',
        )

    def test_optimized_python_is_refused(self):
        result = self.run_verifier('-O')
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('requires assertions', result.stderr)


if __name__ == '__main__':
    unittest.main()
