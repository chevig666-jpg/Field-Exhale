# Reproducing the calculations

This file covers the CMB branch in
`Linux/Расчётные-машины/Оптимизация/`: the scalar-field background is solved
first, then the T and E line-of-sight integrals per k point, then the C_l sum. The
background, BAO and growth scripts in `Linux/Расчётные-машины/` follow the same
pattern; their protocols are in `Linux/Канон/PROMPT.md`.

## Environment

Python 3.14.10, numpy 2.5.5, scipy 1.18.1, camb 2.0.5 (used only for the CAMB
reference spectrum). Install with:

    python3 -m pip install numpy==2.5.5 scipy==1.18.1 camb==2.0.5

The repository includes Plik Lite v22 data used by the criterion 4 replay. The runs were made on
an 8-core ARM phone (Arch Linux ARM under proot); any x86-64 Linux works.

## Criterion 4 and integrity regression

Extract the three NPZ assets of [criterion4-l2708-20261218](https://github.com/chevig666-jpg/Field-Exhale/releases/tag/criterion4-l2708-20261218)
into `Linux/Данные-КМВ/` in a fresh checkout. From the repository root run

    python3 -m unittest discover -s tests -v
    python3 tools/replay_criterion4.py

The second command checks the release manifest, recomputes P1 from the
uncoupled spectrum and replays the historical χ² and decision code.
Expected χ²(A) = 621.277544, GR,NL = 1278.097187. P2 still fails.
The replay does not solve the Boltzmann hierarchy again.

## C0 and early evolution replay

The [22 December release](https://github.com/chevig666-jpg/Field-Exhale/releases/tag/c0-ic-20261222) preserves the original
16 shard archives, all 162 C0 output rows, initial-state checks and
the LSODA traces. **C0 and IC-L both failed.** A successful replay
reproduces those failures. No new spectra or model fits are involved.

Starting in a fresh checkout of the release tag `c0-ic-20261222`,
use Python with NumPy and SciPy as above. CAMB is unnecessary for these
replays. Download the two extended backgrounds to `Linux/Данные-КМВ/`
and the files whose names start with `Field-Exhale-` to `Linux/Replication/`.
The 220,003-byte compact input `c0_early_nodes_20261222.npz` is already in
Git for the offline background check. Its copy in the release is identical.

    tag=c0-ic-20261222
    assets=Linux/Replication
    mkdir -p "$assets"
    gh release download "$tag" -p 'cmb_bg_*_early_20261222.npz' -D Linux/Данные-КМВ
    gh release download "$tag" -p 'Field-Exhale-*' -D "$assets"
    sha256sum -c Linux/Отчёты-расчётов/SHA256SUMS_C0_IC_20261222.txt

Alternatively, download the assets via the release page. For an offline
recount, keep C0 in its own directory. The IC-L archive adds files to IC1
without replacing any. The two pre-run archives are historical snapshots
and stay separate. From the repository root use

    assets=Linux/Replication
    scratch=$(mktemp -d)
    python3 -m zipfile -e "$assets/Field-Exhale-C0-50968750458-FAIL.zip" "$scratch/C0"
    python3 -m zipfile -e "$assets/Field-Exhale-IC1-20261222.zip" "$scratch/IC"
    python3 -m zipfile -e "$assets/Field-Exhale-IC-L-20261222.zip" "$scratch/IC"
    (cd "$scratch/C0" && python3 replay.py)
    (cd "$scratch/IC" && sha256sum -c SHA256SUMS_IC_L && python3 replay.py && python3 tests.py)
    (cd "$scratch/IC" && python3 L1/recount_lsoda.py --csv repeat.csv && cmp repeat.csv L1/exceedances.csv)

Expected results are 196 of 300 C0 comparisons over 0.2%, and
22, 9 and 4 of 162 IC-L endpoints over 10⁻⁶ at the three settings.
The IC1 kit includes the original failures and the unsuccessful order
forecast. The [IC-L protocol](Linux/Отчёты-расчётов/prereg_IC_L_20261222.md)
records the solver settings. The files in `tools/replication_20261222/L1/`
match the scripts in the IC-L archive and use the extracted IC1 inputs.
Use the archive root for those commands. The historical C0 launch
instructions below document the completed run. Keep new runs on hold.

## C0 start-time gate

See [the dated amendment](Linux/Отчёты-расчётов/amendment_C0_20261222.md).
From `Linux/Расчётные-машины/Независимый-эталон-C` run

    python3 c_validate.py background

The small early-node input reconstructs the two verified extended tables
in memory. Each compute job runs `python3 c_run.py --out rows --shard N`
for one distinct N in 0…15. Download all 16 artifacts to one new rows
directory. Keep the original artifacts. In the C directory run

    python3 c_validate.py start --rows rows > start.json

Exit 2 indicates a failed gate. Incomplete results cannot pass.
A passing start-time check alone leaves C0 open. No automatic C1 or C2.
Legacy checkpoint files without solver, driver or exclusion provenance
are preserved. Start with a new tag instead of attributing old rows
to a new version of the solver. Historical commands below describe
the original runs. Use a fresh directory and unused tag for a new run.

## What has to exist before a run

| File | Role |
|---|---|
| `grid_step1_khybrid_lowk_1606.npy` | the 1606-point k grid, Mpc⁻¹, ascending |
| `cmb_bg_stage1_planck.npz` | background table (`--bg-tag stage1_planck`) |
| `cmb11b.py` | physics: background, tight coupling, full hierarchy, `theta_l`, `E_l_uniform` |
| `diag_total.py` | `bf_bg`, the background interpolator |
| `tools/merge_checkpoint_shards.py` | merge strided shard checkpoints |
| `tools/compare_runs.py` | compare two run products by l bands |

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

The production E run uses the same grid and settings with the tag
`stage1_planck_khybrid_lowk_ztc20k_teee`; its checkpoint contains both `TH`
and `EH`. The older TT-only checkpoint `..._ztc20k.npz` has no `EH` and is
rejected by the current loader, so the E run needs a new tag.

Outputs:

    cmb11b_checkpoint_<tag>.npz   # after every completed point (atomic)
    cmb11b_cl_<tag>.npz           # once all points are done

## Sharded run on GitHub Actions

`.github/workflows/cmb-run.yml` is a `workflow_dispatch` job. It runs the same
driver in up to 16 strided shards, four workers per runner, then merges the shard
checkpoints and computes C_l in a final job. Inputs are the tag, the grid file,
`ztc`, `lmax` and `n_uniform`.

The shard command is the production command plus:

    --index-start "$SHARD" --index-stop "$NK" --index-step 16 \
    --checkpoint-every 5 --report-every 10 --no-sync --stall-timeout 3600

`--index-start/--index-stop/--index-step` select the strided subset; the
driver exits 0 when its subset is complete and does not try to integrate C_l.
`--no-sync` is required in CI because there is no phone. The shard job is capped at
200 minutes. The solver stops after 180 minutes so the last checkpoint can be
uploaded.

The merge job downloads the artifacts and runs:

    python3 tools/merge_checkpoint_shards.py \
        --output "Linux/Данные-КМВ/cmb11b_checkpoint_<tag>.npz" \
        --expect-tag "<tag>" shards/shard-*/*.npz
    cd "Linux/Расчётные-машины/Оптимизация"
    python3 cmb11b_cl.py ... --no-sync

The second command sees a complete checkpoint, skips the ODE solve, and writes
`cmb11b_cl_<tag>.npz` with TT/EE/TE and the CAMB comparison. The workflow
uploads `shard-<n>` (each shard checkpoint, including partial progress if the
job times out) and `final-<tag>` (merged checkpoint, final npz, run log).

Large `.npz` products are not committed: they stay in the workflow artifacts
(public repository, 90 days) or in a release. Git keeps the code, reports,
spectra and the manifest; `.gitignore` excludes the full E-run matrices.

## Resume

Re-run the same command with the same `--tag`. The checkpoint is read at start,
completed rows are kept, missing rows are computed. `--stall-timeout` aborts a
worker that hangs; `--sync-every N` mirrors the checkpoint to the phone every N
points, `--no-sync` keeps it local.

`--checkpoint-every N` saves the local checkpoint every N completed points;
`--report-every N` appends the run log every N points. The defaults are 1/1
for the phone protocol. The sharded workflow uses 5/10: a shard can lose at
most four points on a crash, and the report does not grow quadratically.

If the checkpoint is lost, restore it before starting:

    omalauncher get 'Linux/Данные-КМВ/cmb11b_checkpoint_<tag>.npz' .
    # or from a GitHub release:
    curl -L -o cmb11b_checkpoint_<tag>.npz <release asset URL>
    md5sum cmb11b_checkpoint_<tag>.npz      # compare with the canon

## Outputs and units

`Cl_dimless = (16π/9)·A_s·∫ Θ_l(k)² k^(n_s−1) dln k`, `A_s = 2.1e-9`;
`Cl_uK2 = Cl_dimless·T_CMB²`, `T_CMB = 2.7255e6 µK`. Multipoles run
`l = 2…lmax`. `EH` is the reduced E transfer; the `(l+2)!/(l−2)!` factor is
applied only when forming `Cl_EE` and `Cl_TE`. The driver writes
`Cl_EE_uK2`, `Cl_TE_uK2` and their CAMB counterparts. See
`docs/checkpoint-format.md` for every key.

## Expected runtime

Six workers on the phone complete roughly one k point per minute, so the full
1606-point grid takes about a day. The E hierarchy adds the polarization
equations; the 64-point pilot took 26 minutes on six workers. On GitHub,
use the runtime limits above and estimate completion from the live shard logs. One point on a single x86 core
is a few minutes. Memory is dominated by `TH` and `EH`: each is
1606 × 1499 float64 ≈ 18 MiB, so a full checkpoint is ≈ 38 MiB.
