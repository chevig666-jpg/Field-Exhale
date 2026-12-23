# Field-Exhale

Reproducible cosmological computation testing a massive scalar field with a
conformal coupling to dark matter against DESI DR2 BAO, the Planck-normalised
background, growth data and the CMB.

<!-- СТАТУС:НАЧАЛО -->
**Status:** work in progress · canon **2.45** · 2026-12-23
<!-- СТАТУС:КОНЕЦ -->

**22 December 2026 · Independent CMB check on hold.** The
[C0 start-time test](Linux/Отчёты-расчётов/report_C0_start_20261222.md)
exceeded its 0.2% limit in 196 of 300 comparisons. The revised
[initial conditions](Linux/Отчёты-расчётов/report_C_initial_20261222.md)
passed the early reference checks. The [standard LSODA stage](Linux/Отчёты-расчётов/report_IC_L_20261222.md)
still exceeded the endpoint bound in 22 of 162 cases. Four remained
after a hundredfold tightening. **C0 and IC-L are both FAIL / STOP.**
The earlier criterion 4 results below are unchanged.

[Canon in Russian](Linux/Канон/KANON.md) · [English canon](Linux/Канон/kanon_en.md) ·
[Release files and reading copies](https://github.com/chevig666-jpg/Field-Exhale/releases/tag/c0-ic-20261222) ·
[Offline verification](REPRODUCING.md#c0-and-early-evolution-replay)

The family is neither confirmed as a discovery nor excluded. Criterion 4 is
closed as of 18.12.2026 (canon 2.18) in the sense of the frozen
pre-registration: the δc = 0 control is complete (2267/2267 block and 71/71
tail), P1-dc0 PASS, the official lensed χ² over `plik_lite` TTTEEE PASS
(613 bins, Δχ² = −656.82 against the frozen GR,NL reference), P3 PASS and
A/B PASS. The verdict is compatibility, not proof: P2 failed (TE amplitude at ℓ = 40 and sign at ℓ = 400 and 1578), P1-family is not applicable (no admissible
same-physics CAMB reference for δc = 0.06), and nonlinear lensing is not
included — a declared limitation of the paper.

The frozen GR,NL control has a tabulated equation of state. On the same
613 bins the Plik Lite best-fit curve gives χ² = 584.29, the official
hybrid A gives 621.28 and direct linear lensing B gives 589.67.
The −656.82 difference applies only to the frozen control. It does not
establish a preference over optimized ΛCDM.

Title page: [`ТИТУЛ.md`](ТИТУЛ.md) · How to run: [`REPRODUCING.md`](REPRODUCING.md) ·
Canon: [English](Linux/Канон/kanon_en.md)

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
- CMB: own hierarchy and line-of-sight, compared with CAMB 2.0.5. Planck PR3
  spectra and the `plik_lite` v22 covariance are included as official, hashed
  primary sources (`Linux/Первоисточники/planck/`); the official lensed model
  χ² is computed in canon 2.18 with the caveats stated there.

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
  a posterior.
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
- **CMB TT — stage 1 finished, verdict E; the l > 1000 tail closed in §1.81.**
  The normalisation chain is closed
  analytically: Φ0 = 1, P_Φ = (4/9)P_ζ, prefactor 16π/9; the ratio 423 is a
  diagnostic of one CAMB output, not a mode conversion. The old 30.7% shape
  residual was an ODE-grid projection artefact; the remaining low-k error came
  from starting the full hierarchy at z = 1200. With the switch at z_tc = 5000
  (k/opacity ≤ 0.008) the k-scan gives Θ_l/Δ_l = −1.499…−1.502 (spread 0.2%).
  The 1606-point TT run at z_tc = 20000 finished on 07.12.2026 (24 h 18 min,
  6 workers). The shift against the z_tc = 5000 run is +0.105% (30–800),
  +0.667% (800–1200), +1.173% (1200–1400), +1.239% (1400–1500). The 1200–1400
  window exceeds the pre-registered +1.0% and no outcome A–D fits, so
  **verdict E**: the numbers are fixed and no verdict is passed for that
  comparison. The k = 0.2–0.3 tail (§1.81) then removed the high-l deficit:
  median δ in 1200–1400 goes from −0.37% to −0.01%, A_TT = 1.000051
  (least-squares scale, not a ratio of sums; §1.83), and the
  l > 1000 zone opens with k_max = 0.3 (2267 points). Against CAMB the combined
  spectrum has max |δ| 0.78% (at l = 432) and no high-l undershoot. The
  TT/TE/EE control at δc = 0 is closed (§1.77); the family l = 2708 r2 spectrum
  with the 71-point tail and the official lensed χ² are fixed in canon 2.18
  (18.12.2026): criterion 4 closed as compatibility, not proof, with
  `full_613` χ² 621.28 (Δχ² = −656.82 vs frozen GR,NL), P1-dc0 PASS,
  P1-family N/A, P2 failed forever, nonlinear lensing not included.

## Replication layers

| Layer | What it checks | Strength |
|---|---|---|
| GitHub smoke (`kconv64`) | code, environment, artifacts | smoke test, not physics |
| x86 ↔ ARM | architecture reproducibility | not physics |
| Recount B | numbers from ready spectra | not independent physics |
| Third-party observer | ISW physics | external anchor |

Automated checks verify reproducibility, not physics.

## What is not claimed

- No discovery. The family is neither confirmed nor excluded.
- No measurement of m or δc. The 12-point map does not determine either.
- No CMB TT/TE/EE constraint or proof of the family. Criterion 4 is closed as
  compatibility, not proof (canon 2.18): P1-family is not applicable (no
  admissible same-physics CAMB reference for δc = 0.06), P2 failed forever
  (linear prediction at l > 1000, TE), and nonlinear lensing is not included.
  The lensed χ² is a comparison within the declared linear approximation; no
  σ-level exclusion or parameter measurement follows. ε = 5.5% is a background
  estimate, not a spectrum.
- No σ-level exclusion from the DESI+CMB ellipse.
- No family ISW on the horizon.

## Repository layout

- `ТИТУЛ.md`, `ТИТУЛ.txt` — English title page; the canon version is generated.
- `REPRODUCING.md` — environment, commands, expected runtimes.
- `docs/checkpoint-format.md` — every key in the `.npz` files and their units.
- `tools/` — `sync_status.py` (canon version → documents),
  `inspect_checkpoint.py` (keys, shapes, md5 of a result file).
- `Linux/Канон/KANON.md` — canon: every number with its date, status and
  validating run; the single source of truth, Russian.
- `Linux/Канон/kanon_en.md` — the English canon, a full translation kept in
  step with the Russian one; folder names stay Cyrillic, with a
  "Cyrillic ↔ English" path map. Both share one version number.
- `Linux/Канон/PROMPT.md` — operating procedure for the canon and solvers.
- `Linux/Канон/kanon_nav.py` — section navigator:

      python Linux/Канон/kanon_nav.py list
      python Linux/Канон/kanon_nav.py show 4.9

- `Linux/Расчётные-машины/` — solvers and fitting scripts; `Оптимизация/`
  holds the CMB branch: `cmb11b.py`, the driver and the 1606-point k grid.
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
- The status line at the top of this README is generated by
  `tools/sync_status.py`; the rest of the file is written by hand. The canon
  version is propagated into `README.md`, `Linux/README.md` and `ТИТУЛ.md`;
  CI fails if the copies disagree.

## Disclaimer

Work in progress. Criterion 4 is closed as of 18.12.2026 (canon 2.18) as
compatibility, not proof: the δc = 0 control is complete (2267/2267 block and
71/71 tail), P1-dc0 PASS, the official lensed χ² PASS (`full_613` 621.28,
Δχ² = −656.82 against frozen GR,NL), P3 and A/B PASS; P2 failed forever,
P1-family is not applicable, and nonlinear lensing is not included. No
discovery, parameter measurement or σ-level exclusion is claimed, and no
cosmological parameter constraints from this repository should be cited. This
README is a reading aid — the canon prevails.

## License

MIT; see `LICENSE`.


## A note on how this was made

This project is the result of a conceptual study of the relation between time
and matter, embodied in code through the OmaLauncher mobile development
environment. The author acted as a "conductor": he used AI models to turn a
philosophical hypothesis into a working software system, with GitHub Actions as
the cloud computing core. The whole cycle — from the architectural idea on a
smartphone to the automated code run — shows that technological constraints are
not an obstacle to building complex technical systems.

The author did not perform the calculations or write the code. His role was
direction and editorial judgment: choosing what to pursue, stopping lines that
had stalled, and deciding what was ready to publish. The calculations and
drafts were produced by AI assistants (DeepSeek, Copilot, Alisa). He does not
claim professional expertise in cosmology. The basis for every number is not
the author's authority but the canon: a run, a date and a status.

- Development tool: [OmaLauncher](https://github.com/SimonSchubert/omalauncher)
- Device: IQOO VIVO 15R 12/512, Snapdragon 8 Gen 5 (Adreno 829)
