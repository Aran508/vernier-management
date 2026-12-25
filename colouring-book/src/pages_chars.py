"""Category 3: original anime-inspired chibi characters (no existing IP)."""
import math
from lib import inked, Drawing, WHITE, BLACK, BOLD, MED, FINE
from parts import *

W = WHITE

# Design space of one chibi: head centred (0, 0), radius ~200, feet at y ~ 560.


def big_eye(d, x, y, r=42, style="shine", iris=None):
    if style == "happy":
        d.arc(x, y + r * .35, r * .9, r * .9, 200, 340, BOLD)
        return
    d.ellipse(x, y, r, r * 1.3, W, BOLD)
    d.ellipse(x, y + r * .2, r * .72, r * .98, iris or BLACK, FINE)
    if iris:
        d.ellipse(x, y + r * .3, r * .36, r * .5, BLACK, 0)
    d.circle(x - r * .22, y - r * .22, r * .34, W, 0)
    d.circle(x + r * .28, y + r * .68, r * .15, W, 0)
    d.arc(x, y - r * .05, r * 1.08, r * 1.3, 212, 328, 6)
    side = -1 if x < 0 else 1
    for a0, a1, l in ((-42, -30, 1.55), (-22, -14, 1.48)):
        p0 = (x + side * r * 1.08 * math.cos(math.radians(a0)), y - r * .05 + r * 1.3 * math.sin(math.radians(a0)))
        p1 = (x + side * r * l * math.cos(math.radians(a1)), y - r * .05 + r * 1.3 * l / 1.08 * math.sin(math.radians(a1)))
        d.line(p0, p1, w=MED)
    d.circle(x - r * .28, y + r * .45, r * .08, W, 0)
    d.arc(x, y + r * .2, r * .56, r * .76, 35, 145, FINE)


def head_base(d, skin, eyes="shine", m="smile", iris=None, ears=True, cheek=None):
    if ears:
        for s in (-1, 1):
            d.ellipse(s * 190, 40, 34, 44, skin)
    d.path([("M", -195, -20), ("C", -195, -160, -110, -205, 0, -205), ("C", 110, -205, 195, -160, 195, -20),
            ("C", 195, 80, 150, 185, 0, 185), ("C", -150, 185, -195, 80, -195, -20), ("Z",)], skin)
    for s in (-1, 1):
        big_eye(d, s * 82, 30, 40, eyes, iris)
        d.ellipse(s * 132, 108, 30, 18, cheek or skin, FINE)
        for k in (-13, 1, 15):
            d.line((s * 132 + k, 100), (s * 132 + k - 6, 116), w=FINE)
        d.arc(s * 82, -28, 46, 24, 235, 305, MED)
        d.arc(s * 196, 40, 15, 24, 100 if s > 0 else -80, 260 if s > 0 else 80, FINE)
    d.arc(0, 84, 12, 9, 40, 140, FINE)
    mouth(d, 0, 122, 34, m)


def fringe(d, hair, pts):
    """Top of the hair plus a jagged or swoopy fringe; pts are (cx, cy, x, y)."""
    cmds = [("M", -215, 30), ("C", -240, -160, -130, -255, 0, -255), ("C", 130, -255, 240, -160, 215, 30)]
    for c1x, c1y, c2x, c2y, x, y in pts:
        cmds.append(("C", c1x, c1y, c2x, c2y, x, y))
    cmds.append(("Z",))
    d.path(cmds, hair)
    # strands of hair
    for c in ((-150, -90, -170, -160, -110, -215, -55, -232), (-105, -105, -105, -170, -55, -210, -5, -222),
              (150, -100, 170, -160, 120, -210, 75, -230), (112, -112, 118, -165, 80, -200, 40, -215),
              (-185, -40, -200, -80, -195, -115, -180, -140), (188, -45, 202, -85, 198, -115, 182, -142)):
        d.curve((c[0], c[1]), (c[2], c[3]), (c[4], c[5]), (c[6], c[7]), w=FINE)


def bob_fringe(d, hair):
    fringe(d, hair, [(180, 0, 170, -40, 160, -80), (120, -40, 70, -40, 40, -90), (20, -40, -50, -40, -80, -90),
                     (-90, -40, -130, -35, -160, -70), (-170, -40, -185, 0, -215, 30)])


def body_pos(d):
    pass


