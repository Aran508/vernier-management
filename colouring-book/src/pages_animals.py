"""Category 4: Adorable Animals."""
import math
from lib import inked, Drawing, WHITE, BLACK, BOLD, MED, FINE
from parts import *
from pages_chars import big_eye

W = WHITE


def paw(d, x, y, rx, ry, fill=W, pads=True):
    d.ellipse(x, y, rx, ry, fill)
    if pads:
        for k in (-.4, 0, .4):
            d.line((x + rx * k, y + ry * .35), (x + rx * k * 1.05, y + ry * .92), w=MED)


@inked
def puppy(d, c={}):
    body, ear, belly = c.get("body", W), c.get("ear", W), c.get("belly", W)
    d.tube([(150, 250), (270, 210), (290, 90)], 55, body)
    d.path([("M", -140, 50), ("C", -230, 150, -230, 340, -150, 370), ("L", 150, 370), ("C", 230, 340, 230, 150, 140, 50), ("Z",)], body)
    for s in (-1, 1):
        d.ellipse(s * 185, 320, 95, 75, body)
        d.tube([(s * 62, 190), (s * 66, 350)], 80, body)
        paw(d, s * 72, 370, 58, 40, body)
    d.ellipse(0, 150, 62, 85, belly, MED)
    d.ellipse(0, -110, 235, 205, body)
    d.ellipse(95, -135, 80, 92, c.get("patch", body), MED, rot=12)
    d.ellipse(0, -35, 115, 88, belly)
    for s in (-1, 1):
        big_eye(d, s * 92, -135, 34, "shine", c.get("iris"))
        d.ellipse(s * 172, -55, 30, 18, c.get("cheek", body), FINE)
        d.smooth([(s * 140, -285), (s * 250, -285), (s * 340, -130), (s * 320, 30), (s * 255, 50), (s * 215, -90), (s * 170, -200)], ear)
        for k in (0, 1, 2):
            d.circle(s * (48 + k * 16), -20 + (k % 2) * 18, 4, BLACK, FINE)
    d.ellipse(0, -75, 42, 30, BLACK, FINE)
    d.ellipse(-12, -84, 10, 6, W, 0)
    mouth(d, 0, -20, 40, "tongue")
    d.arc(0, 45, 135, 40, 15, 165, BOLD)
    d.circle(0, 100, 32, c.get("trim", W))


def page_puppy(d):
    with d.at(480, 660):
        puppy(d)
    ground(d, 1070, 20, 980, tufts=(120, 870))
    # bone, ball, kennel
    with d.at(230, 1190, rot=-12):
        d.rect(-100, -28, 200, 56, 0)
        for s in (-1, 1):
            d.circle(s * 105, -30, 36)
            d.circle(s * 105, 30, 36)
        d.rect(-112, -25, 224, 50, 0, W, 0)
    d.circle(780, 1190, 70)
    d.curve((715, 1165), (760, 1190), (800, 1190), (848, 1165), w=MED)
    d.curve((715, 1215), (760, 1190), (800, 1190), (848, 1215), w=MED)
    heart(d, 180, 250, 55, -15)
    heart(d, 300, 150, 30, 10)
    butterfly(d, 830, 220, 75, 15)
    for x in (90, 910):
        flower(d, x, 960, 45, stem=90)


