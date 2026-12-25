"""Full-wrap paperback cover (back + spine + front) with 0.125 in bleed."""
import math

import pypdfium2 as pdfium
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas

import parts
from parts import star, sparkle, heart, cloud, flower, sun
from lib import Drawing
from build import OUT, all_pages

PAGE_COUNT = 102
SPINE = PAGE_COUNT * 0.002252          # inches, black ink on white paper
BLEED = 0.125
TW, TH = 8.5, 11.0
W_IN, H_IN = 2 * TW + SPINE + 2 * BLEED, TH + 2 * BLEED
I = 72
SPINE_X = BLEED + TW
FRONT_X = SPINE_X + SPINE

INK = "#2b1a3f"
SKY, SKY2 = "#8fd8ff", "#a9e2ff"
PINK, RED, ORANGE, YELLOW = "#ff7eb6", "#ff5466", "#ff9f31", "#ffd93d"
GREEN, GREEN2, BLUE, PURPLE = "#6fd15b", "#4fb848", "#4d8dff", "#9b6bff"
SKIN, CHEEK, CREAM = "#ffd9b8", "#ff9ab0", "#fff3d6"


def place(cv, fn, cx, base, height, lw=.7, flip=False):
    """Draw fn so that its bottom-centre is at (cx, base) inches and it is `height` inches tall."""
    d = Drawing()
    if flip:
        with d.at(1000, 0, flip=True):
            fn(d)
    else:
        fn(d)
    x0, y0, x1, y1 = d.bbox()
    h = height * I
    w = h * (x1 - x0) / (y1 - y0)
    d.render(cv, (cx * I - w / 2, base * I, w, h), lw=lw, ink=INK)


def rect(cv, x, y, w, h, col, r=0, stroke=None, sw=0):
    cv.setFillColor(HexColor(col))
    if stroke:
        cv.setStrokeColor(HexColor(stroke))
        cv.setLineWidth(sw)
    cv.roundRect(x * I, y * I, w * I, h * I, r * I, stroke=1 if stroke else 0, fill=1)


def outlined(cv, text, cx, y, size, colours, font="LuckiestGuy-Regular"):
    """Sticker lettering: dark outline, white rim, coloured letters."""
    widths = [pdfmetrics.stringWidth(c, font, size) for c in text]
    x = cx * I - sum(widths) / 2
    pos = []
    for ch, wd in zip(text, widths):
        pos.append((ch, x, y * I))
        x += wd
    for stroke, width in ((INK, size * .24), ("#ffffff", size * .12)):
        for ch, px, py in pos:
            cv.saveState()
            t = cv.beginText(px, py)
            t.setFont(font, size)
            t.setTextRenderMode(2)
            cv.setLineWidth(width)
            cv.setLineJoin(1)
            cv.setStrokeColor(HexColor(stroke))
            cv.setFillColor(HexColor(stroke))
            t.textOut(ch)
            cv.drawText(t)
            cv.restoreState()
    for i, (ch, px, py) in enumerate(pos):
        t = cv.beginText(px, py)
        t.setTextRenderMode(0)
        t.setFont(font, size)
        cv.setFillColor(HexColor(colours[i % len(colours)]))
        t.textOut(ch)
        cv.drawText(t)


def centred(cv, text, cx, y, size, col="#ffffff", font="Fredoka-Bold", maxw=None):
    if maxw:
        size = min(size, size * maxw * I / pdfmetrics.stringWidth(text, font, size))
    cv.setFillColor(HexColor(col))
    cv.setFont(font, size)
    cv.drawCentredString(cx * I, y * I, text)


