#!/usr/bin/env python3
"""Check Quizmas question files and report what is available in the pool."""
import argparse
from collections import Counter
from pathlib import Path
import re
import sys

from pool_brief import TARGET, render

ROOT = Path(__file__).resolve().parents[1]
FORMATS = ("spoken", "picture", "music")
DIFFICULTIES = {"easy", "medium", "hard"}
HEADINGS = re.compile(r"^## (.+)\n+", re.MULTILINE)
FIELD = re.compile(r"^- ([^:\n]+): (.+)$", re.MULTILINE)


def read_card(path):
    parts = HEADINGS.split(path.read_text(encoding="utf-8"))
    return path, dict(FIELD.findall(parts[0])), dict(zip(parts[1::2], parts[2::2]))


def pool_cards(root):
    return [read_card(p) for kind in FORMATS
            for p in sorted((root / "questions" / kind).glob("*.md"))]


def check(root=ROOT, cards=None, show_summary=True):
    cards = pool_cards(root) if cards is None else cards
    problems = []
    fact_keys = {}
    prompts = {}
    counts = Counter()
    accepted = Counter()
    themes = Counter()
    for path, metadata, sections in cards:
        relative = path.relative_to(root)
        kind = path.parent.name
        required = {"Prompt", "Answer", "Scoring"}
        if kind != "spoken":
            required.add("Media cue")
        missing = sorted(name for name in required if not sections.get(name, "").strip())
        if missing:
            problems.append(f"{relative}: missing {', '.join(missing)}")
        if metadata.get("Difficulty") not in DIFFICULTIES:
            problems.append(f"{relative}: invalid difficulty")
        if metadata.get("Role") not in {"standard", "tiebreaker"}:
            problems.append(f"{relative}: invalid role")
        if metadata.get("Role") == "tiebreaker" and kind != "spoken":
            problems.append(f"{relative}: tiebreaker should be spoken")
        counts[kind] += 1

        if metadata.get("Pool review") != "accepted":
            continue
        accepted[kind] += 1
        key = metadata.get("Fact key", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key):
            problems.append(f"{relative}: missing or malformed fact key")
        elif key in fact_keys:
            problems.append(f"{relative}: fact key also used by {fact_keys[key]}")
        else:
            fact_keys[key] = relative
        prompt = " ".join(re.findall(r"\w+", sections.get("Prompt", "").casefold()))
        if prompt and prompt in prompts:
            problems.append(f"{relative}: same prompt as {prompts[prompt]}")
        elif prompt:
            prompts[prompt] = relative
        if not sections.get("Source", "").strip():
            problems.append(f"{relative}: missing source or derivation")
        themes.update(tag.strip() for tag in metadata.get("Themes", "").split(",") if tag.strip())

    for path in (root / "README.md", *root.glob("event/*.md"), *root.glob("questions/**/*.md")):
        for target in re.findall(r"\]\(([^)]+\.md)(?:#[^)]+)?\)", path.read_text(encoding="utf-8")):
            if "://" not in target and not (path.parent / target).is_file():
                problems.append(f"{path.relative_to(root)}: missing local link {target}")

    if show_summary:
        for kind in FORMATS:
            print(f"{kind.capitalize():8} {counts[kind]:4} entries, {accepted[kind]:4} marked pool-reviewed")
        print(f"Total    {sum(counts.values()):4} entries, {sum(accepted.values()):4} marked pool-reviewed")
        print(f"Milestone: {sum(accepted.values())}/{TARGET} accepted; {max(0, TARGET-sum(accepted.values()))} remaining")
        if themes:
            print("Accepted themes:", ", ".join(f"{tag} ({count})" for tag, count in themes.most_common()))
        print(f"Validation issues: {len(problems)}")
    for problem in problems:
        print(problem, file=sys.stderr)
    return not problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief", action="store_true", help="validate and print a compact batch briefing")
    parser.add_argument("--candidate", action="append", type=Path, default=[],
                        help="frozen Markdown draft to compare (repeat for each draft)")
    args = parser.parse_args()
    if args.candidate and not args.brief:
        parser.error("--candidate requires --brief")
    cards = pool_cards(ROOT)
    if not check(cards=cards, show_summary=not args.brief):
        return 1
    if args.brief:
        candidates = []
        for supplied in dict.fromkeys(p.resolve() for p in args.candidate):
            if not supplied.is_file() or supplied.suffix.lower() != ".md":
                parser.error(f"not a Markdown file: {supplied}")
            card = read_card(supplied)
            if any(not card[2].get(field, "").strip() for field in ("Prompt", "Answer", "Scoring")):
                parser.error(f"candidate needs Prompt, Answer and Scoring: {supplied}")
            candidates.append(card)
        print(render(ROOT, cards, candidates, FORMATS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
