"""Consistency checks that need no generator. Reads PMC13212489-hop-tests.csv (the sheet) and
the paper's Table 3 (typed in below from the article)."""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
N = 43
COLS = ["Single_leg_hop_cm", "Triple_hop_cm", "Crossover_hop_cm", "Timed_hop_sec",
        "LSI_single_hop", "LSI_triple_hop", "LSI_crossover_hop", "LSI_timed_hop"]
# Table 3: (RTS mean, SD, non-RTS mean, SD, mean difference, CI low, CI high)
T3 = {
    "Single_leg_hop_cm": (162.34, 12.45, 148.76, 14.33, 13.58, 7.94, 19.22),
    "Triple_hop_cm": (480.21, 25.32, 445.67, 28.21, 34.54, 22.10, 46.98),
    "Crossover_hop_cm": (470.78, 22.67, 437.12, 25.87, 33.66, 21.78, 45.54),
    "Timed_hop_sec": (1.92, 0.15, 2.13, 0.18, -0.21, -0.29, -0.13),
    "LSI_single_hop": (95.78, 3.45, 87.12, 4.78, 8.66, 6.74, 10.58),
    "LSI_triple_hop": (94.56, 4.10, 85.89, 5.45, 8.67, 6.55, 10.79),
    "LSI_crossover_hop": (93.89, 3.92, 84.45, 4.33, 9.44, 7.44, 11.44),
    "LSI_timed_hop": (96.45, 2.85, 88.34, 3.65, 8.11, 6.21, 10.01),
}

with open(HERE / "PMC13212489-hop-tests.csv", newline="") as f:
    rows = list(csv.DictReader(f))
grp = [r["Group"] for r in rows]
X = {c: np.array([float(r[c]) for r in rows]) for c in COLS}

print("1. Sheet layout")
print(f"   {len(rows)} rows; Group labels: {grp.count('RTS')} 'RTS' (rows 1-{N}) then "
      f"{grp.count('Non-RTS')} 'Non-RTS'; sorted by group: {grp == ['RTS']*N + ['Non-RTS']*N}")
print(f"   16 blocks x {N} = {16*N} generated values, stream positions 0-{16*N-1}, no gaps "
      "(replay.py consumes exactly this many draws)")

print("\n2. Sheet statistics vs the mean +/- SD printed in Table 3 (2 decimals)")
n_eq_mean = n_eq_sd = 0
print(f"   {'column':19s} {'group':8s} {'Table 3':>16s} {'sheet':>18s}")
for c in COLS:
    for k, (name, sl) in enumerate((("RTS", slice(0, N)), ("Non-RTS", slice(N, 2 * N)))):
        m, s = X[c][sl].mean(), X[c][sl].std(ddof=1)
        pm, ps = T3[c][2 * k], T3[c][2 * k + 1]
        n_eq_mean += round(m, 2) == pm
        n_eq_sd += round(s, 2) == ps
        print(f"   {c:19s} {name:8s} {pm:8.2f} +/- {ps:6.2f} {m:9.2f} +/- {s:6.2f}")
print(f"   sheet mean equals printed mean in {n_eq_mean} of 16 groups; "
      f"sheet SD equals printed SD in {n_eq_sd} of 16")

print("\n3. Table 3 mean differences, 95% CIs and p-values recomputed from the PRINTED means/SDs")
ok_d = ok_ci = 0
for c in COLS:
    m1, s1, m2, s2, d, lo, hi = T3[c]
    sp = np.sqrt((s1**2 + s2**2) / 2)
    se = sp * np.sqrt(2 / N)
    tc = stats.t.ppf(0.975, 2 * N - 2)
    ci = (round(m1 - m2 - tc * se, 2), round(m1 - m2 + tc * se, 2))
    p = 2 * stats.t.sf(abs((m1 - m2) / se), 2 * N - 2)
    ok_d += round(m1 - m2, 2) == d
    ok_ci += abs(ci[0] - lo) <= 0.015 and abs(ci[1] - hi) <= 0.015
    print(f"   {c:19s} diff {m1-m2:7.2f} (printed {d:6.2f}); CI ({ci[0]:.2f}, {ci[1]:.2f}) "
          f"(printed {lo}, {hi}); p = {p:.1e}")
print(f"   difference reproduces printed value in {ok_d} of 8; CI within 0.015 of printed in {ok_ci} of 8")

print("\n4. The same tests on the sheet's own values (pooled-variance t-test, n = 43 + 43)")
for c in COLS:
    a, b = X[c][:N], X[c][N:]
    t, p = stats.ttest_ind(a, b)
    print(f"   {c:19s} diff {a.mean()-b.mean():7.2f}; t = {t:6.2f}; p = {p:.1e}")

print("\n5. Precision of the stored values")
dec = [len(r[c].split('.')[1]) if '.' in r[c] else 0 for r in rows for c in COLS]
sig = [len(r[c].replace('.', '').lstrip('0')) for r in rows for c in COLS]
print(f"   significant digits per cell: min {min(sig)}, max {max(sig)}; decimals: min {min(dec)}, max {max(dec)}")
print(f"   cells with at most 2 decimals: {sum(d <= 2 for d in dec)} of {len(dec)}")
print(f"   Timed_hop_sec example (a stopwatch time per Methods): {rows[0]['Timed_hop_sec']}")

print("\n6. Independence between columns (Pearson r within each group, 28 column pairs)")
for name, sl in (("RTS", slice(0, N)), ("Non-RTS", slice(N, 2 * N))):
    M = np.array([X[c][sl] for c in COLS])
    C = np.corrcoef(M)
    iu = np.triu_indices(8, 1)
    r = C[iu]
    pairs = [(COLS[i], COLS[j]) for i, j in zip(*iu)]
    k = int(np.argmax(np.abs(r)))
    print(f"   {name:8s} max |r| = {abs(r[k]):.2f} ({pairs[k][0]} vs {pairs[k][1]}); "
          f"|r| >= 0.5 in {int((np.abs(r) >= 0.5).sum())} of 28 pairs; "
          f"|r| < 0.3 in {int((np.abs(r) < 0.3).sum())} of 28")
for name, sl in (("RTS", slice(0, N)), ("Non-RTS", slice(N, 2 * N))):
    r1 = np.corrcoef(X["Single_leg_hop_cm"][sl], X["Triple_hop_cm"][sl])[0, 1]
    r2 = np.corrcoef(X["Single_leg_hop_cm"][sl], X["LSI_single_hop"][sl])[0, 1]
    print(f"   {name:8s} Single_leg_hop_cm vs Triple_hop_cm r = {r1:.2f}; "
          f"Single_leg_hop_cm vs LSI_single_hop r = {r2:.2f}")

print("\n7. Sheet contents")
print("   The sheet has 8 hop-test columns and a group label. It has no involved/uninvolved-limb columns, "
      "so the 'Calculated' LSI columns cannot be recomputed;")
print("   it has none of the gait-asymmetry variables behind Tables 2, 4 and 5, none of Table 1's variables, "
      "and no participant ID, age or sex column.")
