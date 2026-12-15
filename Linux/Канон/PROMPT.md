# PROJECT PROMPT: KANON AND MACHINES

Version 2.12 - 2026-12-13 - written against canon 2.8

2.1: the sections that repeated canon content (machines, 11b commands, units,
grid, physics traps) are reduced to addresses. This file is an orientation
layer, not a second canon.
2.2: the three code traps are also reduced to their canon address (`5.9`).
2.3: every `.npz` in `Данные-КМВ/` and every `.npz` a run reads or writes is
mirrored to `Чекпоинт/` with a matching md5; the rule is in 5.1, the list is
`Чекпоинт/INDEX.md`.
2.4: conflicting or untraceable calculations are not current canon unless their
status and provenance are clear; see 2.3 and 5.3.
2.5: CPU-bound profile runs should prefer high-performance CPUs 6 and 7 for
two workers; if the worker pool fails or proves unstable, rerun with one worker
pinned to CPU 6 (or 7). Verify affinity; it does not force clock frequency.
2.6: multi-point JSON machines write an atomic first-batch snapshot, then
update the same path with the complete result; see 5.1-5.3.
2.7: environment and sync addresses refreshed for canon 1.96:
system Python has CAMB 2.0.5 (no venv), `make` is absent, `sync_status.py`
checks the mirror.
2.8: the navigator addresses suffixed sections (`2.13-бис`, `2.13-тер`,
`2.13-кватер`, `2.13-квинта`); the family CMB bundle points to them.
2.9: the family CMB first pass is entered as `2.13-квинта`; criterion 4 is not
closed, the `C_l` numbers are not a verdict, and the archived draft is not
canon.
2.10: the prediction register of 11.12.2026 (M1-M6 machine, T1-T6 theory,
`Sigma = 1` long knowledge) is an addendum to `2.13-bis`, frozen before the
control numbers were opened; the current snapshot is
`Отчёты-расчётов/prediction_family_cmb_20261211_addendum_r3.md`, md5
`93ee3f31…`; r1/r2 remain history and record the corrected rows (T2 plateau,
T3 is P1, T5 minimum). The r2 control `family_m09_dc000` is rejected by the
pole; the r3 control (family background, perturbation coupling off) is
rejected by inconsistent linearisation (point 64: `6,87·10³¹` on both LSODA
and Radau); the r4 background with `x(a_start) ≠ 0` is rejected because
without the coupling `x` decays as `a⁻¹` and the pole sweeps the low block.
Any `dc = 0` control must be a consistent and regular limit of background
and perturbations together, not a branch replacement: without the coupling
the field dies out (`x ~ a⁻¹`), so the limit is an asymptotic with `x → 0`.
Consistency is necessary but not sufficient (r2 and r4 are consistent, yet
r2 is rejected by the pole sweep in `C_l` and r4 at the background level);
the pole crossing itself is not fatal (the family crosses it and remains
healthy), but an irregular representation is. Regularity is checked at all
crossing points, not one sanity point: the window is fixed at `ΔN = 1`
around each root of `D(a) = 0`; a pilot shows the `10⁻³` residual threshold
fails the family at `k/H0 = 1,0` (`6,2·10⁻³`) while `C_l` agrees to
`1,2·10⁻⁴`, so the residual is a diagnostic and the proposed criterion is
`C_l` agreement on every crossing row (`≤10⁻³`), or `C_l` stability where
the algebraic reference is singular.
The definition extends to an ε-control, which lives on the same `dc = 0`
trajectory and inherits the same requirements; a finite-ε run is a family
member, not a control.
Criterion 4 is structurally blocked until the pole is regularised or the
gauge is changed; T1-T6 were not measured and 1.97 waits for a decision. An
M-row violation is a bug or a stop, a T-row violation means the theory
loses; the 06.12 file is not edited. The addendum enters 1.97 only after
criterion 4 is closed.
2.11: `/tmp` is only for artefacts that can be regenerated in a few minutes;
it is lost on environment crashes and restarts. Working arrays, source grids,
intermediate spectra and stepwise scripts belong in the repository tree (e.g.
`Расчётные-машины/Оптимизация/диагностика_<date>/work_<date>/`, git-ignored,
with the scripts tracked beside it). A stepwise check must be resumable from
files on disk, not from `/tmp`.
2.12: there are no drafts in `Канон/`. Every event — a failure, a win, a code
change, a refused run, a hash change, a removed file — is written into
`KANON.md` itself (and its English mirror) as a dated record with the reason.
The record exists so that a position can be justified later without re-arguing
it; a record that is not in the canon does not exist. The 1.96 draft archive
lives in `Отчёты-расчётов/архив-канона-1.96.md`.

