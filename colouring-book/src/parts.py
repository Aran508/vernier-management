"""Reusable original cartoon parts: faces, limbs, plants, sky, props."""
import math
from lib import inked, WHITE, BLACK, BOLD, MED, FINE


def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return (cx + r * math.cos(a), cy + r * math.sin(a))


# ---------- faces ----------
def eye(d, x, y, r, style="shine"):
    if style == "shine":
        d.ellipse(x, y, r, r * 1.18, BLACK, FINE)
        d.circle(x - r * .3, y - r * .45, r * .42, WHITE, 0)
        d.circle(x + r * .38, y + r * .45, r * .2, WHITE, 0)
        d.circle(x + r * .5, y - r * .25, r * .11, WHITE, 0)
        d.arc(x, y - r * .1, r * 1.3, r * 1.55, 225, 315, MED)
        side = -1 if x < 500 else 1
        d.line((x + side * r * .95, y - r * .95), (x + side * r * 1.45, y - r * 1.3), w=MED)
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
            cx_, cy_ = x + side * (ex + s * .25), y + s * .34
            d.ellipse(cx_, cy_, s * .15, s * .095, cheek, FINE)
            for k in (-.06, .01, .08):
                d.line((cx_ + s * k, cy_ - s * .04), (cx_ + s * (k - .03), cy_ + s * .045), w=FINE)
        if brows:
            d.arc(x + side * ex, y - s * .16, s * .2, s * .14, 230, 310, MED)
    mouth(d, x, y + s * .38, s * .22, m)


# ---------- limbs ----------
def hand(d, x, y, r, ang=0, fill=WHITE):
    with d.at(x, y, rot=ang):
        d.ellipse(r * .2, -r * .75, r * .42, r * .55, fill, BOLD, rot=25)
        d.circle(0, 0, r, fill)
        if r >= 34:
            d.arc(r * .45, -r * .18, r * .45, r * .3, -30, 80, FINE)
            d.arc(r * .45, r * .32, r * .42, r * .28, -30, 80, FINE)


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
        d.curve((s * .62, -s * .14), (s * .5, 0), (s * .55, s * .15), (s * .72, s * .2), w=FINE)
        for k in (0, .2):
            d.line((s * (k - .15), -s * .33), (s * (k + .12), -s * .12), w=FINE)
            d.line((s * (k + .12), -s * .33), (s * (k - .15), -s * .12), w=FINE)


def leg(d, x, y, fx, fy, width=28, s=42, side=1, fill=WHITE, sfill=None):
    d.tube([(x, y), ((x + fx) / 2 + side * 6, (y + fy) / 2), (fx, fy)], width, fill)
    shoe(d, fx + side * s * .2, fy + s * .25, s, side, sfill or fill)


# ---------- plants ----------
def leaf(d, x, y, ln, wd, ang, fill=WHITE, plain=False):
    with d.at(x, y, rot=ang):
        d.path([("M", 0, 0), ("C", ln * .2, -wd, ln * .75, -wd * .8, ln, 0),
                ("C", ln * .75, wd * .8, ln * .2, wd, 0, 0), ("Z",)], fill)
        if plain or ln < 60:
            return
        d.line((ln * .08, 0), (ln * .45, -wd * .08), (ln * .78, 0), w=FINE)
        for t in (.25, .43, .6) if ln >= 110 else ():
            for k in (-1, 1):
                d.curve((ln * t, -wd * .04), (ln * (t + .07), k * wd * .1), (ln * (t + .1), k * wd * .22), (ln * (t + .15), k * wd * .34), w=FINE)


def flower(d, x, y, r, n=5, stem=0, fill=WHITE, center=WHITE, lf=WHITE):
    if stem:
        d.tube([(x, y), (x - r * .25, y + stem * .55), (x, y + stem)], r * .22, lf)
        leaf(d, x - r * .12, y + stem * .7, r * 1.5, r * .55, -30, lf)
    for i in range(n):
        a = -90 + i * 360 / n
        px, py = polar(x, y, r * .7, a)
        d.ellipse(px, py, r * .55, r * .42, fill, MED, rot=a)
        if r >= 36:
            d.line(polar(x, y, r * .5, a), polar(x, y, r * .95, a), w=FINE)
    d.circle(x, y, r * .42, center, MED)
    for i in range(5 if r >= 36 else 0):
        d.circle(*polar(x, y, r * .2, i * 72 + 20), r * .045, BLACK, 0)


def tulip(d, x, y, r, stem, fill=WHITE, lf=WHITE):
    d.tube([(x, y), (x + r * .2, y + stem * .5), (x, y + stem)], r * .25, lf)
    leaf(d, x, y + stem, r * 2.2, r * .7, -125, lf)
    leaf(d, x, y + stem, r * 2.2, r * .7, -52, lf)
    d.path([("M", x - r, y - r * .9), ("L", x - r * .4, y - r * .35), ("L", x, y - r * 1.1), ("L", x + r * .4, y - r * .35),
            ("L", x + r, y - r * .9), ("C", x + r * 1.2, y + r * .9, x - r * 1.2, y + r * .9, x - r, y - r * .9), ("Z",)], fill)
    for k in (-1, 1):
        d.curve((x + k * r * .15, y + r * .4), (x + k * r * .5, y + r * .2), (x + k * r * .55, y - r * .15), (x + k * r * .4, y - r * .35), w=FINE)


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
    n = max(3, int((x1 - x0) / 150))
    for i in range(n):
        px = x0 + (x1 - x0) * (i + .5) / n + (i * 37 % 41) - 20
        py = y + h + 18 + (i * 53 % 29)
        if i % 2:
            d.ellipse(px, py, 15, 9, WHITE, FINE, rot=i * 23 % 40 - 20)
        else:
            for dx, top in ((-12, 16), (0, 26), (12, 14)):
                d.curve((px + dx * .4, py + 8), (px + dx * .5, py - 4), (px + dx * .8, py - top * .6), (px + dx, py - top + 6), w=FINE)


