"""Deterministic, advisory batch briefing for the Quizmas question bank."""
from collections import Counter, defaultdict
import math
import re

TARGET = 888
LEVELS = ("easy", "medium", "hard")
STOP = set("""a an and are at be been before by can commonly could does during first
for from had has have how in into is it its known made name named of on one or
original originally recorded said show song symbol than that the their them then
there these they this those through to two used using was were what when where which
while who why will with would year years you your""".split())
ANCHORS = (
    ("spoken/petrol-nozzle-sensing-port-shutoff.md", "strong: ask purpose rather than specialist terminology"),
    ("music/music-tame-impala-less-i-know.md", "music: test the requested target against the exact excerpt"),
    ("picture/penrose-triangle-illusion.md", "picture: check accepted variants for giveaways"),
)
# These event-neutral anchors come from the review method; a missing or held
# anchor is never silently substituted with an unreviewed question.


def line(value, limit=140):
    clean = " ".join(value.split())
    return clean if len(clean) <= limit else clean[:limit - 1] + "…"


def words(value):
    return set(re.findall(r"[^\W_]+", value.casefold())) - STOP


def key(card):
    return card[1].get("Fact key", "")


def concepts(card):
    _, meta, sections = card
    return {w for w in words(" ".join((meta.get("Fact key", ""), sections.get("Prompt", ""),
                                       sections.get("Answer", "")))) if len(w) > 2}