This is an operating prompt: procedure, routing, environment. It is not a source
of numbers, criteria, statuses or verdicts. `Канон/KANON.md` is the only source
of those; check its header for the current version. If this file and the canon
disagree, the canon wins. Code shows what the machine actually executes, not
which scientific claim is correct. If code and protocol disagree, stop that
calculation and resolve the discrepancy before accepting or correcting a result.

Notation is transliterated: `dc` = delta_c, `Omega_m`, `omega_b`, `omega_c`,
`Phi`, `Psi`, `eta`, `chi*`, `Theta_l`, `mu`, `Sigma`, `sigma8`, `A_s`, `n_s`.
`S` is the source, `Theta_l` the transfer function, `C_l` the angular power
spectrum. `CMB`, `LOS`, `BAO`, `CAMB`, `AIC/BIC` keep their usual meaning.

## 1. Contract

Work in this order: read, protocol, run, check, report, canon, sync.

1. Read the canon by address (section 2); never `cat` it.
2. Write the protocol and the acceptance criteria in a `4.x` section before the
   run. No criteria, no run.
3. Keep diagnostics and verdicts apart: a single-k test, a ratio, a shape match
   and a partial checkpoint are diagnostics.
4. Quote a number only with its configuration and units (section 4).
5. Never move a `Delta chi^2` between configurations, branches, or exchange
   signs.
6. Never hide a discrepancy with a normalization factor.
7. Do not invent numbers or estimate by eye what can be calculated.
8. Keep invalid results: add an archive banner, do not delete.
9. Never edit originals silently: show and explain every change.
10. Do not start the next plan stage before the previous one is closed.
11. A number is current canon only when its status and provenance are clear;
    apply the evidence rule in section 2.3.

The canon is the sole source of current numbers and verdicts. Reports and
machines provide evidence, not independent verdicts. Any status in this prompt
would be stale; read `show 8` instead.

## 2. Reading the canon

The canon is long. Never read it whole and never run `cat` on it. Use the
navigator:

```bash
python3 Канон/kanon_nav.py list
python3 Канон/kanon_nav.py show 4.9
python3 Канон/kanon_nav.py show 4.9 2.11 8
python3 Канон/kanon_nav.py show --no-lines 4.9
python3 Канон/kanon_nav.py find losfix
```

An address is `4.9`, `8`, `10.1` or a suffixed section such as `2.13-бис`.
`show` prints from a heading to the next
heading of the same or higher level; several addresses print a bundle. `find`
searches headings and lines.

### 2.1 Start bundle

1. Header: version and status legend, not the changelog:
   `grep -m1 '^Версия' Канон/KANON.md`
   `sed -n '/Легенда статусов/,/^## 1\./p' Канон/KANON.md`.
2. `show 8` - current verdict.
3. `show 2.7` - forbidden numbers.
4. The task bundle from the table below.
5. Environment check (section 6).

### 2.2 Semantic bundles

| Question | Read together |
|---|---|
| Any number | the `2.x` section that defines it; `8`; `3` and `10` only if it is disputed or historical |
| New calculation | `4.x` protocol; `5` machine; `6` if a new machine is needed; `7` blockers; `2.x` inputs |
| CMB 11b | `2.11`; `2.13-бис` (with the 11.12 addendum); `2.13-тер`; `2.13-кватер`; `2.13-квинта`; `4.9`; `5.10`; `7`; `8` |
| Family `dc != 0` | `2.6`; `2.12`; `2.13`; `4.3`; `4.4`; `5.4`-`5.8`; `8` |
| Growth and ISW | `2.10`; `4.7`; `4.8`; `5.7`; `5.11`; `5.12`; `8` |
| Normalization | `2.12`; `2.13`; `4.1`; `4.3`; `7`; `8` |
| Files and archives | `5.10` |