def page_kitten(d):
    # crescent-moon window, cushion and a curled sleeping kitten
    d.rect(170, 40, 660, 480, 30)
    d.rect(200, 70, 600, 420, 16, W, MED)
    d.line((500, 70), (500, 490), w=MED)
    d.line((200, 280), (800, 280), w=MED)
    d.path([("M", 330, 105), ("C", 420, 120, 420, 250, 300, 255), ("C", 355, 210, 370, 160, 330, 105), ("Z",)])
    for x, y, r in ((620, 150, 34), (720, 220, 22), (640, 380, 26), (300, 390, 30)):
        star(d, x, y, r)
    d.rect(140, 505, 720, 45, 16)
    for s in (-1, 1):
        d.path([("M", 500 + s * 370, 40), ("C", 500 + s * 360, 250, 500 + s * 300, 330, 500 + s * 330, 505),
                ("L", 500 + s * 440, 505), ("L", 500 + s * 440, 40), ("Z",)])
        d.line((500 + s * 392, 70), (500 + s * 385, 300), w=MED)
    d.smooth([(70, 1000), (500, 940), (930, 1000), (950, 1180), (500, 1250), (50, 1180)])
    d.curve((100, 1060), (300, 1160), (700, 1160), (900, 1060), w=MED)
    # body
    d.smooth([(230, 860), (400, 700), (650, 660), (830, 780), (850, 960), (680, 1060), (380, 1060), (240, 990)])
    for x, y in ((540, 675), (630, 672), (720, 700)):
        d.line((x, y), (x + 8, y + 45), (x + 2, y + 80), w=MED)
    d.ellipse(730, 960, 105, 90)
    d.tube([(830, 970), (760, 1080), (560, 1095), (420, 1060)], 80)
    d.line((470, 1035), (480, 1110), w=MED)
    d.line((540, 1055), (545, 1135), w=MED)
    # head
    for s in (-1, 1):
        d.path([("M", 330 + s * 60, 720), ("C", 330 + s * 100, 640, 330 + s * 160, 600, 330 + s * 190, 615),
                ("C", 330 + s * 205, 700, 330 + s * 190, 760, 330 + s * 170, 810), ("Z",)])
        d.path([("M", 330 + s * 100, 725), ("C", 330 + s * 125, 680, 330 + s * 150, 655, 330 + s * 170, 655),
                ("C", 330 + s * 178, 700, 330 + s * 170, 730, 330 + s * 160, 760), ("Z",)], W, MED)
    d.ellipse(330, 850, 200, 170)
    for x in (285, 330, 375):
        d.line((x, 690), (x, 730), w=MED)
    for s in (-1, 1):
        eye(d, 330 + s * 80, 845, 36, "sleep")
        d.ellipse(330 + s * 125, 900, 30, 17, W, FINE)
        for dy in (0, 30):
            d.line((330 + s * 160, 890 + dy), (330 + s * 240, 880 + dy * 1.6), w=FINE)
    d.path([("M", 312, 885), ("L", 348, 885), ("L", 330, 903), ("Z",)], BLACK, FINE)
    mouth(d, 330, 925, 34, "cat")
    for x in (250, 420):
        paw(d, x, 1015, 62, 40)
    # Zs and yarn
    for x, y, s in ((760, 640, 22), (840, 600, 30)):
        d.line((x - s, y - s), (x + s, y - s), (x - s, y + s), (x + s, y + s), w=BOLD, t=0)
    d.circle(870, 1270, 75)
    for k in (-40, -10, 20, 50):
        d.arc(870 + k, 1270, 40, 66, 110, 250, FINE)
    d.line((800, 1290), (700, 1320), (560, 1290), (430, 1320), (300, 1295), w=MED)


@inked
def panda(d, c={}):
    dark, light = c.get("dark", W), c.get("body", W)
    for s in (-1, 1):
        d.circle(s * 180, -270, 78, dark)
        d.circle(s * 180, -270, 40, dark, MED)
    d.ellipse(0, 150, 200, 215, light)
    for s in (-1, 1):
        d.ellipse(s * 170, 300, 105, 90, dark)
        d.ellipse(s * 180, 320, 48, 42, light, MED)
        for dx, dy in ((-42, -42), (0, -55), (42, -42)):
            d.circle(s * 180 + dx, 320 + dy, 14, light, MED)
    d.ellipse(0, -100, 245, 205, light)
    for s in (-1, 1):
        d.ellipse(s * 105, -100, 68, 85, dark, BOLD, rot=s * 35)
        big_eye(d, s * 98, -100, 30)
        d.ellipse(s * 175, -5, 32, 19, c.get("cheek", light), FINE)
    d.ellipse(0, -30, 32, 22, BLACK, FINE)
    mouth(d, 0, 22, 38, "open")
    d.arc(0, 40, 175, 80, 10, 170, MED)


