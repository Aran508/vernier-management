"""Category 5: Fantasy and Magical World."""
import math
from lib import inked, Drawing, WHITE, BLACK, BOLD, MED, FINE
from parts import *
from pages_chars import big_eye

W = WHITE


def brick(d, *spots, w=54, h=28):
    for x, y in spots:
        d.rect(x, y, w, h, 7, W, FINE)


def window(d, x, y, w, h, fill=W):
    d.path([("M", x - w / 2, y + h), ("L", x - w / 2, y + w / 2), ("C", x - w / 2, y - w * .17, x + w / 2, y - w * .17, x + w / 2, y + w / 2),
            ("L", x + w / 2, y + h), ("Z",)], fill, MED)
    d.line((x, y), (x, y + h), w=FINE)
    d.line((x - w / 2, y + h * .6), (x + w / 2, y + h * .6), w=FINE)


def tower(d, x, top, wd, base, wall=W, roof=W, flag=W):
    d.rect(x - wd / 2, top, wd, base - top, 4, wall)
    d.line((x, top - wd * 1.15), (x, top - wd * 1.15 - 80), w=MED)
    d.poly([(x, top - wd * 1.15 - 80), (x + 70, top - wd * 1.15 - 62), (x, top - wd * 1.15 - 40)], flag, MED)
    d.path([("M", x - wd * .68, top + 10), ("C", x - wd * .3, top - wd * .3, x - wd * .1, top - wd * .8, x, top - wd * 1.18),
            ("C", x + wd * .1, top - wd * .8, x + wd * .3, top - wd * .3, x + wd * .68, top + 10), ("Z",)], roof)
    window(d, x, top + 55, wd * .36, wd * .6)


@inked
def castle(d, c={}):
    wall, roof, flag, door = c.get("wall", W), c.get("roof", W), c.get("trim", W), c.get("door", W)
    tower(d, 190, 520, 150, 1000, wall, roof, flag)
    tower(d, 810, 520, 150, 1000, wall, roof, flag)
    tower(d, 340, 420, 130, 800, wall, roof, flag)
    tower(d, 660, 420, 130, 800, wall, roof, flag)
    tower(d, 500, 330, 170, 700, wall, roof, flag)
    d.path([("M", 260, 1000), ("L", 260, 620), ("L", 320, 620), ("L", 320, 665), ("L", 380, 665), ("L", 380, 620), ("L", 440, 620),
            ("L", 440, 665), ("L", 560, 665), ("L", 560, 620), ("L", 620, 620), ("L", 620, 665), ("L", 680, 665), ("L", 680, 620),
            ("L", 740, 620), ("L", 740, 1000), ("Z",)], wall)
    d.path([("M", 400, 1000), ("L", 400, 850), ("C", 400, 720, 600, 720, 600, 850), ("L", 600, 1000), ("Z",)], door)
    d.line((500, 752), (500, 1000), w=MED)
    for x in (470, 530):
        d.circle(x, 890, 13, W, MED)
    heart(d, 500, 705, 32)
    for x in (315, 685):
        window(d, x, 730, 60, 95)
    brick(d, (280, 880), (355, 930), (290, 955), (630, 900), (665, 950), (600, 965), (140, 700), (170, 850), (820, 760), (775, 900))


def page_castle(d):
    castle(d)
    d.smooth([(20, 1070), (200, 990), (400, 1000), (600, 1000), (800, 990), (980, 1070), (990, 1250), (500, 1280), (10, 1250)])
    d.curve((420, 1000), (380, 1100), (600, 1150), (380, 1275), w=BOLD)
    d.curve((580, 1000), (540, 1080), (780, 1150), (640, 1277), w=BOLD)
    for x, y, h in ((110, 1100, 130), (900, 1100, 130)):
        tree(d, x, y + 70, h + 60)
    for x in (230, 790):
        bush(d, x, 1210, 150, 70)
    cloud(d, 130, 200, 210)
    cloud(d, 880, 170, 200)
    for x, y, r in ((270, 110, 30), (740, 90, 36), (80, 400, 24), (930, 390, 26)):
        star(d, x, y, r)


