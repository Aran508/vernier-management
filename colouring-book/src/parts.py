"""Reusable original cartoon parts: faces, limbs, plants, sky, props."""
import math
from lib import WHITE, BLACK, BOLD, MED, FINE


def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return (cx + r * math.cos(a), cy + r * math.sin(a))


# ---------- faces ----------
def eye(d, x, y, r, style="shine"):
    if style == "shine":
        d.ellipse(x, y, r, r * 1.18, BLACK, FINE)
        d.circle(x - r * .3, y - r * .45, r * .42, WHITE, 0)
        d.circle(x + r * .38, y + r * .45, r * .2, WHITE, 0)
    elif style == "happy":
        d.arc(x, y + r * .4, r, r, 200, 340, BOLD)
    elif style == "sleep":
        d.arc(x, y - r * .3, r, r * .8, 20, 160, BOLD)


MOUTH = [WHITE]  # the cover sets a colour here


def mouth(d, x, y, s, style="smile"):
    if style == "smile":
        d.arc(x, y - s * .55, s, s, 40, 140, BOLD)
    elif style in ("open", "tongue"):
        d.path([("M", x - s, y - s * .2), ("C", x - s * .8, y + s * 1.2, x + s * .8, y + s * 1.2, x + s, y - s * .2),
                ("Z",)], MOUTH[0], BOLD)
        d.path([("M", x - s * .55, y + s * .62), ("C", x - s * .25, y + s * .2, x + s * .25, y + s * .2, x + s * .55, y + s * .62)],
               None, FINE)
        if style == "tongue":
            d.path([("M", x - s * .35, y + s * .75), ("C", x - s * .35, y + s * 1.5, x + s * .35, y + s * 1.5, x + s * .35, y + s * .75)],
                   WHITE, MED)
    elif style == "cat":
        d.arc(x - s * .42, y - s * .15, s * .42, s * .42, 0, 180, MED)
        d.arc(x + s * .42, y - s * .15, s * .42, s * .42, 0, 180, MED)
    elif style == "o":
        d.ellipse(x, y + s * .2, s * .38, s * .46, WHITE, MED)


def face(d, x, y, s, eyes="shine", m="smile", gap=1.0, cheeks=True, brows=False, cheek="white"):
    """s is roughly half the face width."""
    ex = s * .5 * gap
    for side in (-1, 1):
        if eyes == "wink":
            eye(d, x + side * ex, y, s * .17, "shine" if side < 0 else "happy")
        else:
            eye(d, x + side * ex, y, s * .17, eyes)
        if cheeks:
            d.ellipse(x + side * (ex + s * .25), y + s * .34, s * .15, s * .095, cheek, FINE)
        if brows:
            d.arc(x + side * ex, y - s * .16, s * .2, s * .14, 230, 310, MED)
    mouth(d, x, y + s * .38, s * .22, m)


# ---------- limbs ----------
def hand(d, x, y, r, ang=0, fill=WHITE):
    with d.at(x, y, rot=ang):
        d.ellipse(r * .2, -r * .75, r * .42, r * .55, fill, BOLD, rot=25)
        d.circle(0, 0, r, fill)


def arm(d, pts, width=26, r=28, fill=WHITE, hfill=None):
    d.tube(pts, width, fill)
    x, y = pts[-1]
    px, py = pts[-2]
    hand(d, x, y, r, math.degrees(math.atan2(y - py, x - px)) - 0, hfill or fill)


def shoe(d, x, y, s, side=1, fill=WHITE):
    with d.at(x, y, flip=side < 0):
        d.path([("M", -s * .7, s * .35), ("C", -s * .9, -s * .5, s * .1, -s * .6, s * .4, -s * .2),
                ("C", s * 1.3, -s * .15, s * 1.3, s * .45, s * .9, s * .5),
                ("L", -s * .45, s * .5), ("C", -s * .65, s * .5, -s * .7, s * .45, -s * .7, s * .35), ("Z",)], fill)
        d.line((-s * .55, s * .2), (s * .2, s * .28), (s * 1.02, s * .18), w=FINE)


def leg(d, x, y, fx, fy, width=28, s=42, side=1, fill=WHITE, sfill=None):
    d.tube([(x, y), ((x + fx) / 2 + side * 6, (y + fy) / 2), (fx, fy)], width, fill)
    shoe(d, fx + side * s * .2, fy + s * .25, s, side, sfill or fill)