def page_panda(d):
    for x, top in ((110, 90), (890, 60)):
        for y in range(top, 1000, 160):
            d.rect(x - 30, y, 60, 156, 12)
            d.line((x - 38, y + 156), (x + 38, y + 156), w=BOLD)
        for k in (165, 485):
            leaf(d, x, top + k, 130, 34, -35 if x < 500 else -145)
    with d.at(500, 660):
        panda(d)
        d.tube([(-80, 270), (90, -10)], 44)
        d.line((-20, 165), (20, 190), w=MED)
        d.line((35, 75), (72, 98), w=MED)
        leaf(d, 80, 10, 130, 36, -50)
        leaf(d, 45, 65, 110, 30, -5)
        d.tube([(-185, 75), (-150, 185), (-55, 205)], 100, W)
        d.ellipse(-40, 200, 62, 55)
        d.tube([(185, 75), (165, 150), (75, 120)], 100, W)
        d.ellipse(62, 112, 62, 55)
        for x, y in ((-40, 200), (62, 112)):
            for k in (-18, 12):
                d.arc(x + k, y + 25, 14, 18, 200, 340, MED)
    ground(d, 1100, 20, 980, tufts=(130, 330, 700, 880))
    flower(d, 500, 1200, 48)
    butterfly(d, 350, 190, 60, -12)
    cloud(d, 610, 160, 190)


@inked
def bunny(d, c={}):
    body, inner, dress = c.get("body", W), c.get("inner", W), c.get("dress", W)
    for s, a in ((-1, -12), (1, 16)):
        with d.at(s * 80, -230, rot=a):
            d.ellipse(0, -170, 72, 210, body)
            d.ellipse(0, -165, 36, 155, inner, MED)
    for s in (-1, 1):
        d.tube([(s * 55, 230), (s * 85, 330)], 78, body)
        paw(d, s * 110, 355, 90, 48, body)
    d.path([("M", -100, 60), ("L", 100, 60), ("C", 150, 160, 210, 220, 200, 290), ("C", 80, 330, -80, 330, -200, 290),
            ("C", -210, 220, -150, 160, -100, 60), ("Z",)], dress)
    for x, y in ((-110, 240), (0, 265), (110, 240)):
        flower(d, x, y, 30)
    for s in (-1, 1):
        d.tube([(s * 90, 110), (s * 170, 130), (s * 190, 40)], 66, body)
    d.ellipse(0, -110, 210, 180, body)
    for s in (-1, 1):
        big_eye(d, s * 85, -125, 36, "shine", c.get("iris"))
        d.ellipse(s * 145, -55, 30, 18, c.get("cheek", body), FINE)
        for dy in (0, 26):
            d.line((s * 165, -40 + dy), (s * 245, -48 + dy * 1.6), w=FINE)
    d.path([("M", -20, -62), ("L", 20, -62), ("L", 0, -42), ("Z",)], c.get("nose", W), MED)
    mouth(d, 0, -20, 34, "cat")
    d.rect(-24, -10, 48, 38, 6, W, MED)
    d.line((0, -10), (0, 28), w=FINE)


def page_bunny(d):
    with d.at(500, 640):
        bunny(d)
    # carrot bouquet & eggs
    ground(d, 1060, 20, 980, tufts=(150, 850))
    with d.at(170, 940, rot=25):
        for a in (-120, -90, -60):
            leaf(d, 0, -90, 110, 24, a)
        d.path([("M", -45, -90), ("C", -20, -115, 20, -115, 45, -90), ("C", 35, 0, 15, 80, 0, 100), ("C", -15, 80, -35, 0, -45, -90), ("Z",)])
        d.line((-35, -40), (0, -32), w=MED)
        d.line((30, 10), (0, 16), w=MED)
    for x, y in ((230, 1170), (420, 1200), (610, 1180), (790, 1200)):
        d.path([("M", x, y - 85), ("C", x + 75, y - 70, x + 90, y + 60, x, y + 60), ("C", x - 90, y + 60, x - 75, y - 70, x, y - 85), ("Z",)])
        if x in (230, 610):
            d.line((x - 58, y), (x - 30, y - 22), (x, y), (x + 30, y - 22), (x + 58, y), w=MED, t=0)
        else:
            for dx, dy in ((-22, -25), (22, 5), (-18, 25)):
                d.circle(x + dx, y + dy, 14, W, MED)
    for x, y in ((150, 260), (860, 300)):
        flower(d, x, y, 55)
    butterfly(d, 850, 110, 62, 20)
    heart(d, 150, 110, 40, -15)


