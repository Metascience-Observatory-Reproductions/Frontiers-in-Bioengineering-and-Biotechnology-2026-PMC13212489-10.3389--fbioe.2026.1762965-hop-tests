"""Regenerate the hop-test columns of Table1.xlsx [Raw_Data] with NumPy's legacy generator.

One program, one stream: np.random.seed(42), then for each of the eight columns two calls,
np.random.normal(mean_RTS, sd_RTS, 43) and np.random.normal(mean_nonRTS, sd_nonRTS, 43).
The means and SDs are the "mean +/- SD" values printed in the paper's Table 3.

Writes compare.csv (published, generated, diff for every cell) and exits non-zero unless every
published cell equals the generated value at the 16 significant digits the sheet stores.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 43  # participants per group

# column -> (RTS mean, RTS SD, non-RTS mean, non-RTS SD), the order of the sheet and of Table 3
PARAMS = [
    ("Single_leg_hop_cm", 162.34, 12.45, 148.76, 14.33),
    ("Triple_hop_cm", 480.21, 25.32, 445.67, 28.21),
    ("Crossover_hop_cm", 470.78, 22.67, 437.12, 25.87),
    ("Timed_hop_sec", 1.92, 0.15, 2.13, 0.18),
    ("LSI_single_hop", 95.78, 3.45, 87.12, 4.78),
    ("LSI_triple_hop", 94.56, 4.10, 85.89, 5.45),
    ("LSI_crossover_hop", 93.89, 3.92, 84.45, 4.33),
    ("LSI_timed_hop", 96.45, 2.85, 88.34, 3.65),
]

with open(HERE / "PMC13212489-hop-tests.csv", newline="") as f:
    pub = list(csv.DictReader(f))
assert len(pub) == 2 * N

np.random.seed(42)
gen = {}
for col, m1, s1, m2, s2 in PARAMS:
    rts = np.random.normal(m1, s1, N)
    non = np.random.normal(m2, s2, N)
    gen[col] = np.concatenate([rts, non])

out_rows = []
header = ["Row", "Group"]
for col, *_ in PARAMS:
    header += [f"{col}_published", f"{col}_generated", f"{col}_diff"]

n_ok = n_all = 0
bad = []
for i, r in enumerate(pub):
    row = [r["Row"], r["Group"]]
    for col, *_ in PARAMS:
        p = float(r[col])
        g = float(gen[col][i])
        d = p - g
        n_all += 1
        # the sheet stores 16 significant digits: published must equal generated rounded to them
        if p == float(f"{g:.16g}"):
            n_ok += 1
        else:
            bad.append((r["Row"], col, p, g))
        row += [repr(p), repr(g), "0" if d == 0 else f"{d:.2e}"]
    out_rows.append(row)

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(header)
    w.writerows(out_rows)

for b in bad[:10]:
    print("MISMATCH", b)
print(f"{n_ok} of {n_all} cells reproduced (8 columns x 86 rows; seed 42, 16 significant digits).")
sys.exit(0 if n_ok == n_all else 1)