@inked
def unicorn(d, c={}):
    body, mane, horn, hoof = c.get("body", W), c.get("mane", W), c.get("trim", W), c.get("hoof", W)
    # tail
    d.smooth([(130, 300), (260, 210), (270, 80), (370, 20), (450, 100), (420, 160), (470, 250), (420, 360), (300, 400), (170, 370)], mane)
    d.curve((180, 320), (330, 300), (300, 130), (390, 90), w=MED)
    d.curve((230, 370), (380, 340), (420, 280), (410, 200), w=MED)
    # long mane behind the head
    for s in (-1, 1):
        d.smooth([(s * 100, -240), (s * 240, -190), (s * 300, -60), (s * 270, 30), (s * 330, 110), (s * 250, 160),
                  (s * 290, 220), (s * 190, 225), (s * 120, 110)], mane)
        d.curve((s * 205, -100), (s * 270, -30), (s * 200, 50), (s * 255, 120), w=MED)
    d.path([("M", -110, 40), ("C", -190, 140, -200, 330, -130, 370), ("L", 130, 370), ("C", 200, 330, 190, 140, 110, 40), ("Z",)], body)
    for s in (-1, 1):
        d.ellipse(s * 165, 320, 95, 80, body)
        d.circle(s * 205, 350, 44, hoof, MED)
        d.tube([(s * 55, 170), (s * 60, 345)], 80, body)
        d.path([("M", s * 62 - 46, 335), ("L", s * 62 + 46, 335), ("L", s * 62 + 52, 400), ("L", s * 62 - 52, 400), ("Z",)], hoof)
    heart(d, 0, 140, 36, fill=horn)
    # ears, head, horn
    for s in (-1, 1):
        d.path([("M", s * 75, -250), ("C", s * 105, -350, s * 175, -390, s * 210, -385), ("C", s * 220, -310, s * 195, -240, s * 170, -190), ("Z",)], body)
        d.path([("M", s * 120, -265), ("C", s * 140, -320, s * 170, -345, s * 190, -345), ("C", s * 192, -300, s * 180, -265, s * 165, -235), ("Z",)], mane, MED)
    d.ellipse(0, -100, 210, 195, body)
    d.path([("M", -48, -275), ("L", 0, -500), ("L", 48, -275), ("Z",)], horn)
    for y, hw in ((-335, 35), (-390, 24), (-445, 12)):
        d.line((-hw, y + 12), (hw, y - 10), w=MED)
    d.ellipse(0, 0, 135, 85, body)
    for s in (-1, 1):
        d.ellipse(s * 50, -5, 12, 17, BLACK, FINE)
        big_eye(d, s * 98, -135, 42, "shine", c.get("iris"))
        d.ellipse(s * 170, -55, 30, 19, c.get("cheek", body), FINE)
    mouth(d, 0, 48, 34, "smile")
    # forelock
    d.smooth([(-20, -290), (-110, -285), (-170, -220), (-150, -160), (-105, -215), (-55, -205), (-65, -245), (0, -235), (40, -200),
              (80, -230), (140, -180), (150, -240), (100, -285), (30, -295)], mane)


def page_unicorn(d):
    with d.at(470, 650):
        unicorn(d)
    cloud(d, 260, 1240, 330)
    cloud(d, 560, 1270, 360)
    cloud(d, 830, 1225, 280)
    for x, y, r in ((130, 200, 45), (250, 90, 26), (760, 150, 52), (880, 330, 30), (100, 640, 30), (920, 700, 36)):
        star(d, x, y, r, 8)
    for x, y, r in ((180, 380, 30), (700, 330, 22), (880, 900, 34), (110, 900, 28)):
        sparkle(d, x, y, r)


def rainbow(d, cx, cy, r, band, fills=None):
    for i in range(6):
        rr = r - i * band
        f = fills[i] if fills and i < len(fills) else W
        if i == 5:
            f = W
        d.path([("M", cx - rr, cy), ("C", cx - rr, cy - rr * 1.333, cx + rr, cy - rr * 1.333, cx + rr, cy), ("Z",)], f)