@inked
def elephant(d, c={}):
    body, ear = c.get("body", W), c.get("ear", W)
    d.tube([(190, 210), (270, 240), (290, 320)], 26, body)
    d.ellipse(0, 180, 215, 170, body)
    for s in (-1, 1):
        d.rect(s * 130 - 62, 250, 124, 150, 40, body)
        for k in (-32, 0, 32):
            d.arc(s * 130 + k, 400, 16, 20, 180, 360, MED)
    for s in (-1, 1):
        d.smooth([(s * 130, -230), (s * 300, -300), (s * 420, -180), (s * 410, 0), (s * 290, 80), (s * 150, 30)], body)
        d.smooth([(s * 200, -180), (s * 300, -230), (s * 365, -150), (s * 350, -30), (s * 270, 20), (s * 195, -20)], ear, MED)
    d.ellipse(0, -100, 215, 200, body)
    for s in (-1, 1):
        big_eye(d, s * 100, -120, 34, "shine", c.get("iris"))
        d.ellipse(s * 150, -35, 32, 19, c.get("cheek", body), FINE)
    d.tube([(0, -50), (10, 90), (110, 140), (240, 90), (300, -60), (315, -190)], 90, body)
    d.ellipse(316, -192, 45, 20, W, MED, rot=6)
    for y in (0, 45, 90):
        d.arc(3, y - 15, 42, 14, 25, 155, MED)
    d.arc(-105, 15, 38, 30, 20, 110, BOLD)
    for dx in (-30, 0, 30):
        d.curve((dx, -295), (dx * 1.2, -340), (dx * 2, -350), (dx * 2.4, -340), w=MED)


def page_elephant(d):
    with d.at(470, 650):
        elephant(d)
    # water spray and pond
    for x, y, r in ((785, 385, 24), (730, 320, 20), (850, 320, 20), (685, 385, 16), (900, 400, 18), (790, 260, 26)):
        d.path([("M", x, y - r * 1.7), ("C", x + r * 1.4, y, x + r, y + r, x, y + r), ("C", x - r, y + r, x - r * 1.4, y, x, y - r * 1.7), ("Z",)], W, MED)
    d.smooth([(60, 1120), (250, 1065), (500, 1090), (750, 1065), (940, 1130), (780, 1220), (500, 1200), (220, 1225)])
    for x, y in ((200, 1140), (760, 1150)):
        d.ellipse(x, y, 80, 26, W, MED)
        d.line((x, y), (x + 70, y - 12), w=FINE)
    flower(d, 500, 1140, 38)
    sun(d, 160, 150, 70)
    cloud(d, 480, 150, 240)
    for x in (90, 900):
        for dx, h in ((-30, 150), (25, 200)):
            d.tube([(x + dx, 1110), (x + dx * 1.3, 1110 - h)], 10)
            d.ellipse(x + dx * 1.3, 1110 - h - 35, 22, 55)
        leaf(d, x, 1110, 130, 22, -135)
        leaf(d, x, 1110, 130, 22, -45)


