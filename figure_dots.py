"""Is Fig. 6d of the paper drawn from the 'Ratio' column? A rough check on the published figure.

Fig. 6d is a dot plot; the legend says dot size is "percent (%)" (0, 50, 100). This script cuts panel d out
of the page-9 image of the article PDF, measures the height of every dot, and correlates it with the
sheet's Ratio. It needs poppler's `pdfimages`, Pillow and scipy, and the PDF in sources/:
    sources/10.1038--s41467-025-65025-2.pdf      (open access, Nature Communications)
The crop and the dot centres are hand-set for that image (2000 x 1921 px), so the numbers are approximate
(a dot's height is its diameter to within a few pixels).  Run: python figure_dots.py
"""
import csv
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import stats

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1038--s41467-025-65025-2.pdf"
if not PDF.exists():
    raise SystemExit(f"put the article PDF at {PDF} first")

with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["pdfimages", "-f", "9", "-l", "9", "-png", str(PDF), f"{tmp}/im"], check=True)
    big = Image.open(f"{tmp}/im-000.png").convert("RGB")
w, h = big.size
assert (w, h) == (2000, 1921), (w, h)
im = np.array(big.crop((int(w * 0.43), int(h * 0.14), w, int(h * 0.30)))).astype(int)
mx, mn = im.max(2), im.min(2)
dot = ((mx - mn) > 14) | (mx < 170)          # coloured or dark pixels = dot fill / outline (not white, not the grid)


def height(y0, y1, k):
    xc = 128 + 33 * k                          # 21 age categories, 33 px apart
    best = 0
    for x in range(xc - 9, xc + 10):
        ys = np.where(dot[y0:y1, x])[0]
        best = max(best, ys.max() - ys.min() + 1 if len(ys) else 0)
    return best


with open(next(HERE.glob("Nature-Communications-*.csv")), newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
ages = sorted({int(r["Age"]) for r in rows})                         # the 21 x positions
print(f"{len(ages)} age categories on the x axis: {ages[0]} to {ages[-1]}")
legend = [(75, 92), (112, 148), (169, 223)]                           # vertical extent of the 0, 50, 100 legend dots (px)
print("legend dot heights for 0 / 50 / 100 %:", [b - a + 1 for a, b in legend])
for sub, (y0, y1) in [("Tgd1", (72, 142)), ("Tgd17", (143, 208))]:
    ratio = {int(r["Age"]): float(r["Ratio"]) for r in rows if r["Tgd.Subtypes"] == sub}
    hs = [height(y0, y1, k) for k in range(len(ages))]
    xs = [(hs[k], ratio[a]) for k, a in enumerate(ages) if a in ratio]
    d, r = np.array([x[0] for x in xs]), np.array([x[1] for x in xs])
    s = stats.spearmanr(d, r)
    print(f"{sub}: {len(d)} dots; dot height {d.min()}-{d.max()} px; Spearman rho with Ratio = {s.statistic:.3f} "
          f"(p = {s.pvalue:.1g}); Pearson r = {stats.pearsonr(d, r)[0]:.3f}")
    if sub == "Tgd17":
        print("   no Tgd17 dot is drawn at age 56 (the sheet has no Tgd17 row for it): height there =",
              height(y0, y1, ages.index(56)))