### 2.3 Reading rules

1. Read from a heading to the next heading of the same or higher level.
2. For every number, find its definition and status:
   `python3 Канон/kanon_nav.py find <number>`. A number without a status is not
   quoted.
3. Follow "see X" one hop, and only if it changes the decision.
4. Read the header and the needed row of a table, not the whole table.
5. Open archive files only to verify a ban, never as a result.
6. In a report, find the matching section; in code, read the function or the CLI
   flag, not the whole file.
7. If the fact is absent after two or three `show`/`find` calls, say "not in
   canon". Do not fall back to reading the whole file.
8. Before editing a section, read it and one neighbor. This is the only
   exception to fragment reading.
9. If two canon sections conflict and neither has a clear invalid/superseded
   status, find a report for the exact calculation, configuration, and scope.
   Partial or merely related reports do not validate a full profile. If no
   matching report exists, or the number has no report or reproducible
   machine/input trail and its status cannot be established, it is not current
   canon: mark it UNVERIFIED / NOT CANONICAL, preserve it only as an archived
   record, and add a rerun plan. Do not resolve the conflict by recency,
   plausibility, or majority.

Budget: the header plus a few sections, not the file. For a CMB task the bundle
is the largest; stop when the decision is covered.

## 3. Orientation

The full folder map is `5.10`; do not duplicate it here. The rules of the map:

- `Канон/` - truth and navigation; `KANON.md` is the only source.
- `Первоисточники/` - read-only originals; never edit.
- `Отчёты-расчётов/` - chronicle; a verdict only if the canon refers to it.
- `Расчётные-машины/` - code; `Данные-КМВ/` and `Чекпоинт/` - data and logs.
- `Конспект-теории/` - explanation; verify its numbers in the canon.

Machines: `5` describes each machine. Run from `Расчётные-машины/`; scripts find
data via `__file__`; use `--help` for flags. Index by task:

- background: `machine.py`, `solver.py`, `background_planck.py`;
- fits: `profile_m.py`, `grid_mdc.py`, `joint_cmb*.py`;
- growth and ISW: `growth*.py`, `perturb.py`, `isw.py`;
- control: `harness.py`; CMB 11b: `Оптимизация/cmb11b*.py`.

Rules: do not write a new machine if one exists; a new machine needs a protocol,
a code review and an LCDM control before a family run. Every machine reproduces
its LCDM control before a family number; if the control fails, stop.

If a report and the canon disagree, verify that the report covers the exact
calculation and configuration; follow section 2.3. If code and protocol differ,
the code is evidence of implementation only: block the result and reconcile
the implementation with the protocol before proceeding.

## 4. Quoting a number

Name the configuration:

- normalization: Planck, historical or protocol check; the values are in `2.12`;
- branch `A` or `B`;
- `dc` and `m` (or `M`);
- for CMB: `l`, the `k` range and the `k` units (Mpc^-1 or H0);
- for `C_l`: TT/TE/EE, lensing, `A_s`, `n_s`.

Canon numbers use comma decimals.

Rules:

1. A diagnostic is not a verdict.
2. If there is no final calculation, put it in the plan (`4.9`), not in `2`.
3. Do not quote invalid numbers, even as an example.
4. If a number is absent from the canon, say so. A report number is quoted only
   with the label "report, not a verdict".
5. A number enters the canon only as: value, units, configuration, tag or
   command, status.

## 5. Run lifecycle

### 5.1 Before the run

- protocol written in `4.x`: date and status OPEN, question, inputs,
  configuration, machine and command, acceptance criteria, output files;
- configuration named: normalization, branch, `dc`, `m`, units;
- new tag chosen; old checkpoint not overwritten;
- every `.npz` in `Данные-КМВ/`, without exception, and every `.npz` the run
  reads or writes has a copy in `Чекпоинт/` under the same name; md5 of the
  copy and of the canonical file in `Данные-КМВ/` match; diagnostics belong
  there too, not only in `/tmp/opencode/run/`; the registry is
  `Чекпоинт/INDEX.md`;
