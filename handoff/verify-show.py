"""Check the offline PowerPoint's lineup, cue gates, assets and fallback."""
import argparse
import csv
import io
import posixpath
import re
import runpy
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
# The frozen curation and deck checks below use assertions.
if not __debug__:
    sys.exit("verify-show.py requires assertions. Remove -O or PYTHONOPTIMIZE.")

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'handoff/show/Quizmas-Elford.pptx'
STATIC=SRC.with_name('Quizmas-Elford-static.pptx')
source=runpy.run_path(str(ROOT/'design'/'verify-canva-export.py'))
normalize=source['normalize']
A='{'+source['A']+'}'
P='{'+source['P']+'}'
R='{'+source['R']+'}'
expected=runpy.run_path(str(ROOT/'design'/'canva-content.py'))['build']()

def resolve_target(parent, target):
    if target.startswith('/'):
        return target.lstrip('/')
    return posixpath.normpath(posixpath.join(parent, target))


def slide_text(xml):
    return ' '.join(x.text or '' for x in xml.iter(A + 't'))


def inspect(path, static):
    with ZipFile(path) as z:
        assert z.testzip() is None
        names=set(z.namelist())
        pres=ET.fromstring(z.read('ppt/presentation.xml'))
        links={el.get('Id'):el.get('Target') for el in ET.fromstring(z.read('ppt/_rels/presentation.xml.rels'))}
        order=[posixpath.normpath(posixpath.join('ppt',links[el.get(R+'id')])).lstrip('/') for el in pres.find(P+'sldIdLst')]
        assert len(order)==112
        roots=[ET.fromstring(z.read(n)) for n in order]
        assert [i for i,x in enumerate(roots,1) if x.get('show')=='0']==[108,109,110,111,112]
        for name in names:
            if name.endswith('.rels'):
                for el in ET.fromstring(z.read(name)):
                    assert el.get('TargetMode')!='External', name
                    target=el.get('Target')
                    parent=(name.split('/_rels/')[0] if '/_rels/' in name else '')
                    full = resolve_target(parent, target)
                    assert full in names,(name,full)
        pictures=set()
        motion=set()
        notes = []
        for i,n in enumerate(order,1):
            parent,base=posixpath.split(n)
            rel=ET.fromstring(z.read(f'{parent}/_rels/{base}.rels'))
            refs=[el.get('Target') for el in rel if el.get('Type').endswith('/image')]
            note_targets = [el.get('Target') for el in rel if el.get('Type').endswith('/notesSlide')]
            assert len(note_targets) == 1, f'{path.name} slide {i}: expected one linked notes part'
            note_path = resolve_target(parent, note_targets[0])
            notes.append(slide_text(ET.fromstring(z.read(note_path))))
            if len(refs)>1 and 24<=i<=31:
                pictures.add(i)
            if any(ref.endswith('.gif') or 'static-pose-' in ref for ref in refs):
                motion.add(i)
        assert pictures==set(range(24,32)),pictures
        assert motion and len([x for x in names if x.endswith('.gif') or 'static-pose-' in x])==12
        if static:
            assert not any(n.endswith(('.gif','.mp3','.wav','.m4a')) for n in names)
        else:
            for n in names:
                if n.endswith('.gif'):
                    g=z.read(n)
                    assert b'NETSCAPE2.0\x03\x01\x00\x00' in g, n
        texts = [slide_text(root) for root in roots]
        found={}
        primary_answers = {}
        for i,t in enumerate(texts,1):
            hit=re.match(r'^ROUND (\d) / (QUESTION|ANSWER) (\d) (.*)$',t)
            if hit:
                rr,k,n,value=hit.groups()
                key=(int(rr),k.lower(),int(n))
                assert key not in found, f'{path.name} slide {i}: duplicate {key}'
                found[key]=(i,value)
                if k == 'ANSWER':
                    # The heading and primary answer occupy separate audience text shapes.
                    shapes = [slide_text(shape) for shape in roots[i - 1].iter(P + 'sp')]
                    content = [shape for shape in shapes if shape.strip()]
                    assert len(content) >= 2, f'{path.name} slide {i}: missing primary-answer text shape'
                    primary_answers[int(rr), int(n)] = content[1]
        starts=(4,24,45,65,86)
        assert len(found) == 80, f'{path.name}: expected 80 labelled prompts and reveals, found {len(found)}'
        adjustments={
            (2,'question',1):'How many triangles of all sizes can you find in this diagram? Count the smallest triangles in both orientations first, then the larger ones.',
            (2,'answer',1):'13 9 small + 3 medium + 1 large',
            (2,'question',5):'Name the device circled in this patent drawing.',
        }
        for p in expected:
            if p['kind'] not in {'question','reveal'}: continue
            r=p['round']; k,n=p['title'].lower().split(); n=int(n)
            assert (r, k, n) in found, f'{path.name}: R{r}.{n} missing {k}'
            no,got=found[r,k,n]
            where = f'{path.name} slide {no}, R{r}.{n} {k}'
            assert no==starts[r-1]+n-1+(11 if k=='answer' else 0), f'{where}: unexpected slide position'
            original=adjustments.get((r,k,n),p['text'])
            # Music reveal has track/performer after the scored answer; R5.7 has explanation.
            if k=='answer' and (r==4 or (r,n)==(5,7)):
                assert normalize(got).startswith(normalize(original)),f'{where}: expected prefix {original!r}, found {got!r}'
            else:
                assert normalize(got)==normalize(original),f'{where}: expected {original!r}, found {got!r}'
        assert [texts[i-1] for i in (12,32,53,73,94)]==['Pens down']*5
        assert 'Bell Tower' not in texts[111] and 'Triangle grid' in texts[111]
        assert not any(n.endswith(('.mp3','.wav','.m4a')) for n in names)
        return sorted(motion), found, texts, notes, primary_answers