def front(cv):
    from pages_fruit import apple, strawberry
    from pages_veg import carrot
    from pages_chars import girl, boy
    from pages_animals import puppy, bunny
    from pages_fantasy import unicorn, castle, dragon, rainbow
    x0, cx = FRONT_X, FRONT_X + TW / 2
    right = FRONT_X + TW + BLEED
    cv.saveState()
    p = cv.beginPath()
    p.rect(x0 * I, 0, (right - x0) * I, H_IN * I)
    cv.clipPath(p, stroke=0)
    rect(cv, x0, 0, right - x0, H_IN, SKY)
    for i in range(0, 24, 2):          # sunburst
        a, b = math.radians(i * 15), math.radians(i * 15 + 15)
        q = cv.beginPath()
        q.moveTo(cx * I, 5.2 * I)
        q.lineTo((cx + 14 * math.cos(a)) * I, (5.2 + 14 * math.sin(a)) * I)
        q.lineTo((cx + 14 * math.cos(b)) * I, (5.2 + 14 * math.sin(b)) * I)
        q.close()
        cv.setFillColor(HexColor(SKY2))
        cv.drawPath(q, stroke=0, fill=1)
    place(cv, lambda d: rainbow(d, 500, 600, 480, 62, [RED, ORANGE, YELLOW, GREEN, BLUE, SKY2]), cx, 4.3, 3.3)
    place(cv, lambda d: castle(d, dict(wall="#ffe6f2", roof=PURPLE, trim=YELLOW, door=ORANGE)), cx, 4.45, 2.9, .5)
    for dx, y, w in ((-3.12, 6.7, 180), (3.08, 6.6, 190)):
        place(cv, lambda d: cloud(d, 0, 0, w), cx + dx, y, .7)
    # hills
    for col, pts in ((GREEN, (3.9, 5.4, 3.4, 4.7)), (GREEN2, (2.9, 1.9, 3.6, 2.6))):
        a, b, c, e = pts
        q = cv.beginPath()
        q.moveTo(x0 * I, 0)
        q.lineTo(x0 * I, a * I)
        q.curveTo((x0 + 2.6) * I, b * I, (x0 + 5.6) * I, c * I, right * I, e * I)
        q.lineTo(right * I, 0)
        q.close()
        cv.setFillColor(HexColor(col))
        cv.setStrokeColor(HexColor(INK))
        cv.setLineWidth(2.5)
        cv.drawPath(q, stroke=1, fill=1)
    place(cv, lambda d: unicorn(d, dict(body="#ffffff", mane=PINK, trim=YELLOW, hoof=PURPLE, iris=PURPLE, cheek=CHEEK)),
          x0 + 1.65, 3.35, 3.0)
    place(cv, lambda d: dragon(d, dict(body="#62d6a4", belly=CREAM, wing=PURPLE, trim=ORANGE, iris="#1f9d6b", cheek=CHEEK)),
          x0 + 6.75, 3.45, 2.75)
    place(cv, lambda d: girl(d, dict(skin=SKIN, hair="#8a4b2a", dress=PINK, trim=YELLOW, shoe=RED, iris="#3d7bd9", cheek=CHEEK)),
          x0 + 4.25, 1.75, 3.35, .75)
    place(cv, lambda d: strawberry(d, dict(body=RED, leaf=GREEN, seed=YELLOW, cheek=CHEEK, shoe=PINK)), x0 + 1.4, 1.5, 2.1)
    place(cv, lambda d: carrot(d, dict(body=ORANGE, leaf=GREEN, cheek=CHEEK, shoe=BLUE)), x0 + 7.2, 1.55, 2.25)
    place(cv, lambda d: puppy(d, dict(body="#f2bd7a", ear="#a96a3d", belly=CREAM, patch="#a96a3d", trim=YELLOW, cheek=CHEEK, iris="#6b3f22")),
          x0 + 2.85, 1.05, 2.0)
    place(cv, lambda d: bunny(d, dict(body="#ffffff", inner=PINK, dress=PURPLE, nose=PINK, iris=BLUE, cheek=CHEEK)),
          x0 + 5.75, 1.05, 2.25)
    place(cv, lambda d: apple(d, dict(body="#ff6b5b", leaf=GREEN, stem="#8a5a2b", cheek=CHEEK, shoe=YELLOW)), x0 + 4.3, .98, 1.15, .6)
    for x, y, col in ((.55, 6.3, YELLOW), (8.0, 6.2, PINK), (.7, 7.45, "#ffffff"), (7.85, 7.5, YELLOW)):
        place(cv, lambda d: star(d, 0, 0, 40, 10, col, 4), x0 + x, y, .38)
    # title
    outlined(cv, "CUTIE", cx, H_IN - 1.83, 118, [RED, ORANGE, YELLOW, GREEN, PURPLE])
    outlined(cv, "WORLD", cx, H_IN - 3.18, 118, [BLUE, PINK, ORANGE, GREEN, PURPLE])
    rect(cv, cx - 3.75, H_IN - 3.93, 7.5, .56, PURPLE, .28, INK, 2.5)
    centred(cv, "THE ULTIMATE CARTOON COLORING BOOK", cx, H_IN - 3.74, 24, maxw=7.0)
    # age badge
    bx, by = x0 + .98, 6.95
    cv.setFillColor(HexColor(YELLOW))
    cv.setStrokeColor(HexColor(INK))
    cv.setLineWidth(3)
    cv.circle(bx * I, by * I, .55 * I, stroke=1, fill=1)
    centred(cv, "AGES", bx, by + .08, 17, INK)
    centred(cv, "4\u201310", bx, by - .27, 27, INK)
    # bottom banner
    rect(cv, cx - 3.9, .42, 7.8, .66, "#ff4f8b", .33, INK, 2.5)
    centred(cv, "50 Adorable & Fun Coloring Pages for Kids", cx, .64, 25, maxw=7.2)
    cv.restoreState()


