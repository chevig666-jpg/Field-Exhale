# Field-Exhale

Reproducible cosmological computation testing a massive scalar field with a
conformal coupling to dark matter against DESI DR2 BAO, the Planck-normalised
background, growth data and — in progress — the CMB.

**Status: work in progress** (canon 1.45, 5 December 2026). The family is
neither confirmed as a discovery nor excluded. The CMB module is not validated;
no TT/TE/EE constraints are claimed.

## Model

Massive canonical scalar field with quadratic potential V(φ) = ½ m²φ² and a
conformal coupling to dark matter only (coefficient δc):

    Q_c = (δc/M_Pl) · ρ_c · φ̇,   Q_φ = −Q_c
    ρ̇_c + 3Hρ_c = Q_c
    φ̈ + 3Hφ̇ + V,φ = −(δc/M_Pl) · ρ_c

Ωc0 is not a free parameter: it is fixed by early-time matching as a function of
(M, δc). The sign of Q follows from the action and is not varied. Baryons are
not coupled.

The coupling breaks φ → −φ, so two branches exist at δc ≠ 0. Branch B is
canonical; branch A is ruled out by the data at every δc ≠ 0 node of the
profile.

## Data

- DESI DR2 BAO: 13 components (BGS D_V; 6 bins of D_M and D_H, z = 0.295–2.33),
  official block covariance.
- Planck normalisation of the background (canon §2.12). The δc = 0 CMB control
  uses the fixed point ω_b = 0.02237, ω_c = 0.1200, h = 0.6890, Ωm = 0.2999.
- Growth: fσ8.
- CMB: own hierarchy and line-of-sight, compared with CAMB 2.0.5. Planck
  likelihood files are not redistributed; no CMB χ² is quoted.

## Status

The verdict depends on the background; the four configurations are not
interchangeable.

| Background | χ² (BAO) | Δχ² vs ΛCDM | Planck | Note |
|---|---:|---:|---|---|
| Ωm = 0.314 (early protocol) | 13.737 | +3.47 | not tested | superseded by Planck normalisation |
| Ωm = 0.300, δc = 0 | 8.897 | −1.374 | no (4σ) | gain incompatible with Planck |
| Planck-normalised, δc = 0 | 10.035 | −0.313 | yes | gain shrinks to −0.31 |
| Planck + channel, δc = 0.06 | 8.700 | −1.648 | yes | two extra parameters |

The channel removes the tension at the background level: at δc = 0.06 it raises
ρc at recombination by 5.5%, so Planck sees ω_c(rec) = 0.1200 against
ω_c(0) = 0.1137, and Ωm returns to 0.3002. The improvement is statistically
empty: Δχ² = −1.65 for two extra parameters, p ≈ 0.44; ΔAIC = +2.35 and
ΔBIC = +3.48 in favour of ΛCDM.

- **Profile (m, δc), 12 points** (canon §4.4). Minima: 9.259 at
  (m, δc) = (0.60, 0.045); 8.860 at (0.75, 0.060); 8.700 at (0.90, 0.060).
  m = 0.90 is the upper edge of the grid; the χ² separation between masses is
  0.116–0.160, below the 0.5 required by the protocol, and δc* shifts with m.
  Mass is not determined; m and δc are degenerate. This is a discrete map, not
  a posterior. A Gaussian Planck prior (σ(ω_c) = 0.0011) instead of the hard
  equality does not sharpen the peak: at m = 0.90 it gives δc ≈ [0.039, 0.090]
  (1σ, conservative grid edges), with Δχ²(δc = 0) = 1.92, i.e. ≈1.4σ.
- **Growth.** The fifth force gives μ = 1 + 2δc²Ωc/Ωm = 1.0060 (δc = 0.06) and
  1.0167 (δc = 0.10). With today's amplitude fixed, growth is 0.15–0.39% higher
  at z = 1, well below the fσ8 errors; the fσ8 χ² changes by −0.288 (13.431 vs
  13.719 at Ωm = 0.300).
