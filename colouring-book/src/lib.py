"""Tiny vector drawing toolkit for the colouring book.

A Drawing is a display list in y-down design units. Shapes are painted back to
front with an opaque white fill, so nearer objects hide the lines behind them.
render() fits the whole drawing into a box and keeps line weight constant in
points, whatever the drawing's scale.
"""
import math
from contextlib import contextmanager

WHITE, BLACK = "white", "black"
BOLD, MED, FINE = 4.2, 3.2, 2.4  # line weights in points at interior size
K = 0.5522847498
INNER = .72  # interior lines are finer than the outer contour


def inked(fn):
    """Mark everything a character function draws as one object with a heavy outer contour."""
    def wrapper(d, *a, **k):
        start = len(d.ops)
        fn(d, *a, **k)
        m = d.m
        d.ops[start:] = [("group", d.ops[start:], math.sqrt(abs(m[0] * m[3] - m[1] * m[2])))]
    wrapper.__name__ = fn.__name__
    return wrapper


def _leaves(ops):
    for op in ops:
        if op[0] == "group":
            yield from _leaves(op[1])
        else:
            yield op


def _wobble(x, y):
    """Small smooth displacement so lines are not mechanically perfect."""
    return (x + .42 * math.sin(y / 15 + x / 43) + .2 * math.sin(x / 8.7 - y / 21),
            y + .42 * math.sin(x / 17 - y / 39) + .2 * math.sin(y / 9.1 + x / 24))


def _flatten(cmds, T):
    """Commands -> [(points, closed)] in page points."""
    subs, pts = [], []
    for c in cmds:
        if c[0] == "M":
            if len(pts) > 1:
                subs.append((pts, False))
            pts = [T(c[1], c[2])]
        elif c[0] == "Z":
            if len(pts) > 1:
                subs.append((pts + [pts[0]], True))
            pts = []
        else:
            p0 = pts[-1]
            q = [p0] + [T(c[i], c[i + 1]) for i in range(1, len(c), 2)]
            length = sum(math.dist(q[i], q[i + 1]) for i in range(len(q) - 1))
            n = max(1, int(length / 3.0) + (3 if len(q) == 4 else 0))
            for k in range(1, n + 1):
                t = k / n
                u = 1 - t
                if len(q) == 4:
                    w = (u * u * u, 3 * u * u * t, 3 * u * t * t, t * t * t)
                else:
                    w = (u, t)
                pts.append((sum(a * b[0] for a, b in zip(w, q)), sum(a * b[1] for a, b in zip(w, q))))
    if len(pts) > 1:
        subs.append((pts, math.dist(pts[0], pts[-1]) < .5))
    return [([_wobble(*pt) for pt in s], c) for s, c in subs]


def _nib(cv, pts, closed, base, floor=1.0, taper_ends=True):
    """Stroke a polyline with pressure: heavier on the shadow side, tapered at open ends."""
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(seg)
    if not total:
        return
    area = sum(pts[i][0] * pts[i + 1][1] - pts[i + 1][0] * pts[i][1] for i in range(len(pts) - 1))
    turn = 1 if area >= 0 else -1
    taper = min(13.0, total * .42)
    dist, run, run_w = 0.0, [pts[0]], None

    def emit():
        path = cv.beginPath()
        path.moveTo(*run[0])
        for q in run[1:]:
            path.lineTo(*q)
        cv.setLineWidth(run_w)
        cv.drawPath(path, stroke=1, fill=0)

    for i, ln in enumerate(seg):
        if not ln:
            continue
        a, b = pts[i], pts[i + 1]
        mid = dist + ln / 2
        nx, ny = turn * (b[1] - a[1]) / ln, -turn * (b[0] - a[0]) / ln
        light = nx * .55 - ny * .83
        k = 1 + (.34 * max(0, light) - .12 * max(0, -light) if closed else .05) + .07 * math.sin(mid / 14)
        if not closed and taper_ends:
            k *= .4 + .6 * min(1.0, min(mid, total - mid) / taper)
        w = round(max(floor, base * k) / .12) * .12
        if run_w is None:
            run_w = w
        if w != run_w:
            emit()
            run, run_w = [a], w
        run.append(b)
        dist += ln
    emit()


