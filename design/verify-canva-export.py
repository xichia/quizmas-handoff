"""QA a Canva PDF/PPTX against the exact audience text and sequence."""
from pathlib import Path
import argparse, re, runpy, subprocess, unicodedata, zipfile
from xml.etree import ElementTree as ET

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

def text_pptx(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        names = {e.attrib["Id"]: e.attrib["Target"] for e in
                 ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))}
        ids = [e.attrib[f"{{{R}}}id"] for e in ET.fromstring(z.read("ppt/presentation.xml"))
               .find(f"{{{P}}}sldIdLst")]
        return [" ".join(x.text or "" for x in ET.fromstring(z.read(
                    name.lstrip("/") if name.startswith("/") else f"ppt/{name}"))
                 .iter(f"{{{A}}}t")) for name in (names[id] for id in ids)]

def actual_text(path):
    if path.suffix.lower() == ".pptx":
        return text_pptx(path)
    raw = subprocess.check_output(["pdftotext", "-layout", str(path), "-"], text=True)
    return raw.rstrip("\f").split("\f")

def normalize(text):
    s = unicodedata.normalize("NFKC", text).casefold()
    return re.sub(r"[\s\u00ad\u200b]", "", s)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("export", type=Path)
    a = ap.parse_args()
    pages = runpy.run_path(str(Path(__file__).with_name("canva-content.py")))["build"]()
    got = actual_text(a.export)
    assert len(got) == len(pages), f"expected {len(pages)} pages, found {len(got)}"
    failures = []
    for actual, wanted in zip(got,pages):
        k, n = wanted["kind"], wanted["page"]
        if k == "cover":
            # Final cover is original raster art; visual inspection instead.
            continue
        title = wanted["title"]
        if k == "round":
            expected = f"Round {wanted['round']} {title}"
        elif k in ("question","reveal"):
            expected = f"Round {wanted['round']} / {title} {wanted['text']}"
        elif k == "credits":
            expected = title + " " + wanted["text"]
        else:
            expected = title
        if normalize(expected) != normalize(actual):
            failures.append((n,k,normalize(actual)[:110],normalize(expected)[:110]))
    for failure in failures:
        print("MISMATCH:",failure)
    assert not failures, f"{len(failures)} page text mismatch(es)"
    print("95 pages; all text on pages 2–95 exactly matched ignoring whitespace and case. Cover and picture visibility require visual verification.")

if __name__ == "__main__":
    main()