def page_rainbow(d):
    rainbow(d, 500, 760, 450, 55)
    for x, m in ((130, "open"), (870, "smile")):
        cloud(d, x, 870, 340)
        face(d, x + 5, 790, 85, "happy", m)
    # raindrops with faces and hearts below
    for x, y, r in ((130, 990, 40), (290, 940, 30), (870, 1000, 40), (710, 950, 30), (500, 930, 55)):
        d.path([("M", x, y - r * 1.9), ("C", x + r * 1.5, y - r * .2, x + r * 1.2, y + r, x, y + r), ("C", x - r * 1.2, y + r, x - r * 1.5, y - r * .2, x, y - r * 1.9), ("Z",)])
        face(d, x, y - r * .2, r * .7, "shine", "smile", cheeks=False)
    d.smooth([(40, 1200), (250, 1090), (500, 1150), (760, 1080), (960, 1200), (940, 1270), (60, 1270)], t=.8)
    for x, y in ((170, 1170), (330, 1190), (680, 1180), (840, 1180)):
        flower(d, x, y, 36)
    tree(d, 500, 1215, 200, apples=3)
    sun(d, 500, 160, 85)
    for x, y, r in ((130, 230, 45), (870, 230, 45)):
        heart(d, x, y, r, -12 if x < 500 else 12)
    for x, y, r in ((250, 110, 30), (750, 110, 30), (70, 450, 24), (930, 450, 24)):
        star(d, x, y, r)


def page_fairygarden(d):
    # giant teapot cottage among flowers
    d.tube([(300, 800), (160, 740), (110, 590), (150, 560)], 62)
    d.tube([(690, 700), (830, 700), (850, 850), (700, 910)], 55)
    d.ellipse(500, 820, 230, 220)
    d.rect(340, 1010, 320, 50, 20)
    d.ellipse(500, 605, 180, 48)
    d.path([("M", 345, 605), ("C", 350, 480, 650, 480, 655, 605), ("C", 560, 625, 440, 625, 345, 605), ("Z",)])
    d.circle(500, 490, 36)
    d.path([("M", 440, 1025), ("L", 440, 900), ("C", 440, 820, 560, 820, 560, 900), ("L", 560, 1025), ("Z",)])
    d.circle(535, 945, 11, W, MED)
    for x in (375, 625):
        d.circle(x, 800, 52)
        d.line((x - 52, 800), (x + 52, 800), w=FINE)
        d.line((x, 748), (x, 852), w=FINE)
    for x, y in ((410, 690), (500, 710), (590, 690)):
        flower(d, x, y, 28)
    d.line((40, 1060), (960, 1060), w=BOLD)
    for i, (x, y) in enumerate(((500, 1100), (540, 1165), (480, 1235))):
        d.ellipse(x, y, 75 + i * 8, 27)
    for x, y, r in ((75, 830, 70), (925, 800, 72)):
        flower(d, x, y, r, 6, stem=240)
    for x in (210, 790):
        tulip(d, x, 960, 55, 100)
    for x in (130, 310, 710, 880):
        tulip(d, x, 1160, 40, 100) if x in (310, 710) else flower(d, x, 1180, 48, stem=80)
    # firefly fairies and butterflies
    butterfly(d, 180, 330, 80, -15)
    butterfly(d, 820, 270, 70, 18)
    butterfly(d, 690, 470, 45, -8)
    bee(d, 330, 250, 55, 8)
    for x, y, r in ((470, 170, 36), (600, 300, 24), (90, 170, 28), (920, 470, 30), (320, 420, 22)):
        sparkle(d, x, y, r)


