"""Category 2: Funny Vegetables."""
from lib import inked, Drawing, WHITE, BLACK, BOLD, MED, FINE
from parts import *

W = WHITE


@inked
def carrot(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    for a, ln in ((-145, 220), (-35, 220), (-118, 270), (-62, 270), (-90, 300)):
        leaf(d, 500, 360, ln, ln * .2, a, lf)
    leg(d, 450, 900, 390, 1040, side=-1, sfill=c.get("shoe", W), fill=body)
    leg(d, 550, 900, 610, 1040, sfill=c.get("shoe", W), fill=body)
    d.path([("M", 500, 345), ("C", 660, 340, 750, 420, 720, 530), ("C", 690, 650, 580, 950, 500, 980),
            ("C", 420, 950, 310, 650, 280, 530), ("C", 250, 420, 340, 340, 500, 345), ("Z",)], body)
    for x0, x1, y in ((300, 375, 590), (690, 625, 660), (345, 410, 730), (640, 580, 815), (420, 465, 870)):
        d.line((x0, y), ((x0 + x1) / 2, y + 12), (x1, y + 6), w=MED)
    face(d, 500, 495, 165, "shine", "open", cheek=c.get("cheek", W))
    arm(d, [(320, 610), (200, 590), (150, 480)], 28, 34, body)
    arm(d, [(680, 610), (790, 660), (880, 620)], 28, 34, body)


@inked
def rabbit_mini(d, x, y, s):
    with d.at(x, y, s=s):
        d.ellipse(-35, -130, 26, 85, rot=-12)
        d.ellipse(35, -130, 26, 85, rot=12)
        d.ellipse(0, 70, 70, 60)
        d.circle(0, -10, 75)
        face(d, 0, -15, 60, "shine", "cat")


def page_carrot(d):
    carrot(d)
    ground(d, 1100, 30, 970, tufts=(130, 270))
    rabbit_mini(d, 830, 1085, .95)
    for x in (160, 330, 500, 670):
        d.ellipse(x, 1200, 85, 28)
        for a in (-120, -90, -60):
            leaf(d, x, 1195, 80, 17, a)
    sun(d, 140, 170, 70)
    cloud(d, 840, 210, 210)


@inked
def broccoli(d, c={}):
    body, st = c.get("body", W), c.get("stem", W)
    leg(d, 440, 880, 400, 1000, side=-1, sfill=c.get("shoe", W), fill=st)
    leg(d, 560, 880, 600, 1000, sfill=c.get("shoe", W), fill=st)
    d.path([("M", 370, 520), ("L", 630, 520), ("C", 600, 700, 610, 820, 660, 900), ("C", 580, 950, 420, 950, 340, 900),
            ("C", 390, 820, 400, 700, 370, 520), ("Z",)], st)
    for x, y, r in ((250, 480, 130), (750, 480, 130), (320, 320, 145), (680, 320, 145), (500, 250, 165), (400, 460, 125), (600, 460, 125)):
        d.circle(x, y, r, body)
    d.ellipse(500, 410, 160, 120, body, 0)
    for x, y in ((220, 450), (330, 260), (500, 180), (670, 270), (780, 450), (420, 300), (590, 310)):
        d.arc(x, y, 40, 35, 190, 300, MED)
    face(d, 500, 650, 130, "happy", "open", cheek=c.get("cheek", W))
    arm(d, [(390, 720), (260, 740), (200, 640)], 28, 34, st)
    arm(d, [(610, 720), (740, 740), (800, 640)], 28, 34, st)


def page_broccoli(d):
    broccoli(d)
    ground(d, 1095, 30, 970, tufts=(130, 870))
    for x, col in ((170, 0), (830, 1)):
        tulip(d, x, 930, 48, 170)
    butterfly(d, 150, 180, 65, -18)
    ladybird(d, 500, 1190, 55, 10)
    ladybird(d, 320, 1210, 36, -30)
    d.circle(850, 160, 60)
    face(d, 850, 155, 48, "happy", "smile")
    for x, y in ((730, 100), (920, 280), (320, 90)):
        sparkle(d, x, y, 28)


@inked
def tomato(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    leg(d, 410, 800, 370, 930, side=-1, sfill=c.get("shoe", W), fill=body)
    leg(d, 590, 800, 630, 930, sfill=c.get("shoe", W), fill=body)
    d.path([("M", 500, 370), ("C", 600, 310, 860, 370, 850, 600), ("C", 840, 820, 670, 870, 500, 865),
            ("C", 330, 870, 160, 820, 150, 600), ("C", 140, 370, 400, 310, 500, 370), ("Z",)], body)
    d.tube([(500, 370), (505, 290), (545, 250)], 30, lf)
    for a, ln in ((172, 190), (8, 190), (135, 130), (45, 130), (-150, 130), (-30, 130)):
        leaf(d, 500, 370, ln, ln * .24, a, lf)
    d.arc(500, 610, 290, 195, 195, 240)
    face(d, 500, 600, 190, "shine", "tongue", cheek=c.get("cheek", W))
    arm(d, [(170, 640), (90, 720), (110, 800)], 28, 34, body)
    arm(d, [(830, 620), (900, 520), (870, 410)], 28, 34, body)


def page_tomato(d):
    tomato(d)
    # chef hat
    with d.at(360, 320, rot=-18):
        d.path([("M", -80, 40), ("L", -90, -40), ("C", -200, -50, -170, -200, -60, -160), ("C", -40, -250, 90, -240, 90, -160),
                ("C", 190, -190, 210, -40, 90, -40), ("L", 80, 40), ("Z",)])
        d.line((-85, -5), (85, -5), w=MED)
    # soup pot and spoon
    ground(d, 1010, 30, 970)
    d.path([("M", 340, 1080), ("L", 660, 1080), ("L", 640, 1230), ("C", 600, 1260, 400, 1260, 360, 1230), ("Z",)])
    d.rect(315, 1055, 370, 40, 18)
    d.arc(330, 1150, 50, 40, 90, 270, BOLD)
    d.arc(670, 1150, 50, 40, -90, 90, BOLD)
    face(d, 500, 1160, 70, "happy", "smile")
    d.tube([(780, 1230), (850, 1110)], 30)
    d.ellipse(875, 1075, 45, 60, rot=35)
    for x in (140, 210):
        d.circle(x, 1180, 48)
        leaf(d, x, 1135, 55, 18, -40)
        leaf(d, x, 1135, 55, 18, -140)
    for x in (420, 500, 580):
        d.line((x, 1035), (x - 18, 1005), (x + 10, 975), w=MED) if x != 500 else None
    heart(d, 820, 250, 55, 15)
    heart(d, 900, 160, 30, -10)


@inked
def potato(d, c={}):
    body = c.get("body", W)
    leg(d, 420, 900, 380, 1030, side=-1, sfill=c.get("shoe", W), fill=body)
    leg(d, 580, 900, 620, 1030, sfill=c.get("shoe", W), fill=body)
    d.smooth([(470, 250), (660, 300), (750, 470), (730, 640), (780, 790), (660, 940), (450, 940), (290, 870),
              (240, 700), (280, 540), (270, 370), (360, 270)], body)
    for x, y, a in ((340, 420, 30), (660, 390, -40), (690, 830, 20), (330, 800, -20), (520, 890, 0)):
        d.arc(x, y, 24, 14, 20 + a, 160 + a, MED)
        d.circle(x + 26, y - 8, 4, BLACK, FINE)
    # silly glasses
    for s in (-1, 1):
        d.circle(500 + s * 95, 500, 82, W)
        eye(d, 500 + s * 80, 500, 30)
    d.curve((483, 490), (492, 470), (508, 470), (517, 490), w=BOLD)
    d.line((323, 495), (268, 470), w=BOLD)
    d.line((677, 495), (735, 470), w=BOLD)
    # moustache
    d.path([("M", 500, 640), ("C", 460, 600, 390, 610, 350, 660), ("C", 340, 620, 310, 640, 330, 680),
            ("C", 370, 730, 460, 700, 500, 660), ("C", 540, 700, 630, 730, 670, 680), ("C", 690, 640, 660, 620, 650, 660),
            ("C", 610, 610, 540, 600, 500, 640), ("Z",)], c.get("tash", W))
    mouth(d, 500, 730, 55, "open")
    arm(d, [(260, 660), (150, 620), (170, 500)], 28, 34, body)
    arm(d, [(750, 660), (860, 720), (850, 830)], 28, 34, body)


def page_potato(d):
    potato(d)
    # party hat
    d.poly([(400, 268), (550, 260), (445, 80)])
    d.line((424, 185), (505, 180), w=MED)
    d.line((412, 228), (528, 222), w=MED)
    d.circle(444, 72, 32)
    ground(d, 1090, 30, 970, tufts=(120, 500, 880))
    balloon(d, 850, 240, 85, 180)
    # worm friend
    d.tube([(130, 1230), (190, 1190), (250, 1235), (320, 1200), (330, 1150)], 55)
    d.circle(335, 1125, 52)
    face(d, 335, 1118, 40, "shine", "smile")
    for x in (600, 720, 840):
        d.smooth([(x - 55, 1190), (x - 10, 1160), (x + 55, 1175), (x + 45, 1225), (x - 30, 1230)])
        d.arc(x, 1190, 15, 8, 20, 160, FINE)
    for x, y, r in ((130, 170, 34), (250, 90, 24), (900, 560, 28), (100, 850, 30)):
        star(d, x, y, r)


@inked
def corn(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    with d.at(500, 640, rot=8):
        leg(d, -80, 290, -190, 420, side=-1, sfill=c.get("shoe", W), fill=lf)
        leg(d, 80, 290, 130, 440, sfill=c.get("shoe", W), fill=lf)
        d.path([("M", 0, -440), ("C", 150, -430, 210, -200, 200, 50), ("C", 190, 250, 100, 330, 0, 330),
                ("C", -100, 330, -190, 250, -200, 50), ("C", -210, -200, -150, -430, 0, -440), ("Z",)], body)
        for y in range(-360, -150, 72):
            w = 200 * (1 - ((y + 40) / 420) ** 2) ** .5
            d.curve((-w + 8, y), (-w / 2, y + 28), (w / 2, y + 28), (w - 8, y), w=MED)
        for x in (-100, -35, 35, 100):
            d.curve((x * .7, -420), (x * 1.15, -330), (x * 1.3, -240), (x * 1.35, -170), w=MED)
        face(d, 0, -60, 150, "happy", "open", cheek=c.get("cheek", W))
        d.path([("M", -30, 345), ("C", -230, 340, -290, 120, -260, -180), ("C", -200, -40, -170, 60, -110, 110),
                ("C", -30, 180, 0, 260, -30, 345), ("Z",)], lf)
        d.path([("M", 30, 345), ("C", 230, 340, 290, 120, 260, -180), ("C", 200, -40, 170, 60, 110, 110),
                ("C", 30, 180, 0, 260, 30, 345), ("Z",)], lf)
        d.curve((-40, 320), (-160, 260), (-230, 80), (-245, -110), w=FINE)
        d.curve((40, 320), (160, 260), (230, 80), (245, -110), w=FINE)
        arm(d, [(-230, 40), (-340, -40), (-330, -170)], 28, 34, lf, body)
        arm(d, [(230, 40), (350, 70), (400, -30)], 28, 34, lf, body)


def page_corn(d):
    corn(d)
    ground(d, 1150, 30, 970, tufts=(200, 420, 780))
    for x, y, s in ((140, 250, 50), (860, 300, 58), (900, 850, 36), (100, 700, 38)):
        note(d, x, y, s)
    # little popcorn dancers
    for x, y in ((130, 1040), (870, 1060)):
        for dx, dy, r in ((-35, 0, 38), (35, -5, 38), (0, -35, 42), (0, 20, 38)):
            d.circle(x + dx, y + dy, r)
        d.circle(x, y, 40, W, 0)
        face(d, x, y - 5, 42, "happy", "smile", cheeks=False)
        d.line((x - 20, y + 55), (x - 35, y + 100), w=BOLD)
        d.line((x + 20, y + 55), (x + 35, y + 100), w=BOLD)
    for x, y, r in ((220, 90, 32), (790, 100, 40), (90, 460, 24)):
        star(d, x, y, r, -10)


@inked
def pumpkin(d, c={}):
    body, lf = c.get("body", W), c.get("leaf", W)
    leg(d, 390, 850, 350, 970, side=-1, sfill=c.get("shoe", W), fill=body)
    leg(d, 610, 850, 650, 970, sfill=c.get("shoe", W), fill=body)
    d.path([("M", 470, 390), ("C", 460, 320, 470, 270, 520, 230), ("L", 590, 260), ("C", 550, 300, 540, 340, 545, 390), ("Z",)], c.get("stem", W))
    d.ellipse(270, 640, 170, 240, body)
    d.ellipse(730, 640, 170, 240, body)
    d.ellipse(370, 640, 170, 265, body)
    d.ellipse(630, 640, 170, 265, body)
    d.ellipse(500, 645, 195, 275, body)
    leaf(d, 540, 380, 230, 90, -22, lf)
    d.curve((470, 370), (330, 280), (270, 420), (340, 400))
    face(d, 500, 610, 210, "happy", "open", cheek=c.get("cheek", W))
    arm(d, [(140, 660), (70, 570), (90, 470)], 28, 34, body)
    arm(d, [(860, 660), (930, 570), (910, 470)], 28, 34, body)


def page_pumpkin(d):
    pumpkin(d)
    ground(d, 1030, 20, 980, tufts=(130, 870))
    # farm fence
    for x in (60, 190, 810, 940):
        d.line((x - 30, 1270), (x - 30, 1110), (x, 1080), (x + 30, 1110), (x + 30, 1270), w=BOLD, t=0)
    d.rect(30, 1130, 190, 36, 6)
    d.rect(780, 1130, 190, 36, 6)
    d.tube([(280, 1150), (380, 1110), (500, 1180), (640, 1120), (720, 1170)], 16)
    for x, y in ((380, 1190), (620, 1190)):
        d.ellipse(x - 35, y, 45, 55)
        d.ellipse(x + 35, y, 45, 55)
        d.ellipse(x, y, 45, 62)
        face(d, x, y - 5, 45, "shine", "smile", cheeks=False)
        d.tube([(x, y - 60), (x + 10, y - 85)], 14)
    sun(d, 840, 170, 70)
    cloud(d, 190, 230, 240)
    for x, y, a in ((90, 800, 40), (920, 850, 140)):
        leaf(d, x, y, 90, 40, a)


@inked
def mushroom(d, c={}):
    cap, st = c.get("body", W), c.get("stem", W)
    leg(d, 440, 920, 400, 1030, side=-1, sfill=c.get("shoe", W), fill=st)
    leg(d, 560, 920, 600, 1030, sfill=c.get("shoe", W), fill=st)
    d.path([("M", 340, 540), ("L", 660, 540), ("C", 660, 700, 730, 860, 690, 920), ("C", 640, 990, 360, 990, 310, 920),
            ("C", 270, 860, 340, 700, 340, 540), ("Z",)], st)
    d.path([("M", 110, 560), ("C", 110, 320, 300, 170, 500, 170), ("C", 700, 170, 890, 320, 890, 560),
            ("C", 890, 640, 760, 640, 500, 640), ("C", 240, 640, 110, 640, 110, 560), ("Z",)], cap)
    for x, y, rx, ry, a in ((300, 350, 75, 60, -30), (560, 270, 85, 58, 8), (760, 450, 60, 70, -20), (470, 470, 65, 50, 0), (200, 540, 45, 40, 0)):
        d.ellipse(x, y, rx, ry, c.get("spot", W), MED, rot=a)
    face(d, 500, 760, 140, "shine", "smile", cheek=c.get("cheek", W))
    arm(d, [(340, 790), (220, 800), (170, 710)], 28, 34, st)
    arm(d, [(660, 790), (780, 800), (830, 710)], 28, 34, st)


@inked
def snail(d, x, y, s, flip=False):
    with d.at(x, y, s=s, flip=flip):
        d.tube([(-95, 40), (60, 45), (100, 10), (105, -45)], 55)
        d.circle(-30, -25, 85)
        d.arc(-30, -25, 55, 55, -60, 250, MED)
        d.arc(-18, -22, 28, 28, 0, 270, MED)
        d.line((90, -65), (78, -115), w=BOLD)
        d.line((122, -65), (140, -112), w=BOLD)
        d.circle(78, -122, 12, BLACK, FINE)
        d.circle(140, -119, 12, BLACK, FINE)
        d.circle(105, -45, 40)
        face(d, 107, -50, 32, "shine", "smile", cheeks=False)


def page_mushroom(d):
    mushroom(d)
    ground(d, 1085, 20, 980, tufts=(110, 240, 760, 890))
    snail(d, 790, 1200, 1.0)
    for x, h in ((170, 150), (300, 100)):
        d.rect(x - 28, 1230 - h, 56, h, 20)
        d.path([("M", x - 80, 1240 - h), ("C", x - 80, 1140 - h, x + 80, 1140 - h, x + 80, 1240 - h), ("Z",)])
        d.circle(x - 20, 1205 - h, 14, W, FINE)
    butterfly(d, 830, 130, 60, 15)
    butterfly(d, 140, 190, 45, -20)
    for x, y in ((90, 880), (910, 860)):
        flower(d, x, y, 48, stem=170)


def put(d, fn, x, y, s):
    with d.at(x, y, s=s):
        fn(d)


def page_garden(d):
    sun(d, 500, 150, 80)
    cloud(d, 170, 240, 220)
    cloud(d, 840, 240, 220)
    bunting(d, 60, 310, 940, 310, 80, 9)
    from cast import peapod, eggplant, pepper, onion, radish
    place = lambda fn, x, y, s: put(d, fn, x, y, s)
    place(peapod, 260, 640, .70)
    place(eggplant, 750, 650, .76)
    place(radish, 170, 1050, .58)
    place(onion, 500, 1060, .56)
    place(pepper, 835, 1050, .55)
    ground(d, 1240, 20, 980, h=10)
    for x in (90, 340, 660, 910):
        tulip(d, x, 1285, 30, 75)
    butterfly(d, 500, 500, 50, 10)
    for x, y in ((500, 690), (60, 420), (940, 430)):
        sparkle(d, x, y, 28)


PAGES = [("Happy Carrot", page_carrot), ("Smiling Broccoli", page_broccoli), ("Cute Tomato", page_tomato),
         ("Funny Potato", page_potato), ("Dancing Corn", page_corn), ("Happy Pumpkin", page_pumpkin),
         ("Cute Mushroom", page_mushroom), ("Vegetable Garden Party", page_garden)]