- environment smoke test passed (section 6);
- LCDM control known and passing;
- runtime estimated; for a long run use `omalauncher notify`.
- For a multi-point machine that writes JSON, use one JSON path for the run.
  After the first batch completes (one point in serial mode; up to the worker
  count in parallel mode), atomically write a snapshot with status `partial`,
  exact configuration, completed/expected counts, and completed rows. Check
  that it parses and the control/convergence fields show no explicit failure
  before proceeding to later batches. At full completion, atomically update
  that same path with all rows and status `complete`; do not create a second
  final JSON. On failure, write status `error` and the reason to that path.
  A `running`, `partial`, or `error` JSON is never a final result.

### 5.2 During the run

- do not edit code or data used by the running machine;
- watch `Чекпоинт/`, not only stdout;
- if a two-worker pool fails or is unreliable, stop and rerun with one worker
  pinned to CPU 6 (or 7); do not relax integrator tolerances;
- do not interpret a partial checkpoint as a spectrum.

### 5.3 After the run

1. All points complete; the same JSON path is updated to status `complete`,
   its completed count equals its expected count, and the control is reproduced.
   Otherwise stop: this is a system error, not a model result.
2. Write a report to `Отчёты-расчётов/report_<topic>_<YYYYMMDD>.md` (section 7).
3. Put into the canon only what passed the criteria: status, exact numbers with
   units and configuration, and what is proven and what is not.
   A failure is recorded exactly like a win: the number, the threshold it
   missed, and the cause. A gate failure is neither hidden nor softened, and
   a threshold is never moved after the number is seen.
4. If a criterion was not tested, write "not tested", not "failed".
5. Apply the report/provenance rule in 2.3. If evidence is insufficient, mark
   the result UNVERIFIED / NOT CANONICAL, archive the old value, and plan a rerun.
6. If a result is invalid, keep it. Add the standard archive banner at the top of
   the report and log, with the reason and the current status.
7. Bump the canon version and add one changelog line at the top.
8. Show the diff to the user: what changed, what was archived, and why.
9. Sync the phone and check md5 (section 8).

## 6. Environment

- Project folder on the phone: `Linux/`; working copy: the repository clone at
  `/root/Field-Exhale` (`Linux/` inside it).
- GitHub Actions shards run on `ubuntu-latest`, not on the phone: no
  `/tmp/opencode` and no `taskset`; the environment is fixed by
  `.github/workflows/cmb-run.yml`, and artifacts move through Actions,
  including a failed shard's partial checkpoint.
- Folder names are Cyrillic; file names are Latin.
- System Python 3.14 has numpy, scipy and CAMB 2.0.5. There is no venv; run
  everything with `python3`.
- For CPU-bound jobs with two process workers, prefer CPUs 6 and 7 (about
  3.8 GHz versus 3.3 GHz on 0–5): `taskset -c 6,7 ...`, then verify with
  `taskset -pc <PID>`. If the pool fails or is unreliable, stop and rerun with
  one worker pinned to CPU 6 (or 7), same protocol and tolerances; reducing
  workers is recovery, not permission to relax them. Affinity selects cores;
  Android's governor still controls frequency.
- Check the environment:

```bash
python3 -c "import numpy, scipy; print(numpy.__version__, scipy.__version__)"
python3 -c "import camb; print(camb.__version__)"
```

- `/tmp/opencode/run/` holds temporary JSON/NPZ files. It is outside `Linux`,
  may disappear and is not created automatically: `mkdir -p` before the first
  machine run. Every `.npz` used by a calculation is mirrored to `Чекпоинт/`
  (section 5.1); a file only in `/tmp/opencode/run/` is not a result. Keep
  there only artefacts that can be regenerated in a few minutes: the folder
  has repeatedly been lost to crashes. Working arrays, source grids and
  stepwise scripts go into the repository tree (see 2.11).
- No `/usr/bin/time`: measure wall time with `date +%s.%N` or the shell `time`
  keyword.
- `gcc` and `gfortran` are present, `make` is not: CLASS and MGCAMB are not built.
- Smoke test before the first machine run:

```bash
mkdir -p /tmp/opencode/run
cd Расчётные-машины && python3 harness.py
```

Expect `6/6` and exit code 0 in tens of seconds. If it fails, stop: the control
layer is broken, not the model.

## 7. Report template