def legs(d, skin, shoes, spread=75, y=420, fill=None):
    for s in (-1, 1):
        d.tube([(s * 55, y - 60), (s * spread, y + 100)], 56, fill or skin)
        shoe(d, s * (spread + 12), y + 116, 58, s, shoes)


def chibi_arm(d, pts, sleeve, skin, width=52):
    d.tube(pts, width, sleeve)
    x, y = pts[-1]
    px, py = pts[-2]
    hand(d, x, y, 38, math.degrees(math.atan2(y - py, x - px)), skin)


@inked
def girl(d, c={}, arms="wave"):
    skin, hair, dress, shoes = c.get("skin", W), c.get("hair", W), c.get("dress", W), c.get("shoe", W)
    # pigtails behind
    for s in (-1, 1):
        d.smooth([(s * 170, -100), (s * 300, -60), (s * 330, 80), (s * 285, 200), (s * 340, 265),
                  (s * 230, 260), (s * 190, 130), (s * 200, 20)], hair)
    for s in (-1, 1):
        d.line((s * 222, -40), (s * 288, 60), (s * 262, 165), (s * 300, 238), w=FINE)
        d.line((s * 212, 5), (s * 248, 90), (s * 222, 175), (s * 250, 232), w=FINE)
    legs(d, skin, shoes)
    for s in (-1, 1):
        for y in (500, 520):
            d.line((s * 45, y), (s * 100, y - 3), w=FINE)
    chibi_arm(d, [(-90, 225), (-185, 290), (-215, 360)], skin, skin)
    if arms == "wave":
        chibi_arm(d, [(90, 225), (200, 240), (260, 140)], skin, skin)
    else:
        chibi_arm(d, [(90, 225), (185, 290), (215, 360)], skin, skin)
    d.path([("M", -100, 175), ("L", 100, 175), ("C", 110, 260, 190, 340, 200, 420), ("C", 130, 455, -130, 455, -200, 420),
            ("C", -190, 340, -110, 260, -100, 175), ("Z",)], dress)
    d.line((-112, 275), (0, 290), (112, 275), w=MED)
    heart(d, 0, 355, 36, fill=c.get("trim", W))
    for s in (-1, 1):
        d.curve((s * 70, 295), (s * 95, 340), (s * 120, 385), (s * 128, 438), w=FINE)
        d.curve((s * 105, 290), (s * 140, 330), (s * 165, 370), (s * 178, 420), w=FINE)
        flower(d, s * 78, 395, 17)
    d.line((-190, 408), (-95, 430), (0, 435), (95, 430), (190, 408), w=FINE)
    for s in (-1, 1):
        d.ellipse(s * 45, 200, 52, 30, c.get("trim", W), rot=s * 22)
        d.ellipse(s * 85, 215, 45, 30, c.get("sleeve", dress), MED, rot=s * 35)
    head_base(d, skin, "shine", "open", c.get("iris"), cheek=c.get("cheek"))
    bob_fringe(d, hair)
    for s in (-1, 1):
        for dx in (-1, 1):
            d.ellipse(s * 200 + dx * 38, -125 + dx * s * 14, 36, 24, c.get("trim", W), rot=dx * 25 + s * 15)
        d.circle(s * 200, -125, 20, c.get("trim", W))


@inked
def boy(d, c={}):
    skin, hair, top, pants, shoes = (c.get(k, W) for k in ("skin", "hair", "top", "pants", "shoe"))
    legs(d, skin, shoes)
    for s in (-1, 1):
        d.tube([(s * 55, 360), (s * 66, 440)], 84, pants)
    chibi_arm(d, [(-90, 225), (-190, 270), (-240, 190)], top, skin)
    chibi_arm(d, [(90, 225), (185, 290), (170, 380)], top, skin)
    d.path([("M", -105, 180), ("L", 105, 180), ("L", 135, 385), ("C", 60, 405, -60, 405, -135, 385), ("Z",)], top)
    d.line((-128, 330), (128, 330), w=MED)
    d.line((-130, 358), (130, 358), w=FINE)
    d.arc(0, 180, 52, 34, 0, 180, MED)
    for s in (-1, 1):
        d.line((s * 118, 265), (s * 98, 285), w=FINE)
        d.rect(s * 66 - 30, 392, 60, 34, 8, pants, FINE)
    star(d, 0, 262, 48, fill=c.get("trim", W))
    head_base(d, skin, "shine", "open", c.get("iris"))
    fringe(d, hair, [(200, -10, 170, -30, 165, -75), (140, -60, 110, -55, 100, -30), (90, -80, 60, -95, 20, -100),
                     (10, -70, -20, -45, -55, -40), (-50, -70, -60, -90, -80, -105), (-120, -60, -170, -50, -215, 30)])
    # backwards cap
    d.path([("M", -205, -130), ("C", -200, -330, 200, -330, 205, -130), ("C", 80, -175, -80, -175, -205, -130), ("Z",)], c.get("cap", W))
    d.path([("M", 190, -160), ("C", 260, -190, 320, -165, 310, -125), ("C", 270, -130, 230, -125, 205, -130), ("Z",)], c.get("cap", W))
    d.circle(0, -285, 22, c.get("cap", W))


