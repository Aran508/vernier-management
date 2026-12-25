"""Render finished pages (by number, 1-50) to a contact sheet: preview.py out 1 2 3"""
import sys
import pypdfium2 as pdfium
from PIL import Image
from reportlab.pdfgen import canvas
from lib import Drawing
from build import all_pages, ART_BOX

out, pick = sys.argv[1], [int(a) - 1 for a in sys.argv[2:]]
pages = all_pages()
cv = canvas.Canvas(out + ".pdf", pagesize=(612, 792), initialFontName="Fredoka-Bold")
for i in pick:
    d = Drawing()
    pages[i][1](d)
    d.render(cv, ART_BOX)
    cv.showPage()
cv.save()
ims = [p.render(scale=1.0).to_pil() for p in pdfium.PdfDocument(out + ".pdf")]
cols = min(3, len(ims))
sheet = Image.new("RGB", (cols * 612, (len(ims) + cols - 1) // cols * 792), "white")
for i, im in enumerate(ims):
    sheet.paste(im.convert("RGB"), (i % cols * 612, i // cols * 792))
    sheet.paste((150, 150, 150), (i % cols * 612, i // cols * 792, i % cols * 612 + 2, i // cols * 792 + 792))
sheet.save(out + ".png")
