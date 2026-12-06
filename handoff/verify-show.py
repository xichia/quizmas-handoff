"""Check the offline PowerPoint's lineup, cue gates, assets and fallback."""
import argparse, io, posixpath, re, runpy
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'handoff/show/Quizmas-Elford.pptx'
STATIC=SRC.with_name('Quizmas-Elford-static.pptx')
source=runpy.run_path(str(ROOT/'design'/'verify-canva-export.py'))
normalize=source['normalize']
A='{'+source['A']+'}'
P='{'+source['P']+'}'
R='{'+source['R']+'}'
expected=runpy.run_path(str(ROOT/'design'/'canva-content.py'))['build']()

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
                    full=target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join(parent,target))
                    assert full in names,(name,full)
        pictures=set()
        motion=set()
        for i,n in enumerate(order,1):
            parent,base=posixpath.split(n)
            rel=ET.fromstring(z.read(f'{parent}/_rels/{base}.rels'))
            refs=[el.get('Target') for el in rel if el.get('Type').endswith('/image')]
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
        texts=[' '.join(x.text or '' for x in e.iter(A+'t')) for e in roots]
        found={}
        for i,t in enumerate(texts,1):
            hit=re.match(r'^ROUND (\d) / (QUESTION|ANSWER) (\d) (.*)$',t)
            if hit:
                rr,k,n,value=hit.groups()
                key=(int(rr),k.lower(),int(n))
                assert key not in found,key
                found[key]=(i,value)
        starts=(4,24,45,65,86)
        assert len(found)==80
        adjustments={
            (2,'question',1):'How many triangles of all sizes can you find in this diagram? Count the smallest triangles in both orientations first, then the larger ones.',
            (2,'answer',1):'13 9 small + 3 medium + 1 large',
            (2,'question',5):'Name the device circled in this patent drawing.',
        }
        for p in expected:
            if p['kind'] not in {'question','reveal'}: continue
            r=p['round']; k,n=p['title'].lower().split(); n=int(n)
            no,got=found[r,k,n]
            assert no==starts[r-1]+n-1+(11 if k=='answer' else 0),(r,k,n,no)
            original=adjustments.get((r,k,n),p['text'])
            # Music reveal has track/performer after the scored answer; R5.7 has explanation.
            if k=='answer' and (r==4 or (r,n)==(5,7)):
                assert normalize(got).startswith(normalize(original)),(no,got)
            else:
                assert normalize(got)==normalize(original),(no,got,original)
        assert [texts[i-1] for i in (12,32,53,73,94)]==['Pens down']*5
        assert 'Bell Tower' not in texts[111] and 'Triangle grid' in texts[111]
        assert '13 only' in z.read('ppt/notesSlides/notesSlide35.xml').decode()
        assert not any(n.endswith(('.mp3','.wav','.m4a')) for n in names)
        return sorted(motion)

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
    m=inspect(SRC,False)
    if opt.make_static: make_static()
    assert inspect(STATIC,True)==m
    print('112 slides (107 visible), all 40 prompt/reveal pairs, 8 embedded picture clues,')
    print('12 looping GIF assets and corresponding stills, no audio or external relationships.')
    print('Motion/still cues on slides:',', '.join(map(str,m)))