def place(d, fn, x, y, s=1.0, **kw):
    with d.at(x, y, s=s):
        fn(d, **kw)


def page_girl(d):
    place(d, girl, 500, 520)
    ground(d, 1100, 20, 980, tufts=(130, 870))
    for x in (130, 860):
        flower(d, x, 960, 58, stem=150)
    balloon(d, 140, 200, 80, 260)
    butterfly(d, 840, 230, 75, 15)
    for x, y, r in ((300, 130, 30), (700, 100, 40), (900, 620, 28), (80, 620, 24)):
        sparkle(d, x, y, r)
    for x in (270, 420, 580, 730):
        heart(d, x, 1200, 30, 8 if x > 500 else -8)


def page_boy(d):
    place(d, boy, 530, 560)
    ground(d, 1135, 20, 980, tufts=(150, 260, 870))
    # ball and kite
    d.circle(840, 1030, 85)
    star(d, 840, 1030, 48)
    d.poly([(150, 130), (240, 230), (150, 380), (60, 230)])
    d.line((150, 130), (150, 380), w=MED)
    d.line((60, 230), (240, 230), w=MED)
    d.curve((150, 380), (80, 500), (240, 600), (278, 735), w=FINE)
    for x, y in ((135, 455), (185, 560)):
        d.poly([(x, y), (x - 35, y - 20), (x - 35, y + 20)])
        d.poly([(x, y), (x + 35, y - 20), (x + 35, y + 20)])
    cloud(d, 820, 220, 260)
    sun(d, 860, 500, 55)


@inked
def princess(d, c={}):
    skin, hair, dress = c.get("skin", W), c.get("hair", W), c.get("dress", W)
    d.smooth([(-60, -240), (180, -190), (260, 0), (250, 180), (330, 330), (210, 370), (120, 250), (0, 230),
              (-120, 250), (-210, 370), (-330, 330), (-250, 180), (-260, 0), (-180, -190)], hair)
    chibi_arm(d, [(-80, 225), (-200, 270), (-280, 200)], skin, skin, 46)
    # wand
    d.tube([(268, 265), (338, 50)], 18, c.get("trim", W))
    chibi_arm(d, [(80, 225), (185, 300), (278, 232)], skin, skin, 46)
    star(d, 346, 15, 72, fill=c.get("trim", W), w=BOLD)
    # ball gown
    d.path([("M", -90, 270), ("C", -200, 340, -320, 500, -350, 620), ("C", -300, 660, -250, 620, -200, 650),
            ("C", -140, 690, -80, 640, -20, 660), ("C", 50, 690, 90, 640, 150, 660), ("C", 220, 690, 270, 630, 350, 620),
            ("C", 320, 500, 200, 340, 90, 270), ("Z",)], dress)
    d.path([("M", -90, 290), ("C", -110, 380, -200, 450, -240, 470), ("C", -150, 490, -60, 440, 0, 300),
            ("C", 60, 440, 150, 490, 240, 470), ("C", 200, 450, 110, 380, 90, 290), ("Z",)], c.get("over", W))
    d.path([("M", -92, 180), ("L", 92, 180), ("L", 80, 290), ("L", -80, 290), ("Z",)], dress)
    d.rect(-92, 275, 184, 38, 18, c.get("trim", W))
    for x, y in ((-190, 560), (0, 560), (190, 560)):
        heart(d, x, y, 34, fill=c.get("trim", W))
    for s in (-1, 1):
        d.circle(s * 105, 215, 52, c.get("over", W))
    d.circle(0, 205, 24, c.get("trim", W), MED)
    head_base(d, skin, "shine", "smile", c.get("iris"))
    fringe(d, hair, [(190, -20, 170, -60, 150, -90), (110, -40, 40, -60, 30, -140), (0, -60, -80, -30, -150, -40),
                     (-170, -30, -190, 0, -215, 30)])
    d.poly([(-105, -225), (-135, -345), (-60, -285), (0, -385), (60, -285), (135, -345), (105, -225)], c.get("crown", W))
    d.rect(-112, -240, 224, 36, 16, c.get("crown", W))
    for x, y in ((-135, -345), (0, -385), (135, -345)):
        d.circle(x, y, 17, c.get("trim", W), MED)
    d.ellipse(0, -290, 18, 26, c.get("trim", W), MED)


