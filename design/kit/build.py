"""Build the local Quizmas package from the curated host source and lineup.

From the checkout run python3 design/kit/build.py; the initial staging build
can pass the checkout path as its first argument.
"""
import csv
from html import escape
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[1]
CURATION = ROOT / "curation"
HOST = (CURATION / "host-candidate.md").read_text(encoding="utf-8")
with (CURATION / "lineup.tsv").open(encoding="utf-8", newline="") as input_file:
    MANIFEST = list(csv.DictReader(input_file, delimiter="\t"))

LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
MUSIC_TARGETS = ("Name the singer", "Name the title", "Name the band", "Name the singer",
                 "Name the title", "Name the singer", "Name the singer", "Name the title")
IMAGE_ASSETS = {
    "r2q1": "jpg", "r2q2": "svg", "r2q3": "jpg", "r2q4": "jpg",
    "r2q5": "png", "r2q6": "jpg", "r2q7": "svg", "r2q8": "svg",
    "reserve-2a": "jpg", "reserve-2b": "jpg",
}
REVEAL_NOTES = {
    "r1q1": "Perth’s afternoon sea breeze.",
    "r1q3": "Anne Neil imagined the Terrace’s workers as commuting kangaroos.",
    "r1q5": "Hughes’s three wickets spanned three overs and two West Indies innings.",
    "r1q6": "The WF stood for Westralian Farmers.",
    "r1q8": "The 1983 win was off Newport. Fremantle hosted the defence in 1987.",
    "r2q3": "Each player starts with 15 checkers.",
    "r2q4": "Hokusai puts the mountain far behind the wave.",
    "r2q7": "Each step right or down turns the arrow a quarter-turn clockwise.",
    "r3q1": "Rising fuel covers the sensing port.",
    "r3q4": "The holes let oxygen reach the mould inside the cheese.",
    "r3q7": "Local noon and the reference clock reveal the east–west angle.",
    "r5q3": "Lesotho · 1,388 m\nMount Wellington · 1,271 m",
    "r5q4": "The same catch pulls with less leverage near the hinge.",
    "r5q6": "The four Sundays are 27 November and 4, 11 and 18 December.",
    "r5q7": "Any number on the smaller die matches exactly one of the eight faces.",
    "r5q8": "Twelve stays at the top. The hour hand flips from four to eight.",
}
PHOTO_CREDITS = {
    "r2q1": "Bjørn Christian Tørrissen · Wikimedia Commons · CC BY-SA 3.0",
    "r2q2": "Wikimedia Commons · public domain",
    "r2q3": "TaurusEmerald · Wikimedia Commons · CC BY-SA 4.0",
    "r2q4": "Katsushika Hokusai · The Met, JP2972 · Henry L. Phillips Collection",
    "r2q5": "Douglas Engelbart · US patent 3,541,541, drawing detail",
    "r2q6": "Mariblubb · Wikimedia Commons · CC BY-SA 4.0",
    "r2q7": "Quizmas question bank · arrow grid",
    "r2q8": "Bromskloss · Wikimedia Commons · public domain",
    "reserve-2a": "Jean Siméon Chardin · National Gallery of Art · public domain",
    "reserve-2b": "Pete Heatherwick / Reefpix · Wikimedia Commons · CC BY-SA 4.0",
}


def plain(value):
    return LINK.sub(r"\1", value).replace("**", "").strip()


def html_text(value, source_relative=False):
    fragments = []
    cursor = 0
    for link in LINK.finditer(value):
        fragments.append(escape(value[cursor:link.start()]))
        label, target = link.groups()
        if source_relative and target.startswith("../"):
            target = "../" + target
        fragments.append(f'<a href="{escape(target, quote=True)}">{escape(label)}</a>')
        cursor = link.end()
    fragments.append(escape(value[cursor:]))
    return "".join(fragments)


def numbered(section):
    return re.findall(r"^\d+\. (.+)$", section, flags=re.MULTILINE)


def cue_text(card):
    text = card["cue"]
    if card["id"] == "r2q4":
        text = text.replace("No labels are visible within the artwork.", "The prepared file masks the answer-bearing Japanese cartouche.")
    return text


def image(id_):
    suffix = IMAGE_ASSETS.get(id_)
    filename = f"media/{id_}.{suffix}"
    return filename if suffix and (HERE / filename).is_file() else None