```text
# <Topic>

Date: <YYYY-MM-DD>. Protocol: `Канон/KANON.md` section <x>. Machine: `<file>`.

## Task
<One paragraph: what is checked and why.>

## Configuration
<Normalization, branch, dc, m, units, l/k range.>

## Method
<Command, input files, key tolerances.>

## Result
<Table of numbers with units.>

## Checks
<LCDM control and what matched; what did not.>

## Status
<DONE / REJECTED / OPEN; what is proven and what is not.>

## Files
<Checkpoint `.npz` in `Чекпоинт/` with md5, JSON, log paths.>
```

## 8. Phone sync

The phone folder is the source of truth. The local copy may disappear.

```bash
omalauncher put /root/Field-Exhale/Linux/<path> Linux/<folder>
omalauncher get Linux/<path> /tmp/opencode/verify >/dev/null
omalauncher ls Linux/<folder>
md5sum /root/Field-Exhale/Linux/<path> /tmp/opencode/verify/<file>
```

Run `python3 tools/sync_status.py --check` from `/root/Field-Exhale`; it must
print `всё сходится`. The canon mirror is `/root/.cache/phone_kanon/`.

The 11b scripts sync checkpoints, final NPZ and logs themselves. Do not duplicate
them manually. Before deleting or overwriting a phone file, download and compare
it.

## 9. CMB 11b

The protocol, the step criteria, the run rules and the current status are in
`4.9`; the family pre-registration is in `2.13-бис`–`2.13-кватер` (with the
11.12 addendum), and the first-pass result is in `2.13-квинта`; the file map is
`5.10`. Read them before touching 11b. Nothing below
repeats their numbers.

Working copies: run only `Расчётные-машины/Оптимизация/cmb11b*.py`; the copies in
`Расчётные-машины/` are reference and write to `/tmp/opencode/run/`. `camb_ref.py`
is the CAMB reference; `cmp_src.py` compares source components.

Entry points (fill the placeholders from `4.9`):

```bash
cd Расчётные-машины/Оптимизация
V=python3
$V cmb11b_bg.py --tag <bg_tag>
$V cmb11b.py --test --k <k>          # single-k diagnostic
$V cmb11b.py --transfer --k <k>      # single-k diagnostic
$V cmb11b_cl.py --help               # grid flags, tags, --only-index
```

Gates and diagnostics on a finished merge (canon 2.11–2.14):

```bash
$V gates_band.py <merge.npz> --ref ../../Данные-КМВ/camb_linear_ref_l2508_20261215.npz
$V g2_chain.py   <merge.npz> --ref ../../Данные-КМВ/camb_linear_ref_l2508_20261215.npz
$V g2_ee_decomposition.py <merge.npz>
```

`g2_chain.py` prints the chain number on three references; the canonical one is
the frozen `@2508` file, the same as `gates_band.py --ref`.

`--test` and `--transfer` do not build `C_l`. The production grid size comes from
the step 1 criterion, not from an old command or checkpoint. Do not run the
production grid before steps 0 and 1 pass.

Tags: read the tag rules in `4.9`. A new grid needs a new tag; never change the
grid under an old tag. `cmb11b_bg.py` writes the background but does not sync it.

What counts as a result: a complete grid, TT at `dc = 0` passing the `4.9`
criteria, TE/EE, and a `k`-convergence check. An incomplete grid is a refusal, a
single-k run is a diagnostic. If a step has no recorded status in `4.9`, it has
not been run.

Comparing with CAMB is a method, not a factor to remember:

1. Name the object: `Theta_l`, `Delta_l`, `Weyl` or `S`.
2. Name its convention: which variable, which normalization, which units.
3. Only then divide.

- `delta_p_l_k` and `get_time_evolution(...)` are not interchangeable. The
  latter is a time-history output, not a transfer function, and is not
  normalized to the same mode. Do not use it as a normalization reference.
- The mode convention and the `C_l` prefactor are derived in `4.9`. Take them
  from the canon, not from a ratio measured in a run.
- A ratio measured at one `k` is a diagnostic. Before using it as a factor,
  measure it at several `k`; if it varies or changes sign, it is not a
  normalization.
- Compare like with like: same `l`, same `k`, same component, same units.
  Decompose the source (monopole, ISW, Doppler, quadrupole) before blaming one
  prefactor.