@inked
def dino(d, c={}):
    body, belly, spike = c.get("body", W), c.get("belly", W), c.get("trim", W)
    for x, y, a in ((40, -360, 5), (165, -320, 40), (235, -215, 70), (235, -90, 100), (190, 60, 50), (260, 150, 55), (340, 230, 45)):
        with d.at(x, y, rot=a):
            d.path([("M", -48, 25), ("C", -30, -20, -10, -55, 0, -60), ("C", 10, -55, 30, -20, 48, 25), ("Z",)], spike)
    d.path([("M", 60, 80), ("C", 250, 60, 320, 290, 470, 270), ("C", 420, 400, 240, 420, 80, 350), ("Z",)], body)
    d.ellipse(-10, 190, 185, 195, body)
    d.path([("M", -80, 80), ("C", -180, 160, -180, 340, -20, 370), ("C", 80, 340, 60, 140, -80, 80), ("Z",)], belly, MED)
    for y, a, b in ((160, -136, 20), (230, -148, 45), (300, -125, 38)):
        d.curve((a, y), (a + 50, y + 18), (b - 50, y + 18), (b, y), w=FINE)
    for x in (-130, 85):
        d.tube([(x, 290), (x - 5, 370)], 105, body)
        paw(d, x - 20, 385, 78, 42, body)
    d.tube([(-100, 100), (-200, 130), (-215, 75)], 48, body)
    d.tube([(75, 100), (10, 170), (-55, 160)], 48, body)
    d.smooth([(0, -340), (150, -300), (220, -170), (190, -40), (40, 40), (-120, 50), (-285, 20), (-330, -90), (-260, -170), (-150, -200), (-110, -310)], body)
    big_eye(d, -75, -200, 38, "shine", c.get("iris"))
    big_eye(d, 70, -205, 44, "shine", c.get("iris"))
    d.ellipse(105, -95, 40, 24, c.get("cheek", body), FINE)
    d.circle(-270, -105, 9, BLACK, FINE)
    d.circle(-220, -125, 9, BLACK, FINE)
    d.curve((-295, -45), (-210, 30), (-80, 0), (-20, -55), w=BOLD)
    d.poly([(-205, -12), (-185, 25), (-160, -5)], W, MED)


def page_dino(d):
    with d.at(490, 660):
        dino(d)
    ground(d, 1085, 20, 980, tufts=(140, 870))
    # volcano, ferns, hatching egg
    d.line((600, 260), (720, 90), (760, 90), (890, 300), w=BOLD, t=0)
    d.line((720, 90), (735, 140), (750, 110), (762, 92), w=MED, t=0)
    cloud(d, 790, 70, 120)
    for x, y in ((110, 940), (920, 920)):
        for a in (-150, -120, -90, -60, -30):
            leaf(d, x, y + 140, 170, 28, a)
    x, y = 270, 1200
    d.path([("M", x - 75, y - 20), ("C", x - 85, y + 90, x + 85, y + 90, x + 75, y - 20), ("L", x + 45, y + 5), ("L", x + 15, y - 30),
            ("L", x - 20, y + 5), ("L", x - 48, y - 28), ("Z",)])
    d.circle(x, y - 45, 48)
    face(d, x, y - 50, 38, "shine", "smile", cheeks=False)
    d.path([("M", x - 62, y - 80), ("C", x - 50, y - 160, x + 50, y - 160, x + 62, y - 80), ("L", x + 30, y - 95), ("L", x, y - 75), ("L", x - 30, y - 98), ("Z",)])
    for x in (580, 700, 840):
        d.ellipse(x, 1200, 22, 16, W, MED)
        for dx in (-22, 0, 22):
            d.circle(x + dx, 1170, 9, W, MED)
    sun(d, 160, 160, 65)