# ---------- plants ----------
def leaf(d, x, y, ln, wd, ang, fill=WHITE):
    with d.at(x, y, rot=ang):
        d.path([("M", 0, 0), ("C", ln * .2, -wd, ln * .75, -wd * .8, ln, 0),
                ("C", ln * .75, wd * .8, ln * .2, wd, 0, 0), ("Z",)], fill)
        d.line((ln * .08, 0), (ln * .45, -wd * .08), (ln * .78, 0), w=FINE)


def flower(d, x, y, r, n=5, stem=0, fill=WHITE, center=WHITE, lf=WHITE):
    if stem:
        d.tube([(x, y), (x - r * .25, y + stem * .55), (x, y + stem)], r * .22, lf)
        leaf(d, x - r * .12, y + stem * .7, r * 1.5, r * .55, -30, lf)
    for i in range(n):
        a = -90 + i * 360 / n
        px, py = polar(x, y, r * .7, a)
        d.ellipse(px, py, r * .55, r * .42, fill, MED, rot=a)
    d.circle(x, y, r * .42, center, MED)


def tulip(d, x, y, r, stem, fill=WHITE, lf=WHITE):
    d.tube([(x, y), (x + r * .2, y + stem * .5), (x, y + stem)], r * .25, lf)
    leaf(d, x, y + stem, r * 2.2, r * .7, -125, lf)
    leaf(d, x, y + stem, r * 2.2, r * .7, -52, lf)
    d.path([("M", x - r, y - r * .9), ("L", x - r * .4, y - r * .35), ("L", x, y - r * 1.1), ("L", x + r * .4, y - r * .35),
            ("L", x + r, y - r * .9), ("C", x + r * 1.2, y + r * .9, x - r * 1.2, y + r * .9, x - r, y - r * .9), ("Z",)], fill)


def grass(d, x, y, s=30, fill=WHITE):
    d.path([("M", x - s, y), ("C", x - s * .9, y - s * .5, x - s * .9, y - s * .8, x - s * 1.1, y - s * 1.1),
            ("C", x - s * .6, y - s * .9, x - s * .4, y - s * .6, x - s * .3, y - s * .4),
            ("C", x - s * .2, y - s, x - s * .1, y - s * 1.3, x + s * .1, y - s * 1.6),
            ("C", x + s * .2, y - s * 1.1, x + s * .25, y - s * .7, x + s * .3, y - s * .4),
            ("C", x + s * .5, y - s * .8, x + s * .8, y - s, x + s * 1.2, y - s * 1.1),
            ("C", x + s * .9, y - s * .7, x + s * .9, y - s * .3, x + s, y), ("Z",)], fill, MED)


def ground(d, y, x0=0, x1=1000, tufts=(), bumps=3, h=14):
    pts = [(x0 + (x1 - x0) * i / (bumps * 2), y + (h if i % 2 else -h)) for i in range(bumps * 2 + 1)]
    d.line(*pts, w=BOLD)
    for tx in tufts:
        grass(d, tx, y + 28, 30)


def pine(d, x, y, h, fill=WHITE, trunk=WHITE):
    w = h * .55
    d.rect(x - w * .09, y - h * .18, w * .18, h * .18, 4, trunk)
    for i, (yy, ww) in enumerate(((-.14, 1.0), (-.38, .82), (-.62, .62))):
        by = y + h * yy
        d.path([("M", x, by - h * .38), ("C", x + w * .15, by - h * .2, x + w * .3 * ww, by - h * .08, x + w * .5 * ww, by),
                ("C", x + w * .2, by + h * .045, x - w * .2, by + h * .045, x - w * .5 * ww, by),
                ("C", x - w * .3 * ww, by - h * .08, x - w * .15, by - h * .2, x, by - h * .38), ("Z",)], fill)


def bush(d, x, y, w, h, fill=WHITE):
    d.path([("M", x - w / 2, y),
            ("C", x - w * .72, y - h * .5, x - w * .42, y - h * .85, x - w * .25, y - h * .65),
            ("C", x - w * .22, y - h * 1.2, x + w * .2, y - h * 1.2, x + w * .25, y - h * .68),
            ("C", x + w * .45, y - h * .9, x + w * .72, y - h * .5, x + w / 2, y), ("Z",)], fill)


