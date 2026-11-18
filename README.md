# Reproducing data in "Gait asymmetry as a determinant of functional recovery and return to sport after ACL reconstruction: a cross-sectional biomechanical analysis" with a random number generator

**Summary**

- All 688 values in the eight hop-test columns of the supplementary workbook `Table1.xlsx` (sheet `Raw_Data`, 86 rows: 43 "RTS", then 43 "Non-RTS") are reproduced by one seeded NumPy stream: `np.random.seed(42)` followed by 16 consecutive `np.random.normal(mean, sd, 43)` calls.
- Each `(mean, sd)` is the "mean ± SD" the paper prints in its Table 3 for that group and variable. The sheet's own group means and SDs equal none of the 32 printed numbers (`checks.py`, item 2).
- The paper presents the sheet's variables as measurements on 86 participants ("Methods" in the Abstract, Section 2.5) and does not say that any values were simulated.
- The 688 values use stream positions 0-687 with no gap, and the eight columns are nearly uncorrelated within each group (largest |r| = 0.35).

## Paper

Ali Ibrahim Alhefzi, Ravi Shankar Reddy, Fareed F. Alfaya, Shaker Hassan S. Alshehri, Debjani Mukherjee, Batool A. Alkhamis, Irshad Ahmad, Saleh Kardm, Ghada Mohamed Koura, Zuhair Al Salim, Ajay Prashad Gautam, Faisal M. Alyazedi, Sara Mohamed Samir, Ahmed Mohamed Fathi Elshiwi, Ahmed M. El Melhat. "Gait asymmetry as a determinant of functional recovery and return to sport after ACL reconstruction: a cross-sectional biomechanical analysis". *Frontiers in Bioengineering and Biotechnology* 14, article 1762965 (2026). DOI: [10.3389/fbioe.2026.1762965](https://doi.org/10.3389/fbioe.2026.1762965). Europe PMC: [PMC13212489](https://europepmc.org/article/PMC/PMC13212489).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The paper's only supplementary file is `Table1.xlsx`. Its `Raw_Data` sheet has a `Group` column and eight numeric columns: `Single_leg_hop_cm`, `Triple_hop_cm`, `Crossover_hop_cm`, `Timed_hop_sec` and four limb symmetry indices (`LSI_single_hop`, `LSI_triple_hop`, `LSI_crossover_hop`, `LSI_timed_hop`). A `Metadata` sheet describes the four LSI columns as "Calculated", and a `README` sheet says "This dataset includes participant-level data comparing RTS and Non-RTS groups on gait-related functional performance." (dated 2025-12-07). The values are transcribed unchanged into `PMC13212489-hop-tests.csv` (`Row` is the sheet row).

What the paper says about them:

- Abstract (Methods): "Eighty-six participants (43 RTS, 43 non-RTS) between 6 and 24 months post-ACL reconstruction completed 3D gait analysis and a standardized battery of single-leg hop tests."
- Section 2.5: "Distances were measured using a calibrated floor tape, and time was recorded using a digital stopwatch."
- Section 2.9: "Descriptive statistics were calculated for all variables and presented as means and standard deviations for continuous data".
- Table 3 caption: "Comparison of functional performance (hop tests) between RTS and non-RTS groups." It prints "162.34 ± 12.45" and "148.76 ± 14.33" for the single-leg hop, and so on for the other seven variables.
- Data availability statement: "The raw data supporting the conclusions of this article will be made available by the authors, without undue reservation." The Supplementary material section only links to the publisher's page.

## Finding

```python
import numpy as np
np.random.seed(42)
# (RTS mean, RTS sd, non-RTS mean, non-RTS sd), in the order of the sheet's columns and Table 3
params = [(162.34, 12.45, 148.76, 14.33),   # Single_leg_hop_cm
          (480.21, 25.32, 445.67, 28.21),   # Triple_hop_cm
          (470.78, 22.67, 437.12, 25.87),   # Crossover_hop_cm
          (1.92, 0.15, 2.13, 0.18),         # Timed_hop_sec
          (95.78, 3.45, 87.12, 4.78),       # LSI_single_hop
          (94.56, 4.10, 85.89, 5.45),       # LSI_triple_hop
          (93.89, 3.92, 84.45, 4.33),       # LSI_crossover_hop
          (96.45, 2.85, 88.34, 3.65)]       # LSI_timed_hop
for m1, s1, m2, s2 in params:
    rts = np.random.normal(m1, s1, 43)      # rows 2-44 of the sheet
    non = np.random.normal(m2, s2, 43)      # rows 45-87
```

- Each column is a normal draw with the group's printed mean and SD. The 16 blocks are consecutive stream positions 0-42, 43-85, ..., 645-687, and nothing is drawn before or after them.
- The sheet stores 16 significant digits (for example `168.5240912049898`); nothing is rounded to a measurement precision. A cell is counted as reproduced when it equals the generated value rounded to 16 significant digits. The unrounded generated values differ from the published ones by at most 5.7e-14 (`compare.csv`).
- The LSI columns are independent draws with their own parameters. Nothing in the sheet links an LSI value to the hop value in the same row (`checks.py`, item 6).
- The paper does not say that any of these values were simulated or randomly generated.

Run `python replay.py`; it prints `688 of 688 cells reproduced (8 columns x 86 rows; seed 42, 16 significant digits).` and writes `compare.csv`.

## Published vs generated values

Values are rounded for display only (full values in `compare.csv`). First, second and last rows of each group; `Row` is the sheet row.

**Hop distances and time** (published / generated)

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">Group</th><th colspan="2">Single_leg_hop_cm</th><th colspan="2">Triple_hop_cm</th><th colspan="2">Crossover_hop_cm</th><th colspan="2">Timed_hop_sec</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>RTS</td><td>168.5241</td><td>168.5241</td><td>503.3880</td><td>503.3880</td><td>469.0321</td><td>469.0321</td><td>1.986573</td><td>1.986573</td></tr>
<tr><td>3</td><td>RTS</td><td>160.6186</td><td>160.6186</td><td>488.5340</td><td>488.5340</td><td>478.5139</td><td>478.5139</td><td>2.036195</td><td>2.036195</td></tr>
<tr><td colspan="10">&hellip;</td></tr>
<tr><td>44</td><td>RTS</td><td>160.9002</td><td>160.9002</td><td>482.7332</td><td>482.7332</td><td>463.6328</td><td>463.6328</td><td>1.795651</td><td>1.795651</td></tr>
<tr><td>45</td><td>Non-RTS</td><td>144.4452</td><td>144.4452</td><td>431.4670</td><td>431.4670</td><td>456.7545</td><td>456.7545</td><td>2.029167</td><td>2.029167</td></tr>
<tr><td>46</td><td>Non-RTS</td><td>127.5728</td><td>127.5728</td><td>401.9258</td><td>401.9258</td><td>417.1270</td><td>417.1270</td><td>2.264513</td><td>2.264513</td></tr>
<tr><td colspan="10">&hellip;</td></tr>
<tr><td>87</td><td>Non-RTS</td><td>141.5698</td><td>141.5698</td><td>422.6560</td><td>422.6560</td><td>418.8126</td><td>418.8126</td><td>2.038750</td><td>2.038750</td></tr>
</table>

**Limb symmetry indices** (published / generated)

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">Group</th><th colspan="2">LSI_single_hop</th><th colspan="2">LSI_triple_hop</th><th colspan="2">LSI_crossover_hop</th><th colspan="2">LSI_timed_hop</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>RTS</td><td>94.1549</td><td>94.1549</td><td>89.7086</td><td>89.7086</td><td>95.8536</td><td>95.8536</td><td>98.9284</td><td>98.9284</td></tr>
<tr><td>3</td><td>RTS</td><td>96.5806</td><td>96.5806</td><td>86.1991</td><td>86.1991</td><td>90.0580</td><td>90.0580</td><td>100.3136</td><td>100.3136</td></tr>
<tr><td colspan="10">&hellip;</td></tr>
<tr><td>44</td><td>RTS</td><td>96.9591</td><td>96.9591</td><td>88.3477</td><td>88.3477</td><td>95.4363</td><td>95.4363</td><td>95.7496</td><td>95.7496</td></tr>
<tr><td>45</td><td>Non-RTS</td><td>96.0881</td><td>96.0881</td><td>93.3395</td><td>93.3395</td><td>82.6271</td><td>82.6271</td><td>87.3446</td><td>87.3446</td></tr>
<tr><td>46</td><td>Non-RTS</td><td>91.6630</td><td>91.6630</td><td>94.8551</td><td>94.8551</td><td>85.7047</td><td>85.7047</td><td>78.4964</td><td>78.4964</td></tr>
<tr><td colspan="10">&hellip;</td></tr>
<tr><td>87</td><td>Non-RTS</td><td>78.7132</td><td>78.7132</td><td>90.0069</td><td>90.0069</td><td>80.4570</td><td>80.4570</td><td>86.9719</td><td>86.9719</td></tr>
</table>

## Supporting observations

Run `python checks.py`; the numbers below are its output.

1. **Layout.** 43 "RTS" rows followed by 43 "Non-RTS" rows; 16 blocks x 43 = 688 draws, positions 0-687, no gaps.
2. **Table 3 holds the generator's parameters, not the sheet's statistics.** The sheet's group means and SDs, rounded to 2 decimals, equal the printed ones in 0 of 16 means and 0 of 16 SDs (for example single-leg hop, RTS: printed 162.34 ± 12.45, sheet 160.04 ± 11.60).
3. **Printed differences and intervals.** The 8 mean differences equal the differences of the printed means. The printed 95% CIs are within 0.015 of a pooled-variance t interval computed from the printed means, SDs and n = 43 + 43 in 1 of 8 rows (for example single-leg hop: printed 7.94 to 19.22, recomputed 7.82 to 19.34). The paper does not state how its intervals were computed. Every printed p-value is "<0.001", as are the recomputed ones.
4. **Group tests on the sheet's own values** are also all significant (p between 3.7e-05 and 5.0e-18), so the printed conclusion does not depend on which numbers are used.
5. **Precision.** Cells have 13 to 16 significant digits and 11 to 15 decimals; 0 of 688 have two decimals or fewer. A stopwatch time such as `1.986572914221934` s is stored to 15 decimals.
6. **Independence.** Within each group, the largest absolute correlation among the 28 column pairs is 0.33 (RTS) and 0.35 (Non-RTS); none reaches 0.5. Single-leg hop vs triple hop distance: r = 0.19 (RTS), 0.29 (Non-RTS). Single-leg hop vs `LSI_single_hop`: r = 0.05 and -0.15.
7. **Dates.** Section 2.1 says the study "was conducted between 5 December 2023, and 10 August 2024" and Section 2.3 says participants were recruited "between December 2024 and April 2025". The article was received on 8 December 2025.

## Not explained

- How the sheet's values came to equal a seeded generator's output. This repository does not establish that.
- The `Group` column is two blocks of labels and was not tested against any generator.
- The "Calculated" LSI columns: the sheet contains no involved/uninvolved-limb values, so the paper's formula `LSI (%) = (Involved Limb Performance/Uninvolved Limb Performance) × 100` (Section 2.6) cannot be checked against them.
- The paper's Tables 1, 2, 4 and 5 and the gait-asymmetry variables are not in the sheet and were not tested.
- How the printed confidence intervals in Table 3 were obtained (item 3).
- The date inconsistency in item 7.

## Open checks

- Obtain the authors' raw data (promised in the data availability statement) and compare it with the sheet.
- Check whether the Figure 1 bars (described in its caption as comparing "distances, timed hops, and limb symmetry indices" with error bars) are plotted from Table 3's printed means and SDs or from the sheet; the figure was not digitised here.
- No earlier version of the work (thesis, preprint, conference paper) was searched for.
- The papers listed under "Related reproductions" share authors and the same kind of match; their values were not compared with this sheet.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

Authors overlap (affiliation King Khalid University in each article; no ORCIDs are in the XML). Each linked repository reproduces a spreadsheet from that paper with `np.random.normal(mean, sd, n)` and the means and SDs printed in its tables, at the seed stated.

- [`J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception`](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception): Alkhamis et al. (2025), Journal of Orthopaedic Surgery and Research, doi:10.1186/s13018-025-05572-y; shared: Alkhamis, Koura, Alfaya, Reddy; seed 0.
- [`J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception`](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception): ALMohiza et al. (2025), Journal of Orthopaedic Surgery and Research, doi:10.1186/s13018-025-05683-6; shared: Reddy; seed 0.
- [`J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy`](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy): Alqahtani et al. (2025), Journal of Orthopaedic Surgery and Research, doi:10.1186/s13018-025-06054-x; shared: Kardm, Alyazedi, Reddy; seed 42.
- [`PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data`](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data): Alkhamis et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0298625; shared: Alkhamis, Reddy, Koura, Mukherjee; seed 0.
- [`PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia`](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia): Anand et al. (2025), PLOS One, doi:10.1371/journal.pone.0323457; shared: Ahmad, Mukherjee, Koura, Reddy; seed 42.
- [`Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception`](https://github.com/Metascience-Observatory-Reproductions/Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception): Kandakurti et al. (2025), Frontiers in Bioengineering and Biotechnology, doi:10.3389/fbioe.2025.1622679; shared: Reddy, Alkhamis, Koura, Alyazedi, Mukherjee; seed 42.
- [`Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data): Koura et al. (2026), Frontiers in Medicine, doi:10.3389/fmed.2026.1760680; shared: Koura, Elshiwi, Reddy, Melhat; seed 42.
- [`Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway`](https://github.com/Metascience-Observatory-Reproductions/Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway): Kardm et al. (2025), Frontiers in Aging Neuroscience, doi:10.3389/fnagi.2025.1615399; shared: Kardm, Alkhamis, Reddy; seed 42.
- [`Frontiers-in-Neurology-2025-PMC11834867-10.3389--fneur.2025.1524324-pppd-vrt-dizziness`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Neurology-2025-PMC11834867-10.3389--fneur.2025.1524324-pppd-vrt-dizziness): Alahmari et al. (2025), Frontiers in Neurology, doi:10.3389/fneur.2025.1524324; shared: Alshehri; seed 42.
- [`Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism): Reddy et al. (2025), Frontiers in Neurology, doi:10.3389/fneur.2025.1601778; shared: Reddy, Ahmad; seed 42.
- [`Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance): Koura et al. (2025), Frontiers in Pediatrics, doi:10.3389/fped.2025.1595125; shared: Koura, Elshiwi, Reddy; seed 42.
- [`Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition): Alkhamis et al. (2025), Frontiers in Psychiatry, doi:10.3389/fpsyt.2025.1610894; shared: Alkhamis, Koura, Mukherjee, Kardm, Alyazedi, Reddy; seed 42.
- [`Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults): Reddy et al. (2024), Frontiers in Public Health, doi:10.3389/fpubh.2024.1415882; shared: Reddy, Alkhamis, Koura, Mukherjee; seed 0.
- [`Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics`](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics): Alshahrani et al. (2025), Frontiers in Public Health, doi:10.3389/fpubh.2025.1497079; shared: Reddy; seed 42.
- [`PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm`](https://github.com/Metascience-Observatory-Reproductions/PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm): Reddy et al. (2024), PeerJ, doi:10.7717/peerj.17630; shared: Reddy, Alkhamis, Koura, Mukherjee; seed 0.
- [`PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain`](https://github.com/Metascience-Observatory-Reproductions/PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain): Reddy et al. (2025), PeerJ, doi:10.7717/peerj.20372; shared: Reddy, Alkhamis, Koura, Mukherjee, Alyazedi; seed 42.
- Related flagged paper (no reproduction repo yet): Raizah et al. (2026), Frontiers in Medicine, doi:10.3389/fmed.2026.1743180; shared: Reddy, Alyazedi, Alkhamis, Kardm, Koura, Mukherjee.
- Related flagged paper (no reproduction repo yet): Alkhamis et al. (2026), Frontiers in Medicine, doi:10.3389/fmed.2026.1772639; shared: Alkhamis, Reddy.
- Related flagged paper (no reproduction repo yet): Alshahrani et al. (2025), Frontiers in Aging Neuroscience, doi:10.3389/fnagi.2025.1656854; shared: Reddy.
- Related flagged paper (no reproduction repo yet): Kardm et al. (2026), Frontiers in Public Health, doi:10.3389/fpubh.2026.1689311; shared: Kardm, Reddy, Gautam.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table1.xlsx [Raw_Data], column 'Single_leg_hop_cm' | `np.random.seed(42)`, then `np.random.normal(162.34, 12.45, 43)` | — | 0–42 | 43 of 43 |
| F1B2 | Table1.xlsx [Raw_Data], column 'Single_leg_hop_cm' | `np.random.seed(42)`, then `np.random.normal(148.76, 14.33, 86)` | — | 43–85 | 43 of 43 |
| F1B3 | Table1.xlsx [Raw_Data], column 'Triple_hop_cm' | `np.random.seed(42)`, then `np.random.normal(480.21, 25.32, 129)` | — | 86–128 | 43 of 43 |
| F1B4 | Table1.xlsx [Raw_Data], column 'Triple_hop_cm' | `np.random.seed(42)`, then `np.random.normal(445.67, 28.21, 172)` | — | 129–171 | 43 of 43 |
| F1B5 | Table1.xlsx [Raw_Data], column 'Crossover_hop_cm' | `np.random.seed(42)`, then `np.random.normal(470.78, 22.67, 215)` | — | 172–214 | 43 of 43 |
| F1B6 | Table1.xlsx [Raw_Data], column 'Crossover_hop_cm' | `np.random.seed(42)`, then `np.random.normal(437.12, 25.87, 258)` | — | 215–257 | 43 of 43 |
| F1B7 | Table1.xlsx [Raw_Data], column 'Timed_hop_sec' | `np.random.seed(42)`, then `np.random.normal(1.92, 0.15, 301)` | — | 258–300 | 43 of 43 |
| F1B8 | Table1.xlsx [Raw_Data], column 'Timed_hop_sec' | `np.random.seed(42)`, then `np.random.normal(2.13, 0.18, 344)` | — | 301–343 | 43 of 43 |
| F1B9 | Table1.xlsx [Raw_Data], column 'LSI_single_hop' | `np.random.seed(42)`, then `np.random.normal(95.78, 3.45, 387)` | — | 344–386 | 43 of 43 |
| F1B10 | Table1.xlsx [Raw_Data], column 'LSI_single_hop' | `np.random.seed(42)`, then `np.random.normal(87.12, 4.78, 430)` | — | 387–429 | 43 of 43 |
| F1B11 | Table1.xlsx [Raw_Data], column 'LSI_triple_hop' | `np.random.seed(42)`, then `np.random.normal(94.56, 4.1, 473)` | — | 430–472 | 43 of 43 |
| F1B12 | Table1.xlsx [Raw_Data], column 'LSI_triple_hop' | `np.random.seed(42)`, then `np.random.normal(85.89, 5.45, 516)` | — | 473–515 | 43 of 43 |
| F1B13 | Table1.xlsx [Raw_Data], column 'LSI_crossover_hop' | `np.random.seed(42)`, then `np.random.normal(93.89, 3.92, 559)` | — | 516–558 | 43 of 43 |
| F1B14 | Table1.xlsx [Raw_Data], column 'LSI_crossover_hop' | `np.random.seed(42)`, then `np.random.normal(84.45, 4.33, 602)` | — | 559–601 | 43 of 43 |
| F1B15 | Table1.xlsx [Raw_Data], column 'LSI_timed_hop' | `np.random.seed(42)`, then `np.random.normal(96.45, 2.85, 645)` | — | 602–644 | 43 of 43 |
| F1B16 | Table1.xlsx [Raw_Data], column 'LSI_timed_hop' | `np.random.seed(42)`, then `np.random.normal(88.34, 3.65, 688)` | — | 645–687 | 43 of 43 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC13212489-hop-tests.csv` | the `Raw_Data` sheet of `Table1.xlsx`, transcribed |
| `replay.py` | regenerates the 688 values with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and diff for every cell |
| `checks.py` | recomputed statistics and consistency checks (needs `scipy`) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declared that financial support was received for this work and/or its publication. Deanship of Research and Graduate Studies, King Khalid University. Project no: RGP: 2/336/46."