def page_princess(d):
    place(d, princess, 500, 500)
    # palace arch and floor
    d.line((40, 1180), (960, 1180), w=BOLD)
    d.line((90, 1180), (90, 420), (150, 210), (300, 60), (500, 10), (700, 60), (850, 210), (910, 420), (910, 1180), w=MED, t=.7)
    d.line((40, 1180), (40, 400), (105, 175), (275, 5), (500, -48), (725, 5), (895, 175), (960, 400), (960, 1180), w=MED, t=.7)
    for x, y in ((170, 330), (830, 330), (160, 900), (850, 920)):
        sparkle(d, x, y, 38)
    for x, y in ((250, 1260), (500, 1275), (750, 1260)):
        flower(d, x, y, 48)


@inked
def warrior(d, c={}):
    skin, hair, tunic, cape, shoes = (c.get(k, W) for k in ("skin", "hair", "dress", "cape", "shoe"))
    d.path([("M", -110, 190), ("C", -260, 260, -300, 420, -330, 520), ("C", -230, 480, -150, 560, -60, 500),
            ("C", 40, 560, 150, 470, 290, 510), ("C", 250, 380, 210, 240, 110, 190), ("Z",)], cape)
    legs(d, skin, shoes, 95)
    for s in (-1, 1):
        d.tube([(s * 82, 460), (s * 93, 515)], 72, c.get("boot", W))
    # wooden sword, raised
    d.tube([(262, 135), (330, -130)], 44, W)
    d.poly([(316, -116), (330, -185), (356, -105)])
    d.line((268, 110), (330, -125), w=FINE)
    d.tube([(215, 150), (325, 180)], 26, c.get("trim", W))
    chibi_arm(d, [(90, 225), (190, 240), (255, 160)], tunic, skin)
    chibi_arm(d, [(-90, 225), (-170, 290), (-175, 340)], tunic, skin)
    d.path([("M", -105, 180), ("L", 105, 180), ("L", 150, 420), ("C", 60, 440, -60, 440, -150, 420), ("Z",)], tunic)
    d.rect(-132, 320, 264, 44, 8, c.get("trim", W))
    d.rect(-30, 314, 60, 56, 10, W)
    d.line((-60, 183), (0, 250), (60, 183), w=MED, t=0)
    # round shield
    d.circle(-215, 360, 112, c.get("shield", W))
    d.circle(-215, 360, 84, W, MED)
    heart(d, -215, 362, 48, fill=c.get("trim", W))
    head_base(d, skin, "shine", "smile", c.get("iris"))
    d.path([("M", -215, 30), ("C", -235, -60, -225, -130, -200, -170), ("L", -255, -240), ("C", -200, -240, -170, -230, -140, -215),
            ("L", -130, -330), ("C", -90, -305, -60, -275, -45, -250), ("L", 30, -360), ("C", 55, -320, 70, -285, 75, -250),
            ("L", 175, -315), ("C", 175, -280, 170, -240, 160, -215), ("L", 265, -215), ("C", 235, -190, 220, -170, 205, -150),
            ("C", 235, -90, 230, -30, 215, 30), ("C", 230, -10, 160, -20, 190, -90), ("C", 130, -40, 90, -60, 100, -120),
            ("C", 60, -50, 10, -40, -20, -110), ("C", -40, -50, -90, -30, -130, -40), ("C", -135, -60, -150, -70, -150, -85),
            ("C", -170, -30, -180, 10, -215, 30), ("Z",)], hair)
    d.tube([(-200, -105), (0, -140), (200, -105)], 30, c.get("trim", W))
    d.poly([(0, -172), (30, -140), (0, -108), (-30, -140)], W, MED)