@inked
def mushroom_house(d, c={}):
    cap, st, spot, door = c.get("body", W), c.get("stem", W), c.get("spot", W), c.get("door", W)
    d.rect(660, 180, 80, 220, 8, st)
    d.rect(645, 160, 110, 45, 10, st)
    d.path([("M", 250, 620), ("L", 750, 620), ("C", 750, 800, 800, 950, 770, 1040), ("C", 700, 1080, 300, 1080, 230, 1040),
            ("C", 200, 950, 250, 800, 250, 620), ("Z",)], st)
    d.path([("M", 80, 640), ("C", 90, 380, 300, 180, 500, 180), ("C", 700, 180, 910, 380, 920, 640),
            ("C", 850, 690, 780, 640, 710, 680), ("C", 640, 720, 570, 660, 500, 690), ("C", 430, 720, 360, 660, 290, 690),
            ("C", 220, 720, 150, 650, 80, 640), ("Z",)], cap)
    for x, y, rx, ry, a in ((270, 450, 75, 60, -35), (500, 300, 80, 55, 0), (730, 470, 70, 80, 30), (480, 530, 60, 48, 0), (170, 590, 45, 35, -20), (840, 600, 40, 35, 0)):
        d.ellipse(x, y, rx, ry, spot, MED, rot=a)
    d.path([("M", 420, 1067), ("L", 420, 880), ("C", 420, 750, 580, 750, 580, 880), ("L", 580, 1067), ("Z",)], door)
    for x in (460, 500, 540):
        d.line((x, 800), (x, 1062), w=FINE)
    d.circle(550, 940, 14, W, MED)
    for x in (320, 680):
        d.circle(x, 840, 58)
        d.line((x - 58, 840), (x + 58, 840), w=MED)
        d.line((x, 782), (x, 898), w=MED)
        d.rect(x - 66, 898, 132, 30, 8)
        for k in (-36, 0, 36):
            flower(d, x + k, 895, 20)


def page_mushhouse(d):
    for x, h in ((80, 520), (930, 560)):
        pine(d, x, 1030, h)
    mushroom_house(d)
    ground(d, 1090, 20, 980, tufts=(100, 250, 760, 900), h=8)
    for i, (x, y) in enumerate(((500, 1120), (450, 1185), (520, 1255))):
        d.ellipse(x, y, 70 + i * 12, 26 + i * 3)
    for x, s in ((200, .55), (810, .45)):
        with d.at(x, 1215, s=s):
            d.rect(-30, -80, 60, 110, 20)
            d.path([("M", -100, -65), ("C", -100, -200, 100, -200, 100, -65), ("Z",)])
            d.circle(-35, -110, 20, W, FINE)
            d.circle(35, -125, 16, W, FINE)
    # lantern, smoke, moon
    for x, y, r in ((715, 110, 28), (775, 55, 38), (860, 20, 26)):
        d.circle(x, y, r, W, MED)
    d.path([("M", 180, 100), ("C", 300, 130, 290, 310, 140, 310), ("C", 210, 260, 230, 170, 180, 100), ("Z",)])
    butterfly(d, 90, 360, 48, -15)
    for x, y, r in ((340, 110, 26), (520, 80, 34), (70, 210, 22), (900, 310, 24)):
        star(d, x, y, r)


