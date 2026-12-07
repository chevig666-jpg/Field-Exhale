# Reproducing the calculations

This file covers the CMB branch in
`Linux/Расчётные-машины/Оптимизация/`: the scalar-field background is solved
first, then one line-of-sight integral per k point, then the C_l sum. The
background, BAO and growth scripts in `Linux/Расчётные-машины/` follow the same
pattern; their protocols are in `Linux/Канон/PROMPT.md`.

## Environment

Python 3.14.10, numpy 2.5.5, scipy 1.18.1, camb 2.0.5 (used only for the CAMB
reference spectrum). Install with:

    pip install -r requirements.txt

No Planck likelihood files are needed or redistributed. The runs were made on
an 8-core ARM phone (Arch Linux ARM under proot); any x86-64 Linux works.

## What has to exist before a run

| File | Role |
|---|---|
| `grid_step1_khybrid_lowk_1606.npy` | the 1606-point k grid, Mpc⁻¹, ascending |
| `cmb_bg_stage1_planck.npz` | background table (`--bg-tag stage1_planck`) |
| `cmb11b.py` | physics: background, tight coupling, full hierarchy, `theta_l` |
| `diag_total.py` | `bf_bg`, the background interpolator |

`--grid-file` overrides `--nk`; without it the grid is built from
`--nk/--kmin/--kmax` (the historical `kconv32/64/128` checks).

## Inspect a result first

    python3 tools/inspect_checkpoint.py \
        "Linux/Данные-КМВ/cmb11b_checkpoint_stage1_planck_khybrid_lowk_ztc20k.npz"

It prints the keys, shapes, the completed-point count and the md5, without
loading the 19 MiB into a notebook.

## One k point

    cd "Linux/Расчётные-машины/Оптимизация"
    python3 cmb11b_cl.py \
        --grid-file grid_step1_khybrid_lowk_1606.npy \
        --tag repro_one --bg-tag stage1_planck \
        --only-index 100 --lmax 1500 --workers 1 --ztc 20000 \
        --no-sync

This writes `cmb11b_checkpoint_repro_one.npz` with a single completed row.
A full `C_l` file is written only when every row is done — the driver refuses
to integrate an incomplete grid on purpose.

## Small grid (32 points, minutes)

    python3 cmb11b_cl.py --nk 32 --tag repro_kconv32 --bg-tag stage1_planck \
        --lmax 1500 --workers 2 --ztc 5000 --no-sync

`--ztc` is the tight-coupling switch redshift; the production value for the
stage-1 rerun is 20000, the default is 5000.

## Full stage-1 grid (1606 points)

The exact command used for the run recorded in the canon:

    cd "Linux/Расчётные-машины/Оптимизация"
    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
    nice -n 10 python3 cmb11b_cl.py \
        --grid-file grid_step1_khybrid_lowk_1606.npy \
        --tag stage1_planck_khybrid_lowk_ztc20k \
        --bg-tag stage1_planck \
        --lmax 1500 --workers 6 --solver LSODA --n-uniform 10000 \
        --ztc 20000 --stall-timeout 3600 --sync-every 1

`--solver` is a recorded label, not a mode switch: the physics path is DOP853
across the tight-coupling switch and Radau on the full hierarchy (canon
§1.5x). `--workers` only sets how many k points run in parallel.

Outputs:

    cmb11b_checkpoint_<tag>.npz   # after every completed point (atomic)
    cmb11b_cl_<tag>.npz           # once all points are done

## Resume

Re-run the same command with the same `--tag`. The checkpoint is read at start,
completed rows are kept, missing rows are computed. `--stall-timeout` aborts a
worker that hangs; `--sync-every N` mirrors the checkpoint to the phone every N
points, `--no-sync` keeps it local.

If the checkpoint is lost, restore it before starting:

    omalauncher get 'Linux/Данные-КМВ/cmb11b_checkpoint_<tag>.npz' .
    # or from a GitHub release:
    curl -L -o cmb11b_checkpoint_<tag>.npz <release asset URL>
    md5sum cmb11b_checkpoint_<tag>.npz      # compare with the canon

## Outputs and units

`Cl_dimless = (16π/9)·A_s·∫ Θ_l(k)² k^(n_s−1) dln k`, `A_s = 2.1e-9`;
`Cl_uK2 = Cl_dimless·T_CMB²`, `T_CMB = 2.7255e6 µK`. Multipoles run
`l = 2…lmax`. See `docs/checkpoint-format.md` for every key.

## Expected runtime

Six workers on the phone complete roughly one k point per minute, so the full
1606-point grid takes about a day. One point on a single x86 core is a few
minutes. Memory is dominated by `TH`: 1606 × 1499 float64 ≈ 18 MiB.
