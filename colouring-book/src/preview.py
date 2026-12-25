"""Render a module's pages to a contact sheet for visual checking."""
import importlib, sys
import pypdfium2 as pdfium
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
from lib import Drawing

SRC = Path(__file__).parent
for n in ("Fredoka-Bold", "Fredoka-Medium"):
    pdfmetrics.registerFont(TTFont(n, str(SRC / "fonts" / f"{n}.ttf")))

mod = importlib.import_module(sys.argv[1])
out = sys.argv[2]
pick = [int(a) for a in sys.argv[3:]] or range(len(mod.PAGES))
cv = canvas.Canvas(out + ".pdf", pagesize=(612, 792), initialFontName="Fredoka-Bold")
for i in pick:
    d = Drawing()
    mod.PAGES[i][1](d)
    d.render(cv, (45, 45, 522, 702))
    cv.showPage()
cv.save()
doc = pdfium.PdfDocument(out + ".pdf")
ims = [p.render(scale=.82).to_pil() for p in doc]
cols = min(4, len(ims))
rows = (len(ims) + cols - 1) // cols
w, h = ims[0].size
sheet = Image.new("RGB", (cols * w, rows * h), "white")
for i, im in enumerate(ims):
    sheet.paste(im, (i % cols * w, i // cols * h))
    sheet.paste((150, 150, 150), (i % cols * w, i // cols * h, i % cols * w + 2, i // cols * h + h))
    sheet.paste((150, 150, 150), (i % cols * w, i // cols * h, i % cols * w + w, i // cols * h + 2))
sheet.save(out + ".png")
