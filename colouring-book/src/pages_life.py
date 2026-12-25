"""Category 6: Fun and Everyday Life."""
import math
from lib import inked, Drawing, WHITE, BLACK, BOLD, MED, FINE
from parts import *
from pages_chars import big_eye, girl, boy
from pages_animals import puppy
from cast import kid, critter

W = WHITE


def put(d, fn, x, y, s, **kw):
    with d.at(x, y, s=s):
        fn(d, **kw)


def scoop(d, x, y, r, m="smile", e="shine"):
    d.path([("M", x - r, y), ("C", x - r, y - r * 1.35, x + r, y - r * 1.35, x + r, y),
            ("C", x + r * 1.1, y + r * .35, x + r * .65, y + r * .35, x + r * .5, y + r * .2),
            ("C", x + r * .35, y + r * .5, x, y + r * .45, x - r * .1, y + r * .2),
            ("C", x - r * .3, y + r * .45, x - r * .65, y + r * .4, x - r * .7, y + r * .18),
            ("C", x - r * .95, y + r * .35, x - r * 1.1, y + r * .2, x - r, y), ("Z",)])
    if m:
        face(d, x, y - r * .35, r * .65, e, m)


def cone(d, x, y, w, h):
    d.poly([(x - w / 2, y), (x + w / 2, y), (x, y + h)])
    for t in (.2, .45, .7):
        d.line((x - w / 2 * (1 - t), y + h * t), (x + w / 2 * (1 - t) * .2, y + h * (t + (1 - t) * .4)), w=FINE)
        d.line((x + w / 2 * (1 - t), y + h * t), (x - w / 2 * (1 - t) * .2, y + h * (t + (1 - t) * .4)), w=FINE)


def page_icecream(d):
    cone(d, 500, 760, 310, 450)
    scoop(d, 500, 730, 190, "open")
    scoop(d, 500, 520, 165, "smile", "happy")
    scoop(d, 500, 330, 135, "tongue")
    d.circle(500, 135, 48)
    d.curve((500, 90), (510, 40), (540, 25), (580, 20), w=MED)
    # two party friends: popsicle and cup
    d.rect(120, 1060, 40, 130, 16)
    d.rect(60, 830, 160, 250, 75)
    face(d, 140, 940, 62, "happy", "open")
    d.line((95, 880), (95, 990), w=MED)
    d.path([("M", 750, 1050), ("L", 950, 1050), ("L", 915, 1190), ("L", 785, 1190), ("Z",)])
    scoop(d, 800, 1030, 62, None)
    scoop(d, 900, 1030, 62, None)
    scoop(d, 850, 990, 75, "smile")
    d.tube([(905, 975), (945, 880)], 26)
    face(d, 850, 1125, 55, "shine", "smile")
    d.line((40, 1210), (960, 1210), w=BOLD)
    bunting(d, 20, 40, 380, 40, 60, 4)
    bunting(d, 640, 40, 980, 40, 60, 4)
    for x, y in ((150, 330), (870, 320), (230, 570), (790, 590)):
        heart(d, x, y, 34, 12 if x > 500 else -12)
    for x, y in ((90, 520), (920, 500), (820, 190), (180, 190), (300, 1130), (690, 1130)):
        d.rect(x - 25, y - 9, 50, 18, 9, W, MED)