@inked
def dragon(d, c={}):
    body, belly, wing, horn = c.get("body", W), c.get("belly", W), c.get("wing", W), c.get("trim", W)
    for s in (-1, 1):
        d.path([("M", s * 100, 110), ("C", s * 180, -60, s * 320, -150, s * 460, -110), ("C", s * 420, -60, s * 425, -10, s * 455, 40),
                ("C", s * 390, 20, s * 350, 50, s * 345, 110), ("C", s * 300, 80, s * 240, 110, s * 230, 180), ("C", s * 180, 150, s * 130, 170, s * 100, 180), ("Z",)], wing)
        d.line((s * 130, 100), (s * 300, -50), (s * 450, -105), w=MED)
        d.line((s * 300, -50), (s * 345, 105), w=FINE)
    d.tube([(80, 340), (260, 420), (370, 350), (360, 260)], 70, body)
    d.path([("M", 330, 275), ("L", 350, 170), ("L", 425, 250), ("C", 400, 280, 360, 290, 330, 275), ("Z",)], horn)
    d.ellipse(0, 240, 190, 200, body)
    d.ellipse(0, 260, 115, 160, belly, MED)
    for y, a in ((180, 90), (240, 112), (300, 108), (360, 82)):
        d.curve((-a, y), (-a / 2, y + 22), (a / 2, y + 22), (a, y), w=FINE)
    for s in (-1, 1):
        d.ellipse(s * 140, 405, 95, 62, body)
        for k in (-35, 0, 35):
            d.arc(s * 140 + k, 455, 16, 18, 190, 350, MED)
        d.tube([(s * 160, 180), (s * 210, 270), (s * 120, 290)], 52, body)
        d.path([("M", s * 75, -240), ("C", s * 80, -340, s * 130, -380, s * 195, -390), ("C", s * 165, -330, s * 165, -280, s * 160, -205), ("Z",)], horn)
        d.smooth([(s * 180, -130), (s * 310, -200), (s * 290, -110), (s * 320, -40), (s * 190, -20)], body)
    d.ellipse(0, -90, 225, 190, body)
    d.ellipse(0, -10, 130, 82, belly)
    for s in (-1, 1):
        big_eye(d, s * 88, -135, 42, "shine", c.get("iris"))
        d.ellipse(s * 170, -40, 32, 19, c.get("cheek", body), FINE)
        d.ellipse(s * 38, -35, 11, 15, BLACK, FINE)
    mouth(d, 0, 22, 40, "open")
    d.poly([(-38, 16), (-24, 40), (-10, 18)], W, FINE)
    for x, y, r in ((0, -285, 34), (-55, -270, 24), (55, -270, 24)):
        d.circle(x, y, r, horn, MED)


def page_dragon(d):
    with d.at(500, 640):
        dragon(d)
    cloud(d, 170, 1210, 250)
    cloud(d, 830, 1210, 250)
    ground(d, 1120, 280, 720, h=8)
    # gem pile
    for x, y, s in ((420, 1210, 55), (540, 1230, 45), (615, 1190, 36)):
        d.poly([(x - s, y - s * .3), (x - s * .5, y - s * .8), (x + s * .5, y - s * .8), (x + s, y - s * .3), (x, y + s * .8)])
        d.line((x - s, y - s * .3), (x + s, y - s * .3), w=FINE)
        d.line((x - s * .45, y - s * .3), (x, y + s * .75), (x + s * .45, y - s * .3), w=FINE, t=0)
    for x, y, r in ((500, 130, 26), (150, 190, 48), (850, 200, 48)):
        heart(d, x, y, r)
    for x, y, r in ((300, 90, 30), (700, 90, 30), (80, 900, 28), (920, 900, 28)):
        star(d, x, y, r)


def page_starmoon(d):
    # sleepy crescent moon with nightcap
    d.path([("M", 560, 190), ("C", 200, 150, 40, 500, 170, 790), ("C", 300, 1060, 690, 1040, 860, 800),
            ("C", 620, 890, 400, 760, 400, 540), ("C", 400, 390, 460, 260, 560, 190), ("Z",)])
    eye(d, 230, 510, 38, "sleep")
    eye(d, 345, 525, 34, "sleep")
    d.ellipse(215, 600, 36, 22, W, FINE)
    mouth(d, 310, 640, 40, "smile")
    d.path([("M", 265, 285), ("C", 260, 150, 390, 40, 540, 45), ("C", 660, 50, 740, 130, 760, 250), ("L", 715, 262),
            ("C", 680, 180, 630, 140, 540, 190), ("Z",)])
    d.tube([(262, 290), (385, 215), (548, 188)], 44)
    d.circle(742, 290, 46)
    for x, y, r in ((420, 110, 24), (530, 100, 20), (640, 120, 18)):
        star(d, x, y, r)
    # hanging star friends
    for x, y, r, m, e in ((700, 560, 135, "open", "shine"), (850, 260, 80, "smile", "happy"), (250, 1140, 100, "smile", "happy"), (760, 1120, 110, "tongue", "happy")):
        if y < 700:
            d.line((x, y - r), (x, -20 if x > 800 else 330), w=FINE)
        star(d, x, y, r, 0, W, BOLD, .58)
        face(d, x, y - r * .03, r * .5, e, m)
    cloud(d, 500, 1020, 330)
    for x, y, r in ((110, 130, 40), (90, 940, 30), (920, 750, 36), (500, 1240, 34), (920, 990, 22), (150, 320, 24)):
        sparkle(d, x, y, r)