def unpack():
    matches = list(re.finditer(r"^## Round (\d) · (.+?) \(([^)]+)\)\n(.*?)(?=^## |\Z)",
                               HOST, flags=re.MULTILINE | re.DOTALL))
    assert len(matches) == 5
    result = []
    for match in matches:
        r, title, elapsed, section = match.groups()
        r = int(r)
        prompts = numbered(section.split("### Read aloud\n", 1)[1].split("\n### ", 1)[0])
        reveals = numbered(section.split("### Collect, then reveal\n", 1)[1])
        cues = (numbered(section.split("### Operator cues · provisional\n", 1)[1]
                                 .split("\n### ", 1)[0]) if r in (2, 4) else [""] * 8)
        transition = re.search(r"^\*\*Transition\.\*\* (.+)$", section, re.MULTILINE)[1]
        assert len(prompts) == len(reveals) == len(cues) == 8
        cards = []
        for idx, (prompt, reveal, cue) in enumerate(zip(prompts, reveals, cues), 1):
            answer, notes = re.match(r"^\*\*(.+?)\*\*\. (.*)$", reveal).groups()
            m = MANIFEST[(r - 1)*8 + idx - 1]
            assert m["slot"] == f"R{r}.{idx}" and m["path"] in reveal
            slot = f"r{r}q{idx}"
            cards.append(dict(id=slot, prompt=prompt, answer=answer, notes=notes, cue=cue,
                              path=m["path"], credit=PHOTO_CREDITS.get(slot), image=image(slot),
                              target=MUSIC_TARGETS[idx-1] if r==4 else None))
        for card in cards:
            card["cue"] = cue_text(card)
        result.append(dict(index=r, title=title, elapsed=elapsed, intro=transition, cards=cards))
    return result


def get_reserves():
    text = HOST.split("## Media reserves", 1)[1].split("## Tiebreakers", 1)[0]
    sections = re.split(r"^### (.+)\n", text, flags=re.MULTILINE)
    reserves = {}
    keys = ("reserve-2a", "reserve-2b", "reserve-4a", "reserve-4b")
    positions = ("r2q4", "r2q6", "r4q5", "r4q3")
    for (answer, section), key, slot, row in zip(zip(sections[1::2], sections[2::2]), keys, positions, MANIFEST[40:44]):
        instruction, prompt, notes, cue, _ = section.strip().split("\n\n", 4)
        reserves[slot] = dict(id=key, answer=answer, prompt=prompt.removeprefix("**Read.** "),
                              notes=notes.removeprefix("**Score.** "), cue=cue.removeprefix("**Cue.** "),
                              instruction=instruction, path=row["path"], credit=PHOTO_CREDITS.get(key),
                              image=image(key), target="Name the title" if slot=="r4q5"
                              else "Name the artist" if slot=="r4q3" else None)
    return reserves


def get_ties():
    text = HOST.split("## Tiebreakers", 1)[1]
    sections = re.split(r"^### (.+)\n", text, flags=re.MULTILINE)
    ties = []
    for index, (label, section) in enumerate(zip(sections[1::2], sections[2::2]), 1):
        prompt = re.search(r"^> (.+)$", section, re.MULTILINE)[1]
        field = re.search(r"^\*\*Answer\.\*\* (.+)$", section, re.MULTILINE)[1]
        answer, notes = field.split(". ", 1)
        ties.append(dict(id=f"tie{index}", label=label, prompt=prompt, answer=answer, notes=notes))
    assert len(ties)==2
    for tie, row in zip(ties, MANIFEST[44:46]):
        tie["path"] = row["path"]
    return ties


