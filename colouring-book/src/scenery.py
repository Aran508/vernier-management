"""Background settings drawn behind each subject, in finer lines so the subject stands out.

Everything here is painted first, so the foreground's white fills cover it.
"""
import math
import random

from lib import WHITE, MED, FINE, _leaves
from parts import flower, cloud, pine, bush, sparkle, star


TAKEN = []   # outline points of the subject currently being dressed


def _occupy(ops):
    TAKEN.clear()
    for op in _leaves(ops):
        cur = (0, 0)
        for c in op[1]:
            if c[0] == "C":
                q = (cur, c[1:3], c[3:5], c[5:7])
                for i in range(1, 9):
                    t = i / 8
                    k = ((1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3)
                    TAKEN.append((sum(a * b[0] for a, b in zip(k, q)), sum(a * b[1] for a, b in zip(k, q))))
                cur = c[5:7]
            elif c[0] in "ML":
                nxt = c[1:3]
                if c[0] == "L":
                    TAKEN.extend((cur[0] + (nxt[0] - cur[0]) * i / 8, cur[1] + (nxt[1] - cur[1]) * i / 8) for i in range(1, 9))
                cur = nxt
                TAKEN.append(cur)


def free(x, y, hw, hh):
    return not any(abs(px - x) < hw and abs(py - y) < hh for px, py in TAKEN)


def spot(rng, x, y, hw, hh, spread=(150, 110), bounds=None):
    """A clear position near (x, y), or None."""
    for i in range(40):
        cx = x + (rng.uniform(-1, 1) * spread[0] if i else 0)
        cy = y + (rng.uniform(-1, 1) * spread[1] if i else 0)
        if (bounds is None or bounds[0] + hw <= cx <= bounds[1] - hw) and free(cx, cy, hw, hh):
            TAKEN.extend((cx + dx * hw, cy + dy * hh) for dx in (-1, 0, 1) for dy in (-1, 0, 1))
            return cx, cy
    return None


def _span(box):
    x0, y0, x1, y1 = box
    return x0, y0, x1, y1, x1 - x0, y1 - y0


def _hills(d, box, rng, at=.60, amp=45):
    x0, y0, x1, y1, w, h = _span(box)
    base = y0 + h * at
    out = []
    for level, dy in enumerate((0, h * .075)):
        n = rng.randint(4, 6)
        ph = rng.random() * 6
        pts = [(x0 + w * i / n, base + dy + amp * math.sin(ph + i * (2.1 + level * .4)) + rng.uniform(-12, 12)) for i in range(n + 1)]
        d.line(*pts, w=MED)
        out.append(pts)
    return out


def _at(pts, x):
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        if ax <= x <= bx:
            return ay + (by - ay) * (x - ax) / (bx - ax)
    return pts[-1][1]


def _house(d, x, y, s):
    d.rect(x - s * .5, y - s * .7, s, s * .7, 4, WHITE, FINE)
    d.poly([(x - s * .65, y - s * .68), (x, y - s * 1.25), (x + s * .65, y - s * .68)], WHITE, FINE)
    d.rect(x - s * .14, y - s * .4, s * .28, s * .4, s * .13, WHITE, FINE)
    for k in (-.33, .33):
        d.rect(x + s * k - s * .09, y - s * .55, s * .18, s * .18, 2, WHITE, FINE)


def _lollitree(d, x, y, s):
    d.rect(x - s * .07, y - s * .5, s * .14, s * .55, 4, WHITE, FINE)
    d.circle(x, y - s * .8, s * .38, WHITE, MED)
    for dx, dy in ((-.14, -.88), (.12, -.72), (.06, -.98)):
        d.arc(x + s * dx, y + s * dy, s * .08, s * .06, 190, 350, FINE)


def _sky(d, box, rng, n=2, birds=True):
    x0, y0, x1, y1, w, h = _span(box)
    for i in range(n):
        cw = rng.uniform(150, 195)
        at = spot(rng, x0 + w * (.14 + .72 * i / max(1, n - 1)), y0 + h * rng.uniform(.14, .30), cw * .72, cw * .42, (170, 150), (x0, x1))
        if at:
            cloud(d, at[0], at[1] + cw * .22, cw)
    if birds:
        for _ in range(3):
            at = spot(rng, x0 + w * rng.uniform(.12, .88), y0 + h * rng.uniform(.06, .4), 55, 40, (180, 120), (x0, x1))
            if at:
                x, y = at
                d.curve((x - 30, y), (x - 20, y - 18), (x - 8, y - 14), (x, y), w=MED)
                d.curve((x, y), (x + 8, y - 14), (x + 20, y - 18), (x + 30, y), w=MED)


def village(d, box, rng):
    x0, y0, x1, y1, w, h = _span(box)
    top, _ = _hills(d, box, rng)
    for fx, kind in zip((.07, .2, .8, .93), rng.sample([_house, _lollitree, _house, _lollitree], 4)):
        s = rng.uniform(80, 105)
        for shift in (0, -40, 40, -80, 80, -130, 130):
            x = min(x1 - s * .7, max(x0 + s * .7, x0 + w * fx + shift))
            y = _at(top, x) + 8
            if free(x, y - s * .7, s * .6, s * .5):
                TAKEN.extend((x + k * s * .5, y - s * .7) for k in (-1, 0, 1))
                kind(d, x, y, s)
                break
    _sky(d, box, rng)


def orchard(d, box, rng):
    x0, y0, x1, y1, w, h = _span(box)
    top, _ = _hills(d, box, rng, .58)
    for i in range(6):
        x = x0 + w * (i + .5) / 6
        s = rng.uniform(75, 120)
        if free(x, _at(top, x) - s * .75, s * .45, s * .4):
            _lollitree(d, x, _at(top, x) + 6, s)
    _sky(d, box, rng, 2, False)


def fence(d, box, rng):
    x0, y0, x1, y1, w, h = _span(box)
    base = y0 + h * .68
    height = rng.uniform(.13, .17) * h
    step = rng.uniform(75, 95)
    for dy in (.28, .68):
        d.rect(x0, base - height * (1 - dy), w, 20, 6, WHITE, FINE)
    x = x0 + 10
    while x < x1 - 50:
        d.path([("M", x, base), ("L", x, base - height), ("C", x, base - height - 34, x + 44, base - height - 34, x + 44, base - height), ("L", x + 44, base), ("Z",)], WHITE, MED)
        d.line((x + 22, base - height * .8), (x + 22, base - height * .15), w=FINE)
        x += step
    for fx in (.08, .9):
        bush(d, x0 + w * fx, base + 6, 190, 100)
    _sky(d, box, rng)


def woods(d, box, rng):
    x0, y0, x1, y1, w, h = _span(box)
    base = y0 + h * .66
    x = x0 + 45
    while x < x1 - 40:
        pine(d, x, base + rng.uniform(-14, 26), rng.uniform(.17, .29) * h)
        x += rng.uniform(100, 140)
    d.line((x0, base + 34), (x0 + w * .33, base + 14), (x0 + w * .66, base + 40), (x1, base + 18), w=MED)
    _sky(d, box, rng, 1)


def mountains(d, box, rng):
    x0, y0, x1, y1, w, h = _span(box)
    base = y0 + h * .66
    for fx, fw, fh in ((.17, .46, .26), (.52, .5, .19), (.84, .48, .3)):
        cx, hw, ht = x0 + w * fx, w * fw / 2, h * fh * rng.uniform(.85, 1.05)
        d.path([("M", cx - hw, base), ("C", cx - hw * .5, base - ht * .4, cx - hw * .2, base - ht, cx, base - ht),
                ("C", cx + hw * .2, base - ht, cx + hw * .5, base - ht * .4, cx + hw, base), ("Z",)], WHITE, MED)
        d.line((cx - hw * .27, base - ht * .72), (cx - hw * .1, base - ht * .6), (cx, base - ht * .73), (cx + hw * .13, base - ht * .6), (cx + hw * .27, base - ht * .72), w=FINE, t=.3)
    d.line((x0, base + 20), (x0 + w * .3, base), (x0 + w * .7, base + 30), (x1, base + 4), w=MED)
    _sky(d, box, rng)


def party(d, box, rng):
    x0, y0, x1, y1, w, h = _span(box)
    floor = y0 + h * .70
    top = y0 + h * .2
    for i in range(1, 8):
        x = x0 + w * i / 8
        d.line((x, top), (x, floor), w=FINE)
    d.line((x0, floor), (x1, floor), w=MED)
    d.line((x0, floor + 26), (x1, floor + 26), w=FINE)
    for i in range(-3, 4):
        d.line((x0 + w / 2 + i * w * .11, floor + 26), (x0 + w / 2 + i * w * .155, y1), w=FINE)
    for i in range(5):
        a, b = x0 + w * i / 5, x0 + w * (i + 1) / 5
        d.path([("M", a, top), ("C", a + (b - a) * .2, top + 70, b - (b - a) * .2, top + 70, b, top), ("Z",)], WHITE, MED)
        d.circle(a, top, 17, WHITE, FINE)
    d.circle(x1, top, 17, WHITE, FINE)


def room(d, box, rng):
    x0, y0, x1, y1, w, h = _span(box)
    floor = y0 + h * .72
    d.line((x0, floor), (x1, floor), w=MED)
    d.line((x0, floor + 22), (x1, floor + 22), w=FINE)
    for fx in (.12, .88):
        x, y, s = x0 + w * fx, y0 + h * rng.uniform(.30, .40), 78
        d.rect(x - s, y - s, 2 * s, 2 * s, 12, WHITE, MED)
        d.rect(x - s + 16, y - s + 16, 2 * s - 32, 2 * s - 32, 6, WHITE, FINE)
        if fx < .5:
            flower(d, x, y - 6, 38, 6)
        else:
            star(d, x, y + 3, 46)
    for i in range(14):
        x, y = x0 + w * rng.uniform(.04, .96), y0 + h * rng.uniform(.05, .62)
        if free(x, y, 30, 30):
            sparkle(d, x, y, 14) if i % 2 else d.circle(x, y, 9, WHITE, FINE)


def bluesky(d, box, rng):
    _sky(d, box, rng, 3)
    x0, y0, x1, y1, w, h = _span(box)
    top, _ = _hills(d, box, rng, .78, 30)
    for fx in (.1, .27, .73, .9):
        x = x0 + w * fx
        bw, bh, by = rng.uniform(90, 130), rng.uniform(55, 75), _at(top, x) + 14
        if free(x, by - bh * .6, bw * .8, bh):
            bush(d, x, by, bw, bh)


def night(d, box, rng):
    x0, y0, x1, y1, w, h = _span(box)
    for i in range(16):
        x, y = x0 + w * (i % 4 + rng.uniform(.2, .8)) / 4, y0 + h * (.05 + .12 * (i // 4) + rng.uniform(0, .08))
        if free(x, y, 40, 40):
            star(d, x, y, rng.uniform(15, 23)) if i % 3 == 0 else sparkle(d, x, y, rng.uniform(12, 19))


SCENES = {
    "Smiling Apple": orchard, "Happy Strawberry": fence, "Funny Banana": party, "Cute Watermelon": bluesky,
    "Dancing Pineapple": party, "Cheerful Orange": orchard, "Cute Grapes": orchard, "Fruit Basket Party": room,
    "Happy Carrot": village, "Smiling Broccoli": fence, "Cute Tomato": village, "Funny Potato": fence,
    "Dancing Corn": orchard, "Happy Pumpkin": village, "Cute Mushroom": woods, "Vegetable Garden Party": village,
    "Cute Chibi Girl": village, "Cute Chibi Boy": mountains, "Magical Princess": night, "Little Fantasy Warrior": mountains,
    "Cute Fairy": woods, "Magical School Student": room, "Puffle the Pet Companion": room, "Best-Friends Adventure": mountains,
    "Cute Puppy": village, "Sleeping Kitten": night, "Baby Panda": mountains, "Happy Bunny": fence,
    "Little Elephant": woods, "Baby Dinosaur": mountains, "Cute Fox": woods, "Animal Friendship": village,
    "Magical Castle": mountains, "Cute Unicorn": night, "Rainbow and Clouds": bluesky, "Fairy Garden": fence,
    "Magical Mushroom House": night, "Friendly Dragon": mountains, "Star and Moon Friends": night, "Enchanted Forest": night,
    "Ice Cream Party": party, "Birthday Celebration": party, "Cute Bakery": village, "Toy Shop": room,
    "Happy School Day": bluesky, "Camping Adventure": mountains, "Garden Picnic": orchard, "Cute Teddy Bear": room,
    "Hot Air Balloon Adventure": bluesky, "Friends Playing Together": village,
}
def dress(name, fn, index):
    """Return a page function that paints the scene first and the subject over it."""
    def page(d):
        art = type(d)()
        fn(art)
        box = art.bbox()
        rng = random.Random(1000 + index * 7)
        _occupy(art.ops)
        scene = SCENES[name]
        back = type(d)()
        scene(back, box, rng)
        d.ops.extend(back.ops + art.ops)
    return page