class Overlaps:
    def __init__(self, cards):
        self.cards = cards
        self.terms = [concepts(c) for c in cards]
        self.index = defaultdict(set)
        self.answers = defaultdict(set)
        self.keys = defaultdict(set)
        for i, card in enumerate(cards):
            for word in self.terms[i]:
                self.index[word].add(i)
            if answer := self.answer(card):
                self.answers[answer].add(i)
            if key(card):
                self.keys[key(card)].add(i)

    @staticmethod
    def answer(card):
        return " ".join(re.findall(r"[^\W_]+", card[2].get("Answer", "").casefold()))

    def matches(self, card):
        left = concepts(card)
        common = Counter(i for term in left for i in self.index.get(term, ()))
        exact_key = self.keys.get(key(card), set())
        answer = self.answer(card)
        # A shared number (e.g. 364) is not itself a useful originality lead.
        exact_answer = self.answers.get(answer, set()) if any(c.isalpha() for c in answer) else set()
        candidates = {i for i, n in common.items() if n >= 2} | exact_key | exact_answer
        found = []
        for i in candidates:
            other = self.cards[i]
            if card[0] == other[0]:
                continue
            shared = left & self.terms[i]
            rare = sorted((w for w in shared if len(self.index[w]) <= max(4, len(self.cards) // 12)),
                          key=lambda w: (len(self.index[w]), w))
            union = left | self.terms[i]
            score = sum(1 + math.log1p(len(self.cards) / len(self.index[w])) for w in rare) / max(3, len(union))**0.5
            if i in exact_key or i in exact_answer or (len(rare) >= 2 and score >= 1.35):
                why = ("same fact key" if i in exact_key else "same answer" if i in exact_answer
                       else "shared cues: " + ", ".join(rare[:4]))
                found.append((score + 100*(i in exact_key) + 20*(i in exact_answer), other, why))
        return sorted(found, key=lambda entry: (-entry[0], str(entry[1][0])))


def next_experiment(path):
    if not path.is_file():
        return "No recorded experiment."
    run, note, follow = "", "", False
    for row in path.read_text(encoding="utf-8").splitlines():
        if row.startswith("## Run "):
            run, note, follow = row[3:], "", False
        elif row.startswith("**Next run.**"):
            note, follow = row.removeprefix("**Next run.**").strip(), True
        elif row.startswith("### Next run"):
            note, follow = "", True
        elif follow and row.strip():
            if row.startswith(("#", "**")):
                follow = False
            elif len(note) < 280:
                note = (note + " " + row.strip()).strip()
        elif follow and note:
            follow = False
    return f"{run}: {line(note, 285)}" if note else f"{run or 'Run log'}: no explicit next experiment."


def render(root, cards, candidates, formats, limit=3):
    accepted = [c for c in cards if c[1].get("Pool review") == "accepted"]
    by_level = Counter((p.parent.name, m.get("Difficulty")) for p, m, _ in accepted)
    by_role = Counter(m.get("Role") for _, m, _ in accepted)
    themes = Counter(t.strip().casefold() for _, m, _ in accepted for t in m.get("Themes", "").split(",") if t.strip())
    topics = Counter(m["Topic"].strip().casefold() for _, m, _ in accepted if m.get("Topic", "").strip())
    out = [f"Quizmas batch briefing: {len(accepted)}/{TARGET} accepted; {max(0, TARGET-len(accepted))} to milestone.",
           "Rehearsal follows the verified milestone. Keep the lineup unchanged.",
           "Coverage (easy / medium / hard; includes tiebreakers):"]
    sparse = []
    for kind in formats:
        counts = [by_level[kind, d] for d in LEVELS]
        out.append(f"- {kind}: {' / '.join(map(str, counts))} (total {sum(counts)})")
        sparse.extend((count, kind, d) for count, d in zip(counts, LEVELS))
    out.append("- Thinnest cells (signals, not quotas): " + ", ".join(f"{kind}/{d} {count}" for count, kind, d in sorted(sparse)[:3]))
    out.append(f"- Tiebreakers: {by_role['tiebreaker']}; venue-ready is a separate check.")
    editorial = ("perth", "christmas", "engineering", "design", "philosophy", "modelling", "indie pop", "rock ’n’ roll")
    out.append("- Editorial themes: " + ", ".join(f"{t} {themes[t]}" for t in editorial))
    if topics:
        low = sorted(topics.items(), key=lambda pair: (pair[1], pair[0]))[:4]
        out.append("- Thin tagged topics: " + ", ".join(f"{t} {n}" for t, n in low) +
                   f"; {len(accepted)-sum(topics.values())} without a Topic tag.")
    out.append("Next experiment: " + next_experiment(root / "questions/reviews/hourly-runs.md"))
    out.append("Calibration (links to prompt, answer and evidence):")
    by_path = {c[0].relative_to(root / "questions").as_posix(): c for c in accepted}
    anchors = [(by_path[name], why) for name, why in ANCHORS if name in by_path]
    if not anchors:
        anchors = [(c, "read with the review rubric") for kind in formats
                   for c in [next((c for c in accepted if c[0].parent.name == kind), None)] if c]
    for (path, _, s), why in anchors:
        out.append(f"- {path.relative_to(root)} ({why}): {line(s.get('Prompt', ''), 110)}")
    out.append("- For a borderline example, use a recent hold from the referenced run; hide its prior verdict.")
    out.append("Likely overlaps (advisory only; reviewer decides whether the tested fact is the same):")
    pool = Overlaps(accepted)
    if candidates:
        # Include candidate-to-candidate comparisons as well as the accepted bank.
        unique = {c[0]: c for c in (*accepted, *candidates)}
        index = Overlaps(list(unique.values()))
        for card in candidates:
            p = card[0]
            label = p.relative_to(root) if p.is_relative_to(root) else p.name
            results = index.matches(card)[:limit]
            out.append(f"- {label}:")
            for _, (other, _, _), why in results:
                target = other.relative_to(root) if other.is_relative_to(root) else other.name
                out.append(f"  - {target} ({why})")
            if not results:
                out.append("  - No close lexical match; still check underlying fact and scoring target.")
    else:
        seen = set()
        examples = []
        # Full bank is searched; cap surfaced pairs so a briefing stays short.
        for c in accepted:
            matches = [(score, other, why) for score, other, why in pool.matches(c) if why != "same answer"]
            for score, other, why in matches[:1]:
                pair = tuple(sorted((c[0], other[0])))
                if pair not in seen:
                    seen.add(pair)
                    examples.append((score, pair, why))
        for _, (left, right), why in sorted(examples, key=lambda e: (-e[0], e[1]))[:limit]:
            out.append(f"- {left.relative_to(root)} ↔ {right.relative_to(root)} ({why})")
        out.append("- Screen frozen drafts with --brief --candidate FILE (repeat for each draft).")
    return "\n".join(out)