def payloads(rounds, reserves, ties):
    cover = dict(id="welcome", kind="cover", text="Quizmas", meta="The Elford",
                 footer="The Bag", counter="5 rounds · 40 points", detail="A Christmas quiz night")
    audience = [cover]
    operator = [{"screen":cover, "label":"Welcome"}]
    for round_ in rounds:
        r = round_["index"]
        meta = f"Round {r}"
        title = round_["title"]
        divider = dict(id=f"round{r}",kind="divider",text=title,meta=meta,
                       label="Picture round" if r==2 else "Music round" if r==4 else "Spoken round",
                       counter="8 questions")
        question_states = []
        reveals = []
        for i, card in enumerate(round_["cards"], 1):
            kind = "picture" if r==2 else "audio" if r==4 else "question"
            state = dict(id=card["id"], kind=kind, text=card["prompt"], meta=meta, counter=f"{i} / 8")
            if card["image"]:
                state["image"] = card["image"]
            if card["target"]:
                state["target"] = card["target"]
            question_states.append(dict(screen=state, label=f"{meta} · Q{i}", card=card))
            cleaned_answer = card["answer"]
            if card["id"] == "r3q1":
                cleaned_answer = "Shut off the fuel flow automatically."
            detail = REVEAL_NOTES.get(card["id"]) or card["credit"]
            if r==4:
                detail = plain(card["notes"].split(" [Bank card", 1)[0]).rsplit(". ", 1)[-1].strip(".")
                if " · " not in detail:
                    detail = None
            reveals.append(dict(screen=dict(id=f"{card['id']}-answer", kind="reveal",
                                             text=cleaned_answer, meta=meta, counter=f"{i} / 8",
                                             target=f"Answer {i}", detail=detail),
                                label=f"{meta} · answer {i}", card=card,
                                gate=f"round{r}", questionId=card["id"]))
        collect = dict(id=f"collect{r}",kind="collect",text="Sheets in",meta=meta,
                       detail="Hand your completed sheet to the host.",counter="8 questions")
        steps = [dict(screen=divider,label=title,intro=round_["intro"]), *question_states,
                 dict(screen=collect,label=f"{meta} · collect"), *reveals]
        if r in (2,4):
            resume = "Round 3 follows" if r==2 else "Final round follows"
            steps.append(dict(screen=dict(id=f"break{r}",kind="break",text="Bar break",meta=meta,
                                           label="10 minutes",detail=resume),label="Bar break"))
        audience.extend(step["screen"] for step in steps if step["screen"]["kind"] != "reveal")
        operator.extend(steps)
    for i, card in enumerate(ties, 1):
        state = dict(id=card["id"],kind="tie",text=card["prompt"],meta=f"Tiebreak {i}",footer="Closest guess wins")
        operator.append(dict(screen=state,label=f"Tiebreak {i}",card=card))
        operator.append(dict(screen=dict(id=f"tie{i}-answer", kind="reveal",text=card["answer"],
                                         meta=f"Tiebreak {i}",target="Answer"),
                             label=f"Tiebreak {i} · answer",card=card,gate=f"tie{i}"))
    close = dict(id="scores",kind="divider",text="Scores are coming",meta="Quizmas",detail="Thanks for playing.")
    operator.append(dict(screen=close,label="Scores"))
    audience.append(close)
    assert len([s for s in audience if s["kind"] in {"question", "picture", "audio"}]) == 40
    assert len([s for s in operator if s["screen"]["kind"] == "reveal"]) == 42
    return audience, {"steps":operator, "reserves":reserves}


def write_js(filename, var, data):
    (HERE / filename).write_text(f"window.{var} = {json.dumps(data, ensure_ascii=False, indent=2)};\n",encoding="utf-8")


def print_doc(filename, title, pages):
    (HERE / filename).write_text("""<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>""" + escape(title) + """</title><link rel="stylesheet" href="print.css"></head>
<body>""" + "\n".join(pages) + "</body></html>\n",encoding="utf-8")


def page(label, title, content, extra=""):
    return (f'<section class="page {extra}"><header class="book-head"><span class="brand">Quizmas</span>'
            f'<span class="kicker">{escape(label)}</span></header><h1>{escape(title)}</h1>{content}</section>')


def answersheets(rounds):
    pages=[]
    for r in rounds:
        slots="".join(f'<li><img class="number" src="../assets/quizmas-sheet-{i}.png" alt="{i}"><span class="rule"></span></li>'
                      for i in range(1,9))
        pages.append(f'''<section class="page answer-sheet">
<header class="book-head"><img class="print-masthead" src="../assets/quizmas-sheet-masthead.png" alt="Quizmas"><span class="kicker">The Elford</span></header>
<div class="round-row"><h1>{escape(r["title"])}</h1><p class="kicker">Round {r["index"]} of 5</p></div>
<div class="team-line"><img src="../assets/quizmas-sheet-team.png" alt="Team name:"><span></span></div><ol class="write-ins">{slots}</ol>
<footer><span>Hand this sheet to the host.</span><span>Score &nbsp; ____ / 8</span></footer></section>''')
    print_doc("answer-sheets.html","Quizmas · A4 team answer sheets",pages)