def page_birthday(d):
    bunting(d, 40, 80, 960, 80, 100, 10)
    for x, y, r, s in ((110, 330, 85, 330), (230, 250, 70, 380), (890, 330, 85, 330), (770, 250, 70, 380)):
        balloon(d, x, y, r, s, sway=26)
    # three-tier cake
    d.ellipse(500, 1010, 390, 62)
    for x, y, w, h in ((220, 800, 560, 190), (295, 640, 410, 165), (360, 500, 280, 145)):
        d.rect(x, y, w, h, 24)
        n = max(3, w // 90)
        step = w / n
        cmds = [("M", x, y + 30), ("C", x, y - 12, x + w, y - 12, x + w, y + 30)]
        for i in range(n):
            xr = x + w - i * step
            cmds.append(("C", xr - step * .1, y + 85, xr - step * .9, y + 85, xr - step, y + 40))
        cmds.append(("Z",))
        d.path(cmds)
    face(d, 500, 908, 90, "happy", "open")
    for x in (290, 710):
        heart(d, x, 920, 30)
    for x in (380, 500, 620):
        flower(d, x, 750, 25)
    for x in (400, 450, 500, 550, 600):
        d.rect(x - 12, 410, 24, 95, 6)
        d.line((x - 12, 440), (x + 12, 428), w=FINE)
        d.line((x - 12, 470), (x + 12, 458), w=FINE)
        d.path([("M", x, 335), ("C", x + 27, 368, x + 20, 395, x, 395), ("C", x - 20, 395, x - 27, 368, x, 335), ("Z",)], W, MED)
    gift(d, 130, 1230, 180, 140)
    gift(d, 870, 1230, 170, 170)
    gift(d, 340, 1250, 110, 90)
    cupcake(d, 660, 1215, 72, top="star")
    for x, y, r in ((370, 290, 28), (630, 290, 28), (90, 700, 30), (910, 720, 30), (500, 240, 36)):
        star(d, x, y, r)
    with d.at(500, 1150):
        d.poly([(-55, 80), (55, 80), (0, -55)])
        d.circle(0, -62, 18)
        d.line((-30, 25), (30, 25), w=MED)


def page_bakery(d):
    # shop front
    d.rect(60, 250, 880, 950, 12)
    d.rect(280, 70, 440, 140, 30)
    cupcake(d, 500, 205, 56, faced=False)
    for x in (355, 645):
        heart(d, x, 140, 32)
    for i in range(8):
        x = 40 + i * 115
        d.path([("M", x, 250), ("L", x + 115, 250), ("L", x + 115, 360), ("C", x + 115, 425, x, 425, x, 360), ("Z",)])
    d.rect(100, 460, 800, 470, 18)
    for y in (620, 775):
        d.rect(100, y, 800, 24, 4)
    for i, x in enumerate((200, 350, 500, 650, 800)):
        cupcake(d, x, 605, 55, faced=(i % 2 == 0), top=("cherry", "heart", "star")[i % 3])
    for x in (210, 370):  # donuts
        d.circle(x, 718, 58)
        d.circle(x, 718, 19)
        for a in range(0, 360, 60):
            px, py = polar(x, 718, 39, a + 20)
            d.line((px - 6, py - 3), (px + 6, py + 3), w=MED)
    d.smooth([(480, 765), (485, 690), (540, 660), (600, 665), (660, 695), (665, 765)], t=.7)  # bread
    for x in (530, 575, 620):
        d.line((x - 12, 690), (x + 8, 715), w=MED)
    face(d, 572, 732, 42, "happy", "smile", cheeks=False)
    d.path([("M", 710, 775), ("L", 850, 775), ("L", 850, 710), ("L", 710, 740), ("Z",)])
    d.circle(800, 700, 18)
    # counter with baker bear
    with d.at(500, 940, s=.5):
        for s in (-1, 1):
            d.circle(s * 150, -200, 70)
        d.ellipse(0, -60, 210, 180)
        d.ellipse(0, -5, 90, 68)
        d.ellipse(0, -30, 30, 20, BLACK, FINE)
        mouth(d, 0, 15, 34, "open")
        for s in (-1, 1):
            big_eye(d, s * 85, -105, 30)
        d.path([("M", -110, -215), ("C", -230, -230, -200, -390, -80, -345), ("C", -60, -450, 100, -440, 100, -345),
                ("C", 210, -380, 240, -225, 110, -215), ("Z",)])
    d.rect(100, 970, 800, 230, 14)
    for x in (130, 390, 650):
        d.rect(x, 1005, 220, 165, 14, W, MED)
        heart(d, x + 110, 1088, 36)
    for x in (230, 770):
        d.ellipse(x, 958, 36, 20)
    d.line((20, 1200), (980, 1200), w=BOLD)


def page_toyshop(d):
    d.rect(70, 130, 860, 1050, 14)
    d.rect(250, 30, 500, 130, 40)
    for i, x in enumerate((330, 415, 500, 585, 670)):
        star(d, x, 95, 36) if i % 2 == 0 else heart(d, x, 95, 28)
    for y in (470, 800, 1140):
        d.rect(50, y, 900, 36, 8)
    # top shelf: teddy, rocket, ball
    with d.at(220, 390, s=.34):
        teddy(d)
    with d.at(500, 340):
        d.path([("M", 0, -150), ("C", 85, -80, 90, 40, 62, 100), ("L", -62, 100), ("C", -90, 40, -85, -80, 0, -150), ("Z",)])
        d.circle(0, -35, 35)
        for s in (-1, 1):
            d.path([("M", s * 62, 30), ("L", s * 125, 130), ("L", s * 55, 100), ("Z",)])
        d.rect(-40, 100, 80, 30, 6)
    d.circle(780, 370, 100)
    d.curve((690, 330), (750, 380), (810, 380), (872, 330), w=MED)
    d.curve((690, 410), (750, 360), (810, 360), (872, 410), w=MED)
    star(d, 780, 370, 26)
    # middle: train
    for i, x in enumerate((150, 390, 630)):
        if i < 2:
            d.rect(x, 660, 190, 90, 14)
            if i == 0:
                d.rect(x + 25, 600, 62, 62, 6)
                d.circle(x + 135, 620, 40)
            else:
                d.poly([(x + 20, 660), (x + 95, 585), (x + 170, 660)])
            d.line((x + 190, 720), (x + 240, 720), w=BOLD)
        else:
            d.rect(x, 660, 220, 90, 14)
            d.rect(x, 570, 100, 92, 14)
            d.rect(x + 18, 590, 62, 48, 10, W, MED)
            d.rect(x + 140, 590, 44, 72, 6)
            d.rect(x + 128, 565, 68, 28, 10)
            face(d, x + 162, 700, 40, "happy", "smile", cheeks=False)
        for w in (48, 142 if i < 2 else 172):
            d.circle(x + w, 762, 38)
            d.circle(x + w, 762, 12, W, MED)
    for x, y, r in ((790, 500, 22), (840, 540, 16)):
        d.circle(x, y, r, W, MED)
    # bottom: blocks, robot, duck
    for x, y in ((120, 1030), (232, 1030), (176, 918)):
        d.rect(x, y, 110, 110, 12)
        if y < 1000:
            heart(d, x + 55, y + 55, 30)
        elif x < 200:
            star(d, x + 55, y + 55, 36)
        else:
            d.circle(x + 55, y + 55, 30)
    with d.at(500, 990):
        d.line((0, -135), (0, -105), w=BOLD)
        d.circle(0, -148, 18)
        d.rect(-70, -105, 140, 100, 22)
        for s in (-1, 1):
            d.circle(s * 32, -62, 20)
            eye(d, s * 32, -62, 9)
            d.tube([(s * 70, 25), (s * 120, 65)], 28)
            d.rect(s * 45 - 28, 105, 56, 45, 10)
        d.line((-28, -25), (0, -18), (28, -25), w=MED)
        d.rect(-75, 0, 150, 110, 16)
        d.circle(-25, 45, 18)
        d.rect(10, 30, 45, 30, 6, W, MED)
    d.smooth([(690, 1060), (720, 1010), (790, 1020), (870, 990), (890, 1060), (840, 1138), (740, 1138)])
    d.circle(735, 960, 68)
    d.poly([(680, 958), (620, 978), (682, 1000)])
    eye(d, 722, 945, 13)
    d.curve((770, 1070), (800, 1110), (840, 1100), (855, 1060), w=MED)
    d.line((20, 1250), (980, 1250), w=BOLD)


def page_school(d):
    # school house
    d.rect(250, 330, 500, 400, 8)
    d.poly([(215, 340), (500, 130), (785, 340)])
    d.rect(455, 40, 16, 100, 0)
    d.poly([(470, 45), (570, 70), (470, 100)])
    d.circle(500, 260, 55)
    d.line((500, 228), (500, 260), (528, 272), w=MED, t=0)
    d.path([("M", 440, 730), ("L", 440, 590), ("C", 440, 510, 560, 510, 560, 590), ("L", 560, 730), ("Z",)])
    d.line((500, 532), (500, 730), w=MED)
    for x in (320, 680):
        for y in (400, 560):
            d.rect(x - 45, y, 90, 100, 8)
            d.line((x, y), (x, y + 100), w=FINE)
            d.line((x - 45, y + 50), (x + 45, y + 50), w=FINE)
    for x in (130, 870):
        tree(d, x, 735, 340)
    ground(d, 740, 20, 980, h=6)
    sun(d, 120, 140, 55)
    cloud(d, 830, 170, 220)
    # children with backpacks
    for x, args in ((250, ("buns", "overalls", "wave_l")), (750, ("short", "tee", "wave"))):
        d.rect(x - 110, 1020, 220, 150, 55)
        put(d, kid, x, 950, .5, hair=args[0], outfit=args[1], pose=args[2])
    # apple, pencil, books
    d.circle(500, 870, 42)
    leaf(d, 500, 828, 55, 22, -40)
    face(d, 500, 868, 36, "shine", "smile", cheeks=False)
    with d.at(500, 1080, rot=-90):
        d.rect(-110, -35, 220, 70, 4)
        d.poly([(110, -35), (180, 0), (110, 35)])
        d.poly([(157, -12), (180, 0), (157, 12)], BLACK, FINE)
        d.rect(-145, -35, 40, 70, 8)
        d.line((-105, 0), (110, 0), w=FINE)
    face(d, 500, 1080, 30, "happy", "smile", cheeks=False)
    d.rect(420, 1250, 160, 36, 6)
    d.line((440, 1268), (570, 1268), w=FINE)
    for x in (80, 920):
        flower(d, x, 1150, 36, stem=80)


def page_camping(d):
    # tent
    d.poly([(70, 940), (390, 360), (710, 940)])
    d.poly([(390, 450), (250, 940), (530, 940)])
    d.poly([(390, 450), (250, 940), (320, 940)])
    d.poly([(390, 450), (530, 940), (460, 940)])
    d.line((390, 360), (375, 310), w=BOLD)
    d.line((390, 360), (408, 312), w=BOLD)
    put(d, critter, 390, 800, .29, kind="koala", pose="wave", eyes="happy", m="open")
    for x, h in ((830, 470), (940, 340), (90, 330)):
        pine(d, x, 800, h)
    ground(d, 960, 20, 980, h=10)
    # campfire and marshmallow friend
    d.path([("M", 700, 1150), ("C", 620, 1090, 650, 1010, 690, 975), ("C", 695, 1020, 715, 1030, 730, 1030),
            ("C", 720, 950, 760, 900, 790, 880), ("C", 790, 950, 850, 970, 845, 1040), ("C", 860, 1030, 872, 1010, 875, 990),
            ("C", 910, 1040, 900, 1110, 850, 1150), ("Z",)])
    d.path([("M", 750, 1150), ("C", 710, 1100, 750, 1050, 780, 1030), ("C", 780, 1070, 820, 1080, 815, 1150), ("Z",)], W, MED)
    for a in (-18, 18):
        with d.at(775, 1170, rot=a):
            d.rect(-135, -24, 270, 48, 22)
    for x in (650, 720, 830, 900):
        d.ellipse(x, 1220, 40, 24)
    d.line((300, 1160), (650, 1000), w=BOLD)
    d.rect(618, 975, 70, 62, 22)
    face(d, 653, 1004, 30, "shine", "smile", cheeks=False)
    # backpack and lantern
    d.rect(90, 1060, 170, 190, 55)
    d.rect(115, 1150, 120, 80, 20)
    d.arc(175, 1062, 45, 40, 180, 360, BOLD)
    d.rect(330, 1180, 90, 90, 14)
    d.rect(322, 1165, 106, 24, 8)
    d.arc(375, 1167, 34, 40, 180, 360, MED)
    d.ellipse(375, 1225, 18, 28, W, MED)
    # night sky
    d.path([("M", 790, 90), ("C", 900, 120, 890, 300, 740, 300), ("C", 800, 250, 830, 170, 790, 90), ("Z",)])
    for x, y, r in ((130, 130, 38), (280, 220, 24), (500, 110, 34), (620, 260, 22), (160, 330, 20), (930, 340, 22)):
        star(d, x, y, r)


def page_picnic(d):
    sun(d, 160, 140, 65)
    cloud(d, 780, 160, 250)
    tree(d, 840, 700, 470, apples=4)
    bush(d, 120, 640, 200, 120)
    ground(d, 660, 20, 760, h=8)
    put(d, critter, 290, 610, .5, kind="piglet", pose="wave_l", m="open")
    put(d, critter, 680, 630, .48, kind="mouse", pose="wave", eyes="happy")
    d.poly([(130, 830), (870, 830), (990, 1270), (10, 1270)])
    for i in range(1, 6):
        t = i / 6
        d.line((130 + 740 * t, 830), (10 + 980 * t, 1270), w=FINE)
    for t in (.28, .62):
        d.line((130 - 120 * t, 830 + 440 * t), (870 + 120 * t, 830 + 440 * t), w=FINE)
    # basket
    d.arc(500, 940, 130, 150, 180, 360, BOLD)
    d.tube([(500, 920), (560, 800)], 36)
    d.circle(440, 910, 45)
    d.path([("M", 340, 940), ("L", 660, 940), ("L", 620, 1090), ("L", 380, 1090), ("Z",)])
    d.rect(325, 915, 350, 46, 20)
    for x in (420, 500, 580):
        d.line((x, 965), (x, 1085), w=MED)
    d.line((362, 1025), (638, 1025), w=MED)
    # food
    d.ellipse(190, 1110, 125, 50)
    d.poly([(130, 1100), (245, 1100), (188, 1010)])
    d.line((140, 1085), (235, 1085), w=MED)
    d.ellipse(820, 1120, 135, 52)
    cupcake(d, 780, 1110, 52, faced=False)
    cupcake(d, 875, 1112, 46, faced=False, top="heart")
    d.path([("M", 400, 1150), ("L", 610, 1150), ("C", 600, 1260, 410, 1260, 400, 1150), ("Z",)])
    d.path([("M", 428, 1152), ("C", 440, 1230, 570, 1230, 582, 1152)], None, MED)
    for x in (465, 505, 545):
        d.ellipse(x, 1177, 6, 10, BLACK, FINE)
    butterfly(d, 500, 360, 58, -10)
    butterfly(d, 420, 180, 40, 15)


@inked
def teddy(d, c={}):
    body, muzzle, bow = c.get("body", W), c.get("belly", W), c.get("trim", W)
    for s in (-1, 1):
        d.circle(s * 180, -270, 85, body)
        d.circle(s * 180, -270, 44, muzzle, MED)
    for s in (-1, 1):
        d.ellipse(s * 215, 90, 72, 135, body, rot=s * -38)
    d.ellipse(0, 130, 195, 210, body)
    d.ellipse(0, 165, 115, 130, muzzle, MED)
    for s in (-1, 1):
        d.ellipse(s * 165, 310, 110, 95, body, rot=s * 10)
        d.ellipse(s * 178, 325, 62, 55, muzzle, MED)
    d.ellipse(0, -130, 225, 195, body)
    d.ellipse(0, -55, 102, 80, muzzle)
    for s in (-1, 1):
        big_eye(d, s * 92, -150, 32)
        d.ellipse(s * 160, -65, 32, 20, c.get("cheek", body), FINE)
    d.ellipse(0, -88, 34, 24, BLACK, FINE)
    mouth(d, 0, -35, 36, "open")
    for s in (-1, 1):
        d.smooth([(0, 72), (s * 80, 25), (s * 140, 40), (s * 138, 115), (s * 78, 128)], bow)
        d.curve((s * 30, 75), (s * 60, 65), (s * 85, 62), (s * 105, 66), w=FINE)
    d.circle(0, 75, 34, bow)


def page_teddy(d):
    d.smooth([(60, 1050), (500, 990), (940, 1050), (960, 1160), (500, 1230), (40, 1160)])
    d.curve((90, 1100), (300, 1190), (700, 1190), (910, 1100), w=MED)
    put(d, teddy, 500, 660, 1.05)
    # stitches
    for y in (690, 720, 750):
        d.line((370, y + 150), (398, y + 150), w=MED)
    heart(d, 600, 850, 48)
    for x, y, r in ((130, 260, 65), (870, 240, 55), (230, 120, 34), (780, 100, 34), (90, 500, 30), (910, 520, 34)):
        heart(d, x, y, r, -14 if x < 500 else 14)
    for x, y, r in ((370, 130, 28), (630, 120, 28), (90, 880, 30), (910, 870, 30)):
        star(d, x, y, r)
    for x in (160, 290):
        d.rect(x, 1200, 100, 100, 10)
    heart(d, 210, 1250, 28)
    star(d, 340, 1250, 32)
    d.circle(780, 1240, 70)
    d.curve((715, 1215), (760, 1250), (800, 1250), (848, 1215), w=MED)


def page_balloon(d):
    d.path([("M", 500, 40), ("C", 750, 40, 860, 230, 850, 400), ("C", 840, 580, 640, 700, 580, 790), ("L", 420, 790),
            ("C", 360, 700, 160, 580, 150, 400), ("C", 140, 230, 250, 40, 500, 40), ("Z",)])
    for k in (.66, .3):
        for s in (-1, 1):
            d.curve((500, 40), (500 + s * 340 * k * 1.25, 100), (500 + s * 340 * k * 1.3, 560), (500 + s * 80 * k, 790), w=MED)
    d.path([("M", 158, 340), ("C", 350, 420, 650, 420, 842, 340), ("L", 848, 450), ("C", 650, 535, 350, 535, 152, 450), ("Z",)])
    for x, y in ((230, 420), (365, 455), (500, 465), (635, 455), (770, 420)):
        star(d, x, y, 34) if x != 500 else heart(d, x, y, 34)
    for x, x2 in ((420, 380), (480, 460), (520, 540), (580, 620)):
        d.line((x, 790), (x2, 1000), w=MED)
    d.rect(400, 775, 200, 34, 12)
    put(d, critter, 425, 935, .30, kind="frog", pose="wave_l")
    put(d, critter, 580, 935, .30, kind="hedgehog", pose="wave", eyes="happy")
    d.path([("M", 340, 1010), ("L", 660, 1010), ("L", 630, 1180), ("C", 560, 1205, 440, 1205, 370, 1180), ("Z",)])
    d.rect(322, 990, 356, 44, 20)
    for y in (1085, 1135):
        d.line((353, y), (647, y), w=MED)
    for x in (410, 470, 530, 590):
        d.line((x, 1038), (x, 1190), w=MED)
    cloud(d, 130, 220, 180)
    cloud(d, 870, 650, 200)
    cloud(d, 140, 860, 220)
    for x, y, s in ((830, 110, 1), (110, 620, -1)):
        d.circle(x, y, 40)
        d.smooth([(x - s * 25, y), (x - s * 75, y - 30), (x - s * 55, y + 18)])
        d.poly([(x + s * 38, y - 8), (x + s * 66, y + 4), (x + s * 36, y + 14)])
        eye(d, x + s * 14, y - 8, 9)
    d.smooth([(30, 1270), (220, 1170), (420, 1260), (680, 1200), (970, 1270), (500, 1300)], t=.7)
    for x, y in ((140, 1200), (840, 1205)):
        tree(d, x, y + 40, 130)


def page_playing(d):
    sun(d, 850, 130, 65)
    cloud(d, 200, 150, 250)
    # slide
    d.tube([(90, 690), (90, 330)], 22)
    d.tube([(190, 690), (190, 330)], 22)
    for y in (420, 500, 580, 650):
        d.line((100, y), (180, y), w=BOLD)
    d.path([("M", 190, 330), ("C", 300, 340, 320, 620, 460, 640), ("L", 450, 700), ("C", 280, 690, 270, 420, 190, 400), ("Z",)])
    d.rect(70, 305, 150, 34, 10)
    put(d, kid, 150, 205, .30, hair="short", outfit="tee", pose="up")
    # swing
    d.tube([(560, 690), (640, 300)], 26)
    d.tube([(930, 690), (850, 300)], 26)
    d.rect(600, 280, 290, 36, 16)
    for x in (685, 805):
        d.line((x, 315), (x, 560), w=MED)
    put(d, kid, 745, 440, .30, hair="buns", outfit="dress", pose="reach", eyes="happy")
    d.rect(660, 545, 170, 30, 12)
    ground(d, 710, 20, 980, h=6)
    # seesaw
    with d.at(500, 1150):
        d.poly([(-75, 90), (75, 90), (0, -20)])
        with d.at(0, -20, rot=-9):
            d.rect(-440, -22, 880, 44, 20)
            for s in (-1, 1):
                d.line((s * 300, -22), (s * 300, -85), (s * 260, -85), w=BOLD, t=0)
    put(d, kid, 140, 1000, .33, hair="curls", outfit="overalls", pose="wave_l")
    put(d, kid, 850, 850, .33, hair="long", outfit="tee", pose="wave", eyes="happy")
    d.circle(500, 880, 70)
    d.curve((440, 848), (480, 890), (520, 890), (562, 848), w=MED)
    star(d, 500, 905, 24)
    for x, y in ((360, 830), (330, 870), (640, 830), (670, 870)):
        d.line((x, y), (x + (-30 if x < 500 else 30), y - 14), w=MED)
    for x in (60, 270, 730, 940):
        flower(d, x, 1250, 34)


PAGES = [("Ice Cream Party", page_icecream), ("Birthday Celebration", page_birthday), ("Cute Bakery", page_bakery),
         ("Toy Shop", page_toyshop), ("Happy School Day", page_school), ("Camping Adventure", page_camping),
         ("Garden Picnic", page_picnic), ("Cute Teddy Bear", page_teddy), ("Hot Air Balloon Adventure", page_balloon),
         ("Friends Playing Together", page_playing)]