def tree(d, x, y, h, fill=WHITE, trunk=WHITE, apples=0):
    d.path([("M", x - h * .09, y), ("C", x - h * .05, y - h * .15, x - h * .05, y - h * .3, x - h * .07, y - h * .45),
            ("L", x + h * .07, y - h * .45), ("C", x + h * .05, y - h * .3, x + h * .05, y - h * .15, x + h * .09, y), ("Z",)], trunk)
    cy = y - h * .68
    pts = []
    for i in range(10):
        pts.append(polar(x, cy, h * .29, i * 36))
    cmds = [("M", *pts[0])]
    for i in range(10):
        a = i * 36
        c1 = polar(x, cy, h * .39, a + 6)
        c2 = polar(x, cy, h * .39, a + 30)
        cmds.append(("C", *c1, *c2, *pts[(i + 1) % 10]))
    cmds.append(("Z",))
    d.path(cmds, fill)
    for i in range(apples):
        px, py = polar(x, cy, h * .16, i * 360 / apples - 60)
        d.circle(px, py, h * .045, WHITE, MED)
        d.line((px, py - h * .045), (px + h * .015, py - h * .075), w=FINE)


# ---------- sky and sparkle ----------
def cloud(d, x, y, w, fill=WHITE):
    h = w * .5
    d.path([("M", x - w * .38, y),
            ("C", x - w * .6, y, x - w * .58, y - h * .55, x - w * .3, y - h * .48),
            ("C", x - w * .3, y - h, x + w * .08, y - h * 1.08, x + w * .15, y - h * .66),
            ("C", x + w * .36, y - h * .9, x + w * .56, y - h * .55, x + w * .42, y - h * .38),
            ("C", x + w * .62, y - h * .3, x + w * .56, y, x + w * .36, y), ("Z",)], fill)


def star(d, x, y, r, ang=0, fill=WHITE, w=MED, inner=.48):
    pts = [polar(x, y, r if i % 2 == 0 else r * inner, -90 + ang + i * 36) for i in range(10)]
    d.poly(pts, fill, w)


def sparkle(d, x, y, r, fill=WHITE):
    k = r * .18
    d.path([("M", x, y - r), ("C", x + k, y - k, x + k, y - k, x + r, y), ("C", x + k, y + k, x + k, y + k, x, y + r),
            ("C", x - k, y + k, x - k, y + k, x - r, y), ("C", x - k, y - k, x - k, y - k, x, y - r), ("Z",)], fill, MED)


def heart(d, x, y, s, ang=0, fill=WHITE, w=MED):
    with d.at(x, y, rot=ang):
        d.path([("M", 0, s), ("C", -s * 1.6, -s * .1, -s * .9, -s * 1.35, 0, -s * .45),
                ("C", s * .9, -s * 1.35, s * 1.6, -s * .1, 0, s), ("Z",)], fill, w)


def sun(d, x, y, r, fill=WHITE, faced=True):
    for i in range(10):
        a = i * 36
        d.poly([polar(x, y, r * 1.18, a - 9), polar(x, y, r * 1.62, a), polar(x, y, r * 1.18, a + 9)], fill, MED)
    d.circle(x, y, r, fill)
    if faced:
        face(d, x, y - r * .1, r * .75, "happy", "smile", cheek=fill)


def note(d, x, y, s):
    d.line((x + s * .45, y), (x + s * .45, y - s * 1.8), w=BOLD)
    d.line((x + s * .45, y - s * 1.8), (x + s, y - s * 1.45), (x + s * 1.1, y - s * .9), w=BOLD)
    d.ellipse(x, y, s * .5, s * .38, BLACK, FINE, rot=-20)


def butterfly(d, x, y, s, ang=0, fill=WHITE, spot=WHITE):
    with d.at(x, y, rot=ang):
        for side in (-1, 1):
            d.ellipse(side * s * .62, -s * .35, s * .62, s * .5, fill, BOLD, rot=side * -28)
            d.ellipse(side * s * .46, s * .42, s * .44, s * .38, fill, BOLD, rot=side * 28)
            d.circle(side * s * .7, -s * .4, s * .18, spot, MED)
            d.curve((side * s * .06, -s * .55), (side * s * .1, -s * 1.0), (side * s * .2, -s * 1.1), (side * s * .38, -s * 1.12))
            d.circle(side * s * .38, -s * 1.12, s * .07, BLACK, FINE)
        d.ellipse(0, 0, s * .14, s * .66, fill)