- **ISW.** The baseline is closed: EdS 0, ΛCDM 1, matter+Λ 0.610. The old
  anchor 0.78 was low by 1.64. The family ISW on the horizon is not computed;
  the quasi-static estimate was withdrawn.
- **CPL.** The track satisfies w0 + wa ≈ −1 structurally (no phantom). A direct
  CPL fit gives a broad degenerate valley. The published DESI+CMB ellipse
  distance does not reproduce even for ΛCDM, so "sigma" claims are void.
- **CMB TT/TE/EE — step 0 closed, spectrum open.** The normalisation chain is
  closed analytically: Φ0 = 1, P_Φ = (4/9)P_ζ, prefactor 16π/9; the ratio 423
  is a diagnostic of one CAMB output, not a mode conversion. Step 0 now passes
  on a k-scan: the old 30.7% was an ODE-grid projection artifact, and the
  remaining low-k residual came from the quadrupole that was dropped by
  starting the full hierarchy at z = 1200. Starting at z = 1500 fixed low k
  but left a first-order tight-coupling closure error, visible at high k
  (k/opacity = 0.096 at k = 0.08); the final switch is z = 5000, where
  k/opacity ≤ 0.008. The full scan k = 0.005–0.08 gives Θ_l/Δ_l ≈ −1.499 to
  −1.502 (spread ≈0.20%), with 0.11–0.58% shape residual at LMAX = 120;
  re-projecting the saved sources to l = 300 gives 0.11–0.56% and all bands
  ≤ 0.75%. The CAMB reference uses BessIntBoost = 5, and 10 for l = 2 at
  k = 0.08; LMAX = 400 changes nothing. The one-line change A_TC = 1/5000
  is applied. `losfix` still stopped at 3/32; the k-grid and steps 1–2 are
  unblocked but not yet run. There is no TT/TE/EE spectrum and no χ².

## What is not claimed

- No discovery. The family is neither confirmed nor excluded.
- No measurement of m or δc. The 12-point map does not determine either.
- No CMB TT/TE/EE result. ε = 5.5% is a background estimate, not a spectrum.
- No σ-level exclusion from the DESI+CMB ellipse.
- No family ISW on the horizon.

## Repository layout

- `Linux/Канон/KANON.md` — canon: every number with its date, status and
  validating run; the single source of truth. Current version 1.45.
- `Linux/Канон/PROMPT.md` — operating procedure for the canon and solvers.
- `Linux/Канон/kanon_nav.py` — section navigator:

      python Linux/Канон/kanon_nav.py list
      python Linux/Канон/kanon_nav.py show 4.9

- `Linux/Расчётные-машины/` — solvers and fitting scripts; `Оптимизация/`
  holds the two-worker CMB branch.
- `Linux/Данные-КМВ/`, `Linux/Чекпоинт/` — input data, checkpoints and the
  file registry.
- `Linux/Отчёты-расчётов/` — numerical reports, including the 12-point profile.
- `Linux/Конспект-теории/` — public-facing essay (Russian).
- `Linux/Первоисточники/`, `Linux/Сторонний наблюдатель/` — history,
  protocols and an independent replication of the ISW baseline.

## Status labels (canon)

| Label | Meaning |
|---|---|
| ✅ CANON | verified by a run; independent of the coupling sign |
| ⚠️ RECOMPUTE | depends on δc / coupling sign; numbers outdated |
| ⛔ VOID | computed on a Bianchi-violating background; historical only |
| 🔧 TOOL | code; status listed separately |
| 🔄 RECOMPUTED | recomputed on the current basis; valid as of the stated date |
| ⏳ OPEN | protocol fixed, calculation not finished; no result may be quoted |

## Conventions

- Results superseded by protocol or data errors are not removed; they are
  archived with the reason of supersession.
- A number is quoted only with its date and validating run; unlabelled numbers
  are not part of the canon.
- The canon is maintained in Russian; this README is the English entry point.
  Directory names are Russian and are reproduced verbatim.

## Disclaimer

Work in progress. The CMB spectrum module is not validated; no cosmological
parameter constraints from this repository should be cited until §4.9 is
closed. This README is a reading aid — the canon prevails.

## License

MIT; see `LICENSE`.