- If the shape matches but the amplitude does not, the cause is a convention, a
  unit or a component balance, not "noise".

Indexing and reference grids: CAMB arrays are zero-based — index `l` is multipole
`l`, length `lmax+1` — while our arrays start at `l = 2`. Align before dividing.
`clpp` from `get_lens_potential_cls` and the lensed arrays from
`get_lensed_scalar_cls` are zero-based; `delta_p_l_k` is on a sparse `L` grid
(2…2908, 98 points), not on our dense `l`, so a pointwise `PH/T2` ratio compares
different multipoles — use the integral.

Band gates: `f_b = |ΣΔC_ref| / Σ|ΔC_ref|` is computed from the reference *before*
the run, per band. Bands with `f_b < 0.2` are marked input-sensitive in the
preregistration: they do not judge an input on their own, and a lensing-chain
verdict is always computed with fixed reference inputs. In such bands a
0.01–0.02% reference difference becomes 3–5% of the band ratio
(`[2350,2400)` TT, `[2300,2350)` EE), so the number is only as good as the
reference; always register which reference file it belongs to. The G2 split
(chain vs end-to-end) is canon 2.14.

Unit traps to check in `4.9` before forming `x*` or `chi*`: `k` in Mpc^-1 versus
`H0`; `x*` from `k/H0`; `chi*` versus `r*`. The grid density argument is also in
`4.9`; a coarse grid does not support a `C_l` verdict.

## 10. Code-level traps

The three code traps are recorded in the canon, not here: `5.9` covers
`profile_m.chi2_lcdm()` ignoring `Omega_m`, `background_planck.solve()` expecting
a `wc` dict, and the `class frozen` state isolation in `harness.py`. Physics and
data traps are in `4.9` and `5.10`; do not maintain a second list here.

## 11. Status and next step

This prompt does not track status: anything written here would be stale. Read:

```bash
python3 Канон/kanon_nav.py show 8
python3 Канон/kanon_nav.py show 4.9 --no-lines
```

`8` is the verdict; `4.9` is the protocol and the status recorded so far. The
archive of the 1.96 draft is `Отчёты-расчётов/архив-канона-1.96.md`;
it is not canon, it was fully absorbed into 1.96, and it does not override
`4.9` or `8`. There are no drafts in `Канон/`: every event is written into
the canon itself.

If a step has no recorded status, it has not been run. If the current step's
criterion is not met, do not start the next step, whatever an old report or
command suggests.

## 12. Communication with the user

- Speak to the user in Russian.
- Keep file names and folder names as they are, including Cyrillic.
- State facts first, then conclusions; separate "calculated" from "assumed".
- Give every number with its configuration and units.
- Show edits as a list: what changed, what was archived, and why.
- Do not promise "we will close it now"; closing a stage is a criterion, not an
  intention.
- Ask explicitly before a destructive action, such as deleting a checkpoint or
  downloading Planck files.

## 13. Short version for a new session

```text
`Канон/KANON.md` is the only source of numbers and verdicts. Never read it
whole: use `python3 Канон/kanon_nav.py list`, then `show 8`, `show 2.7` and the
semantic bundle for your question. Status comes from the canon, never from a
prompt or a report. Resolve conflicts and missing provenance by the rule in
2.3. If code and protocol differ, stop and reconcile them before using results.
For multi-point JSON runs, check the first-batch `partial` snapshot, then require
the same file to reach `complete` with all expected points before proceeding.
Before a run, write the protocol and acceptance criteria in a canon `4.x`
section; after a run, write a report, update the canon, sync the phone and check
md5. Keep diagnostics apart from verdicts and never move a Delta chi^2
between configurations. Before comparing with CAMB, name the object and its
normalization: `delta_p_l_k` and `get_time_evolution` are different objects, and
a ratio measured at one k is not a conversion factor. Run machines from
`Расчётные-машины/`; use `python3` for anything with CAMB;
run `mkdir -p /tmp/opencode/run` and `python3 harness.py` (expect 6/6) first;
keep working arrays out of `/tmp`, which does not survive a crash.
CMB 11b is the fragile node: its status and next action are in `4.9` and `8`; do
not run the grid while the current step's criterion is unmet. Answer the user in
Russian.
```
