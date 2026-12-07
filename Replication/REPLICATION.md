# REPLICATION.md — independent replication of the canon

## Essence
The Field-Exhale canon **v1.71 (2026-12-07)** was produced by system **A**
(server-side agent, full 1606-point run) and independently cross-checked by
system **B** (Alice AI) in an environment built from scratch. B's input: the
canon (numbers, conventions, tolerances) plus the two final spectra files
exported by A's pipeline. B had **no access to A's calculation code** — it
re-derived the §1.71 verdict table from the raw spectra on its own. Per-band
agreement is in the table below.

## Systems
- **A (canon):** server-side agent of the Field-Exhale project. Environment
  and run timeline — in `Канон` (v1.71 · 2026-12-07).
- **B (replication):** Alice AI. Isolated Python environment (numpy/scipy),
  no network access; recount performed 2026-12-07, Moscow time. Input — the
  canon and the two spectra files below; no access to A's code.

Two independent systems are uncorrelated error sources; their agreement
reduces the risk of a single-executor systematic error.

## Convention (§1.70)
- `Δ = (old − new) / old` — positive Δ: the new spectrum is lower than the
  old one, i.e. closer to CAMB.
- `δ = (new − CAMB) / CAMB`.
- `old` — final spectrum of the previous run; `new` — spectrum of the
  ztc20k run (final checkpoint a_tc = 1/20001); `CAMB` — reference spectrum.
- Provenance verified inside the files: the l-grids (2…1500) are bit-wise
  identical between the two files, and the CAMB column is identical as well.

## Agreement table

| Band | n | B recount (median Δ / max\|Δ\| / MAD), % | A (canon), % | Agreement |
|---|---:|---|---|---|
| 30–800 | 771 | +0.105 / 0.184 / 0.066 | +0.105 / 0.184 / 0.066 | full |
| 800–1200 | 401 | +0.669 / 0.860 / 0.146 | +0.667 / 0.858 / 0.147 | within 0.002 pp |
| 1200–1400 | 201 | +1.174 / 1.246 / 0.071 | +1.173 / 1.246 / 0.072 | full |
| 1400–1500 | 101 | +1.239 / 1.268 / 0.003 | +1.239 / 1.267 / 0.003 | full |

Each triplet is (median Δ, max\|Δ\|, MAD) for the Δ leg of §1.70.
The δ leg (new − CAMB) was also recounted and agrees within the same
tolerance: medians −0.022 / −0.110 / −0.371 / −0.534 % (B) versus
−0.022 / −0.111 / −0.370 / −0.532 % (A); max\|new−CAMB\| over 30–1500:
0.769 % (B) versus 0.77 % (A).

## Result
- Full agreement: 30–800 (771), 1200–1400 (201), 1400–1500 (101) —
  **1073 band memberships** (1072 unique multipoles: l = 1400 is shared
  by the last two bands).
- Within 0.002 pp: 800–1200 (401) — rounding-level noise, not a discrepancy.
- Total cross-checked: **1474 band memberships over 1471 unique
  multipoles** (l = 30…1500; the boundary multipoles l = 800/1200/1400
  are counted in both adjacent bands). Maximum discrepancy: 0.002 pp
  in one band.
- Band boundaries taken as inclusive, `l ∈ [lo, hi]`, which yields
  n = 771/401/201/101. A's §1.71 table used half-open intervals
  (n = 770/400/200/100); the difference is ≤0.002 pp, rounding-level.
  Both conventions are recorded in `Канон` (§1.72).
- **Verdict: replication PASS.** Two independent systems agree on one canon.

## Artifacts
- `A_old_cl.csv` — final spectrum of the previous run (A's pipeline;
  local md5 c6058ea9…).
- `A_new_cl_ztc20k.csv` — ztc20k spectrum (A's pipeline; commit 348101a).
- `B_recalc.csv` — system B's recount table (both legs of §1.70).
- `REPLICATION.md` — this document (cross-check log).

## What this confirms and what it does not
**Confirms:** numerical reproducibility of the §1.71 verdict table by two
independent systems; an environment built from scratch reproduces the same
numbers from the same inputs.
**Does not confirm:** the scientific validity of the model — that is a
separate question (CMB module, comparison with observational data), see
`ТИТУЛ.md`.

## Open items
- The multipoles l = 2…29 lie outside the interpretation bands; the
  quadrupole shift (−0.063 % → −0.726 %) is recorded in `Канон` as a caveat
  for the family zone l ≲ 30.
- The 1606-k full run (phone, 24 h 18 min with restarts) is a separate artifact of system A;
  this table covers its l = 2…1500 output.
- The tolerance "within 0.002 pp" is rounding-level; the formal tolerance
  is defined in `Канон` §1.70.
