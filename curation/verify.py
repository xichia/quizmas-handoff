"""Verify the separate host draft against the pinned accepted bank."""
import csv
import re
import subprocess
from collections import Counter
from pathlib import Path

from inventory import FROZEN
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
RUN_ID = re.compile(r"R([1-5])\.([1-8])")
FORMATS = ("spoken", "picture", "spoken", "music", "spoken")


def read_tsv(filename):
    with (ROOT / filename).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def normalize(value):
    return " ".join(value.split())


def main():
    inventory = read_tsv("inventory.tsv")
    assert len(inventory) == 890
    by_path = {row["path"]: row for row in inventory}
    assert len(by_path) == 890
    assert Counter(row["format"] for row in inventory) == {
        "spoken": 787, "picture": 40, "music": 63}
    rebuilt = subprocess.check_output(
        ["python3", str(ROOT / "inventory.py")], cwd=ROOT.parent)
    assert rebuilt == (ROOT / "inventory.tsv").read_bytes()

    manifest = read_tsv("lineup.tsv")
    assert len(manifest) == 46
    assert len({row["path"] for row in manifest}) == 46
    assert len({row["fact_key"] for row in manifest}) == 46
    assert len({row["slot"] for row in manifest}) == 46
    primary = [row for row in manifest if RUN_ID.fullmatch(row["slot"])]
    assert [row["slot"] for row in primary] == [
        f"R{rnd}.{slot}" for rnd in range(1, 6) for slot in range(1, 9)]

    for row in manifest:
        path = row["path"]
        entry = by_path[path]
        assert all(entry[field] == row[field] for field in ("role", "difficulty", "fact_key"))
        with ZipFile(FROZEN) as cards:
            card = cards.read(path).decode("utf-8")
        assert "- Pool review: accepted\n" in card
        assert "\n## Source\n\n" in card and entry["scoring"]
        if entry["format"] in {"picture", "music"}:
            assert "\n## Media cue\n\n" in card

    reserves = [row for row in manifest if row["slot"].startswith("Reserve")]
    assert Counter(by_path[row["path"]]["format"] for row in reserves) == {"picture": 2, "music": 2}
    assert all(row["role"] == "standard" for row in reserves)
    tiebreakers = [row for row in manifest if row["slot"].startswith("Tiebreaker")]
    assert len(tiebreakers) == 2
    assert all(row["role"] == "tiebreaker" and by_path[row["path"]]["format"] == "spoken"
               for row in tiebreakers)

    script = (ROOT / "host-candidate.md").read_text(encoding="utf-8")
    assert "40 points" in script and "Every correct answer earns one point" in script
    assert re.findall(r"\]\(\.\./(questions/(?:spoken|picture|music)/[^/)]+\.md)\)", script) == [
        row["path"] for row in manifest]
    blocks = re.split(r"^## Round [1-5] · .+\n", script, flags=re.MULTILINE)[1:]
    assert len(blocks) == 5
    for idx, (kind, block) in enumerate(zip(FORMATS, blocks), 1):
        block = block.split("\n## Media reserves", 1)[0]
        prompts = block.split("### Read aloud\n", 1)[1].split("\n### ", 1)[0]
        lines = re.findall(r"^(\d+)\. (.+)$", prompts, flags=re.MULTILINE)
        reveals = block.split("### Collect, then reveal\n", 1)[1]
        assert [int(n) for n, _ in lines] == list(range(1, 9))
        assert re.findall(r"^(\d+)\. \*\*", reveals, re.MULTILINE) == [str(n) for n in range(1, 9)]
        for number, prompt in lines:
            row = primary[(idx - 1) * 8 + int(number) - 1]
            assert row["role"] == "standard" and by_path[row["path"]]["format"] == kind
            assert normalize(prompt) == by_path[row["path"]]["premise"]
        assert ("### Operator cues · provisional" in block) == (kind != "spoken")

    for target in re.findall(r"\]\((\.\./[^)]+)\)", script):
        assert (ROOT / target).is_file(), target
    print("890 accepted cards reproduced; 40 scored references in 5 rounds, "
          "4 media reserves and 2 tiebreakers; all references and prompts verified.")


if __name__ == "__main__":
    main()