def hostpack(rounds,reserves,ties):
    times=re.findall(r"^\| ([\d:]+–[\d:]+) \| (.+) \|$",HOST,re.MULTILINE)
    timeline="".join(f"<tr><td>{escape(a)}</td><td>{escape(b)}</td></tr>" for a,b in times)
    cover=f'''<section class="page cover"><header class="book-head"><span class="brand">Quizmas</span><span class="kicker">Host and scorer only</span></header>
<h1 class="cover-title">Quizmas</h1><p class="subtitle">The Bag at the Elford</p>
<p>Five rounds of eight. Forty points. About 2 hours 15 minutes.</p>
<div class="section"><h2>Run of show</h2><table class="timeline"><tbody>{timeline}</tbody></table></div>
<div class="section"><h2>Welcome</h2><p>I’m the Bag. Write your team name on every sheet. Every correct answer earns one point. Put your phones away during play. We’ll collect the sheets before I give the answers.</p></div>
<div class="section"><h2>Scoring</h2><p>Accept recognisable spellings and the listed equivalents. No half-points. Where two conflicting answers are given, score zero unless the team has crossed all but one out. Round 5 question 7 needs a valid reason for its point.</p></div></section>'''
    pacing = re.search(r"^\*\*Pacing\.\*\* (.+)$", HOST, re.MULTILINE)[1]
    pages=[cover.replace("</section>", f'<div class="section"><h2>Pacing</h2><p>{escape(pacing)}</p></div></section>')]
    for r in rounds:
        cards=[]
        for i,c in enumerate(r["cards"],1):
            cards.append(f'''<li><span class="slot">{i}</span><div><p class="ask">{escape(c["prompt"])}</p>
<p class="score"><strong>{escape(c["answer"])}</strong> {html_text(c["notes"], True)}</p></div></li>''')
        pages.append(page(f'Host only · Round {r["index"]} · {r["elapsed"]}',r["title"],
                         f'<p class="round-note">{escape(r["intro"])}</p><ol class="question-list">{"".join(cards)}</ol>'))
    games=[]
    for card in ties:
        games.append(f'''<div class="section"><h2>{escape(card["label"])}</h2>
<p>{escape(card["prompt"])}</p><p><strong>{escape(card["answer"])}</strong> {html_text(card["notes"],True)}</p></div>''')
    for slot,c in reserves.items():
        games.append(f'''<div class="section"><h3>{escape(slot.upper())} reserve</h3>
<p>{escape(c["prompt"])}</p><p><strong>{escape(c["answer"])}</strong> {html_text(c["notes"])}</p></div>''')
    pages.append(page("Host only","Tiebreaks and reserves",
                      "<p>Ask only tied teams. Take one written guess in the stated unit per team. Compare absolute differences. Use the spare among teams still tied.</p>"+"".join(games)))
    rows="<tr>"+"<td></td>"*8+"</tr>"
    headings=["Team","R1 /8","R2 /8","R3 /8","R4 /8","R5 /8","Total /40","Tie"]
    pages.append(page("Scorer only","Team totals","<p>Check all five round totals before announcing the result. Print a second tally page for more than 14 teams.</p>"
                      + '<table class="tally"><thead><tr>'+"".join(f"<th>{escape(x)}</th>" for x in headings)
                      + "</tr></thead><tbody>"+rows*14+"</tbody></table>"))
    print_doc("host-scorer.html","Quizmas · Host and scorer pack",pages)


def cuebook(rounds,reserves):
    pages=[]
    for r in (rounds[1],rounds[3]):
        cards=[]
        for i,c in enumerate(r["cards"],1):
            local = (" Bundled local artwork." if c["image"] else
                     " Load a locally prepared clip in the operator window." if r["index"]==4 else " Exact image needed.")
            cards.append(f'<li><span class="slot">{i}</span><div><h3>{escape(c["answer"])}</h3>'
                         f'<p class="cue">{html_text(c["cue"], True)}{local}</p></div></li>')
        pages.append(page("Operator only · provisional",r["title"],
                           '<p>Use the exact version listed. Hide player, filenames, artwork labels and captions. Confirm cues at room distance and normal volume.</p><ol class="cues">'+"".join(cards)+"</ol>"))
    check='''<div class="section"><h2>Local run</h2><p>Open operator.html. Move its audience window to the projector, then press F in that window. Keep the operator window on the host display. Use browser extension and OS notifications controls before projecting. Artwork previews and audio controls stay on the operator display.</p>
<p>Only use locally prepared audio. Test each start and stop, especially title questions, and retain a reserve if the title leaks or the excerpt is unrecognisable. The app never starts audio by advancing a slide. Trigger each clip with Play.</p></div>'''
    for slot,c in reserves.items():
        status = " Bundled local artwork." if c["image"] else (
            " HOLD. The linked photo does not show both gaps. Load a source-checked local replacement." if slot=="r2q6" else " Prepare a local excerpt.")
        check+=f'<div class="section"><h3>{escape(slot.upper())} reserve · {escape(c["answer"])}</h3><p>{html_text(c["instruction"])} {html_text(c["cue"],True)}{status}</p></div>'
    check+='''<div class="section"><h2>Fallback</h2><p>Open audience.html directly to use the static question-only deck. Use the host pack to read the answers. For a failed image use an approved local replacement or a reserve. A blank cue is a hold.</p></div>'''
    pages.append(page("Operator only · provisional","Reserves and fallback",check))
    print_doc("operator-cues.html","Quizmas · Operator cues",pages)


def main():
    rounds=unpack()
    reserves=get_reserves()
    ties=get_ties()
    audience,operator=payloads(rounds,reserves,ties)
    write_js("questions.js","QUIZMAS_QUESTIONS",audience)
    write_js("host-data.js","QUIZMAS_HOST",operator)
    answersheets(rounds)
    hostpack(rounds,reserves,ties)
    cuebook(rounds,reserves)

if __name__ == "__main__":
    main()