@inked
def fox(d, c={}):
    body, white, dark = c.get("body", W), c.get("belly", W), c.get("trim", W)
    d.smooth([(90, 310), (260, 330), (390, 220), (400, 40), (320, -80), (300, 40), (230, 150), (110, 210)], body)
    d.path([("M", 320, -80), ("C", 375, -40, 405, 30, 400, 100), ("L", 360, 75), ("L", 345, 125), ("L", 305, 85), ("L", 280, 100),
            ("C", 305, 40, 300, -20, 320, -80), ("Z",)], white)
    d.path([("M", -100, 40), ("C", -200, 140, -220, 320, -140, 370), ("L", 140, 370), ("C", 220, 320, 200, 140, 100, 40), ("Z",)], body)
    d.smooth([(-70, 60), (0, 50), (70, 60), (45, 150), (0, 230), (-45, 150)], white, MED)
    for s in (-1, 1):
        d.tube([(s * 60, 200), (s * 62, 360)], 66, body)
        paw(d, s * 68, 375, 52, 34, dark)
    for s in (-1, 1):
        d.path([("M", s * 70, -250), ("C", s * 130, -360, s * 210, -420, s * 255, -420), ("C", s * 270, -330, s * 250, -220, s * 220, -150), ("Z",)], body)
        d.path([("M", s * 130, -260), ("C", s * 165, -320, s * 205, -365, s * 232, -370), ("C", s * 235, -310, s * 222, -260, s * 205, -215), ("Z",)], dark, MED)
    d.path([("M", 0, -285), ("C", 140, -285, 230, -180, 235, -90), ("L", 305, -40), ("L", 225, -20), ("L", 250, 25),
            ("C", 170, 60, 80, 70, 0, 70), ("C", -80, 70, -170, 60, -250, 25), ("L", -225, -20), ("L", -305, -40), ("L", -235, -90),
            ("C", -230, -180, -140, -285, 0, -285), ("Z",)], body)
    d.path([("M", -300, -38), ("C", -170, -100, -70, -90, 0, -30), ("C", 70, -90, 170, -100, 300, -38), ("L", 225, -20), ("L", 248, 24),
            ("C", 170, 58, 80, 68, 0, 68), ("C", -80, 68, -170, 58, -248, 24), ("L", -225, -20), ("Z",)], white)
    for s in (-1, 1):
        big_eye(d, s * 100, -130, 36, "shine", c.get("iris"))
        d.ellipse(s * 165, -30, 30, 17, c.get("cheek", white), FINE)
    d.ellipse(0, -32, 34, 24, BLACK, FINE)
    mouth(d, 0, 20, 34, "open")


def page_fox(d):
    for x, h in ((110, 560), (900, 620), (220, 370)):
        pine(d, x, 900, h)
    with d.at(470, 700):
        fox(d)
    ground(d, 1105, 20, 980, tufts=(130, 850))
    for x, y, a in ((180, 190, 30), (330, 110, 130), (660, 100, 60), (830, 190, 150), (130, 1190, -20), (870, 1200, 200)):
        leaf(d, x, y, 100, 44, a)
    for x, y in ((390, 1200), (600, 1215)):
        d.path([("M", x - 45, y), ("C", x - 40, y + 80, x + 40, y + 80, x + 45, y), ("Z",)])
        d.path([("M", x - 58, y + 5), ("C", x - 60, y - 55, x + 60, y - 55, x + 58, y + 5), ("Z",)])
        d.line((x, y - 40), (x + 8, y - 68), w=BOLD)
        for dx in (-25, 0, 25):
            d.line((x + dx - 8, y - 28), (x + dx + 8, y - 5), w=FINE)
    butterfly(d, 500, 180, 52, 10)


def page_friendship(d):
    sun(d, 500, 130, 70)
    cloud(d, 180, 180, 220)
    cloud(d, 830, 200, 220)
    from cast import critter
    for kind, x, y, s, pose, e in (("koala", 280, 590, .56, "wave_l", "shine"), ("frog", 725, 610, .54, "up", "shine"),
                                   ("piglet", 165, 1000, .44, "down", "happy"), ("mouse", 505, 1000, .44, "reach", "shine"),
                                   ("hedgehog", 840, 1000, .42, "wave", "happy")):
        with d.at(x, y, s=s):
            critter(d, kind, pose, e, "open")
    ground(d, 1225, 20, 980, h=10)
    for x in (110, 330, 500, 670, 890):
        flower(d, x, 1290, 32)
    for x, y, r in ((500, 400, 36), (430, 500, 22), (575, 510, 22)):
        heart(d, x, y, r)


PAGES = [("Cute Puppy", page_puppy), ("Sleeping Kitten", page_kitten), ("Baby Panda", page_panda), ("Happy Bunny", page_bunny),
         ("Little Elephant", page_elephant), ("Baby Dinosaur", page_dino), ("Cute Fox", page_fox), ("Animal Friendship", page_friendship)]
