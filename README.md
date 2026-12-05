# Field-Exhale

Reproducible cosmological computation testing a scalar-field dark matter model with a
conformal interaction channel against DESI DR2 BAO, Planck-normalised background data
and the growth dataset fσ8.

## Model

Massive canonical scalar field with quadratic potential V(φ) = ½ m²φ² and a
conformal coupling to dark matter only (coefficient δc):

    Q_c = (δc/M_Pl) · ρ_c · φ̇,   Q_φ = −Q_c
    ρ̇_c + 3Hρ_c = Q_c
    φ̈ + 3Hφ̇ + V,φ = −(δc/M_Pl) · ρ_c

Ωc0 is not a free parameter: it is fixed by early-time matching as a function of
(M, δc). The sign of Q follows from the action and is not varied.

## Data

- DESI DR2 BAO: 13 components (BGS D_V; 6 bins of D_M and D_H, z = 0.295–2.33),
  official block covariance.
- Planck renormalisation of the background (§2.12 of the canon).
- Growth: fσ8.

## Status

- Background + BAO: validated. δc = 0 family: Δχ² = −1.37 vs ΛcdCDM
  (≈1.2σ, 1 dof); BAO + fσ8: Δχ² = −1.66. The gain is concentrated in a
  single bin (LRG2, z = 0.706); two bins disfavour the model.
- δc ≠ 0 channel: not supported by BAO alone; the only live application is the
  CMB transfer channel (ε ≈ 5.5% at δc = 0.06).
- CMB CPL projection of the family track: w0 + wa ≈ −1 (structural, no phantom).
- **Open issue:** CMB spectrum module (TT/TE/EE). Current spectrum differs from CAMB
  by 8.9% in TT; cause not identified. Normalisation of the mode, the 16π/9 prefactor
  and k-grid density are recorded as candidate sources (canon §4.9, plan 0–5).

## Repository layout

- `Linux/Канон/KANON.md` — project canon: all numbers with dates, status labels and protocols.
- `Linux/Канон/PROMPT.md` — operating instructions for the canon and the solvers.
- `Linux/Канон/kanon_nav.py` — section navigator:

      python Linux/Канон/kanon_nav.py list
      python Linux/Канон/kanon_nav.py show 4.9

- `Linux/Расчётные-машины/` — solvers and fitting scripts.
- `Linux/Данные-КМВ/`, `Linux/Чекпоинт/` — input data and run artifacts.
- Other project notes and reports are kept in their corresponding directories under `Linux/`.

## Status labels (canon)

| Label | Meaning |
|---|---|
| ✅ CANON | verified by a run; independent of the coupling sign |
| ⚠️ RECOMPUTE | depends on δc / coupling sign; numbers outdated |
| ⛔ VOID | computed on a Bianchi-violating background; historical only |
| 🔧 TOOL | code; status listed separately |
| 🔄 RECOMPUTED | recomputed on the current basis; valid as of the stated date |

## Conventions

- Results superseded by protocol or data errors are not removed; they are archived with
  the reason of supersession.
- A number is quoted only with its date and validating run; unlabelled numbers are not
  part of the canon.
- The canon is maintained in Russian; this README is the English summary.

## Disclaimer

This is work in progress. The CMB spectrum module is not validated; no cosmological
parameter constraints from this repository should be cited until §4.9 is closed.

## Warning!!! All computations were carried out by AI: DeepSeek (Flash 4.1, Free OpenCode), Copilot (GPT Luna 5.6, free), and Alisa AI. The author only provides general direction and does not claim to understand the subject.