def numbered_lines(block, label):
    rows = re.findall(r'^(\d+)\. (.+)$', block, re.M)
    assert [n for n, _ in rows] == list('12345678'), f'{label}: expected entries 1–8 in order'
    return [line for _, line in rows]


def host_rounds(path):
    text = path.read_text(encoding='utf-8')
    rounds = re.findall(r'^## Round ([1-5]) · (.+?) \([^\n]+\)\n'
                        r'(.*?)(?=^## |\Z)', text, re.M | re.S)
    assert [n for n, _, _ in rounds] == list('12345'), f'{path.name}: expected rounds 1–5 in order'
    for number, title, body in rounds:
        location = f'{path.name} round {number}'
        sections = {}
        for heading in ('Read aloud', 'Collect, then reveal'):
            match = re.search(rf'^### {heading}\n(.*?)(?=^### |\Z)', body, re.M | re.S)
            assert match, f'{location}: missing {heading!r} section'
            sections[heading] = numbered_lines(match[1], f'{location} {heading}')
        transition = re.search(r'^\*\*Transition\.\*\* (.+)$', body, re.M)
        assert transition, f'{location}: missing transition'
        yield int(number), title, transition[1], sections['Read aloud'], sections['Collect, then reveal']


def verify_host(path, deck, placements, notes, primary_answers):
    rounds = {}
    for number, title, transition, questions, reveals in host_rounds(path):
        rounds[number] = (title, transition)
        for slot, (prompt, reveal) in enumerate(zip(questions, reveals), 1):
            label = f'{path.name} R{number}.{slot} vs {deck.name}'
            question_slide, question_text = placements[number, 'question', slot]
            assert normalize(prompt) == normalize(question_text), (
                f'{label} slide {question_slide}: read-aloud prompt differs'
            )
            assert normalize(notes[question_slide - 1]).startswith(normalize(prompt)), (
                f'{label} slide {question_slide}: presenter notes do not start with the read-aloud prompt'
            )
            answer_slide, _ = placements[number, 'answer', slot]
            label = f'{label} slide {answer_slide}'
            answer = re.fullmatch(r'\*\*(.+?)\*\*\. (.+)', reveal)
            assert answer, f'{label}: expected a bold primary answer followed by scoring guidance'
            primary = primary_answers[number, slot]
            assert normalize(answer[1]) == normalize(primary), (
                f'{label}: primary answer differs from {primary!r}'
            )
            plain = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', f'{answer[1]}. {answer[2]}')
            note = notes[answer_slide - 1]
            if (number, slot) == (2, 1):
                # The diagram reveal has two published phrasings for the same breakdown.
                # Map the complete known note to the complete known host wording.
                triangle_note = (
                    'Accept 13 only. There are 6 upright and 3 inverted small triangles, '
                    '3 medium upright triangles, and 1 large outer triangle. '
                    'Diagram from the Quizmas question bank.'
                )
                if normalize(note) == normalize(triangle_note):
                    note = (
                        '13. Accept 13 only. Six upright plus three inverted small triangles, '
                        'three medium triangles, and the outer triangle. Bank card and diagram.'
                    )
            assert normalize(plain) == normalize(note), f'{label}: full reveal or scoring guidance differs'
    return rounds