def page_warrior(d):
    place(d, warrior, 500, 540)
    d.smooth([(20, 1130), (200, 1095), (500, 1120), (800, 1095), (980, 1130), (990, 1200), (500, 1215), (10, 1200)])
    # mountains and flag
    d.line((20, 800), (130, 620), (200, 720), w=BOLD, t=0)
    d.line((90, 685), (130, 705), (160, 670), w=MED, t=0)
    d.line((790, 720), (880, 560), (985, 760), w=BOLD, t=0)
    d.line((845, 625), (880, 645), (915, 620), w=MED, t=0)
    d.line((100, 130), (100, 420), w=BOLD)
    d.path([("M", 100, 140), ("C", 170, 110, 220, 190, 300, 150), ("L", 300, 260), ("C", 220, 300, 170, 220, 100, 250), ("Z",)])
    star(d, 195, 200, 30)
    cloud(d, 780, 160, 220)
    for x in (180, 330, 690, 840):
        d.smooth([(x - 45, 1165), (x - 15, 1140), (x + 35, 1148), (x + 45, 1175), (x - 20, 1185)], w=MED)
    sparkle(d, 910, 340, 34)


@inked
def fairy(d, c={}):
    skin, hair, dress, wing = c.get("skin", W), c.get("hair", W), c.get("dress", W), c.get("wing", W)
    for s in (-1, 1):
        d.smooth([(s * 70, 220), (s * 220, 0), (s * 420, -90), (s * 450, 100), (s * 300, 250)], wing)
        d.smooth([(s * 75, 265), (s * 280, 280), (s * 370, 420), (s * 280, 500), (s * 140, 420)], wing)
        d.ellipse(s * 340, 60, 40, 62, W, MED, rot=s * 35)
        d.circle(s * 270, 390, 30, W, MED)
    for s, pts in ((-1, [(-40, 380), (-90, 480), (-175, 520)]), (1, [(40, 380), (60, 500), (20, 580)])):
        d.tube(pts, 50, skin)
        shoe(d, pts[-1][0] - 5 * s, pts[-1][1] + 12, 50, -1, c.get("shoe", W))
    chibi_arm(d, [(-80, 225), (-170, 215), (-230, 130)], skin, skin, 44)
    chibi_arm(d, [(80, 225), (170, 300), (250, 290)], skin, skin, 44)
    d.path([("M", -85, 180), ("L", 85, 180), ("C", 90, 260, 120, 300, 190, 380), ("L", 115, 370), ("L", 90, 445),
            ("L", 40, 385), ("L", 0, 455), ("L", -40, 385), ("L", -90, 445), ("L", -115, 370), ("L", -190, 380),
            ("C", -120, 300, -90, 260, -85, 180), ("Z",)], dress)
    flower(d, 0, 250, 36, fill=c.get("trim", W))
    head_base(d, skin, "happy", "open", c.get("iris"))
    d.circle(0, -285, 92, hair)
    d.arc(0, -285, 58, 58, 200, 330, MED)
    bob_fringe(d, hair)
    for x, y in ((-110, -205), (0, -228), (110, -205)):
        flower(d, x, y, 38, fill=c.get("trim", W))


def page_fairy(d):
    place(d, fairy, 500, 430)
    # big daisy perch and toadstools
    d.tube([(500, 1190), (480, 1270), (500, 1350)], 30)
    leaf(d, 490, 1290, 220, 70, -18)
    leaf(d, 490, 1305, 200, 65, 198)
    for a in sorted(range(0, 360, 36), key=lambda a: math.sin(math.radians(a))):
        x, y = 170 * math.cos(math.radians(a)), 55 * math.sin(math.radians(a))
        d.ellipse(500 + x, 1165 + y, 80, 34, rot=math.degrees(math.atan2(y * 2, x)))
    d.ellipse(500, 1158, 125, 42)
    for x, y, r in ((90, 170, 30), (900, 150, 38), (170, 80, 20), (330, 1010, 26), (860, 820, 30), (110, 760, 36)):
        sparkle(d, x, y, r)
    for x, y in ((140, 1180), (870, 1150)):
        flower(d, x, y, 55, stem=130)


