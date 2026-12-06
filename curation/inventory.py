"""Rebuild the historical accepted-card inventory from the bundled frozen files."""
import csv
import re
import sys
from pathlib import Path
from zipfile import ZipFile

FROZEN = Path(__file__).resolve().with_name("frozen-cards.zip")


def compact(value):
    return " ".join(value.split())


def main():
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["path", "format", "role", "topic", "themes", "difficulty",
                     "fact_key", "premise", "scoring_target", "scoring"])
    with ZipFile(FROZEN) as archive:
        paths = sorted(archive.namelist())
        assert len(paths) == len(set(paths)) == 890
        for path in paths:
            assert re.fullmatch(r"questions/(?:spoken|picture|music)/[^/]+\.md", path), path
            card = archive.read(path).decode("utf-8")
            parts = re.split(r"^## (.+)\n+", card, flags=re.MULTILINE)
            fields = dict(re.findall(r"^- ([^:\n]+): (.+)$", parts[0], re.MULTILINE))
            assert fields.get("Pool review") == "accepted", path
            sections = dict(zip(parts[1::2], parts[2::2]))
            writer.writerow([path, path.split("/")[1], fields["Role"], fields.get("Topic", ""),
                             fields.get("Themes", ""), fields["Difficulty"], fields["Fact key"],
                             *[compact(sections[name]) for name in ("Prompt", "Answer", "Scoring")]])


if __name__ == "__main__":
    main()