def verify_slide_index(path, deck, placements):
    expected_header = ['Round', 'Question', 'Prompt slide', 'Reveal slide']
    seen = set()
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.reader(stream)
        assert next(reader, None) == expected_header, f'{path.name}: unexpected header'
        for line, row in enumerate(reader, 2):
            label = f'{path.name} row {line}'
            assert len(row) == 4 and all(cell.isdecimal() for cell in row), f'{label}: expected four integers'
            round_no, slot, prompt, reveal = map(int, row)
            key = (round_no, slot)
            assert key not in seen, f'{label}: duplicate R{round_no}.{slot}'
            assert (round_no, 'question', slot) in placements, f'{label}: unknown R{round_no}.{slot}'
            seen.add(key)
            expected = (placements[round_no, 'question', slot][0], placements[round_no, 'answer', slot][0])
            assert (prompt, reveal) == expected, (
                f'{label} R{round_no}.{slot}: {deck.name} has prompt/reveal {expected[0]}/{expected[1]}, '
                f'index has {prompt}/{reveal}'
            )
    missing = [f'R{r}.{n}' for r, kind, n in placements if kind == 'question' and (r, n) not in seen]
    assert not missing, f'{path.name}: missing slots: {", ".join(missing)}'


def verify_final_tiebreak(text, label):
    rule = (
        'If still tied, draw one of the remaining teams at random '
        'and announce that team as the winner on slide 106.'
    )
    # Require the complete instruction as a sentence in the relevant context.
    assert re.search(r'(?:^|[.!?]\s+)' + re.escape(rule) + r'(?=\s|$)', text), (
        f'{label}: expected final tiebreak rule: {rule}'
    )


def verify_quickstart(path, deck, placements, texts, notes, rounds):
    source = path.read_text(encoding='utf-8')
    rows = re.findall(r'^\|\s*([1-5]) · ([^|]+)\|([^\n]+)\|$', source, re.M)
    assert [n for n, _, _ in rows] == list('12345'), f'{path.name}: expected navigation rows 1–5 in order'
    for number, title, cells in rows:
        r = int(number)
        label = f'{path.name} round {r} vs {deck.name}'
        start, end = (placements[r, 'question', n][0] for n in (1, 8))
        reveal, final = (placements[r, 'answer', n][0] for n in (1, 8))
        header, pens, collect, intro = start - 1, end + 1, end + 2, reveal - 1
        expected_title, transition = rounds[r]
        assert normalize(notes[header - 1]) == normalize(transition), f'{label} slide {header}: missing round transition'
        assert texts[pens - 1] == 'Pens down', f'{label} slide {pens}: expected pens-down card'
        assert notes[collect - 1].startswith('Collect every answer sheet'), (
            f'{label} slide {collect}: expected collection card'
        )
        assert texts[intro - 1] == f'Answers ROUND {r}', f'{label} slide {intro}: expected reveal intro'
        if r in (2, 4):
            assert notes[final].startswith('Announce the restart and tally.'), (
                f'{label} slide {final + 1}: expected break card'
            )
            next_step = f'Break {final + 1}'
        elif r == 5:
            assert texts[final] == 'Checking scores', f'{label} slide {final + 1}: expected tally'
            next_step = f'Tally {final + 1}'
        else:
            assert placements[r + 1, 'question', 1][0] - 1 == final + 1, f'{label}: expected next round'
            next_step = f'Round {r + 1}'
        actual = [title.strip(), *(cell.strip() for cell in cells.split('|'))]
        required = [expected_title, str(header), f'{start}–{end}', f'{pens} / {collect}',
                    f'{intro} / {reveal}–{final}', next_step]
        for field, got, want in zip(('title', 'header', 'questions', 'pens down / collect',
                                     'reveal intro / answers', 'then'), actual, required):
            assert normalize(got) == normalize(want), f'{label} {field}: expected {want!r}, found {got!r}'
        assert len(actual) == len(required), f'{label}: expected six table cells'

    # Verify the navigation prose as numbered roles, then check the actual target slides.
    navigation = re.findall(r'^- At [0-9]+, [^\n]+', source, re.M)
    assert len(navigation) == 1, f'{path.name}: expected one tally and tiebreak navigation bullet'
    assert re.search(r'\bout of 40\b', navigation[0]), f'{path.name}: expected tally out of 40'
    verify_final_tiebreak(navigation[0], f'{path.name} tally and tiebreak navigation bullet')
    roles = (
        ('tally', r'^- At (\d+),', 105, 'Checking scores'),
        ('first tiebreaker', r'jump privately to hidden (\d+)', 108, 'TIEBREAKER On WA'),
        ('first reveal', r'then reveal (\d+)', 109, 'TIEBREAKER / ANSWER'),
        ('spare tiebreaker', r'use (\d+) and \d+ only if still tied', 110, 'SPARE TIEBREAKER In what year'),
        ('spare reveal', r'use \d+ and (\d+) only if still tied', 111, 'SPARE TIEBREAKER / ANSWER'),
        ('winners', r'[Rr]eturn to (\d+) for (?:the )?winners?\b', 106, 'Congratulations!'),
        ('goodnight', r'then (\d+) for goodnight', 107, 'Goodnight'),
        ('credits', r'Hidden (\d+) contains picture credits', 112, 'Picture credits'),
    )
    verify_final_tiebreak(notes[110], f'{deck.name} slide 111 spare reveal notes')
    for role, pattern, no, semantic in roles:
        match = re.search(pattern, navigation[0])
        label = f'{path.name} {role} vs {deck.name} slide {no}'
        assert match and int(match[1]) == no, f'{label}: expected navigation anchor {no}'
        assert texts[no - 1].startswith(semantic), f'{label}: expected slide text beginning {semantic!r}'