def pine(d, x, y, h, fill=WHITE, trunk=WHITE):
    w = h * .55
    d.rect(x - w * .09, y - h * .18, w * .18, h * .18, 4, trunk)
    for i, (yy, ww) in enumerate(((-.14, 1.0), (-.38, .82), (-.62, .62))):
        by = y + h * yy
        d.path([("M", x, by - h * .38), ("C", x + w * .15, by - h * .2, x + w * .3 * ww, by - h * .08, x + w * .5 * ww, by),
                ("C", x + w * .2, by + h * .045, x - w * .2, by + h * .045, x - w * .5 * ww, by),
                ("C", x - w * .3 * ww, by - h * .08, x - w * .15, by - h * .2, x, by - h * .38), ("Z",)], fill)
        for k in (-.28, -.06, .18):
            d.curve((x + w * ww * k, by - h * .055), (x + w * ww * (k + .03), by - h * .02), (x + w * ww * (k + .08), by - h * .02), (x + w * ww * (k + .11), by - h * .05), w=FINE)


def bush(d, x, y, w, h, fill=WHITE):
    d.path([("M", x - w / 2, y),
            ("C", x - w * .72, y - h * .5, x - w * .42, y - h * .85, x - w * .25, y - h * .65),
            ("C", x - w * .22, y - h * 1.2, x + w * .2, y - h * 1.2, x + w * .25, y - h * .68),
            ("C", x + w * .45, y - h * .9, x + w * .72, y - h * .5, x + w / 2, y), ("Z",)], fill)
    for dx, dy, a in ((-.3, -.3, -40), (-.08, -.6, -80), (.18, -.35, -120), (.32, -.55, -60), (.02, -.2, -100)):
        leaf(d, x + w * dx, y + h * dy, h * .24, h * .09, a, fill) if h >= 160 else d.arc(x + w * dx, y + h * dy, h * .12, h * .1, 200, 340, FINE)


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
    for k, (dx, dy) in enumerate(((-.2, -.06), (-.06, -.2), (.15, -.14), (.22, .06), (.04, .14), (-.17, .13), (.02, -.02))):
        d.arc(x + h * dx, cy + h * dy, h * .04, h * .033, 190, 350, FINE)
        d.arc(x + h * (dx + .045), cy + h * (dy + .02), h * .028, h * .022, 190, 350, FINE)
    for k in (-1, 1):
        d.curve((x + k * h * .02, y - h * .05), (x + k * h * .035, y - h * .15), (x + k * h * .01, y - h * .25), (x + k * h * .03, y - h * .36), w=FINE)
    d.ellipse(x, y - h * .22, h * .016, h * .028, WHITE, FINE)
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
    d.curve((x - w * .3, y - h * .2), (x - w * .34, y - h * .4), (x - w * .18, y - h * .44), (x - w * .14, y - h * .3), w=FINE)
    d.curve((x + w * .1, y - h * .16), (x + w * .14, y - h * .34), (x + w * .3, y - h * .34), (x + w * .34, y - h * .2), w=FINE)
    d.curve((x - w * .06, y - h * .72), (x - w * .02, y - h * .84), (x + w * .08, y - h * .84), (x + w * .11, y - h * .72), w=FINE)


def star(d, x, y, r, ang=0, fill=WHITE, w=MED, inner=.48):
    pts = [polar(x, y, r if i % 2 == 0 else r * inner, -90 + ang + i * 36) for i in range(10)]
    d.poly(pts, fill, w)
    if r > 40:
        for i in range(0, 10, 2):
            d.line(polar(x, y, r * .72, -90 + ang + i * 36), polar(x, y, r * .86, -90 + ang + i * 36), w=FINE)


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
        d.line(polar(x, y, r * 1.18, a + 18), polar(x, y, r * 1.38, a + 18), w=FINE)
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
            d.circle(side * s * .48, s * .46, s * .14, spot, FINE)
            for ex_, ey_ in ((1.02, -.22), (.88, -.02), (.5, -.72)):
                d.circle(side * s * ex_, s * ey_, s * .06, spot, FINE)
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
    d.arc(x, y, r * .68, r * .82, 258, 270, MED)
    d.arc(x, y, r * .8, r * .96, 20, 80, FINE)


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
    for i, (dx, dy) in enumerate(((-.3, -.7), (-.34, -.28), (.3, -.56), (.34, -.16), (-.2, -.48), (.22, -.82))):
        heart(d, x + w * dx, y + h * dy, min(w, h) * .055) if i % 2 else d.circle(x + w * dx, y + h * dy, min(w, h) * .045, fill, FINE)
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
    for dx, dy, a in ((-.55, -.95, 30), (.6, -1.02, -40), (-.2, -1.5, -20), (.28, -1.48, 50), (-.72, -.82, -60), (.02, -.72, 10)):
        d.line(polar(x + s * dx, y + s * dy, s * .07, a), polar(x + s * dx, y + s * dy, s * .07, a + 180), w=MED)
    if faced:
        face(d, x, y - s * 1.12, s * .55, "happy", "smile", cheek=icing)
    if top == "cherry":
        d.circle(x, y - s * 1.85, s * .2, WHITE, MED)
        d.curve((x, y - s * 2.02), (x + s * .05, y - s * 2.3), (x + s * .15, y - s * 2.35), (x + s * .3, y - s * 2.38), w=FINE)
    elif top == "heart":
        heart(d, x, y - s * 1.92, s * .22)
    elif top == "star":
        star(d, x, y - s * 1.95, s * .28)