def back(cv):
    cx = BLEED + TW / 2
    rect(cv, 0, 0, FRONT_X, H_IN, "#6a48c9")
    for x, y, s in ((.7, 10.6, .12), (8.1, 10.55, .16), (.55, 6.9, .1), (8.25, 4.4, .1), (.75, 2.2, .14), (4.5, 1.0, .11), (5.6, .65, .08)):
        place(cv, lambda d: star(d, 0, 0, 40, 10, YELLOW, 4), x, y - s, 2.2 * s)
    outlined(cv, "GRAB YOUR CRAYONS!", cx, H_IN - 1.15, 40, [YELLOW])
    lines = ("Giggle with a dancing pineapple, fly with a friendly",
             "dragon and join a picnic with brand-new friends!",
             "Cutie World is packed with 50 big, bold, original",
             "pictures made for little hands to color and love.")
    for i, t in enumerate(lines):
        centred(cv, t, cx, H_IN - 1.68 - i * .31, 17, "#ffffff", "Fredoka-Medium", 7.2)
    # sample pages
    pages = dict(all_pages())
    for i, name in enumerate(("Smiling Apple", "Magical Princess", "Baby Dinosaur", "Cute Unicorn")):
        x = BLEED + (1.25 if i % 2 == 0 else 4.55)
        y = 5.05 if i < 2 else 2.0
        rect(cv, x, y, 2.3, 2.9, "#ffffff", .12, INK, 2)
        d = Drawing()
        pages[name](d)
        d.render(cv, ((x + .14) * I, (y + .14) * I, 2.02 * I, 2.62 * I), lw=.32)
    bullets = ("50 single-sided pages", "Big 8.5 x 11 in size", "Six fun themes", "Bold, easy outlines")
    for i, t in enumerate(bullets):
        y = 1.45 - i * .29
        place(cv, lambda d: heart(d, 0, 0, 40, 0, PINK, 4), BLEED + .85, y, .16)
        cv.setFillColor(white)
        cv.setFont("Fredoka-Bold", 15)
        cv.drawString((BLEED + 1.05) * I, y * I, t)
    # Barcode zone (2 x 1.2 in, lower right of the back cover) is deliberately left empty.


def spine(cv):
    rect(cv, SPINE_X, 0, SPINE, H_IN, "#6a48c9")
    cv.saveState()
    cv.translate((SPINE_X + SPINE / 2) * I, H_IN / 2 * I)
    cv.rotate(-90)
    cv.setFillColor(white)
    cv.setFont("LuckiestGuy-Regular", 9.5)
    cv.drawCentredString(0, -3.4, "CUTIE WORLD  \u2022  COLORING BOOK")
    cv.restoreState()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pdf = OUT / "CutieWorld_Cover_FullWrap.pdf"
    cv = canvas.Canvas(str(pdf), pagesize=(W_IN * I, H_IN * I), initialFontName="Fredoka-Bold")
    cv.setTitle("Cutie World - full wrap cover")
    parts.MOUTH[0] = "#e8486a"
    back(cv)
    spine(cv)
    front(cv)
    parts.MOUTH[0] = "white"
    cv.showPage()
    cv.save()

    im = pdfium.PdfDocument(str(pdf))[0].render(scale=300 / 72).to_pil().convert("RGB")
    px = lambda v: round(v * 300)
    im.crop((px(FRONT_X), px(BLEED), px(FRONT_X) + 2550, px(BLEED) + 3300)).save(OUT / "CutieWorld_Front_Cover.png", dpi=(300, 300))
    im.crop((px(BLEED), px(BLEED), px(BLEED) + 2550, px(BLEED) + 3300)).save(OUT / "CutieWorld_Back_Cover.png", dpi=(300, 300))
    print(f"spine {SPINE:.4f} in, wrap {W_IN:.4f} x {H_IN:.3f} in")


if __name__ == "__main__":
    main()
