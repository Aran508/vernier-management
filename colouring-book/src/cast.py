"""Supporting characters used only in group scenes, so no earlier art is repeated.

Every figure is centred on its head at (0, 0) with feet near y = 500.
"""
from lib import inked, WHITE, BLACK, BOLD, MED, FINE
from parts import *
from pages_chars import big_eye, head_base, bob_fringe, fringe, legs, chibi_arm

W = WHITE

POSES = {
    "down": ([(-90, 225), (-180, 290), (-215, 360)], [(90, 225), (180, 290), (215, 360)]),
    "up": ([(-90, 225), (-210, 210), (-260, 90)], [(90, 225), (210, 210), (260, 90)]),
    "wave": ([(-90, 225), (-185, 290), (-215, 360)], [(90, 225), (200, 240), (270, 130)]),
    "wave_l": ([(-90, 225), (-200, 240), (-270, 130)], [(90, 225), (185, 290), (215, 360)]),
    "reach": ([(-90, 225), (-200, 280), (-270, 270)], [(90, 225), (200, 280), (270, 270)]),
}


@inked
def kid(d, hair="buns", outfit="overalls", pose="down", eyes="shine", m="open"):
    if hair == "buns":
        for s in (-1, 1):
            d.circle(s * 165, -180, 85)
            d.arc(s * 165, -180, 50, 50, 200, 320, MED)
    if hair == "long":
        d.smooth([(-60, -240), (170, -200), (250, -20), (230, 200), (300, 300), (130, 290), (-130, 290), (-300, 300),
                  (-230, 200), (-250, -20), (-170, -200)])
    legs(d, W, W)
    a, b = POSES[pose]
    chibi_arm(d, a, W, W)
    chibi_arm(d, b, W, W)
    d.path([("M", -105, 180), ("L", 105, 180), ("L", 135, 400), ("C", 60, 425, -60, 425, -135, 400), ("Z",)])
    if outfit == "overalls":
        d.rect(-85, 275, 170, 130, 20)
        for s in (-1, 1):
            d.line((s * 75, 180), (s * 62, 280), w=BOLD)
            d.circle(s * 58, 297, 13, W, MED)
        d.rect(-40, 325, 80, 55, 14, W, MED)
    elif outfit == "dress":
        d.path([("M", -115, 300), ("L", 115, 300), ("L", 185, 430), ("C", 60, 465, -60, 465, -185, 430), ("Z",)])
        d.rect(-118, 285, 236, 34, 16)
        for x in (-90, 0, 90):
            flower(d, x, 380, 24)
    else:
        for y in (245, 300, 355):
            d.line((-118 - (y - 245) * .1, y), (0, y + 14), (118 + (y - 245) * .1, y), w=MED)
    head_base(d, W, eyes, m)
    if hair in ("buns", "long"):
        bob_fringe(d, W)
    elif hair == "curls":
        for x, y, r in ((-200, -40, 62), (200, -40, 62), (-180, -130, 68), (180, -130, 68), (-100, -200, 75), (100, -200, 75),
                        (0, -215, 80), (-90, -115, 52), (15, -130, 55), (110, -112, 50)):
            d.circle(x, y, r)
    else:
        fringe(d, W, [(180, -60, 140, -60, 130, -110), (90, -60, 60, -50, 40, -100), (10, -55, -30, -50, -55, -105),
                      (-80, -60, -120, -50, -140, -90), (-170, -50, -200, -10, -215, 30)])
    if hair == "long":
        d.tube([(-200, -110), (0, -165), (200, -110)], 34)
        heart(d, 120, -140, 40, 14)


@inked
def critter(d, kind, pose="down", eyes="shine", m="smile"):
    if kind == "mouse":
        d.tube([(90, 330), (240, 380), (310, 270), (260, 210)], 24)
        for s in (-1, 1):
            d.circle(s * 190, -150, 125)
            d.circle(s * 190, -150, 75, W, MED)
    elif kind == "koala":
        for s in (-1, 1):
            d.smooth([(s * 120, -170), (s * 230, -220), (s * 320, -140), (s * 320, -30), (s * 230, 20), (s * 150, -20)], t=1.2)
            d.circle(s * 240, -100, 55, W, MED)
    elif kind == "piglet":
        d.curve((130, 340), (300, 330), (260, 210), (220, 270), w=BOLD)
        for s in (-1, 1):
            d.path([("M", s * 60, -170), ("C", s * 110, -300, s * 200, -300, s * 250, -270), ("C", s * 240, -180, s * 200, -120, s * 160, -100), ("Z",)])
    elif kind == "hedgehog":
        pts = []
        for i in range(25):
            a = 150 + i * 10
            pts.append(polar(0, 10, 330 if i % 2 else 255, a))
        d.poly(pts + [(230, 160), (-230, 160)])
    elif kind == "frog":
        for s in (-1, 1):
            d.circle(s * 110, -175, 92)
    for s in (-1, 1):
        d.tube([(s * 65, 290), (s * 85, 420)], 80)
        d.ellipse(s * 110, 440, 80, 46)
        for k in (-22, 22):
            d.line((s * 110 + k, 455), (s * 110 + k, 484), w=MED)
    a, b = POSES[pose]
    d.tube([(a[0][0], 190), a[1], a[2]], 62)
    d.circle(*a[2], 40)
    d.tube([(b[0][0], 190), b[1], b[2]], 62)
    d.circle(*b[2], 40)
    d.ellipse(0, 250, 145, 140)
    d.ellipse(0, 275, 85, 85, W, MED)
    d.ellipse(0, 0, 225, 185)
    if kind == "frog":
        for s in (-1, 1):
            d.circle(s * 110, -175, 62, W, MED)
            eye(d, s * 110, -170, 30, eyes if eyes != "shine" else "shine")
            d.ellipse(s * 140, 20, 34, 21, W, FINE)
        d.path([("M", -110, 40), ("C", -80, 140, 80, 140, 110, 40), ("Z",)])
        d.curve((-55, 105), (-25, 75), (25, 75), (55, 105), w=MED)
        return
    if kind == "hedgehog":
        d.path([("M", -215, -30), ("C", -180, -170, -60, -150, 0, -90), ("C", 60, -150, 180, -170, 215, -30)], None, BOLD)
    for s in (-1, 1):
        if eyes == "shine":
            big_eye(d, s * 90, -25, 32)
        else:
            eye(d, s * 90, -20, 34, eyes)
        d.ellipse(s * 150, 55, 32, 19, W, FINE)
    if kind == "piglet":
        d.ellipse(0, 45, 66, 46)
        for s in (-1, 1):
            d.ellipse(s * 22, 45, 9, 15, BLACK, FINE)
        mouth(d, 0, 120, 30, m)
    elif kind == "koala":
        d.ellipse(0, 40, 42, 62, BLACK, FINE)
        d.ellipse(-12, 14, 10, 16, WHITE, 0)
        mouth(d, 0, 132, 28, m)
    else:
        d.ellipse(0, 35, 26, 19, BLACK, FINE)
        mouth(d, 0, 90, 34, m)
        if kind == "mouse":
            for s in (-1, 1):
                for dy in (0, 28):
                    d.line((s * 160, 80 + dy), (s * 260, 66 + dy * 1.7), w=FINE)


