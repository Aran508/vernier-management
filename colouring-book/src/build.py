"""Build the interior PDF and the 50 PNG files."""
import importlib
import re
from pathlib import Path

import pypdfium2 as pdfium
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from lib import Drawing
from parts import star, sparkle, heart, face
from scenery import dress

SRC = Path(__file__).parent
OUT = SRC.parent / "output"
for n in ("Fredoka-Bold", "Fredoka-Medium", "LuckiestGuy-Regular"):
    pdfmetrics.registerFont(TTFont(n, str(SRC / "fonts" / f"{n}.ttf")))

PW, PH = 612, 792               # 8.5 x 11 in
MARGIN = 45                     # 0.625 in: clears KDP's 0.375 in gutter and 0.25 in outside minimum
ART_BOX = (MARGIN, MARGIN, PW - 2 * MARGIN, PH - 2 * MARGIN)
MODULES = ("pages_fruit", "pages_veg", "pages_chars", "pages_animals", "pages_fantasy", "pages_life")


def all_pages():
    pages = [p for m in MODULES for p in importlib.import_module(m).PAGES]
    return [(name, dress(name, fn, i)) for i, (name, fn) in enumerate(pages)]


def title_page(cv):
    cv.setFillGray(0)
    cv.setFont("LuckiestGuy-Regular", 62)
    cv.drawCentredString(PW / 2, 600, "CUTIE WORLD")
    cv.setFont("Fredoka-Bold", 21)
    cv.drawCentredString(PW / 2, 562, "The Ultimate Cartoon Coloring Book")
    d = Drawing()
    d.circle(500, 500, 190)
    face(d, 500, 480, 150, "shine", "open")
    for x, y, r in ((210, 330, 55), (800, 370, 40), (790, 660, 60), (200, 650, 38)):
        star(d, x, y, r, 10)
    for x, y, r in ((300, 240, 35), (710, 230, 30), (130, 500, 30), (880, 520, 34)):
        sparkle(d, x, y, r)
    heart(d, 500, 250, 40)
    d.render(cv, (126, 270, 360, 260))
    cv.setFillGray(0)
    cv.setFont("Fredoka-Bold", 24)
    cv.drawCentredString(PW / 2, 200, "This book belongs to")
    cv.setStrokeGray(0)
    cv.setLineWidth(2)
    cv.line(126, 135, 486, 135)


def copyright_page(cv):
    cv.setFillGray(0)
    cv.setFont("Fredoka-Medium", 11)
    for i, t in enumerate(("Cutie World: The Ultimate Cartoon Coloring Book",
                           "Copyright \u00a9 2026. All rights reserved.",
                           "No part of this book may be reproduced or resold without written permission,",
                           "except that the owner may color and display the pages for personal use.",
                           "All characters and illustrations are original to this book.",
                           "Tip: slip a spare sheet behind the page when using markers.")):
        cv.drawCentredString(PW / 2, 220 - i * 18, t)


def main():
    (OUT / "png").mkdir(parents=True, exist_ok=True)
    pdf = OUT / "CutieWorld_Interior_8.5x11.pdf"
    cv = canvas.Canvas(str(pdf), pagesize=(PW, PH), initialFontName="Fredoka-Bold")
    cv.setTitle("Cutie World - interior")
    title_page(cv)
    cv.showPage()
    copyright_page(cv)
    cv.showPage()
    pages = all_pages()
    assert len(pages) == 50
    for _, fn in pages:
        d = Drawing()
        fn(d)
        d.render(cv, ART_BOX)
        cv.showPage()      # art on the right-hand page
        cv.showPage()      # blank back
    cv.save()

    doc = pdfium.PdfDocument(str(pdf))
    for i, (name, _) in enumerate(pages):
        im = doc[2 + 2 * i].render(scale=300 / 72, grayscale=True).to_pil().convert("L").crop((0, 0, 2550, 3300))  # renderer rounds up 1 px
        im = im.point(lambda v: 255 if v > 140 else 0).convert("1")
        slug = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_")
        im.save(OUT / "png" / f"{i + 1:02d}_{slug}.png", dpi=(300, 300))
    print("interior pages:", len(doc))


if __name__ == "__main__":
    main()
