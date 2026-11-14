"""Regenerate the 'Ratio' values of the Tgd17 rows of sheet "Fig. 6d" (Source Data of Ontiveros et al.,
Nat Commun 2025) from R's default random-number generator, and compare them with the published values.

Recipe (the same in replay.R):
    set.seed(0)
    runif(21)               # 21 draws, 0-20: not found in the sheet
    runif(20, 0.2, 1)       # draws 21-40 = Ratio of the 20 Tgd17 rows, in sheet order

A value is reproduced when 0.2 + 0.8 * u printed to 15 significant digits (what Excel stored)
equals the published value. Writes compare.csv; exits non-zero unless all 20 are reproduced.
Needs numpy only (rstream.py replicates R's generator).
"""
import csv
import sys
from pathlib import Path

import rstream

HERE = Path(__file__).resolve().parent
SEED, SKIP, N = 0, 21, 20

with open(next(HERE.glob("Nature-Communications-*.csv")), newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
tgd17 = [r for r in rows if r["Tgd.Subtypes"] == "Tgd17"]
assert len(tgd17) == N

u = rstream.runif(SEED, SKIP + N)          # draws 0 .. 40
gen = 0.2 + 0.8 * u[SKIP:]                 # draws 21 .. 40

by_row = {int(r["sheet_row"]): g for r, g in zip(tgd17, gen)}
out = [["sheet_row", "Tgd.Subtypes", "Age", "Ratio_published", "Ratio_generated", "Ratio_diff", "draw"]]
ok = 0
for r in rows:
    i = int(r["sheet_row"])
    if i not in by_row:
        out.append([i, r["Tgd.Subtypes"], r["Age"], r["Ratio"], "", "", ""])
        continue
    g, pub = by_row[i], float(r["Ratio"])
    d = pub - g
    hit = float(f"{g:.15g}") == pub
    ok += hit
    if not hit:
        print(f"MISMATCH row {i} age {r['Age']}: published {r['Ratio']}, generated {g!r}")
    draw = SKIP + [x["sheet_row"] for x in tgd17].index(r["sheet_row"])
    out.append([i, r["Tgd.Subtypes"], r["Age"], r["Ratio"], repr(float(g)), "0" if d == 0 else f"{d:.2e}", draw])

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f, lineterminator="\n").writerows(out)

print(f"set.seed({SEED}); draws {SKIP}-{SKIP + N - 1} mapped by 0.2 + 0.8 * u")
print(f"{len([r for r in rows if r['Tgd.Subtypes'] == 'Tgd1'])} Tgd1 rows: not claimed (real-looking fractions, see checks.py)")
print(f"{ok} of {N} claimed Ratio values (Tgd17 rows) reproduced at the printed precision (15 significant digits)")
sys.exit(0 if ok == N else 1)
