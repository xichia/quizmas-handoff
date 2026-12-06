"""Prepare Canva's audience slide text from the verified host draft, not visual output."""
from pathlib import Path
import argparse
import csv
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CARD_KINDS = ["spoken", "picture", "spoken", "music", "spoken"]

def read_cards():
    with (ROOT / "curation/lineup.tsv").open(encoding="utf-8", newline="") as f:
        by_slot = {r["slot"]: r["path"] for r in csv.DictReader(f, delimiter="\t")}
    text = (ROOT / "curation/host-candidate.md").read_text(encoding="utf-8")
    parts = re.split(r"^## Round ([1-5]) · (.+?) \([^\n]+\)\n", text, flags=re.M)
    rounds = []
    for number, title, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        prompt_block = body.split("### Read aloud\n", 1)[1].split("\n### ", 1)[0]
        reveal_block = body.split("### Collect, then reveal\n", 1)[1].split("\n## ", 1)[0]
        qs = re.findall(r"^(\d+)\. (.+)$", prompt_block, re.M)
        ans = re.findall(r"^(\d+)\. \*\*(.+?)\*\*\. ", reveal_block, re.M)
        expected = [str(i) for i in range(1, 9)]
        assert [i for i, _ in qs] == [i for i, _ in ans] == expected, number
        assert [p.strip() for _, p in qs] == [p for _, p in qs], number
        cards = []
        for (slot, prompt), (_, answer) in zip(qs, ans):
            sid = f"R{number}.{slot}"
            assert f"](../{by_slot[sid]})" in reveal_block
            cards.append(dict(slot=sid, prompt=prompt, answer=answer))
        rounds.append((int(number), title, CARD_KINDS[int(number)-1], cards))
    assert len(rounds) == 5
    return rounds

def build():
    pages = []
    def add(kind, title, **details):
        pages.append(dict(page=len(pages)+1, kind=kind, title=title, **details))
    add("cover", "Quizmas at the Elford")
    for no, title, form, cards in read_cards():
        add("round", title, round=no)
        for card in cards:
            add("question", "Question "+card["slot"][-1], round=no,
                slot=card["slot"], text=card["prompt"],
                media="picture-clue" if form=="picture" else "operator-audio-only" if form=="music" else "none")
        add("collect", "Sheets in", round=no)
        for card in cards:
            add("reveal", "Answer "+card["slot"][-1], round=no, slot=card["slot"], text=card["answer"])
        if no in (2,4):
            add("break", "Bar break")
    add("closing", "Quizmas winners")
    add("credits", "Picture credits", text=(
        "The Bell Tower: Bjørn Christian Tørrissen / Wikimedia Commons (CC BY-SA 3.0)\n"
        "Backgammon: TaurusEmerald / Wikimedia Commons (CC BY-SA 4.0)\n"
        "Axolotl: Mariblubb / Wikimedia Commons (CC BY-SA 4.0)\n"
        "The Great Wave: Katsushika Hokusai / The Metropolitan Museum of Art (public domain)\n"
        "Patent drawing: Douglas Engelbart / U.S. Patent 3,541,541\n"
        "Nepal flag and Bromskloss’s Penrose triangle: Wikimedia Commons (public domain)\n"
        "Arrow grid: Quizmas question bank. Photos resized or reframed for projection."))
    assert len(pages) == 95
    for no in range(1, 6):
        group = [p for p in pages if p.get("round") == no]
        assert [p["kind"] for p in group] == ["round"] + ["question"]*8 + ["collect"] + ["reveal"]*8
    assert sum(p.get("media") == "picture-clue" for p in pages) == 8
    return pages

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=("json","csv"), default="json")
    args = parser.parse_args()
    pages = build()
    if args.format == "csv":
        writer = csv.DictWriter(sys.stdout, fieldnames=("page","kind","title","round","slot","text","media"), lineterminator="\n")
        writer.writeheader()
        writer.writerows(pages)
    else:
        print(json.dumps(pages, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