@inked
def student(d, c={}):
    skin, hair, top, skirt = (c.get(k, W) for k in ("skin", "hair", "top", "skirt"))
    d.smooth([(-60, -240), (170, -200), (250, -40), (235, 150), (290, 260), (190, 270), (130, 150), (-130, 150),
              (-190, 270), (-290, 260), (-235, 150), (-250, -40), (-170, -200)], hair)
    for s in (-1, 1):
        d.tube([(s * 55, 380), (s * 70, 520)], 56, c.get("sock", W))
        d.line((s * 40, 440), (s * 96, 434), w=MED)
        shoe(d, s * 82, 536, 58, s, c.get("shoe", W))
    d.path([("M", -105, 310), ("L", 105, 310), ("L", 165, 425), ("C", 60, 450, -60, 450, -165, 425), ("Z",)], skirt)
    for x in (-60, 0, 60):
        d.line((x * .8, 315), (x * 1.45, 437), w=MED)
    d.path([("M", -105, 180), ("L", 105, 180), ("L", 110, 325), ("L", -110, 325), ("Z",)], top)
    d.poly([(-75, 180), (0, 265), (75, 180)], W)
    for s in (-1, 1):
        d.poly([(0, 228), (s * 50, 210), (s * 50, 262)], c.get("trim", W))
    d.circle(0, 232, 16, c.get("trim", W), MED)
    # arm holding spell book
    chibi_arm(d, [(-90, 215), (-160, 300), (-90, 340)], top, skin)
    with d.at(-95, 320, rot=-10):
        d.rect(-85, -85, 170, 190, 12, c.get("book", W))
        d.line((-55, -85), (-55, 105), w=MED)
        star(d, 18, 5, 42)
    hand(d, -40, 370, 34, 20, skin)
    # wand
    d.tube([(240, 215), (330, 60)], 18, c.get("trim", W))
    chibi_arm(d, [(90, 215), (180, 275), (250, 195)], top, skin)
    head_base(d, skin, "shine", "open", c.get("iris"))
    bob_fringe(d, hair)
    # floppy pointed hat
    d.path([("M", -170, -175), ("C", -100, -260, -80, -380, 40, -430), ("C", 130, -465, 230, -420, 250, -330),
            ("C", 190, -365, 130, -370, 100, -320), ("C", 130, -270, 150, -220, 170, -175), ("Z",)], c.get("hat", W))
    d.path([("M", -285, -130), ("C", -270, -210, 270, -210, 285, -130), ("C", 180, -175, -180, -175, -285, -130), ("Z",)], c.get("hat", W))
    d.tube([(-155, -200), (0, -222), (155, -200)], 30, c.get("trim", W))
    star(d, 40, -300, 45, 10, c.get("trim", W))
    d.circle(252, -318, 30, c.get("trim", W))


def page_student(d):
    place(d, student, 480, 520)
    star(d, 850, 505, 48, 10)
    for x, y, r in ((900, 410, 26), (770, 420, 20), (930, 580, 22)):
        sparkle(d, x, y, r)
    ground(d, 1105, 20, 980)
    # stack of books, inkpot, floating candles
    for i, (x, w) in enumerate(((70, 250), (95, 210), (80, 230))):
        d.rect(x, 1210 - i * 55, w, 55, 8)
        d.line((x + 25, 1228 - i * 55), (x + w - 12, 1228 - i * 55), w=FINE)
    d.smooth([(760, 1180), (800, 1140), (880, 1140), (920, 1180), (900, 1260), (780, 1260)], t=.7)
    d.rect(805, 1105, 70, 45, 8)
    d.line((840, 1105), (905, 975), w=MED)
    leaf(d, 862, 1060, 140, 36, -62)
    for x, y in ((130, 250), (260, 120), (840, 180)):
        d.rect(x - 22, y, 44, 110, 14)
        d.path([("M", x, y - 70), ("C", x + 35, y - 30, x + 25, y - 8, x, y - 8), ("C", x - 25, y - 8, x - 35, y - 30, x, y - 70), ("Z",)])
    d.circle(150, 700, 62)
    d.arc(150, 700, 40, 40, 190, 260, MED)
    d.poly([(100, 810), (200, 810), (180, 755), (120, 755)])


