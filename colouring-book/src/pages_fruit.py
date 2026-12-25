"""Category 1: Cute Fruits. Character functions accept colours for the cover."""
import math
from lib import inked, Drawing, WHITE, BLACK, BOLD, MED, FINE
from parts import *

W = WHITE


@inked
def apple(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    leg(d, 420, 850, 390, 960, side=-1, fill=body, sfill=c.get("shoe", W))
    leg(d, 580, 850, 610, 960, sfill=c.get("shoe", W), fill=body)
    d.tube([(505, 430), (500, 350), (540, 290)], 36, c.get("stem", W))
    leaf(d, 520, 345, 230, 95, -25, lf)
    d.path([("M", 500, 440), ("C", 580, 340, 830, 370, 820, 610), ("C", 815, 800, 690, 930, 590, 905),
            ("C", 540, 890, 460, 890, 410, 905), ("C", 310, 930, 185, 800, 180, 610), ("C", 170, 370, 420, 340, 500, 440), ("Z",)], body)
    d.curve((250, 540), (265, 480), (310, 450), (360, 445))
    face(d, 500, 630, 190, "shine", "open", cheek=c.get("cheek", W))
    arm(d, [(200, 660), (110, 620), (90, 520)], 30, 36, body)
    arm(d, [(800, 660), (880, 700), (920, 780)], 30, 36, body)


def page_apple(d):
    apple(d)
    ground(d, 1045, 30, 970, tufts=(130, 850))
    for x, y in ((170, 1180), (840, 1200)):
        flower(d, x, y, 55)
    ladybird(d, 500, 1190, 55, -15)
    butterfly(d, 170, 250, 70, -15)
    butterfly(d, 850, 190, 55, 20)
    for x, y, r in ((820, 390, 32), (120, 400, 24), (330, 160, 30), (640, 100, 22)):
        sparkle(d, x, y, r)


@inked
def strawberry(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    leg(d, 440, 880, 400, 1000, side=-1, sfill=c.get("shoe", W), fill=body)
    leg(d, 560, 880, 600, 1000, sfill=c.get("shoe", W), fill=body)
    d.path([("M", 500, 360), ("C", 660, 310, 850, 390, 840, 540), ("C", 830, 700, 620, 930, 500, 940),
            ("C", 380, 930, 170, 700, 160, 540), ("C", 150, 390, 340, 310, 500, 360), ("Z",)], body)
    for x, y, a in ((270, 500, 20), (730, 500, -20), (300, 680, 30), (700, 680, -30), (400, 820, 10), (600, 820, -10), (500, 870, 0)):
        d.ellipse(x, y, 13, 20, c.get("seed", W), MED, rot=a)
    face(d, 500, 580, 180, "happy", "tongue", cheek=c.get("cheek", W))
    d.tube([(500, 360), (495, 280), (530, 230)], 32, lf)
    for a, ln in ((178, 250), (2, 250), (140, 190), (40, 190), (90, 140)):
        leaf(d, 500, 355, ln, ln * .34, a, lf)
    arm(d, [(190, 600), (110, 540), (110, 430)], 28, 34, body)
    arm(d, [(810, 600), (890, 540), (890, 430)], 28, 34, body)


def page_strawberry(d):
    strawberry(d)
    for x, y, r, a in ((180, 230, 70, -20), (830, 210, 55, 20)):
        heart(d, x, y, r, a)
    heart(d, 330, 130, 35, 10)
    heart(d, 690, 110, 45, -12)
    ground(d, 1090, 30, 970, tufts=(880,))
    for x in (150, 320, 690, 850):
        flower(d, x, 1190 + (x % 3) * 12, 52, stem=80)
    d.circle(500, 1210, 46)
    face(d, 500, 1205, 40, "happy", "smile")
    leaf(d, 500, 1168, 70, 28, -60)
    leaf(d, 500, 1168, 70, 28, -125)


@inked
def banana(d, c={}):
    body = c.get("body", W)
    leg(d, 520, 990, 450, 1120, side=-1, sfill=c.get("shoe", W), fill=body)
    leg(d, 650, 970, 710, 1110, sfill=c.get("shoe", W), fill=body)
    d.path([("M", 540, 180), ("L", 615, 165), ("C", 640, 260, 905, 350, 870, 660), ("C", 840, 920, 620, 1060, 420, 1030),
            ("C", 360, 1022, 300, 1010, 270, 975), ("C", 280, 935, 320, 915, 370, 915), ("C", 500, 850, 525, 720, 495, 580),
            ("C", 465, 420, 520, 300, 540, 180), ("Z",)], body)
    d.poly([(538, 182), (522, 118), (592, 100), (617, 167)], c.get("stem", W))
    d.curve((600, 260), (800, 420), (850, 650), (760, 850))
    d.line((300, 940), (325, 975), (320, 1005), w=FINE)
    face(d, 660, 580, 150, "wink", "tongue", brows=True, cheek=c.get("cheek", W))
    arm(d, [(505, 660), (380, 640), (330, 530)], 28, 34, body)
    arm(d, [(855, 620), (940, 560), (930, 450)], 28, 34, body)


def page_banana(d):
    banana(d)
    ground(d, 1190, 60, 940, tufts=(180, 830))
    for x, y, s in ((150, 260, 45), (860, 220, 60), (230, 130, 30)):
        note(d, x, y, s)
    for x, y, r in ((790, 110, 30), (370, 190, 26), (110, 750, 30), (900, 1050, 36)):
        star(d, x, y, r, 8)
    # party hoops
    d.circle(130, 1090, 55)
    d.curve((76, 1085), (110, 1060), (150, 1120), (184, 1090), w=MED)
    d.curve((130, 1035), (100, 1070), (160, 1110), (130, 1145), w=MED)


@inked
def watermelon(d, c={}):
    rind, flesh = c.get("rind", W), c.get("body", W)
    leg(d, 400, 800, 370, 920, side=-1, sfill=c.get("shoe", W), fill=rind)
    leg(d, 600, 800, 630, 920, sfill=c.get("shoe", W), fill=rind)
    d.path([("M", 90, 420), ("L", 910, 420), ("C", 905, 700, 730, 870, 500, 870), ("C", 270, 870, 95, 700, 90, 420), ("Z",)], rind)
    d.path([("M", 140, 420), ("L", 860, 420), ("C", 850, 660, 700, 800, 500, 800), ("C", 300, 800, 150, 660, 140, 420), ("Z",)], c.get("pith", W), MED)
    d.path([("M", 185, 420), ("L", 815, 420), ("C", 800, 620, 670, 740, 500, 740), ("C", 330, 740, 200, 620, 185, 420), ("Z",)], flesh, MED)
    for x, y, a in ((260, 480, 25), (740, 480, -25), (320, 630, 35), (680, 630, -35), (500, 690, 0)):
        d.ellipse(x, y, 17, 27, c.get("seed", W), MED, rot=a)
    face(d, 500, 535, 170, "shine", "open", cheek=c.get("cheek", W))
    arm(d, [(150, 620), (80, 700), (60, 780)], 28, 32, rind)
    arm(d, [(850, 620), (930, 570), (940, 480)], 28, 32, rind)


def page_watermelon(d):
    sun(d, 500, 170, 85)
    cloud(d, 170, 300, 200)
    cloud(d, 840, 270, 220)
    watermelon(d)
    # picnic blanket
    d.poly([(130, 1040), (870, 1040), (970, 1280), (30, 1280)])
    for t in (.2, .4, .6, .8):
        d.line((130 + 740 * t, 1040), (30 + 940 * t, 1280), w=FINE)
    for y in (1112, 1192):
        k = (y - 1040) / 240
        d.line((130 - 100 * k, y), (870 + 100 * k, y), w=FINE)
    # juice glass and a slice
    d.poly([(130, 1000), (250, 1000), (232, 1150), (148, 1150)])
    d.line((137, 1050), (243, 1050), w=MED)
    d.tube([(200, 1030), (222, 940), (270, 915)], 18)
    d.path([("M", 700, 1130), ("L", 900, 1130), ("C", 890, 1230, 710, 1230, 700, 1130), ("Z",)])
    d.curve((725, 1130), (740, 1200), (860, 1200), (875, 1130))
    for x in (765, 800, 835):
        d.ellipse(x, 1152, 6, 10, BLACK, FINE)


@inked
def pineapple(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    with d.at(500, 660, rot=-6):
        leg(d, -90, 250, -200, 390, side=-1, sfill=c.get("shoe", W), fill=body)
        d.tube([(90, 250), (190, 300), (290, 270)], 30, body)
        shoe(d, 310, 255, 46, 1, c.get("shoe", W))
        for a, ln in ((-160, 250), (-20, 250), (-135, 300), (-45, 300), (-110, 340), (-70, 340), (-90, 370)):
            leaf(d, 0, -270, ln, ln * .2, a, lf)
        d.ellipse(0, 20, 240, 320, body)
        for k in (-1, 1):
            for off in (-200, -80, 40, 160, 280):
                pts = []
                for i in range(41):
                    x = -240 + i * 12
                    y = k * x * .8 + off
                    if (x / 228) ** 2 + ((y - 20) / 308) ** 2 < 1:
                        pts.append((x, y))
                if len(pts) > 2:
                    d.line(pts[0], pts[-1], w=FINE)
        d.ellipse(0, 40, 165, 130, c.get("face", body), 0)
        face(d, 0, 10, 160, "happy", "open", cheek=c.get("cheek", W))
        arm(d, [(-230, 30), (-330, -40), (-340, -160)], 28, 34, body)
        arm(d, [(230, 30), (330, 90), (400, 40)], 28, 34, body)


def page_pineapple(d):
    pineapple(d)
    # dance floor
    d.ellipse(500, 1190, 440, 90)
    d.ellipse(500, 1180, 300, 55, W, MED)
    for x, y, s in ((110, 300, 48), (890, 330, 55), (130, 800, 36), (880, 850, 44)):
        note(d, x, y, s)
    for x, y, r in ((210, 130, 34), (800, 110, 42), (90, 560, 26), (930, 640, 30)):
        star(d, x, y, r, 12)
    for x, y in ((140, 1000), (870, 1020)):
        d.line((x, y), (x - 30, y - 50), w=BOLD)
        d.line((x + 35, y + 10), (x + 45, y - 50), w=BOLD)


@inked
def orange(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    leg(d, 420, 780, 390, 900, side=-1, sfill=c.get("shoe", W), fill=body)
    leg(d, 580, 780, 610, 900, sfill=c.get("shoe", W), fill=body)
    d.circle(500, 560, 280, body)
    leaf(d, 500, 285, 190, 75, -30, lf)
    leaf(d, 500, 285, 130, 55, -150, lf)
    d.tube([(500, 290), (505, 240)], 30, c.get("stem", W))
    for x, y in ((280, 470), (300, 430), (320, 500), (720, 680), (690, 715), (740, 640)):
        d.circle(x, y, 5, BLACK, FINE)
    face(d, 500, 550, 190, "happy", "open", cheek=c.get("cheek", W))
    arm(d, [(240, 620), (130, 560), (130, 430)], 30, 36, body)
    arm(d, [(760, 620), (870, 560), (870, 430)], 30, 36, body)


def page_orange(d):
    orange(d)
    for x, y, r, col in ((140, 215, 85, 0), (870, 190, 70, 1)):
        balloon(d, x, y, r, 190, sway=30)
    ground(d, 990, 30, 970)
    # orange slices and juice
    for x in (190, 810):
        d.circle(x, 1150, 100)
        d.circle(x, 1150, 80, W, MED)
        for i in range(8):
            d.poly([(x, 1150), polar(x, 1150, 72, i * 45 + 5), polar(x, 1150, 76, i * 45 + 22), polar(x, 1150, 72, i * 45 + 40)], W, FINE)
    d.poly([(420, 1060), (580, 1060), (555, 1260), (445, 1260)])
    d.line((430, 1120), (570, 1120), w=MED)
    d.tube([(500, 1100), (540, 990), (610, 970)], 20)
    face(d, 500, 1170, 55, "happy", "smile")


@inked
def grapes(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    leg(d, 460, 920, 420, 1050, side=-1, sfill=c.get("shoe", W), fill=body)
    leg(d, 540, 920, 580, 1050, sfill=c.get("shoe", W), fill=body)
    d.tube([(500, 320), (490, 230), (560, 170)], 34, c.get("stem", W))
    d.curve((520, 215), (640, 120), (720, 230), (650, 250), w=MED)
    d.curve((650, 250), (600, 255), (620, 195), (665, 210), w=MED)
    arm(d, [(300, 540), (170, 500), (130, 400)], 26, 32, body)
    arm(d, [(700, 540), (820, 590), (880, 680)], 26, 32, body)
    r = 98
    for x, y in ((500, 880), (420, 780), (580, 780), (340, 670), (660, 670), (500, 700), (260, 540), (740, 540),
                 (300, 410), (700, 410), (430, 360), (570, 360)):
        d.circle(x, y, r, body)
        d.arc(x, y, r * .7, r * .7, 200, 245, MED)
    d.circle(500, 540, 190, body)
    face(d, 500, 525, 165, "shine", "smile", cheek=c.get("cheek", W))
    leaf(d, 500, 300, 250, 120, -165, lf)


def page_grapes(d):
    grapes(d)
    ground(d, 1140, 30, 970, tufts=(140, 270, 740, 870))
    bee(d, 830, 250, 68, -10, flip=True)
    d.line((900, 270), (940, 300), (930, 340), (960, 370), w=FINE)
    butterfly(d, 150, 830, 62, -12)
    for x, y in ((150, 220), (880, 890)):
        flower(d, x, y, 55)
    for x, y, r in ((340, 110, 28), (900, 470, 24), (110, 620, 24)):
        sparkle(d, x, y, r)


def page_basket(d):
    bunting(d, 40, 60, 960, 60, 70, 9)
    d.tube([(150, 840), (185, 520), (330, 340), (500, 290), (670, 340), (815, 520), (850, 840)], 40)
    # fruits peeking out
    d.tube([(230, 560), (220, 500)], 22)
    d.circle(230, 650, 130)
    leaf(d, 228, 520, 100, 40, -30)
    face(d, 230, 630, 95, "happy", "open")
    with d.at(780, 610, rot=14):
        for a in (-140, -90, -40):
            leaf(d, 0, -130, 140, 32, a)
        d.ellipse(0, 0, 100, 155)
        for off in (-60, 60):
            d.line((-80, off - 40), (80, off + 40), w=FINE)
            d.line((-80, off + 40), (80, off - 40), w=FINE)
        face(d, 0, -10, 75, "shine", "smile", cheeks=False)
    with d.at(505, 520):
        d.path([("M", 0, -110), ("C", 70, -180, 180, -120, 165, 10), ("C", 150, 140, 70, 190, 0, 160),
                ("C", -70, 190, -150, 140, -165, 10), ("C", -180, -120, -70, -180, 0, -110), ("Z",)])
        d.tube([(0, -105), (15, -185)], 20)
        leaf(d, 10, -160, 110, 45, -10)
        face(d, 0, -10, 110, "shine", "open")
    with d.at(360, 720, rot=-25):
        d.ellipse(0, 0, 80, 130)
        d.poly([(-60, -85), (0, -60), (60, -85), (25, -140), (-25, -140)], W, MED)
        face(d, 0, 0, 60, "happy", "smile", cheeks=False)
    for x, y in ((625, 700), (700, 740), (660, 790), (590, 770)):
        d.circle(x, y, 55)
    face(d, 645, 748, 55, "happy", "smile", cheeks=False)
    d.path([("M", 110, 830), ("L", 890, 830), ("C", 870, 1040, 800, 1180, 700, 1200), ("L", 300, 1200), ("C", 200, 1180, 130, 1040, 110, 830), ("Z",)])
    for y, a, b in ((925, 128, 872), (1020, 155, 845), (1115, 200, 800)):
        d.curve((a, y), (350, y + 25), (650, y + 25), (b, y))
    for i, x in enumerate(range(220, 820, 85)):
        d.line((x, 838 + (i % 2) * 95), (x + 3, 918 + (i % 2) * 95), w=MED)
        d.line((x + 30, 1035 - (i % 2) * 5), (x + 28, 1120), w=MED) if 240 < x < 760 else None
    d.rect(80, 790, 840, 70, 35)
    heart(d, 500, 1075, 55)
    for x, y, r in ((110, 280, 34), (890, 300, 34), (500, 225, 26)):
        star(d, x, y, r) if y > 260 else None
    d.circle(100, 1200, 55)
    face(d, 100, 1195, 45, "happy", "smile")
    leaf(d, 100, 1145, 70, 28, -50)


PAGES = [("Smiling Apple", page_apple), ("Happy Strawberry", page_strawberry), ("Funny Banana", page_banana),
         ("Cute Watermelon", page_watermelon), ("Dancing Pineapple", page_pineapple), ("Cheerful Orange", page_orange),
         ("Cute Grapes", page_grapes), ("Fruit Basket Party", page_basket)]