def veg_limbs(d, y, wd, up=True):
    for s in (-1, 1):
        leg(d, s * 40, y, s * 75, y + 110, side=s, width=22, s=34)
    for s in (-1, 1):
        lift = -90 if (up and s > 0) else 70
        arm(d, [(s * wd, 30), (s * (wd + 70), 40), (s * (wd + 100), lift)], 22, 27)


@inked
def peapod(d):
    veg_limbs(d, 170, 110)
    d.smooth([(-20, -310), (110, -230), (150, -20), (110, 190), (20, 260), (-110, 190), (-150, -20), (-120, -220)])
    for y, r in ((-190, 72), (-55, 92), (125, 82)):
        d.circle(0, y, r)
        face(d, 0, y - r * .1, r * .72, "shine" if y == -55 else "happy", "smile")
    d.tube([(-18, -308), (-10, -360), (40, -385)], 24)
    d.path([("M", -60, -290), ("C", -30, -250, 20, -280, 40, -310), ("C", 0, -330, -40, -325, -60, -290), ("Z",)])


@inked
def eggplant(d):
    veg_limbs(d, 200, 150, False)
    d.path([("M", -30, -230), ("C", 70, -260, 90, -110, 140, -20), ("C", 230, 130, 140, 270, 0, 270), ("C", -150, 270, -220, 130, -140, 0),
            ("C", -90, -90, -110, -200, -30, -230), ("Z",)])
    d.tube([(0, -230), (5, -300), (60, -330)], 30)
    d.smooth([(-105, -180), (-40, -255), (20, -260), (80, -215), (85, -150), (30, -185), (10, -120), (-25, -190), (-70, -140)], t=.5)
    d.arc(0, 80, 120, 140, 110, 160, MED)
    face(d, 0, 50, 115, "happy", "open")


@inked
def pepper(d):
    veg_limbs(d, 170, 170)
    d.smooth([(0, -170), (130, -210), (200, -90), (180, 90), (120, 220), (40, 195), (-40, 195), (-120, 220), (-180, 90), (-200, -90), (-130, -210)])
    for s in (-1, 1):
        d.curve((s * 60, -165), (s * 130, -110), (s * 140, 60), (s * 90, 165), w=FINE)
    d.tube([(0, -170), (10, -240), (60, -270)], 44)
    face(d, 0, 0, 120, "shine", "tongue")


@inked
def onion(d):
    veg_limbs(d, 180, 165, False)
    for a in (-112, -90, -68):
        leaf(d, 0, -180, 190, 26, a)
    d.path([("M", 0, -210), ("C", 30, -140, 200, -110, 200, 50), ("C", 200, 180, 90, 225, 0, 225), ("C", -90, 225, -200, 180, -200, 50),
            ("C", -200, -110, -30, -140, 0, -210), ("Z",)])
    for s in (-1, 1):
        d.curve((0, -200), (s * 110, -90), (s * 160, 60), (s * 90, 214), w=FINE)
    d.ellipse(0, 40, 118, 92, WHITE, 0)
    face(d, 0, 20, 115, "wink", "open")
    for dx in (-30, 0, 30):
        d.curve((dx, 225), (dx, 250), (dx * 1.5, 250), (dx * 1.8, 268), w=FINE)


@inked
def radish(d):
    for a, ln in ((-130, 190), (-90, 230), (-50, 190)):
        leaf(d, 0, -110, ln, ln * .25, a)
    veg_limbs(d, 130, 130)
    d.path([("M", 0, -140), ("C", 110, -140, 175, -70, 170, 20), ("C", 165, 120, 60, 150, 15, 180), ("L", 0, 240), ("L", -15, 180),
            ("C", -60, 150, -165, 120, -170, 20), ("C", -175, -70, -110, -140, 0, -140), ("Z",)])
    face(d, 0, -10, 115, "happy", "smile")
