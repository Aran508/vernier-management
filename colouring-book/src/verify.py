"""Measure the finished files against the KDP paperback figures used for this book."""
import itertools, re, subprocess, hashlib
from pathlib import Path
import numpy as np
import pypdfium2 as pdfium
from PIL import Image, ImageFilter
from pypdf import PdfReader
from cover import W_IN, H_IN, SPINE, SPINE_X, BLEED, TW
from build import OUT

interior, cover = OUT / "CutieWorld_Interior_8.5x11.pdf", OUT / "CutieWorld_Cover_FullWrap.pdf"
fails = []
def check(ok, label):
    print(("PASS " if ok else "FAIL ") + label)
    ok or fails.append(label)

r = PdfReader(interior)
check(len(r.pages) == 102, f"interior page count = {len(r.pages)} (even, matches spine calculation)")
check(all(abs(float(p.mediabox.width) - 612) < .01 and abs(float(p.mediabox.height) - 792) < .01 for p in r.pages), "every interior page is 8.5 x 11 in")
for f in (interior, cover):
    rows = subprocess.run(["pdffonts", f], capture_output=True, text=True).stdout.splitlines()[2:]
    check(all(row.split()[-5] == "yes" for row in rows), f"{f.name}: all {len(rows)} font entries embedded")
    imgs = subprocess.run(["pdfimages", "-list", f], capture_output=True, text=True).stdout.splitlines()[2:]
    check(not imgs, f"{f.name}: pure vector, no raster images")
    res = [p.get("/Resources", {}).get("/ExtGState", {}) for p in PdfReader(f).pages]
    check(not any(res), f"{f.name}: no transparency states")

colour, grays, widths = 0, set(), []
for p in r.pages:
    c = p.get_contents()
    s = c.get_data().decode("latin1") if c is not None else ""
    colour += len(re.findall(r"(?<=\s)(rg|RG|k|K|sh)(?=\s)", s))
    grays |= {float(v) for v in re.findall(r"([\d.]+)\s+[gG](?=\s)", s)}
    widths += [float(v) for v in re.findall(r"([\d.]+)\s+w(?=\s)", s)]
check(colour == 0 and grays <= {0.0, 1.0}, f"interior uses only pure black and white (gray levels {sorted(grays)})")
check(min(widths) >= .75, f"thinnest interior stroke = {min(widths):.2f} pt (KDP minimum 0.75 pt)")

doc = pdfium.PdfDocument(str(interior))
mins = {"gutter": 9, "outer": 9, "top": 9, "bottom": 9}
for i in range(2, 102):
    a = np.array(doc[i].render(scale=100 / 72, grayscale=True).to_pil()) < 250
    if i % 2 == 1:
        a.any() and fails.append(f"page {i + 1} should be blank")
        continue
    ys, xs = np.where(a)
    h, w = a.shape[:2]
    for k, v in zip(mins, (xs.min(), w - 1 - xs.max(), ys.min(), h - 1 - ys.max())):
        mins[k] = min(mins[k], v / 100)
check(not any("blank" in f for f in fails), "art on pages 3, 5 ... 101; every back is blank")
check(mins["gutter"] >= .375 and min(mins["outer"], mins["top"], mins["bottom"]) >= .25,
      "nothing cropped; smallest measured margins (in): " + ", ".join(f"{k} {v:.2f}" for k, v in mins.items()))

files = sorted((OUT / "png").glob("*.png"))
ims = [Image.open(f) for f in files]
check(len(files) == 50 and all(im.size == (2550, 3300) and im.mode == "1" and round(im.info["dpi"][0]) == 300 for im in ims),
      f"{len(files)} PNGs, each 2550 x 3300 px, 300 DPI, 1-bit black/white")
ink = [1 - np.array(im).mean() for im in ims]
check(max(ink) < .15, f"white space: ink covers {min(ink):.1%} to {max(ink):.1%} of each page")
check(len({hashlib.md5(im.tobytes()).hexdigest() for im in ims}) == 50, "no two PNGs identical")
v = []
for im in ims:
    a = 255 - np.array(im.convert("L").resize((85, 110), Image.BOX).filter(ImageFilter.GaussianBlur(1)), float)
    a -= a.mean()
    v.append(a.ravel() / np.linalg.norm(a))
sim, i, j = max((float(v[i] @ v[j]), i, j) for i, j in itertools.combinations(range(50), 2))
check(sim < .8, f"most alike pair: {files[i].stem} / {files[j].stem}, correlation {sim:.2f} (1.00 = same)")

c = PdfReader(cover).pages[0]
cw, ch = float(c.mediabox.width) / 72, float(c.mediabox.height) / 72
check(abs(cw - W_IN) < .001 and abs(ch - H_IN) < .001, f"cover wrap {cw:.4f} x {ch:.4f} in (spine {SPINE:.4f} in, bleed {BLEED} in)")
a = np.array(pdfium.PdfDocument(str(cover))[0].render(scale=600 / 72).to_pil().convert("RGB"))
strip = a[600:-600, round((SPINE_X) * 600) + 2: round((SPINE_X + SPINE) * 600) - 2]
xs = np.where((np.abs(strip.astype(int) - strip[0, 0].astype(int)).sum(2) > 60))[1]
left, right = (xs.min() + 2) / 600, SPINE - (xs.max() + 3) / 600
check(min(left, right) >= .0625, f"spine text clearance {left:.4f} / {right:.4f} in (minimum 0.0625)")
x1 = BLEED + TW - .25
box = a[round((H_IN - BLEED - 1.45) * 600):round((H_IN - BLEED - .25) * 600), round((x1 - 2) * 600):round(x1 * 600)]
check(np.ptp(box.reshape(-1, 3), axis=0).max() == 0, "2 x 1.2 in barcode area is clear")
print(f"sizes: interior {interior.stat().st_size / 1e6:.1f} MB, cover {cover.stat().st_size / 1e6:.2f} MB")
print("\nRESULT:", "all checks passed" if not fails else fails)