@inked
def pet(d, c={}):
    """'Puffle': original round companion with leaf-tip ears, wings and a swirl tail."""
    body, wing, tip = c.get("body", W), c.get("wing", W), c.get("trim", W)
    d.tube([(130, 140), (290, 130), (330, 10), (270, -50), (220, -10), (250, 40)], 56, body)
    for s in (-1, 1):
        d.smooth([(s * 150, 20), (s * 270, -90), (s * 400, -80), (s * 360, -10), (s * 410, 50), (s * 330, 60), (s * 340, 120), (s * 190, 110)], wing)
        d.path([("M", s * 70, -170), ("C", s * 90, -320, s * 230, -420, s * 320, -400), ("C", s * 310, -290, s * 260, -180, s * 180, -110), ("Z",)], body)
        d.path([("M", s * 120, -185), ("C", s * 140, -270, s * 200, -330, s * 270, -355), ("C", s * 260, -280, s * 220, -215, s * 170, -160), ("Z",)], tip, MED)
        d.ellipse(s * 110, 215, 75, 48, body)
        for k in (-22, 22):
            d.line((s * 110 + k, 232), (s * 110 + k, 260), w=MED)
    d.smooth([(-60, -200), (0, -235), (60, -200), (190, -120), (215, 50), (150, 190), (0, 225), (-150, 190), (-215, 50), (-190, -120)], body)
    d.ellipse(0, 158, 100, 55, c.get("belly", W), MED)
    for s in (-1, 1):
        big_eye(d, s * 90, -40, 46, "shine", c.get("iris"))
        d.ellipse(s * 150, 45, 34, 20, c.get("cheek", body), FINE)
        d.line((s * 165, 10), (s * 120, 5), w=FINE) if False else None
    d.ellipse(0, 18, 18, 12, BLACK, FINE)
    mouth(d, 0, 58, 42, "cat")
    star(d, 0, -150, 36, fill=tip)


def page_pet(d):
    place(d, pet, 480, 640, 1.05)
    d.smooth([(130, 960), (500, 915), (870, 960), (880, 1050), (500, 1090), (120, 1050)])
    for s in (-1, 1):
        d.circle(500 + s * 380, 1055, 30)
        d.line((500 + s * 380, 1085), (500 + s * 395, 1120), w=MED)
    d.line((200, 1000), (500, 972), (800, 1000), w=MED)
    # food bowl and toys
    d.path([("M", 90, 1140), ("L", 330, 1140), ("L", 300, 1240), ("L", 120, 1240), ("Z",)])
    for x in (140, 210, 280):
        d.circle(x, 1120, 36)
    d.ellipse(210, 1190, 40, 26, W, MED)
    d.circle(790, 1175, 80)
    d.curve((715, 1150), (760, 1190), (840, 1200), (862, 1140), w=MED)
    d.curve((760, 1100), (810, 1130), (830, 1200), (815, 1250), w=MED)
    moon_x = 850
    d.path([("M", moon_x, 130), ("C", moon_x + 110, 160, moon_x + 100, 330, moon_x - 40, 330),
            ("C", moon_x + 20, 280, moon_x + 40, 190, moon_x, 130), ("Z",)])
    for x, y, r in ((120, 190, 44), (260, 90, 26), (640, 130, 30), (90, 560, 24), (920, 600, 34)):
        star(d, x, y, r, 10)


def page_friends(d):
    from cast import kid
    d.rect(140, 660, 280, 190, 60)
    d.rect(590, 660, 280, 190, 60)
    with d.at(280, 560, s=.66):
        kid(d, "curls", "tee", "wave_l")
    with d.at(730, 560, s=.66):
        kid(d, "long", "dress", "wave", "happy")
    with d.at(505, 1010, s=.36):
        pet(d)
    # signpost, hills, path
    ground(d, 945, 20, 370, h=8)
    ground(d, 945, 640, 990, h=8)
    d.curve((370, 940), (300, 1060), (240, 1180), (150, 1290), w=BOLD)
    d.curve((640, 940), (690, 1060), (780, 1180), (870, 1290), w=BOLD)
    d.rect(478, 110, 36, 290, 6)
    d.poly([(380, 110), (600, 110), (660, 160), (600, 210), (380, 210)])
    heart(d, 495, 160, 30)
    sun(d, 150, 130, 60)
    cloud(d, 830, 190, 240)
    for x in (80, 170, 830, 930):
        flower(d, x, 1030 + (x % 4) * 15, 40, stem=80)
    for x in (110, 900):
        d.circle(x, 1210, 50)
        d.circle(x, 1210, 20, W, MED)


PAGES = [("Cute Chibi Girl", page_girl), ("Cute Chibi Boy", page_boy), ("Magical Princess", page_princess),
         ("Little Fantasy Warrior", page_warrior), ("Cute Fairy", page_fairy), ("Magical School Student", page_student),
         ("Puffle the Pet Companion", page_pet), ("Best-Friends Adventure", page_friends)]