def page_forest(d):
    for x, h in ((330, 470), (690, 540), (520, 370)):
        pine(d, x, 930, h)
    ground(d, 950, 120, 880, h=10)
    d.curve((450, 950), (360, 1060), (650, 1130), (330, 1300), w=BOLD)
    d.curve((560, 950), (500, 1040), (860, 1140), (650, 1300), w=BOLD)
    # two great trunks and a leafy arch
    for s in (-1, 1):
        x = 500 + s * 390
        d.path([("M", x - 75, 250), ("C", x - 45, 600, x - 55, 900, x - 130, 1180), ("C", x - 60, 1150, x - 30, 1160, x, 1195),
                ("C", x + 30, 1160, x + 70, 1150, x + 120, 1180), ("C", x + 55, 900, x + 45, 600, x + 75, 250), ("Z",)])
        d.line((x - 20, 700), (x - 30, 820), (x - 15, 940), w=MED)
        d.line((x + 25, 560), (x + 15, 640), (x + 28, 720), w=MED)
    face(d, 890, 420, 62, "happy", "smile", cheeks=False)
    for x, y, r in ((90, 210, 130), (910, 210, 130), (240, 120, 130), (760, 120, 130), (410, 80, 125), (590, 80, 125)):
        d.circle(x, y, r)
    for x, y in ((100, 170), (260, 90), (420, 60), (600, 60), (750, 90), (900, 170)):
        d.arc(x, y, 55, 45, 190, 300, MED)
    # big owl on a branch
    d.tube([(150, 640), (280, 610), (440, 620)], 36)
    leaf(d, 430, 620, 110, 40, -25)
    d.ellipse(280, 490, 105, 120)
    for s in (-1, 1):
        d.poly([(280 + s * 40, 380), (280 + s * 105, 335), (280 + s * 98, 430)])
        d.ellipse(280 + s * 90, 520, 34, 72, rot=s * -12)
        d.circle(280 + s * 45, 450, 48, W, MED)
        eye(d, 280 + s * 42, 450, 24)
        d.circle(280 + s * 32, 612, 17, W, MED)
    d.poly([(262, 500), (298, 500), (280, 535)], W, MED)
    d.ellipse(280, 565, 45, 28, W, MED)
    # mushrooms, bunny, flowers
    for x, y, s in ((230, 1100, 1.15), (800, 1110, 1.0)):
        with d.at(x, y, s=s):
            d.rect(-42, -40, 84, 130, 26)
            d.path([("M", -125, -25), ("C", -125, -195, 125, -195, 125, -25), ("Z",)])
            d.circle(-45, -85, 26, W, FINE)
            d.circle(40, -108, 21, W, FINE)
            face(d, 0, 22, 42, "shine", "smile", cheeks=False)
    with d.at(630, 880, s=1.0):
        d.ellipse(-30, -120, 24, 75, rot=-12)
        d.ellipse(35, -120, 24, 75, rot=12)
        d.ellipse(0, 70, 70, 65)
        for s in (-1, 1):
            d.ellipse(s * 38, 128, 34, 20)
        d.circle(0, -10, 75)
        face(d, 0, -15, 60, "shine", "cat")
    for x, y in ((120, 1260), (270, 1280), (740, 1270), (890, 1260)):
        flower(d, x, y, 36)
    butterfly(d, 610, 430, 65, 14)
    for x, y, r in ((500, 290, 34), (700, 300, 26), (420, 790, 26), (700, 660, 24), (220, 780, 28)):
        sparkle(d, x, y, r)


PAGES = [("Magical Castle", page_castle), ("Cute Unicorn", page_unicorn), ("Rainbow and Clouds", page_rainbow),
         ("Fairy Garden", page_fairygarden), ("Magical Mushroom House", page_mushhouse), ("Friendly Dragon", page_dragon),
         ("Star and Moon Friends", page_starmoon), ("Enchanted Forest", page_forest)]