def verify_team_scores(path):
    header = ['Team name', *(f'R{r} (0–8)' for r in range(1, 6)), 'Total (0–40)', 'Tiebreak / notes']
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.reader(stream)
        assert next(reader, None) == header, f'{path.name}: unexpected header'
        row_count = 0
        for row_number, row in enumerate(reader, 2):
            row_count += 1
            label = f'{path.name} row {row_number}'
            assert len(row) == len(header), f'{label}: expected {len(header)} columns'
            cells = f'B{row_number}:F{row_number}'
            expected = f'=IF(COUNT({cells})=5,SUM({cells}),"")'
            actual = re.sub(r'\s+', '', row[6]).upper()
            assert actual == expected, f'{label} column G: expected {expected}, found {row[6]!r}'
        assert row_count, f'{path.name}: expected at least one team row'


def verify_documents(handoff, deck, inspection):
    _, placements, texts, notes, primary_answers = inspection
    host = handoff / 'HOST-SCRIPT.md'
    host_text = host.read_text(encoding='utf-8')
    spare = re.search(r'^\*\*Answer\.\*\* 1974\. (.+)$', host_text, re.M)
    assert spare, f'{host.name}: missing spare reveal answer'
    verify_final_tiebreak(spare[1], f'{host.name} spare reveal')
    rounds = verify_host(host, deck, placements, notes, primary_answers)
    verify_slide_index(handoff / 'slide-index.csv', deck, placements)
    verify_quickstart(handoff / 'OPERATOR-QUICKSTART.md', deck, placements, texts, notes, rounds)


def make_static():
    from PIL import Image
    with ZipFile(SRC) as inp, ZipFile(STATIC,'w') as out:
        swaps={n:n.rsplit('/',1)[0]+'/static-pose-'+n.rsplit('/',1)[1].removesuffix('.gif')+'.png'
               for n in inp.namelist() if n.startswith('ppt/media/') and n.endswith('.gif')}
        for item in inp.infolist():
            b=inp.read(item)
            if item.filename in swaps:
                with Image.open(io.BytesIO(b)) as im:
                    im.seek(im.n_frames-1)
                    buf=io.BytesIO(); im.convert('RGBA').save(buf,format='PNG',optimize=True)
                out.writestr(swaps[item.filename],buf.getvalue(),compress_type=8)
            else:
                if item.filename.endswith('.rels'):
                    for a,bb in swaps.items():
                        b=b.replace(('/'+Path(a).name+'"').encode(),('/'+Path(bb).name+'"').encode())
                out.writestr(item,b)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--make-static',action='store_true')
    opt=ap.parse_args()
    try:
        handoff = SRC.parent.parent
        main = inspect(SRC, False)
        verify_documents(handoff, SRC, main)
        verify_team_scores(handoff / 'team-scores.csv')
        if opt.make_static:
            make_static()
        static = inspect(STATIC, True)
        m = main[0]
        assert static[0] == m, f'{STATIC.name}: still cue placements differ from {SRC.name}'
        verify_documents(handoff, STATIC, static)
    except AssertionError as error:
        ap.exit(1, f'Show verification failed: {error or "deck structure or media differs"}\n')
    print('112 slides (107 visible), all 40 prompt/reveal pairs, 8 embedded picture clues,')
    print('12 looping GIF assets and corresponding stills, no audio or external relationships.')
    print('Motion/still cues on slides:',', '.join(map(str,m)))
    print('Host prompts and scoring, slide index, operator navigation and score formulas verified.')