def bee(d, x, y, s, ang=0, fill=WHITE, flip=False):
    with d.at(x, y, rot=ang, flip=flip):
        d.ellipse(-s * .05, -s * .75, s * .34, s * .55, WHITE, MED, rot=-25)
        d.ellipse(s * .4, -s * .7, s * .3, s * .48, WHITE, MED, rot=25)
        d.poly([(-s * .9, -s * .1), (-s * 1.25, 0), (-s * .9, s * .12)], fill, MED)
        d.ellipse(0, 0, s, s * .68, fill)
        for xx in (-.45, -.05):
            d.arc(xx * s - s * .5, 0, s * .6, s * .62, -55, 55, MED)
        eye(d, s * .52, -s * .12, s * .11)
        d.arc(s * .6, s * .05, s * .18, s * .16, 30, 140, MED)


def ladybird(d, x, y, s, ang=0, fill=WHITE):
    with d.at(x, y, rot=ang):
        d.circle(0, -s * .8, s * .5, BLACK)
        for side in (-1, 1):
            d.line((side * s * .2, -s * 1.25), (side * s * .45, -s * 1.6), w=MED)
            d.circle(side * s * .45, -s * 1.6, s * .1, BLACK, FINE)
            d.circle(side * s * .2, -s * 1.0, s * .11, WHITE, 0)
        d.circle(0, 0, s, fill)
        d.line((0, -s), (0, s), w=MED)
        for px, py in ((-.5, -.3), (.5, -.3), (-.45, .4), (.45, .4)):
            d.circle(px * s, py * s, s * .18, BLACK, FINE)


def balloon(d, x, y, r, string=200, fill=WHITE, sway=30):
    d.curve((x, y + r * 1.2), (x - sway, y + r * 1.2 + string * .35), (x + sway, y + r * 1.2 + string * .65), (x, y + r * 1.2 + string), w=FINE)
    d.ellipse(x, y, r, r * 1.18, fill)
    d.poly([(x, y + r * 1.14), (x - r * .16, y + r * 1.36), (x + r * .16, y + r * 1.36)], fill, MED)
    d.arc(x, y, r * .68, r * .82, 195, 250, MED)


def bunting(d, x0, y0, x1, y1, sag, n, fills=None):
    def q(t):
        return (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 4 * sag * t * (1 - t))
    d.line(*[q(i / 12) for i in range(13)], w=MED)
    for i in range(n):
        a, b = q((i + .15) / n), q((i + .85) / n)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + (b[0] - a[0]) * .9)
        d.poly([a, b, m], fills[i % len(fills)] if fills else WHITE)


def gift(d, x, y, w, h, fill=WHITE, ribbon=WHITE):
    d.rect(x - w / 2, y - h, w, h, 8, fill)
    d.rect(x - w * .56, y - h - h * .22, w * 1.12, h * .24, 8, fill)
    d.rect(x - w * .08, y - h * 1.22, w * .16, h * 1.22, 0, ribbon, MED)
    for s in (-1, 1):
        d.ellipse(x + s * w * .19, y - h * 1.36, w * .2, h * .13, ribbon, MED, rot=s * -25)
    d.circle(x, y - h * 1.27, w * .08, ribbon, MED)


def cupcake(d, x, y, s, fill=WHITE, icing=WHITE, faced=True, top="cherry"):
    d.poly([(x - s * .78, y - s * .75), (x + s * .78, y - s * .75), (x + s * .56, y + s * .2), (x - s * .56, y + s * .2)], fill)
    for k in (-.5, -.17, .17, .5):
        d.line((x + s * k * 1.15, y - s * .6), (x + s * k * .9, y + s * .12), w=FINE)
    d.path([("M", x - s * .9, y - s * .72), ("C", x - s * 1.15, y - s * 1.25, x - s * .6, y - s * 1.45, x - s * .4, y - s * 1.35),
            ("C", x - s * .45, y - s * 1.9, x + s * .45, y - s * 1.9, x + s * .4, y - s * 1.35),
            ("C", x + s * .6, y - s * 1.45, x + s * 1.15, y - s * 1.25, x + s * .9, y - s * .72),
            ("C", x + s * .5, y - s * .55, x - s * .5, y - s * .55, x - s * .9, y - s * .72), ("Z",)], icing)
    if faced:
        face(d, x, y - s * 1.12, s * .55, "happy", "smile", cheek=icing)
    if top == "cherry":
        d.circle(x, y - s * 1.85, s * .2, WHITE, MED)
        d.curve((x, y - s * 2.02), (x + s * .05, y - s * 2.3), (x + s * .15, y - s * 2.35), (x + s * .3, y - s * 2.38), w=FINE)
    elif top == "heart":
        heart(d, x, y - s * 1.92, s * .22)
    elif top == "star":
        star(d, x, y - s * 1.95, s * .28)
