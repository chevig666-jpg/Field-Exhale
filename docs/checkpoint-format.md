# Data files

Two kinds of `.npz` live in `Linux/Данные-КМВ/` and `Linux/Чекпоинт/`: a
checkpoint (partial, one row per k point) and a finished `C_l` archive. Both
are written atomically: a temporary file is renamed over the target, so a
reader never sees half a file.

## Checkpoint: `cmb11b_checkpoint_<tag>.npz`

| Key | Type | Shape | Meaning |
|---|---|---|---|
| `ks` | float64 | `(N,)` | k grid, Mpc⁻¹, ascending |
| `TH` | float64 | `(N, lmax−1)` | Θ_l(k) for l = 2…lmax; one row per k |
| `EH` | float64 | `(N, lmax−1)` | reduced E transfer for l = 2…lmax; the `(l+2)!/(l−2)!` factor is applied only in C_l |
| `done` | bool | `(N,)` | row completed; unfinished rows are zeros |
| `lmax` | int64 | scalar | 1500 in production, so 1499 multipoles |
| `tag` | unicode | scalar | run tag, matches the file name |
| `solver` | unicode | scalar | label only, not a mode switch (see below) |
| `n_uniform` | int64 | scalar | nodes on the uniform χ grid |
| `a_tc` | float64 | scalar | 1/(1+z_tc) of the tight-coupling switch |

The `solver` string is recorded for provenance. The physics path does not read
it: the background and tight-coupling region use DOP853, the full hierarchy
uses Radau. Do not infer the integration method from this field.

Rows are independent: two runs with the same grid can be merged by copying
rows where `done` is true. The canon describes this as `--reuse-tag` and the
repair protocol.

## Finished archive: `cmb11b_cl_<tag>.npz`

Same keys as the checkpoint plus:

| Key | Type | Shape | Meaning |
|---|---|---|---|
| `Cl_dimless` | float64 | `(lmax−1,)` | TT alias, (16π/9)·A_s·∫ Θ_l² k^(n_s−1) dln k |
| `Cl_TT_dimless` | float64 | `(lmax−1,)` | same as `Cl_dimless` |
| `Cl_EE_dimless` | float64 | `(lmax−1,)` | (16π/9)·A_s·∫ E_l² k^(n_s−1) dln k, `E_l = EH·sqrt((l+2)!/(l−2)!)` |
| `Cl_TE_dimless` | float64 | `(lmax−1,)` | (16π/9)·A_s·∫ Θ_l E_l k^(n_s−1) dln k, one sqrt factor |
| `Cl_uK2` | float64 | `(lmax−1,)` | `Cl_dimless`·T_CMB², T_CMB = 2.7255e6 µK |
| `Cl_EE_uK2` | float64 | `(lmax−1,)` | `Cl_EE_dimless`·T_CMB² |
| `Cl_TE_uK2` | float64 | `(lmax−1,)` | `Cl_TE_dimless`·T_CMB² |
| `Cl_camb_uK2` | float64 | `(lmax−1,)` | CAMB 2.0.5 TT reference on the same cosmology |
| `Cl_camb_EE_uK2` | float64 | `(lmax−1,)` | CAMB 2.0.5 EE reference |
| `Cl_camb_TE_uK2` | float64 | `(lmax−1,)` | CAMB 2.0.5 TE reference |
| `ls` | int64 | `(lmax−1,)` | 2…lmax |

`old_cl.npz` has the same layout; it is the previous TT run used as the
comparison baseline. Older archives may also carry `main` and `extras` string
keys from before the layout was fixed.

## Verifying a file

    md5sum cmb11b_checkpoint_<tag>.npz
    python3 tools/inspect_checkpoint.py cmb11b_checkpoint_<tag>.npz

The inspector prints size, md5, every key with its shape and dtype, the number
of completed rows and whether `TH` contains NaN or Inf. The canon records the
md5 of every file that a result depends on; compare before trusting a copy.
