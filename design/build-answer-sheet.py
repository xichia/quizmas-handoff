#!/usr/bin/env python3
"""Fit the original raster illustration to A4 without re-typesetting or sharpening."""
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

root = Path(__file__).resolve().parents[1]
source = root / 'design' / 'assets' / 'quizmas-original-answer-sheet.png'
out = root / 'handoff' / 'show' / 'Quizmas-answer-sheet-A4.pdf'
out.parent.mkdir(parents=True, exist_ok=True)
with Image.open(source) as panel:
    assert panel.size == (540, 780) and panel.mode == 'L'
    page_w,page_h = A4
    h = 270*mm
    w = h*panel.width/panel.height
    pdf = canvas.Canvas(str(out), pagesize=A4, pageCompression=1, invariant=1)
    pdf.setTitle('Quizmas at the Elford — Original eight-line answer sheet')
    pdf.drawImage(ImageReader(panel), (page_w-w)/2, (page_h-h)/2, width=w, height=h)
    pdf.showPage()
    pdf.save()
print(out)