class Drawing:
    def __init__(self):
        self.ops = []
        self.m = (1, 0, 0, 1, 0, 0)

    # ---------- transforms ----------
    def _pt(self, x, y):
        a, b, c, d, e, f = self.m
        return (a * x + c * y + e, b * x + d * y + f)

    @contextmanager
    def at(self, x=0, y=0, s=1.0, rot=0, flip=False):
        old = self.m
        r = math.radians(rot)
        co, si = math.cos(r), math.sin(r)
        sx = -s if flip else s
        n = (co * sx, si * sx, -si * s, co * s, x, y)
        a, b, c, d, e, f = old
        A, B, C, D, E, F = n
        self.m = (a * A + c * B, b * A + d * B, a * C + c * D, b * C + d * D,
                  a * E + c * F + e, b * E + d * F + f)
        try:
            yield self
        finally:
            self.m = old

    # ---------- core ----------
    def path(self, cmds, fill=WHITE, w=BOLD, stroke=BLACK):
        out = []
        for c in cmds:
            pts = []
            for i in range(1, len(c), 2):
                pts.extend(self._pt(c[i], c[i + 1]))
            out.append((c[0], *pts))
        self.ops.append(("path", out, fill, w, stroke))

    def poly(self, pts, fill=WHITE, w=BOLD, close=True):
        cmds = [("M", *pts[0])] + [("L", *p) for p in pts[1:]]
        if close:
            cmds.append(("Z",))
        self.path(cmds, fill if close else None, w)

    def smooth(self, pts, fill=WHITE, w=BOLD, close=True, t=1.0):
        """Catmull-Rom curve through the points."""
        n = len(pts)
        cmds = [("M", *pts[0])]
        for i in range(n if close else n - 1):
            p0 = pts[(i - 1) % n] if (close or i > 0) else pts[0]
            p1, p2 = pts[i], pts[(i + 1) % n]
            p3 = pts[(i + 2) % n] if (close or i + 2 < n) else pts[-1]
            c1 = (p1[0] + (p2[0] - p0[0]) * t / 6, p1[1] + (p2[1] - p0[1]) * t / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) * t / 6, p2[1] - (p3[1] - p1[1]) * t / 6)
            cmds.append(("C", *c1, *c2, *p2))
        if close:
            cmds.append(("Z",))
        self.path(cmds, fill if close else None, w)

    def line(self, *pts, w=MED, t=1.0):
        """Open stroke: straight for 2 points, smooth through 3 or more."""
        if len(pts) == 2:
            self.path([("M", *pts[0]), ("L", *pts[1])], None, w)
        else:
            self.smooth(list(pts), None, w, close=False, t=t)

    def curve(self, p0, c1, c2, p1, w=MED):
        self.path([("M", *p0), ("C", *c1, *c2, *p1)], None, w)

    def ellipse(self, cx, cy, rx, ry, fill=WHITE, w=BOLD, rot=0):
        with self.at(cx, cy, rot=rot):
            kx, ky = rx * K, ry * K
            self.path([("M", rx, 0),
                       ("C", rx, ky, kx, ry, 0, ry),
                       ("C", -kx, ry, -rx, ky, -rx, 0),
                       ("C", -rx, -ky, -kx, -ry, 0, -ry),
                       ("C", kx, -ry, rx, -ky, rx, 0), ("Z",)], fill, w)

    def circle(self, cx, cy, r, fill=WHITE, w=BOLD):
        self.ellipse(cx, cy, r, r, fill, w)

    def rect(self, x, y, wd, ht, r=0, fill=WHITE, w=BOLD):
        r = min(r, wd / 2, ht / 2)
        k = r * (1 - K)
        x2, y2 = x + wd, y + ht
        self.path([("M", x + r, y), ("L", x2 - r, y),
                   ("C", x2 - k, y, x2, y + k, x2, y + r), ("L", x2, y2 - r),
                   ("C", x2, y2 - k, x2 - k, y2, x2 - r, y2), ("L", x + r, y2),
                   ("C", x + k, y2, x, y2 - k, x, y2 - r), ("L", x, y + r),
                   ("C", x, y + k, x + k, y, x + r, y), ("Z",)], fill, w)

    def arc(self, cx, cy, rx, ry, a0, a1, w=MED, fill=None, close=False):
        """Elliptic arc; degrees, clockwise on screen, 0 = east."""
        n = max(1, int(math.ceil(abs(a1 - a0) / 90)))
        d = math.radians(a1 - a0) / n
        k = 4 / 3 * math.tan(d / 4)
        a = math.radians(a0)
        cmds = [("M", cx + rx * math.cos(a), cy + ry * math.sin(a))]
        for _ in range(n):
            b = a + d
            cmds.append(("C",
                         cx + rx * (math.cos(a) - k * math.sin(a)), cy + ry * (math.sin(a) + k * math.cos(a)),
                         cx + rx * (math.cos(b) + k * math.sin(b)), cy + ry * (math.sin(b) - k * math.cos(b)),
                         cx + rx * math.cos(b), cy + ry * math.sin(b)))
            a = b
        if close:
            cmds.append(("Z",))
        self.path(cmds, fill, w)

    def tube(self, pts, width, fill=WHITE, w=BOLD):
        """Outlined sausage shape along a smooth line (limbs, stems, tails)."""
        n = len(pts)
        cmds = [("M", *pts[0])]
        for i in range(n - 1):
            p0 = pts[max(i - 1, 0)]
            p1, p2 = pts[i], pts[i + 1]
            p3 = pts[min(i + 2, n - 1)]
            cmds.append(("C", p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                         p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2))
        a, b, c, d, _, _ = self.m
        sc = math.sqrt(abs(a * d - b * c))
        out = []
        for c_ in cmds:
            q = []
            for i in range(1, len(c_), 2):
                q.extend(self._pt(c_[i], c_[i + 1]))
            out.append((c_[0], *q))
        self.ops.append(("tube", out, fill, w, width * sc))

    def text(self, x, y, s, size, font="Fredoka-Bold", fill=BLACK):
        a, b, c, d, _, _ = self.m
        self.ops.append(("text", *self._pt(x, y), s, size * math.sqrt(abs(a * d - b * c)), font, fill))

    # ---------- output ----------
    def bbox(self):
        xs, ys = [], []
        for op in _leaves(self.ops):
            if op[0] == "text":
                continue
            cur = (0, 0)
            pad = op[4] / 2 if op[0] == "tube" else 0
            for c in op[1]:
                if c[0] == "C":
                    p = [cur, c[1:3], c[3:5], c[5:7]]
                    for i in range(13):
                        t = i / 12
                        u = 1 - t
                        b = (u * u * u, 3 * u * u * t, 3 * u * t * t, t * t * t)
                        x = sum(k * q[0] for k, q in zip(b, p))
                        y = sum(k * q[1] for k, q in zip(b, p))
                        xs += [x - pad, x + pad]
                        ys += [y - pad, y + pad]
                    cur = c[5:7]
                elif c[0] in "ML":
                    cur = c[1:3]
                    xs += [cur[0] - pad, cur[0] + pad]
                    ys += [cur[1] - pad, cur[1] + pad]
        return min(xs), min(ys), max(xs), max(ys)

    def render(self, cv, box, lw=1.0, ink=None):
        """Fit into box=(x, y, width, height) in PDF points, centred."""
        from reportlab.lib.colors import HexColor
        x0, y0, x1, y1 = self.bbox()
        bx, by, bw, bh = box
        s = min(bw / (x1 - x0), bh / (y1 - y0))
        ox = bx + (bw - (x1 - x0) * s) / 2 - x0 * s
        oy = by + bh - (bh - (y1 - y0) * s) / 2 + y0 * s
        T = lambda x, y: (ox + x * s, oy - y * s)

        def paint(kind, col):
            f = cv.setFillGray if kind == "fill" else None
            g = cv.setStrokeGray if kind == "stroke" else None
            if col == BLACK and ink:
                col = ink
            if col == WHITE:
                (f or g)(1)
            elif col == BLACK:
                (f or g)(0)
            else:
                (cv.setFillColor if f else cv.setStrokeColor)(HexColor(col))

        def shape(subs):
            path = cv.beginPath()
            for pts, closed in subs:
                path.moveTo(*pts[0])
                for q in pts[1:]:
                    path.lineTo(*q)
                if closed:
                    path.close()
            return path

        def tube_width(op):
            return max(op[4], (op[3] * INNER * lw + 2.0) / s) * s

        def halo(ops, extra):
            for op in _leaves(ops):
                if op[0] == "path" and op[2] and op[3]:
                    base = op[3] * INNER * lw
                elif op[0] == "tube":
                    base = tube_width(op) + op[3] * INNER * lw
                else:
                    continue
                paint("stroke", BLACK)
                for pts, closed in _flatten(op[1], T):
                    _nib(cv, pts, closed, base + 2 * extra, taper_ends=False)

        def draw(ops):
            for op in ops:
                if op[0] == "group":
                    halo(op[1], 2.0 * lw * min(1.15, max(.35, op[2] * s / .55)))
                    draw(op[1])
                elif op[0] == "path":
                    _, cmds, fill, w, stroke = op
                    subs = _flatten(cmds, T)
                    if fill:
                        paint("fill", fill)
                        cv.drawPath(shape(subs), stroke=0, fill=1)
                    if w:
                        paint("stroke", stroke)
                        for pts, closed in subs:
                            _nib(cv, pts, closed, w * INNER * lw)
                elif op[0] == "tube":
                    _, cmds, fill, w, _width = op
                    subs = _flatten(cmds, T)
                    width = tube_width(op)
                    paint("stroke", BLACK)
                    for pts, closed in subs:
                        _nib(cv, pts, closed, width + w * INNER * lw, taper_ends=False)
                    paint("stroke", fill)
                    cv.setLineWidth(width - w * INNER * lw)
                    cv.drawPath(shape(subs), stroke=1, fill=0)
                else:
                    _, x, y, t, size, font, fill = op
                    paint("fill", fill)
                    cv.setFont(font, size * s)
                    cv.drawCentredString(*T(x, y), t)

        cv.saveState()
        cv.setLineCap(1)
        cv.setLineJoin(1)
        draw(self.ops)
        cv.restoreState()
        return s
