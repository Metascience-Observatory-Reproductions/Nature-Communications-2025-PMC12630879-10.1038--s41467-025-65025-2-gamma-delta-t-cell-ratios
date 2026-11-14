"""Consistency checks on sheet "Fig. 6d" that need no knowledge of how the values were made.
Run: python checks.py   (numpy and scipy; uses rstream.py from this folder)
"""
import csv
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import stats

import rstream

HERE = Path(__file__).resolve().parent
with open(next(HERE.glob("Nature-Communications-*.csv")), newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
t1 = [r for r in rows if r["Tgd.Subtypes"] == "Tgd1"]
t17 = [r for r in rows if r["Tgd.Subtypes"] == "Tgd17"]
col = lambda rs, c: np.array([float(r[c]) for r in rs])      # noqa: E731
age1, age17 = col(t1, "Age"), col(t17, "Age")
ex1, ex17 = col(t1, "Expr"), col(t17, "Expr")
ra1, ra17 = col(t1, "Ratio"), col(t17, "Ratio")
print(f"Sheet 'Fig. 6d': {len(t1)} Tgd1 rows, {len(t17)} Tgd17 rows; columns Tgd.Subtypes, Age, Expr, Ratio\n")


def simple_fraction(v, max_den):
    """Smallest k/n (n <= max_den) that prints as v at 15 significant digits, else None."""
    for n in range(1, max_den + 1):
        k = round(v * n)
        if k > 0 and float(f"{k / n:.15g}") == v:
            return Fraction(k, n)
    return None


# ---------------------------------------------------------------- 1. Ratio as k/n
f1 = [simple_fraction(v, 1000) for v in ra1]
f17 = [simple_fraction(v, 1000) for v in ra17]
print("1. Is each Ratio a fraction k/n of whole cells (n up to 1000)?")
print(f"   Tgd1 : {sum(x is not None for x in f1)} of {len(ra1)} are; largest denominator "
      f"{max(x.denominator for x in f1 if x)}, e.g. {f1[0]}, {f1[1]}, {f1[4]}, {f1[11]}")
print(f"   Tgd17: {sum(x is not None for x in f17)} of {len(ra17)} are")
print(f"   Tgd1 takes {len(set(ra1))} distinct Ratio values; Tgd17 values lie between "
      f"{ra17.min():.4f} and {ra17.max():.4f}\n")

# ---------------------------------------------------------------- 2. distribution
u = (ra17 - 0.2) / 0.8
ks = stats.kstest(u, "uniform")
print("2. Distribution of the 20 Tgd17 Ratio values")
print(f"   min {ra17.min():.6f}, max {ra17.max():.6f}, mean {ra17.mean():.4f}; "
      f"KS test of (Ratio - 0.2) / 0.8 against uniform(0, 1): p = {ks.pvalue:.2f}")
print(f"   Tgd1: min {ra1.min():.4f}, max {ra1.max():.4f}, mean {ra1.mean():.4f}; "
      f"{int((ra1 < 0.2).sum())} of {len(ra1)} below 0.2 (Tgd17: {int((ra17 < 0.2).sum())} of {len(ra17)})\n")

# ---------------------------------------------------------------- 3. Expr vs Ratio
print("3. Does Ratio go with Expr within each subtype? (Spearman rho)")
for name, e, r in [("Tgd1", ex1, ra1), ("Tgd17", ex17, ra17)]:
    s = stats.spearmanr(e, r)
    print(f"   {name}: rho = {s.statistic:+.3f}, p = {s.pvalue:.3g}  (n = {len(e)})")
print(f"   Expr: Tgd1 {ex1.min():.2f} to {ex1.max():.2f}; Tgd17 {ex17.min():.2f} to {ex17.max():.2f} "
      f"(all negative: {bool((ex17 < 0).all())})\n")

# ---------------------------------------------------------------- 4. stream bookkeeping
us = rstream.runif(0, 41)
g = 0.2 + 0.8 * us
print("4. Stream bookkeeping (set.seed(0))")
print(f"   {len(t1)} Tgd1 rows come before the Tgd17 rows in the sheet; the matched block starts at "
      f"draw {len(t1)} (0-based), i.e. {len(t1)} draws precede it")
same = sum(float(f"{x:.15g}") == v for x, v in zip(g[:21], ra1)) + sum(float(f"{x:.15g}") == v for x, v in zip(us[:21], ra1))
print(f"   Tgd1 Ratio equal to draws 0-20 (as 0.2 + 0.8 u or as u): {same} of {len(ra1)}")
print(f"   Tgd17 Ratio in sheet order equals draws 21-40 in order: "
      f"{sum(float(f'{x:.15g}') == v for x, v in zip(g[21:], ra17))} of {len(ra17)}; "
      f"sorted by age already: {bool((np.diff(age17) > 0).all())}")
print(f"   Ages: Tgd1 has {len(age1)} (29 to 83), Tgd17 has {len(age17)}; missing from Tgd17: "
      f"{[int(a) for a in sorted(set(age1) - set(age17))]}\n")

# ---------------------------------------------------------------- 5. text vs data
print("5. The paper's statement: 'expression of IFNγ and IL-17 in Tγδ1 and Tγδ17 populations, respectively, "
      "did not differ notably based on host age (Fig. 6d)'")
for name, a, r in [("Tgd1", age1, ra1), ("Tgd17", age17, ra17)]:
    s = stats.spearmanr(a, r)
    young, old = r[a < 67], r[a > 67]
    print(f"   {name}: Ratio vs Age rho = {s.statistic:+.3f}, p = {s.pvalue:.2f}; mean Ratio age < 67: "
          f"{young.mean():.3f} (n = {len(young)}), age > 67: {old.mean():.3f} (n = {len(old)}) (age 67 in neither)")
print("   The Fig. 6c percentages (16.1 % / 22.7 %) and the per-donor cell counts are not in this sheet, "
      "so they cannot be recomputed here.")
