# FIELD-EXHALE CANON — summary, statuses, machines

Version 2.85, 31.12.2026.

> **31.12.2026 · §4.11 · T-memory** Entry 44 holds for the full system. The exact upper bound in 43 is too low on primary a6. T1–T3 and C0 remain FAIL / STOP.

Compiled from the eight files of the `Linux` folder after reading them in full
and after actual runs of `machine.py` / `machine2.py`. Version 1.1 added step 1
(renormalization to Planck, §2.12) and step 2 (the joint fit with the channel, §2.13);
1.2 — folder revision: the file registry §5.10, the notes reconciled with the canon;
1.3 — module 9: validation harness, 11/11 (§5.9);
1.4 — module 5: the CPL projection; the ellipse basis of §2.3 declared ⛔ (§4.5);
1.5 — copy-editing after a full study: AIC/BIC, statuses of §4.4–§4.6, glossary §9,
the 🔄 legend, spelling, precision footnotes.
1.6 — module 7: pre-run revision — u ≠ Φ, the EdS controls separated, the family ISW assigned to machine 11;
1.7 — module 7: ISW baseline computed (EdS 0, ΛCDM 1, matter+Λ 0,610);
1.8 — module 11 split: §4.8 (11a — perturbations, μ/Σ, growth) and §4.9 (11b — TT/TE/EE); protocols written before the computation;
1.9 — 11a computed: μ = 1 + 2δc²Ωc/Ωm (1,0060 / 1,0167), growth +0,15…0,39% by z = 1; QS-ISW retired (criterion 6 not met);
1.10 — external replication of the ISW (`Сторонний наблюдатель/`): EdS and matter+Λ confirmed; the ΛCDM row is not independent (Ωr fitted); at the canonical Ωr the discrepancy of 5,75·10⁻⁴ is explained by the initial condition; the convention Ωr = 9,1·10⁻⁵ recorded.
1.11 — 11b, stage 1: the intrinsic hierarchy and the background/visibility written; the metric (Φ+Ψ) reproduces CAMB in shape (9·10⁻⁵), but the TT control has not been run yet — the module stays ⏳.
1.12 — 11b, stage 1: before the first TT run, the Planck control cosmology, the CAMB inputs for recombination, the spectrum units and the k-grid convergence check were fixed.
1.13 — a separate `Расчётные-машины/Оптимизация/` added for 11b: a serial run with an atomic checkpoint after each k and restoration from the phone; the original machines unchanged.
1.14 — the optimized copy of 11b switched from storing a dense Radau trajectory to `t_eval` at the line-of-sight nodes; the previous run was stopped at the first k with no result and no checkpoint.
1.15 — after a low RSS but an unacceptable serial run time, the protocol changed to two independent worker processes; the checkpoint is saved upon completion of any point; a phone-sync error is printed explicitly but does not discard the local result.
1.16 — the two-worker run ended in `BrokenProcessPool` after one saved point; the optimized machine now automatically resumes unfinished k values with one worker. Integrator tolerances are never relaxed automatically.
1.17 — a standalone computation of a single k index and a run log added: start, checkpoint, heartbeat and tracebacks of caught errors; after a hard SIGKILL no traceback is obtainable, but the last heartbeat remains.
1.18 — a standalone computation of the first k point launched with one worker; the start/checkpoint log is already synced into `Отчёты-расчётов`.
1.19 — the first k point completed with one worker in 1392,8 s; the checkpoint now holds 2/32 points. The full C_l was deliberately not run.
1.20 — the full grid computation resumed with two workers from the checkpoint 2/32; processing of the remaining points started.
1.21 — two workers completed points 2–26; then the pool broke again. 27/32 points saved; the last five continued with one worker. Partial points give no spectral verdict.
1.22 — the status of the full run and the interpretation limits of partial Θ_l(k) clarified; the old estimate "14 s per k" and a simple extrapolation from the first points are no longer to be treated as an estimate for the whole grid.
1.23 — the checkpoint grew to 31/32; one point remains, k = 0,3 Mpc⁻¹. The current log converted into a Markdown snapshot; the optimized machine configured to create new `.md` logs.
1.24 — technical launch logs go into `Чекпоинт` as `.md`; `Отчёты-расчётов` is reserved for narrative Markdown reports.
1.25 — the full 11b grid computed (32/32); later the spectrum was declared invalid (two LOS errors and a coarse k-grid), the stage not closed.
1.26 — the 11b revision revealed wrong visibility derivatives and an inconsistent polarization-quadrupole equation in the LOS source; fixed in the optimized copy, the spectrum not yet recomputed.
1.27 — the corrected grid recomputation launched under a new tag; the two-worker pool broke again and fell back to one worker. Parallel `--transfer` diagnostics gave a non-constant ratio to CAMB and were recorded in a report.
1.28 — confirmed that the active run uses the separate checkpoint `stage1_planck_losfix`; the old 32 points and the spectrum left untouched as invalid archived data.
1.29 — a refined transfer test over k-matched ranges revealed non-constancy of the ratio to CAMB; the run `stage1_planck_losfix` was stopped after 3/32 points. The cause of the discrepancy is not yet established; the checkpoint saved.
1.30 — `--test --k 0.02` executed: visibility and metric shape agree, but the source gives an 8,9% scatter. 846 is the ratio to `Weyl = (Φ+Ψ)/2`, that is, an amplitude ratio of 423; the normalization and the k-grid are not closed. The background NPZ exported to CSV.
1.31 — 11b: the invalid numbers of the old 32/32 removed from the canon (archive in the report); criterion 1 reworded as "not tested"; recorded: the factor 2 in the CAMB Weyl, the missing mode normalization, the undeduced prefactor 16π/9 and the insufficiency of the 32-point grid; the grid density recalculated from the kernel phase (≈92 rad per step at k = 0,02) and from the acoustic period 2π/(k r*); a plan 0–5 added before the first valid TT/TE/EE.
1.32 — `Канон/PROMPT.md` added: the operating instruction "how to work with the canon and the machines" (sources, editing rules, commands, tags, pitfalls); physics and numbers unchanged.
1.33 — the way of reading the canon clarified: not cover to cover, but in semantic bundles (number + status + protocol + verdict); this rule added to `PROMPT.md` and to "How to use"; physics and numbers unchanged.
1.34 — `Канон/kanon_nav.py` added: an addressable navigator (`list`, `show`, `find`); `PROMPT.md` switched to it; physics and numbers unchanged.
1.35 — 11b, step 0: the chain `S → Θ_l → C_l` written out and closed analytically. `Φ₀ = 1` translates into `A_s` via `P_Φ = (4/9)P_ζ`; the prefactor `16π/9` is derived; `8,77` is the transition `P_ζ → P_Φ`, not a discrepancy. The ratio 423,156 is a diagnostic of `get_time_evolution`, not a mode rescaling: at k = 0,005…0,04 it equals 973,7/1237,6/418,4/−132,3. The constancy criterion `Θ_l/Δ_l` not met (0,144–0,177, residual 30,7%); the cause of the discrepancy is open, the grid not run.
1.36 — the checkpoint rule: all `.npz` files from `Данные-КМВ/` (the background, the valid checkpoint 3/32, the archive of the invalid 32/32 and its spectrum) and all `.npz` files that the computation reads or writes are copied into `Linux/Чекпоинт/` under the same names; the originals in `Данные-КМВ/` remain canonical, and the md5 of the copy and the original are cross-checked. The diagnostic step-0 checkpoint `step0_k002_20261204.npz` and the registry `INDEX.md` are saved there as well; physics and verdicts unchanged.

1.37 — 11b, step 0, item 3: the protocol of a self-consistent evolution of the metric and the initial conditions. Checked: the residual `dΦ/dN − Phi_p/Hc`, the corrected-IC variants, excluding the CDM density from the coupling, and projections; the intermediate criterion is a residual `< 10⁻⁶` and `Φ = 1 ± 10⁻³` at `a = 10⁻⁵…10⁻⁴`. Physics and verdicts unchanged.

1.38 — 11b, step 0, item 3(c): the residual `dΦ/dN − Phi_p/Hc` taken with the self-consistent background `3H² = a²(ρ + 3Ω_Λ)` (`−3,7·10⁻¹¹` instead of `−15,692` with the NPZ background); the cause is the mismatch of `H_conf` and the sum of densities by `2,2·10⁻⁴`. The criterion `Φ = 1 ± 10⁻³` at `10⁻⁵…10⁻⁴` is not achievable for `k = 0,02` (horizon crossing; the CAMB `Weyl/k²` falls to `0,9697`); the shape of `Φ` agrees with CAMB within `1,3%`. Rerun of step 0: the amplitude of `Θ_l/Δ_l` rose toward `−3/2`, the shape residual stayed at `30,7%`; the cause is in the source, not the ICs. Physics and verdicts unchanged.
1.39 — the contradiction audit: the reports `grid_report.md` and `report_joint_cmb.md` do not support the full profile of §4.4 or the Gaussian-prior interval of §4.6. These results are explicitly excluded from the current canon until recomputed; the separate points covered by `report_joint_cmb.md` are kept with their original scope of applicability. A rule of verifying reports and the provenance of numbers added to `PROMPT.md`. Before the recomputation, a mismatch of the code with the protocol was found: `joint_cmb.py` used `a_rec = 1/1101`; it has been brought to the fixed `a_rec = 1/1100`.
1.40 — `joint_cmb.py` gained an optional two-process-workers mode for independent profile points; the serial mode remains the default. The ΛCDM control runs before any parallelization; the canonical physical equations and criteria unchanged.
1.41 — the multi-node JSON machines `profile_m.py`, `joint_cmb.py` and `joint_cmb_prior.py` save an atomic snapshot after the first point/batch and update the same file with the full result upon completion; statuses and point counts are written explicitly. The ΛCDM controls and the finiteness of results are checked before continuing; a failure is recorded as `error`. `joint_cmb_prior.py` accepts only a complete profile with a consistent `a_rec`. Physics and criteria unchanged.
1.42 — the full profile of §4.4 recomputed and recorded in `report_profile_m_dc_20261205.md`: 12/12 points, branch B, `a_rec=1/1100`; the result is a weak trend toward a larger mass without a convincing determination of m. The profile and the boundaries of inference updated in §2.13, §4.4 and §8; the model physics unchanged.
1.43 — 11b, step 0 closed: the 30,7% residual was an artifact of the projection (trapezoid on a non-uniform ODE grid; a separate variant with origin `η[-1]` gave 9,38%); on a uniform χ-grid with `η0 = b.eta0` the residual at `k = 0,02` is 0,22%. The low-k residual was the quadrupole: the full hierarchy started at `z = 1200` with `Pg = E0 = 0`, although `g(1200) = 0,335 g_max`; starting at `z = 1500` gives `k = 0,005…0,03` residuals of 0,39/0,14/0,10/0,31/0,22/0,90%. The CAMB reference uses `BessIntBoost = 5`: at `boost = 2` the `l = 2` mode is truncated and flips sign for `k ≥ 0,03`; a manual projection of `T_source` confirms `boost = 5`. The step-0 criterion is met over the reliable range of `l`; the k-grid and steps 1–2 are unlocked. The working copy requires a one-line edit `A_TC = 1/1500` (in diagnostics — a monkey-patch, the original untouched). The family physics unchanged. **Addendum 1.45:** a start at `z = 1500` is insufficient at high `k`; the final start is `z = 5000`.

1.44 — §4.6 closed by the report `report_joint_cmb_prior_20261205.md`: the archived numbers reproduced — ΛCDM with the prior `10,3276` versus `10,3274` (prior term `0,0087 < 0,01`), the node `m = 0,9, δc = 0,06` — `8,678` versus the hard `8,700` (a change of `−0,022 < 0,1`). A bug of the `lcdm` mode of `joint_cmb_prior.py` found and fixed: it started from the family row `m = 0,9, δc = 0` and gave `χ²_BAO ≈ 54`; starting from the canonical `h = 0,6890` returns `10,3276`. The profile at `m = 0,9`: `δc = 0,045` — `9,187`, `0,06` — `8,678`, `0,075` — `8,745` (measured; the archived estimate `8,72` replaced). The 1σ interval: conservative edges `[0,039; 0,090]`, exact crossings `[0,037; 0,085]`; `Δχ²(δc = 0) = 1,92`, i.e. 0 is outside the interval at ≈1,4σ. The conclusion of §2.13 unchanged: the channel is needed at the ≈1,4σ level, not a detection; the prior is one number, not TT/TE/EE. Physics and criteria unchanged.

1.45 — 11b, step 0 closed definitively; the start of the full hierarchy moved from `z = 1500` to `z = 5000`. Reason: closing the first tight-coupling stage, `Db = 0,75 Dg`, `vb = 0,75 qg`, carries an error `O(k/opacity)`; at `z = 1500` and `k = 0,08` it equals `0,096` and contributes ≈7% to the acoustic amplitude (`c = −1,588`), while `Φ/Ψ` and `g` match CAMB. At `z = 5000`, `k/opacity = 0,008` for `k = 0,08`. The final k-scan `0,005…0,08`: `c = −1,499…−1,502` (a spread of ≈0,20%), residuals of 0,11–0,58% at `LMAX = 120`; re-projection of the saved sources up to `l = 300` — 0,11–0,56%, all bands ≤ 0,75%. `l = 2–3` at `k = 0,08` give 0,51% at `BessIntBoost = 10` (at `boost = 5` the `l = 2` mode has not yet converged). `LMAX = 400` does not change the source; at `k = 0,08` it matches CAMB to 0,25–0,45%. The edit `A_TC = 1/5000` was applied to the working copy after the diagnostics (monkey-patch in the runs); the k-grid and steps 1–2 unlocked. Report — `report_step0_kscan_20261205.md`. The family physics unchanged.

1.46 — a general numerical rule added to the canon, §3.1: an interpolant that enters an integral with an oscillating kernel must be C² over the whole interval; PCHIP and piecewise-linear interpolation are forbidden. The occasion was a check of the 11b projection at `k = 0,02`: PCHIP gives an absolute error of 5·10⁻⁴ of the maximum of `Θ_l` versus 5·10⁻⁶ for `CubicSpline` at the same `n = 10000`. The rule is common to all machines; the physics and numbers of the family unchanged.

1.47 — 11b, step 1: the k-grid rebuilt; the log-uniform 128-point run was stopped at 70/128 (`k = 0,0110868`) by the user's decision (`k = 0,0110868`); the checkpoint is intact, there is no final `C_l`, the run is reversible. Diagnosis: a log-uniform grid (`5·10⁻⁴…0,15`, `Δln k = 0,0449`) does not resolve the projection kernel `j_l(kχ*)`. The period of the kernel in k is constant, `2π/χ* = 4,54·10⁻⁴`, while the log-grid step `Δk = k·Δln k` grows with k, so the number of points per period `2π/(χ* k Δln k)` falls as `1/k`: 0,91 at `k = 0,0111`, 0,51 at `k = 0,02`, 0,10 at `k = 0,1`. Above `k ≈ 0,01` the quadrature aliases; convergence on such a grid is unreachable. The working grid has two steps in k: `dk = 7,57·10⁻⁵` (6 points per kernel period) up to `k = 0,02`, then `dk = 1,51·10⁻⁴` (3 points) up to `k = 0,2`; 1511 points in total, all 64 points of `kconv64` included. A free test against CAMB on the new grid (`χ = 13833 Mpc`): 30–800 — median 0,1385%, p90 0,2699%, max 0,4360% (`l = 350`); 800–1500 — median 0,2312%, p90 0,4707%, max 0,6158% (`l = 1500`), i.e. the criterion of §4.9 (1% and 3%) is met. The run `stage1_planck_khybrid` is going on 8 workers; the watchdog is 3600 s without a single completed point (a point at `k = 0,2` is expected to take 450–700 s). Physics and `S(η)` unchanged.

1.48 — 11b, step 1: the main run `stage1_planck_khybrid` completed on 06.12 at 13:42, 1511/1511; 18 pool breaks, 0 hangs, 0 duplicates; the final `cmb11b_cl_stage1_planck_khybrid.npz` (18 184 268 bytes) and CSV (1499 rows, `l = 2…1500`) saved, md5 of inputs matches the control (`cmb11b.py 523250a2…`, background `5ab5d33f…`, grid `09b3735a…`, json `07cd221d…`). Cross-check with CAMB: max `|ΔC_l/C_l|` = 0,8752% at 30 ≤ l ≤ 800 and 1,0073% up to 1500 — criterion 1 met on the main grid; `l = 2` and `5` give −58,6% and −45,8% (expected: the low end `k < 5·10⁻⁴` not computed), `l = 10` — 0,4%, `l = 30` — 0,6%. The low-frequency block `stage1_planck_lowk` (96 points, LSODA, 8 workers) launched at 17:31; points at the low end take 884–1093 s; stopped by the operator at 4/96 (indices 5, 6, 7, 95; the boundary `5·10⁻⁴` imported), the checkpoint intact, a marker "stopped by the operator, not a machine failure" added to the log; relaunched under the same tag at 18:43 from 92/96. Radau at `k = 1,2286·10⁻⁵`: 992,0 s versus 1092,9 s (9% faster), but `max_rel` over `Θ_l` = 0,243, the criterion of 10⁻⁶ not met; at the seam `5·10⁻⁴` Radau reproduces the boundary bitwise but is 1,6 times slower than LSODA (21,3 versus 13,1 s). Decision — stay on LSODA, do not mix solvers and do not introduce a second seam. The cost of the block recalculated from the measured `t(k)`: α = 2,572; scenarios of 5,0/17,0/24,0 CPU hours and 0,7/2,3/3,3 wall hours, realistically ~1,5 h; the expectation model for watchdog v2 is the measured `t(k)`, deadlines by p99 in bins. Established: above `LMAX = 120` the hierarchy truncates to zero (`Jp[-1] = Gp[-1] = Ep[-1] = 0`), there is no closure; the hypothesis of a contribution of the truncation to the damping tail tested with the test `k = 0,1`: `LMAX 120→180` changes `Θ_l` by ≤0,1% at `l = 800` and ≤0,001% at `l ≥ 1000`; `n_uniform 10000→20000` — ≤0,001%. The truncation and the χ-projection resolution do not explain the 0,8% drift. §4.9 (status of step 1), §8 and the report registry updated. Physics and `S(η)` unchanged.

1.49 — 11b, step 1 closed: the low-frequency block `stage1_planck_lowk` finished on 06.12 at 19:41, 96/96 in 3482,7 s (58 min) on 8 workers; 0 pool breaks (the kill at 17:51 was operator action, not a failure), 0 hangs, 0 duplicates, no quarantine. The merge `step1_merge.py`: 95 points added, the boundary `5·10⁻⁴` deduplicated, 1606 points in total, `k = 10⁻⁵…0,2`. Cross-check with CAMB over the full range: `l = 2/3/5` — −0,063%/−0,057%/+0,162% (before the merge: −58,6%/−45,8%); 30–800 — max 0,8752%, median 0,1394%, p90 0,3482%; 30–1500 — max 1,0073% (`l = 1295`), median 0,2858%, p90 0,7632%; 801–1500 — max 1,0073%. Criterion 1 met over the whole range. The residual drift of +0,8% at `l = 1200–1400` remains a diagnostic (LMAX and `n_uniform` rejected in 1.48; the `z_tc` test in 1.51 produced a signature; the run with `z_tc = 20000` is under way since 06.12 22:12, confirmation is the comparison of `C_l` after the finish, see 1.52–1.53). Files: `cmb11b_cl_stage1_planck_khybrid_lowk.npz` (19 322 580 bytes, md5 `c6058ea9…`) and CSV (1499 rows) in `Данные-КМВ`, a mirror on the phone. Steps 1–2 of §4.9 closed; TE/EE (step 3), the family run (step 4) and χ² (step 5) are open. Physics and `S(η)` unchanged.

1.50 — 11b, pre-registration of the family CMB spectrum: a §2.13-bis added (06.12.2026, 20:48 MSK); the qualitative prediction recorded before the family run. Four zones/criteria: the ISW at `l ≲ 30` below the control; peaks `l ≈ 200–1000` — a smooth shift of relative amplitudes of order `Δμ = 2δc²Ωc/Ωm ≈ 0,6%` at `δc = 0,06`, with no alternating sign oscillations; `l > 1000` closed until the `+0,8%` drift is resolved; a signal is only a systematic deviation in these zones, consistent between TT/TE/EE, not a win in unpredicted bins. Frozen snapshot: `Отчёты-расчётов/prediction_family_cmb_20261206.md`, md5 `0063e6361437a1305a24fd33b4930da6`. Caveats: the family Boltzmann channel in `cmb11b.py` is not yet implemented; the "μ-toy" is a separate hypothesis; the transfer of `ρc` (`ε = +5,5%`) may shift the peaks; the pilot must separate `ε` and `μ`; TE/EE — after step 3 of §4.9. Log: `Чекпоинт/cmb11b_run_prediction_20261206T204800.md`. Physics and `S(η)` unchanged.

1.51 — 11b, drift diagnostics: the `z_tc` test at the exact production point `k = 0,09994169155724478`. The baseline `z_tc = 5000` reproduces the stored `TH` **bitwise** (`max|d| = 0`). The variant `z_tc = 20000` lowers the smoothed `Θ_l²` by 0,99% at `l = 800–1200`, by 1,04% at `l = 1300`, by 1,36% at `l = 1400`; at `l = 1500` — the convolution edge (+2,76%), not to be interpreted. The observed drift of `C_l` of +0,8% at `l = 1200–1400` corresponds to `k ≈ 0,087–0,101`, where the effect is ~1%; conclusion: the drift is more likely numerical, from the tight-coupling transition at `z = 5000`, not from `LMAX`/`n_uniform`. The price at `k = 0,1` did not rise (213,5 versus 222,9 s). The zone `l > 1000` remains closed until the run with `z_tc = 20000`; the next step is a new tag on the same 1606-point grid, an estimate of ~10–12 wall hours on 8 workers. Physics and `S(η)` unchanged.

1.52 — 11b, the `--ztc` driver and the run launch: a `--ztc` flag added to `cmb11b_cl.py` (`A_TC = 1/(1+z_tc)` in the workers) and an `a_tc` field in the checkpoint; `cmb11b.py` untouched (`523250a2…`), the driver `e03feec0…` → `4466c531…`. Protection against mixing physics tested: old checkpoints without `a_tc` are read as 1/5000; an attempt to reuse them at `a_tc = 1/20001` is rejected (checked on `khybrid` 1511 points and `lowk` 96). A self-test at the production point `k = 0,09994169155724478`: the first launch was without `--bg-tag` — 655 pool breaks, not a single point, stopped by the operator (record `Чекпоинт/cmb11b_selftest_ztc_fail_20261206T210646.md`); the second, with the correct background, gave a `TH` **bitwise** equal to production (`max|d| = 0`, 147,3 s). Launch on 06.12.2026 22:12 MSK: tag `stage1_planck_khybrid_lowk_ztc20k`, a 1606-point grid (`grid_step1_khybrid_lowk_1606.npy`, md5 `51a8b054…`), background `5ab5d33f…`, `z_tc = 20000`, LSODA, `n_uniform = 10000`, 8 workers, watchdog 3600 s, checkpoint and mirror after each point. Launch verified: 8 workers at 90–99% CPU, `a_tc = 4,99975·10⁻⁵` in the launch log. The live run log: `Чекпоинт/cmb11b_run_stage1_planck_khybrid_lowk_ztc20k_20261206T221203.md`. Expectation ~10–12 wall hours. Physics and `S(η)` unchanged.

1.53 — 11b, three levels of the `z_tc` check (a methodological clarification).
**Regression.** `--ztc` without the flag gives a bitwise `TH` (`max|d| = 0`). This is a check of the optionality of the flag and the reproducibility of old runs, not a confirmation of the drift.
**Signature at one `k`.** `k = 0,09994169155724478`, `z_tc: 5000 → 20000`, Gaussian smoothing σ = 12 in `l`, the magnitude of `Θ_l²`: −0,99% at `l = 300–1200` (band spread 0,001–0,003), −1,04% at 1300, −1,36% at 1400; in 1400–1499 — the convolution edge (up to +2,76% at 1500), not to be interpreted. The effect is **broadband in `l` at fixed `k`**, not local at 1200–1400.
**Projection.** `k = 0,1` contributes to `C_l` around `l ≈ k·χ* ≈ 1400`, so the signature and the median residual of `C_l` of +0,76% in 1200–1400 (800–1200: +0,46%; 30–800: +0,07%) agree in sign and order. But `C_l` is an integral over `k` with visibility weights and the χ-projection; a 1% effect at one `k` cannot be transferred to a band without a run.
**Confirmation — only a comparison of the old and new `C_l` on the shared 1606 points.** Criterion: in 1200–1400, `ΔC_l = old − new` is +0,8…+1,0% (the new one closer to CAMB). If, at the same time, the shift in 800–1200 is also ~1%, then z_tc does not explain everything: the +0,46% residual will go to −0,5%, i.e. one band improves, the other worsens.
Refutation: `|ΔC_l| < 0,3%` in 1200–1400 or a wrong sign — the cause is not z_tc, keep looking. Artifacts: `Оптимизация/ztc_signature.py` (md5 `52a57d5c…`), `Данные-КМВ/ztc_signature_20261206.npz` (md5 `400ea717…`), index 939, `LMAX = 120`, `n_uniform = 10000`, `lmax = 1500`. Physics and `S(η)` unchanged.

1.54 — 11b, a clarification about the watchdog (06.12.2026, 22:40). The watchdog in `cmb11b_cl.py` is a **global** timer: it kills the pool only if not a single point completed within `--stall-timeout` (3600 s); an individual point may take longer than 3600 s if other workers keep delivering points and the timer resets. There are no per-k deadlines (v2, by the measured `t(k)`) in the code. First points of `z_tc = 20000`: index 7 (`k = 1,28028·10⁻⁵`) — 1212,7 s versus 912,7 s at `z_tc = 5000` (+33%); index 2 (`k = 1,04204·10⁻⁵`) — 1404,2 s versus 1586,0 s (−11%); the first point completed after 1214 s, the checkpoint and the mirror appeared. Physics and `S(η)` unchanged.

1.55 — 11b, a plan for missed points (06.12.2026, 22:45, operator decision). If the run completes or fails and a point is missing from the checkpoint which, by the `t(k)` calibration, should take longer than ~7500 s, compute it separately: 1–3 independent processes, each with its own tag (`…_fix<i>_a/b/c`), `--only-index <i> --workers 1 --stall-timeout 0 --no-sync`, the same grid, background and `--ztc 20000`. More than one `--workers` with `--only-index` is pointless: there is one task, so "several workers" means several processes. Wait 1–2 h; if none delivered a point — investigate separately. If delivered — cross-check bitwise (`np.array_equal`); if they match, take any (LSODA is deterministic with the same inputs and single-threaded BLAS; threads are set to 1). On a mismatch, do not average the point; find the cause of the non-determinism. The found row is inserted into the main checkpoint and the driver restarted under the same tag — it will assemble `C_l` once `done` is full.

1.56 — 11b, the watchdog and points longer than 7500 s (06.12.2026, 22:56). In the main run a point that needs more than 7500 s is **not killed** while other workers complete their points: the timer is global (1.54) and resets on every completion. Only the case "one long point left" is dangerous: then after 3600 s the pool restarts and the point starts over; the data are not corrupted, the checkpoint intact. For this case, plan 1.55 works: separate processes with `--stall-timeout 0` — the watchdog is off, the point is not touched. The first batch of the low end completed 8/8, a maximum of 2296 s versus 1819 s at `z_tc = 5000` (+26%), i.e. the risk window has passed. For future runs the right solution is per-k deadlines by the measured `t(k)` (v2), not a global timer.

1.57 — 11b, the watchdog in a repair run (06.12.2026, 23:00, operator clarification). This concerns the endgame: after the main and repeat runs, gaps are found over `done` and the missing points are computed separately. For such a run, tell the watchdog explicitly that 7500 s is normal: `--stall-timeout 10800` (3 h). This replaces the `--stall-timeout 0` of 1.55: a fully disabled watchdog cannot tell a slow point from a hung one. Outside, set `timeout 14400` (4 h) so that a true hang does not spin forever; exit code 124 = hit the limit. The rest per 1.55: its own tag per process, `--only-index`, `--workers 1`, `--ztc 20000`, `--no-sync`, 1–3 processes, bitwise cross-check.

1.58 — 11b, what each outcome will mean (pre-registered interpretation, 06.12.2026, 23:05). We compare the old spectrum (`z_tc = 5000`) with the new one (`20000`) on the shared 1606 points; bands 30–800, 800–1200, 1200–1400, the edge 1400–1500 is not interpreted.
- **A. A shift of −0,8…−1,0% in 1200–1400, noticeably less in 800–1200.** The drift is numerical, the hypothesis confirmed: the δc=0 control is good to ~0,2% at high `l`, the zone `l > 1000` opens, the working `z_tc = 20000` is fixed for the family run.
- **B. A shift of ~1% in all bands.** `z_tc` changes the scale but does not explain a localized drift; 1% exceeds the expected family signal (~0,5–0,6%), so the run with 5000 has not converged: the absolute scale must be recomputed at 20000, and the drift pursued further.
- **C. |shift| < 0,3%.** `z_tc` is not the cause; the tight-coupling error is bounded above by 0,3%, the +0,8% drift remains, `l > 1000` stays closed, look in the visibility, the χ-projection or the LSODA tolerances.
- **D. An upward, alternating-sign or patchy shift.** A tight-coupling switching defect or an instability; the code is unfit for the family run until fixed, so such a shift does not count as a signal.
In all cases this is the first measurement of the tight-coupling approximation error on the full spectrum: without it, the family signal (~0,5%) is indistinguishable from numerical error (~1%).

1.59 — 11b, emergency recovery and resumption (07.12.2026, 01:40). Overnight the opencode server stopped responding at 00:39 MSK (the log has no `shutdown`, only a new session at 01:18); the driver kept computing and wrote the checkpoint until 01:13, then died, and `/tmp/opencode` was wiped at the start of the new server. A mirror survived: the checkpoint `…_ztc20k.npz` (489/1606, `a_tc = 1/20001`, `ks` of 1606), the old `C_l` (md5 `c6058ea9…`), the run log. Restored: the grid from the `ks` of the checkpoint (md5 `51a8b054…` matched), `cmb11b.py` from the phone (md5 `08fa3f77…`; the run copy `523250a2…` did not survive), the driver with `--ztc`, `a_tc`, `--solver`, `--n-uniform`, `--grid-file`, `--sync-every`, `--stall-timeout` written anew. Checks: the `ztc20k` checkpoint and `old_cl` are consistent on all 489 shared points (corr ≈ 1; a ~0,03% difference — the `z_tc` effect); point 939 (`a_tc = 1/5000`, DOP853+Radau, background `bf_bg`) gives `max|d| = 3,4·10⁻¹²`; point 487 (`a_tc = 1/20001`) — `maxrel = 0` in the checkpoint and `2,5·10⁻⁹` through the driver. Key point: the driver background is `bf_bg` (§1.38), not `M.Bg`; checks against `M.Bg` give spurious 0,81 and −0,04. The `solver = LSODA` field in the checkpoint is a label; the actual method of `solve_k` is DOP853 (tight coupling) + Radau (full system); confirmed by an exact match at point 487. The working copy moved to `/root/Field-Exhale` (from `/tmp/opencode`); the run resumed on 07.12 01:40 from 489/1606 under the same tag, 8 workers; the driver and the checkpoint are mirrored to the phone. Physics and `S(η)` unchanged.

1.60 — 11b, a reviver and a computation watchdog (07.12.2026, 02:50). So that a driver crash does not require a human, `revive.sh` and a rewritten `watch.sh` were added to `run/`. `revive.sh` brings the computation up if it is not running: it checks that the driver is indeed absent (pidfile + `/proc/<pid>/cmdline` + `ps` over `cmb11b_cl.py`), that not all 1606 are computed, that `numpy`/`scipy` import; it validates the checkpoint (`ks` of 1606, `a_tc = 1/20001`) and replaces a broken/alien one with the phone copy; missing code, background and checkpoint are pulled via `omalauncher get`, the grid is built from `ks`; it launches `launch_ztc20k.sh` through `setsid` (the pid is written by the script itself). At most once per 120 s; after 20 restarts it sets `run/REVIVE_OFF` and notifies. `watch.sh` once per 60 s: driver dead — call `revive.sh`; 15 min without new points — a notification to the phone; 1606 computed — "done" and exit. The flag `run/STOP` disables both the watchdog and the reviver (`touch run/STOP`). A hook in `~/.bashrc` calls `revive.sh` when an interactive terminal opens (the OpenCode window starts as `bash -c`, the hook does not fire there). What it cannot do: survive a container restart (it dies with it) and come up on an empty rootfs without `numpy`/`scipy` — in that case, only a notification. No autostart in the launcher. Physics, tag and `a_tc` unchanged.

1.61 — 11b, a recovery snapshot (07.12.2026, 02:40). The whole `/root/Field-Exhale` (except the live checkpoint) packed into `Field-Exhale-20261207.tar.gz` (16 MB, md5 `0f3b17c1…`) and placed on the phone in `Linux/Данные-КМВ/`; the current checkpoint manually synced there as well. The instruction — `Linux/Чекпоинт/ВОССТАНОВЛЕНИЕ.md` (restore guide, md5 `b1b75a28…`). Order: `omalauncher get` the archive → `tar xzf` into `/root` → `get` the fresh checkpoint into `Linux/Данные-КМВ/` → `sh run/revive.sh`. If there is no `numpy/scipy` — `pacman -S python-numpy python-scipy`, no venv needed. The snapshot taken at 626/1606; after the finish it must be rebuilt (the live checkpoint is not in the archive; it is mirrored separately after each point). Since 02:51 the rebuild is automated: the watchdog, at `done = 1606`, runs `run/snapshot.sh` — it puts the fresh checkpoint, assembles the full snapshot `Field-Exhale-snapshot.tar.gz` (a permanent name, overwritten; without `.git`, the old snapshot and the live checkpoint), sends it to the phone and cross-checks md5 by downloading; the result arrives as a notification. Since 05:25 the working copy holds the whole `Linux` from the phone (185 files, 285 MB): references, primary sources, reports, old checkpoints. Physics unchanged.

1.62 — 11b, a worker death and pool protection (07.12.2026, 06:55). At 06:44–06:50 one pool worker died (`BrokenProcessPool`, points 965–966): `cmb11b_cl.py` survives such a case but switches to ONE worker forever (lines 394–401, `workers = 1`), and the rate falls from 1,1 to 0,24 points/min (250–260 s per point) — the remaining 639 points would have cost ~44 h. At 06:52 the driver group was shut down (SIGTERM of the whole session) and at 06:52:58 brought up again by `revive.sh` with 8 workers (restart #1); the computation continued from 967/1606 under the same tag; one point was in flight, the checkpoint saved after the previous one. The cause of the worker death not established (LMK/OOM not proven: total python RSS ~0,2 GB, the cgroup hidden). A pool check added to `watch.sh`: every 60 s the number of forkserver children is counted; if it is below 4 and not all 1606 are computed, the driver is restarted, but no more often than once per 30 min (`WORKERS_MIN = 4`, `POOL_FIX = 1800`), with a notification to the phone. The physics body, the tag, `a_tc` and the checkpoint format unchanged. Mirroring of the checkpoint and the log to the phone is done by the driver itself (`omalauncher put`, lines 60/89). The phone on charge (19%, 42 °C); the charge grows slowly — watch that `charging: true`.

1.63 — 11b, a pause for charging (07.12.2026, 06:56). By the user's decision the computation was stopped at 967/1606 so that the phone could charge without load: under 8 workers the charge barely grew (11% at 05:25 → 19% at 06:50), and a drain to zero would power the phone off and kill the run. Pause order: `touch run/STOP` (watchdog and reviver go silent) → SIGTERM of the whole driver session; the checkpoint saved after point 967, one point lost in flight. Resumption automated: `run/charge_wait.sh` (PID 18293) reads `omalauncher battery` every 5 min; at charge ≥ 85% and `charging = true` it removes `STOP`, calls `revive.sh` (continuation from 967), starts `watch.sh` and notifies. Log — `run/charge.log`; the wait timeout is 48 h. While `STOP` is in place, auto-raise does not work: a container restart during the pause will not raise the computation by itself. Physics, tag and `a_tc` unchanged.

1.64 — 11b, start on command (07.12.2026, 07:00). Auto-resumption by charge canceled: the user wants to use the phone and start the computation themselves. `charge_wait.sh` stopped (PID 18293 removed), `run/STOP` left in place — the watchdog, the reviver and the `~/.bashrc` hook are silent; the computation will not start by itself. Starting on the user's command: remove `STOP`, then `sh run/revive.sh` (continuation from 967) and `setsid --fork sh run/watch.sh`. Charge — `omalauncher battery`. The checkpoint of 967 cross-checked against the phone copy: md5 `b821e178…` matched. Physics, tag and `a_tc` unchanged.

1.65 — 11b, the computation resumed (07.12.2026, 08:33). On the user's command `run/STOP` was removed; `revive.sh` brought the driver up (restart #2, PID 3961) with 8 workers, continuing from 967/1606, 639 points in the queue; `watch.sh` (PID 4118) is watching again. The phone charged to 94%, 38 °C. Physics, tag and `a_tc` unchanged.

1.66 — 11b, 6 workers and a series of crashes (07.12.2026, 17:02). Since 14:08 the workers have been dying roughly every 30 min: SIGKILL without a Python traceback (`BrokenProcessPool`), memory normal (8 workers ~0,7 GB, ~3,8 GB free), looks like the Android LMK/phantom-killer. Every time the pool collapsed to one worker; the watchdog restarted the driver (restarts #3–#8: 14:08, 14:38, 15:11, 15:41, 16:12, 16:42); over 14:08–16:56 the average rate fell to ~0,6 points/min. Eight workers were getting ~50% of a core each (~4 cores total), so 8 processes are not faster than 4. By the user's decision `launch_ztc20k.sh` moved to `--workers 6`; at 17:01:56 restart #9, 1399/1606 (207 remaining). The watchdog (`WORKERS_MIN = 4`) keeps watching the pool. Physics, tag and `a_tc` unchanged.

1.67 — 11b, the pool no longer collapses to one worker (07.12.2026, 17:38). The cause of the 14:08–17:37 stalls: the old `cmb11b_cl.py` set `workers = 1` forever upon `BrokenProcessPool`, the watchdog waited out the cooldown and restarted the driver — a cycle costing up to 30 min. The driver fixed: a `pool_breaks` counter; on a break the pool is recreated with the same worker count, the counter resets after each completed point; after 3 consecutive breaks with not a single point — fall back to 1 worker (the watchdog will raise it again). Physics, tag, `a_tc` unchanged. md5 of the new driver `35d8b43f…` (was `c91bf08a…`), a backup of the old one — `run/cmb11b_cl_pre_patch_20261207.py`, the copy on the phone cross-checked. `watch.sh`: `POOL_FIX` 1800 → 600 s. `revive.sh`: the restart limit 20 → 50. Restart #11 at 17:37:27 (PID 24159), 6 workers, 1417/1606, 189 remaining.

1.68 — repository hygiene, the computation untouched (07.12.2026, 19:35). README reconciled with the canon through markers and the generator `tools/sync_status.py` (plus a CI check); the canon version is now a single one across `README.md`, `Linux/README.md` and `ТИТУЛ.md`. Added: an English title page `ТИТУЛ.md` / `ТИТУЛ.txt`, `REPRODUCING.md` (environment, commands, output files), `docs/checkpoint-format.md` (all npz keys and units), `tools/inspect_checkpoint.py`, `requirements.txt` and `.github/workflows/check.yml`. `Linux/README.md`, a duplicate of the root README, turned into an English folder index. `.gitignore` skips `run/*.sh`: run scripts may now live in the repository; logs and pid files remain ignored. The npz duplicates in `Данные-КМВ` and `Чекпоинт` are untouched in the git index — a separate decision. Physics, tag, `a_tc` and the checkpoint unchanged; the run continues.
1.69 — two canons, one version (07.12.2026, 21:20). By the user's decision the canon is kept in two languages: `Канон/KANON.md` (Russian, primary) and `Канон/kanon_en.md` (this English translation, 1550 lines, folder names kept in Cyrillic, with a "Cyrillic ↔ English" path map). Both are maintained in parallel: every canon edit goes into both, the version number is shared. The version line of the English canon is synchronised by the same `tools/sync_status.py` (pattern `Version X.Y, DD.MM.YYYY`) and checked in CI. The English file was received from the phone (md5 `98441f51…`); this entry was added to it; the copies in the repository and on the phone are cross-checked after the edit. Physics, numbers, tag and `a_tc` unchanged; the run continues.

1.70 — 11b, notation for the §1.58 verdict, fixed before the measurement (07.12.2026, 21:50). §1.52 and §1.53 wrote `ΔC_l = old − new`, while §1.58-A wrote `−0,8…−1,0%`, i.e. `new − old`: one and the same shift with opposite signs. Before any number is opened, a single definition is fixed; the thresholds, bands and conditions of A–D do not change, only the notation.

**Definition.** `Δ_l ≡ (C_l(old) − C_l(new)) / C_l(old) · 100%`; positive Δ means the new spectrum is lower. This is the §1.52/§1.53 convention and is primary. The second, diagnostic leg: `δ_l ≡ (C_l(new) − C_l(CAMB)) / C_l(CAMB) · 100%`; positive δ means the new spectrum is above CAMB; do not compare the sign of δ with that of Δ.

**The §1.58 outcomes in §1.70 notation** (thresholds unchanged):
- A: `Δ = +0,8…+1,0%` at 1200–1400, markedly smaller at 800–1200; the δc = 0 control is good to ~0,2% at high `l`; the `l > 1000` zone opens and the working `z_tc = 20000` is fixed.
- B: `|Δ| ≈ 1%` in every band 30–800, 800–1200, 1200–1400.
- C: `|Δ| < 0,3%` at 1200–1400.
- D: `Δ < 0` (the new spectrum higher), or sign alternation / spots; a tight-coupling switching defect or an instability, not a signal.
- E: no outcome matches — the numbers are recorded, no verdict is issued, a separate decision follows.

**Band statistics.** For each band print: median Δ, `max|Δ|`, MAD = median of `|Δ − median|`, and n. The median and MAD separate a stable shift (A) from spots and sign alternation (D); `max|Δ|` exposes local outliers. The same three numbers for δ. The 1400–1500 edge is printed but not interpreted (§1.51/§1.53).

**Order.** After 1606 `tools/compare_cl.py` (read-only on the npz) prints the provenance (`md5`, matching `ks` and `ls`, `nk`, `lmax`) and the band table; the numbers go into the canon before any plot and before any verdict; the A–E verdict is issued by the operator. The origin of `old_cl.npz` is already established in §1.49 (md5 `c6058ea9…`), §1.52 (grid and background) and §1.59 (489 common points); re-checking it in the table is a formality.

Physics, numbers, tag, `a_tc` and the driver unchanged; the run continues.

1.71 — 11b, the `z_tc = 20000` finish and verdict E (07.12.2026, 22:40). The run `stage1_planck_khybrid_lowk_ztc20k` finished on 07.12 at 22:29: 1606/1606, `a_tc = 1/20001`, full run time 24 h 18 min (06.12 22:12 → 07.12 22:29, with restarts; final session 17 523,6 s = 4 h 52 min), 6 workers; checkpoint `cmb11b_checkpoint_…_ztc20k.npz` (md5 `3342022b…`), `C_l` `cmb11b_cl_…_ztc20k.npz` (19 322 710 bytes, md5 `004f0bd1…`), report `Чекпоинт/…_20261207T173722.md`. The §1.70 comparison on the common 1606 points: `ks` bitwise, `ls` 2…1500, CAMB identical; `old_cl` is byte-identical to the old `khybrid_lowk` (md5 `c6058ea9…`).

| band | n | median Δ | max\|Δ\| | MAD | median δ | max\|δ\| |
|---|---:|---:|---:|---:|---:|---:|
| 30–800 | 770 | +0,105% | 0,184 | 0,066 | −0,022% | 0,769 |
| 800–1200 | 400 | +0,667% | 0,858 | 0,147 | −0,111% | 0,481 |
| 1200–1400 | 200 | +1,173% | 1,246 | 0,072 | −0,370% | 0,611 |
| 1400–1500 | 100 | +1,239% | 1,267 | 0,003 | −0,532% | 0,746 |

The 1400–1500 edge is not interpreted. The shift is broad-band: l=900 +0,28%, 1000 +0,67%, 1100 +0,80%, 1200 +0,86%, 1250 +1,00%, 1300 +1,17%, 1350–1500 +1,24…1,27%. By §1.70: A requires +0,8…+1,0% at 1200–1400 (median 1,17 — the window is exceeded), B — ~1% in every band (0,1% at 30–800), C is far off (|Δ| ≈ 1,2%), D is excluded (the shift is positive, stable, MAD 0,07). No outcome matched — **verdict E**: the numbers are fixed, no verdict is issued, a separate decision follows. **§1.81 clarification:** E meant that the pre-registered set A–D did not cover the observed shift, not that data were absent; the subsequent path is §1.79–§1.80, verdict §1.81.

Agreement with CAMB improved: max|new−CAMB| over 30–1500 0,77% versus 1,01%; median δ at 1200–1400 −0,37% versus +0,76%, at 800–1200 −0,11% versus +0,51%, at 30–800 −0,02% versus +0,07%. The new spectrum is below CAMB at high l (down to −0,61%), i.e. 20000 overshot zero instead of converging to it. The quadrupole l=2 moved from −0,06% to −0,73% (Δ +0,66%) — outside the §1.58 bands, but to be kept in mind for the family zone l ≲ 30. The `l > 1000` zone stays closed until a separate decision.

Provenance caveat: the old run's `cmb11b.py` (`523250a2…`) was not saved; the restored `08fa3f77…` reproduced point 939 to `3,4·10⁻¹²` (§1.59), the physics unchanged. Separate decision: a convergence probe on one `k` at `z_tc` = 40000/80000, or accept 20000 with the −0,37% residual as a systematic, or return to the visibility/χ projection. Physics and `a_tc` unchanged.

1.72 — 11b, an independent recount of the §1.71 table (07.12.2026, 23:40). Per the operator, system B (Alice AI) built an environment from scratch and recounted the §1.71 table from the two ready spectra — `old_cl.npz` (md5 `c6058ea9…`) and `…_ztc20k.npz` (md5 `004f0bd1…`) — without access to A's code. Report: `Replication/REPLICATION.md`, table: `Replication/B_recalc.csv`; exports of the same spectra — `Replication/A_old_cl.csv` and `A_new_cl_ztc20k.csv`. This is a recount of numbers from ready files, not an independent physics run: the code, the grid and the CAMB array are the same on both sides.

B took the bands inclusively, `l ∈ [lo, hi]`: n = 771/401/201/101; A in §1.71 — half-open `[lo, hi)`: 770/400/200/100. The boundaries l = 800/1200/1400 belong to both adjacent bands, so 1474 memberships = 1471 unique multipoles at l = 30…1500. A check against the npz reproduces B's table to rounding (differences ≤ 0,002 pp):

| band | n | median Δ | max\|Δ\| | MAD | median δ | max\|δ\| | MAD δ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 30–800 | 771 | +0,105% | 0,184 | 0,066 | −0,022% | 0,769 | 0,128 |
| 800–1200 | 401 | +0,669% | 0,860 | 0,146 | −0,110% | 0,481 | 0,090 |
| 1200–1400 | 201 | +1,174% | 1,246 | 0,071 | −0,371% | 0,611 | 0,105 |
| 1400–1500 | 101 | +1,239% | 1,268 | 0,003 | −0,534% | 0,746 | 0,053 |

`max|new−CAMB|` over 30–1500: 0,769% versus 0,7686% in §1.71. The differences from the §1.71 table are only the boundary membership and rounding; none of the §1.71 conclusions change. **Verdict E of §1.71 stands**: the recount confirms the numbers, not the physics; the scientific validity of the model is a separate question (`ТИТУЛ.md`).

1.73 — 11b, clarification of the ztc20k run duration (07.12.2026, 23:50). §1.71 gave the duration as 17 523,6 s (4 h 52 min) — that is only the final session after the last restart (17:37–22:29). The full run duration from the reports: first launch 06.12.2026 22:12:03, the final `C_l` written 07.12.2026 22:29:57 — 24 h 18 min, with restarts. The numbers, `a_tc`, the tag and verdict E are unchanged; the final session 17 523,6 s is correct.

1.74 — 11b, the `z_tc` convergence probe at point 939: 20000 is on the asymptote (08.12.2026, 02:20). The point `k = 0.09994169155724478` Mpc^-1 (index 939) was recomputed with the same code (`cmb11b.py` `08fa3f77…`); only `A_TC = 1/(1+z_tc)` changed, `lmax = 1500`, `n_uniform = 10000`. The recompute at `z_tc = 20000` matched the §1.71 production `TH` row **bitwise** (`max|d| = 0`), so the probe and the run are one code. Time per point: 138.6 s (20000), 156.3 s (40000), 158.3 s (80000).

Smoothed `Θ_l²` (Gaussian, σ = 12) at this `k`, band medians:

| pair | 800–1200 | 1200–1400 | l = 1300 |
|---|---:|---:|---:|
| 5000 → 20000 | −0.9873% | −1.0378% | −1.0383% |
| 20000 → 40000 | −0.0086% | −0.0073% | −0.0073% |
| 40000 → 80000 | −0.0012% | −0.0011% | −0.0011% |

The successive differences fall by a factor 6.4–7.3 per doubling of `z_tc`, faster than `1/z_tc²` (4) and far faster than `1/z_tc` (2): the curve reaches its asymptote rather than a power-law tail. A three-point `P = P∞ + A/z` extrapolation leaves `P∞/P_20000 − 1 = −0.014%` (800–1200) and `−0.012%` (1200–1400) at 20000; the decay is faster than `1/z`, so this is an upper bound: `|P∞ − P_20000| ≤ 0.015%`.

**What this means.** The ~1% jump between 5000 and 20000 is, by the evidence of §1.51, the tight-coupling switch error; at 20000, at the peak of the integrand (`k ≈ l/χ_rec ≈ 0.09–0.10` for `l = 1200–1400`), it is already ≤0.015%. The −0.37% residual in the 1200–1400 band is **not** a `z_tc` artefact: it does not shrink at 40000/80000. A full run at 40000 would change `C_l` by ~0.01% and costs of order a day; it is not required. The decision to accept 20000 is the operator's; `l > 1000` stays closed until the residual is explained. The physics, grid and `a_tc` of §1.71 are unchanged. Artefacts: `Оптимизация/ztc_convergence.py`, `Данные-КМВ/ztc_convergence_20261208.npz`. Summary §8, blocker 7 and the §5.10 registry are brought into line with §1.71.

1.75 — 11b, the `z_tc` decision: 20000 accepted (08.12.2026, 02:33). The operator's decision on the §1.74 probe: the residual at 20000 is ≤0.015% (smoothed `Θ_l²`, point 939); a further doubling of `z_tc` changes the power by 0.009%/0.001%, so a full run at 40000 is not required. The working value is fixed: `z_tc = 20000`, `a_tc = 1/20001`; the `C_l` `…_ztc20k.npz` (md5 `004f0bd1…`) is the δc = 0 TT reference, and the tag `stage1-ztc20k` is not moved. The `l > 1000` zone stays closed for interpretation: the −0.37% residual in 1200–1400 is unexplained and is not a `z_tc` artefact (§1.71, §1.74). The numbers, physics and `S(η)` are unchanged.

1.76 — 11b, the E transfer, TE/EE, the 64-k pilot and the GitHub Actions smoke test (08.12.2026, 04:05). The reduced E transfer is implemented in the CAMB convention: `S_E = (15/8)·g·Π/(kχ)²`, `E_l = ∫S_E j_l dη`; the `sqrt((l+2)!/(l−2)!)` factor enters only when forming `C_l^EE`, and `C_l^TE` carries one such factor; `A_TC = 1/20001`, `BessIntBoost = 10`. An E comparison with CAMB is valid only at the same `q` as the solution: the CAMB `q` grid is logarithmic, and solving at `k = 0,02` while projecting at a neighbouring `q = 0,01998075` gives a phase error in `j_l(kχ)` and corrupts the low `l`.

The E check at fixed `q` (not over the grid `k`):

| `q`, Mpc⁻¹ | `l` band | `A` | rms |
|---|---:|---:|---:|
| 0,01998075 | 50–100 | −1,507 | 1,19% |
| 0,01998075 | 100–200 | −1,499 | 0,98% |
| 0,01998075 | 200–300 | −1,500 | 0,01% |
| 0,04995188 | 50–100 | −1,506 | 3,35% |
| 0,04995188 | 100–200 | −1,500 | 1,73% |
| 0,04995188 | 200–300 | −1,502 | 1,69% |

`A ≈ −1,50` is the sign/normalization convention of the reduced E transfer, not a fit. At `l ≥ 50` the shape of E agrees with CAMB; at `l = 30–49` the single-k ratio crosses the E zeros and is ill-conditioned, so there is no verdict for that band until the full `C_l`.

The pilot on the 64 points of `grid_step1_planck_kconv64.npy` (`tag = stage1_planck_kconv64_e`, 6 workers, `lmax = 1500`, `n_uniform = 10000`, 1577.3 s) gave: T did not move against the full `ztc20k` — max relative difference `5.2·10⁻⁴` (`l = 2–30`), `1.5·10⁻⁵` (`30–100`), `1.5·10⁻⁵` (`100–300`), `2.7·10⁻⁶` (`300–800`); E is stable. The pilot `C_l` over 64 `k` does not converge: TT/EE medians `0.95–0.99` at `30–300`, IQR `0.73–1.20`. Recomputing the full `ztc20k` TT on the same 64 `k` reproduces this scatter to `10⁻⁷`, so it is grid rarefaction, not E; a verdict on `l < 100` requires the full 1606-k run.

Sharding: a local test of 4 shards × 1 point, the merge of `TH`/`EH` matched the pilot bitwise; in shard mode the driver exits 0 and does not compute `C_l`. GitHub Actions: public repository, 16 shards × 2 workers, a 4 h job, `timeout 12600` (3.5 h of solving), a checkpoint every 5 points, a report every 10, the merge with CAMB 2.0.5; Python 3.14, numpy 2.5.5, scipy 1.18.1. The smoke test on `kconv64` (run 47957467962) passed: 16/16 shards and the merge in 4 min; CI against the phone — `TH` rms ≤ `1.3·10⁻⁷` (max `6.2·10⁻⁷`), `EH` rms ≤ `2.2·10⁻⁷` (max `2.0·10⁻⁶`), `C_l` TT/EE/TE rms ≤ `4.6·10⁻⁷` (max `1.4·10⁻⁵`, TE at high `l`). This is a reproducibility check of x86 against ARM, not a physics verdict.

Data policy: the full E checkpoint and the final `.npz` (≈38.6 and ≈42 MB) are not committed; they stay in GitHub Actions artifacts (90 days) or in a release, while git keeps the code, the grid, the spectra `ls + C_l` and the manifest `Linux/Данные-КМВ/cmb11b_kconv64_e_manifest.json` (pilot md5 `b6336e0c…`/`c5d36241…`). `.gitignore` excludes `cmb11b_checkpoint_*_e.npz` and `cmb11b_cl_*_e.npz`.

The next step is the full E run of 1606 `k` with the tag `stage1_planck_khybrid_lowk_ztc20k_teee`; until its `C_l` there are no verdicts on TE/EE or on `l = 30–49`. The physics, `z_tc = 20000`, `a_tc` and the TT reference of §1.75 are unchanged. Report: `Отчёты-расчётов/report_pilot_kconv64_e_20261208.md`; log: `Чекпоинт/cmb11b_run_stage1_planck_kconv64_e_20261208T030910.md`.

1.77 — 11b, the full E run and the step-3 verdict (08.12.2026, 08:20). Run `47959809506` (16 shards + merge) completed: 1606/1606, 16/16, the slowest shard 2 h 24 min 50 s, the merge 39 s, wall time 3 h 15 min (01:07–04:22 UTC). Checkpoint `Данные-КМВ/…_teee.npz` (38 535 136 bytes, md5 `9ea9d0e8…`, sha256 `9cd5a68e…`), final `C_l` (38 667 836 bytes, md5 `8d027628…`, sha256 `bbae74dd…`), log `Чекпоинт/…_20261208T042154.md` (9 230 bytes, md5 `c825ec83…`, sha256 `4e85717a…`). Provenance: `ks` bitwise against the grid, `k = 10⁻⁵…0.2`, `lmax = 1500`, `a_tc = 1/20001`, `n_uniform = 10000`, LSODA; `TH`/`EH` (1606, 1499), no NaN/Inf; recomputing `C_l` from `TH`/`EH` matches the stored values to `4.4·10⁻¹⁶` (TT/EE) and `1.9·10⁻¹⁴` (TE). The driver help recommends `n_uniform ≥ 20000` for E; at 10000 the pilot and the full run agree on the shared `k = 5·10⁻⁴` to `5.5·10⁻⁸` in `TH`, and the criterion below is met on this grid.

The step-3 criterion of §4.9 — "sign and phase match; amplitude ≤ 5%" — is met. Against CAMB 2.0.5 (`BessIntBoost = 10`; against the default CAMB it differs by ≤ 0.011%).

Measurement convention (fixed here, does not change the criterion):
`A` is the least-squares scale in the band, **not the ratio of sums**:
it minimizes `Σ (C_l^own − A·C_l^CAMB)²`, i.e.
`A = Σ C_l^own·C_l^CAMB / Σ (C_l^CAMB)²`, with the sums over the same
`l` band, no extra weights; `own = A·CAMB` is the model notation, not a
formula for `A`. The ratio of sums `Σ C_l^own / Σ C_l^CAMB` is a
different number and must not be compared with the `A` of the tables.
rms and max are the rms and maximum of `|own − CAMB|`, normalized by
the rms and max of CAMB **of the same band**; the 30–1500 row uses the
whole range.

| `l` band | EE `A` | EE rms | EE max | TE `A` | TE rms | TE max |
|---|---:|---:|---:|---:|---:|---:|
| 30–49 | 0.99949 | 0.268% | 0.425% | 1.00069 | 1.161% | 1.219% |
| 50–99 | 1.00001 | 0.134% | 0.272% | 0.99906 | 0.501% | 0.885% |
| 100–299 | 0.99991 | 0.208% | 0.379% | 0.99937 | 0.237% | 0.375% |
| 300–799 | 1.00009 | 0.165% | 0.442% | 1.00031 | 0.361% | 0.668% |
| 800–1199 | 1.00004 | 0.073% | 0.135% | 1.00015 | 0.307% | 0.467% |
| 1200–1500 | 0.99990 | 0.051% | 0.108% | 0.99832 | 0.288% | 0.435% |
| 30–1500 | 1.00006 | 0.165% | 0.442% | 0.99949 | 0.392% | 0.991% |

`corr` in the 30–1500 band: EE `0.9999967`, TE `0.999992`.
Sign convention: the sign is compared on modes with `|CAMB| > 10⁻⁶·max|CAMB|`; below the threshold the sign is undefined. EE: 1499/1499. TE: formally 1498/1499; above the threshold 1491/1491 (8 modes below). The only mismatch over all modes is `l = 1486` (`|CAMB| = 1.2·10⁻⁷` of the maximum, below the threshold): the TE zero lies between 1486 and 1487, the own zero between 1485 and 1486, so the sign is physically undefined. Phase: the first five TE zeros 52.6239/210.7244/398.3653/547.4872/638.4358 against 52.6242/210.7294/398.5810/547.1402/638.5333; the maximum shift over all ten zeros is `0.347` in `l` (547.4872 against 547.1402; rounding to tenths 547.5/547.1 gives 0.4 — an artifact of rounding). Acoustic peaks: EE 364/364 (`C_l`), 394/394 (`D_l`); TE 286/287 (`C_l`), 312/309 (`D_l`). The 30–49 band, where the pilot gave no verdict: EE `A = 0.99949`, rms `0.268%`, max `0.425%`; TE `corr = 0.99963`, `A = 1.00069`, rms `1.161%`, max `1.219%`, sign 100%. The worst `A` deviation over the bands is `0.168%` (TE, 1200–1500), i.e. the margin against the `5%` tolerance is almost 30×.

**Verdict: the step-3 criterion is met, step 3 is closed; the TT/TE/EE control at δc = 0 is complete.** This is not an A–E scale: §1.58/§1.70 applies only to the TT 5000→20000 comparison and is closed by verdict E in §1.71 (§1.72); the canon has no pre-registered outcome set for TE/EE, and none is introduced after the numbers are open. χ² was not computed: there are no Planck files.

TT low-`l` caveat: 30–1500 agrees with the `ztc20k` reference to `6·10⁻⁵`, while at `l = 2–29` there is a shift (`l = 2` +0.69%). 80% of the `l = 2` shift comes from `k = 4.8·10⁻⁵…2.3·10⁻⁴`, where `TH` differs by `1.4%` median (up to `27%` at the very low end); `k > 3·10⁻⁴` contributes 2.5%. The reference low `k` were computed by code `523250a2`, which is not preserved (§1.71); the new TT is closer to CAMB (`l = 2` −0.05% vs −0.73%, `l = 3` −0.06% vs −0.32%), so the control uses the new low end rather than the reference `l = 2–5`. This does not affect the TE/EE criterion. The `l > 1000` zone stays closed for interpretation (the −0.37% residual, §1.71).

Artifacts: `final-stage1_planck_khybrid_lowk_ztc20k_teee` in GitHub Actions (60.0 MB compressed); the full `.npz` do not go into git (§1.76); git keeps the log, a compact CSV `ls + TT/EE/TE + CAMB` and the manifest `Данные-КМВ/cmb11b_full_e_teee_manifest.json`. The physics, `z_tc = 20000`, `a_tc`, the grid and the TT reference of §1.75 are unchanged. Report: `Отчёты-расчётов/report_pilot_kconv64_e_20261208.md`, section 7.

1.78 — 11b, independent check of the full E run and correction of the TE peak (08.12.2026, 09:05).
System B (Alice AI, independent container) recomputed the §1.77 table from the compact CSV
`Данные-КМВ/cmb11b_cl_stage1_planck_khybrid_lowk_ztc20k_teee.csv` (md5 `7c96077a…`);
the file `Replication/replication_B_stage1_planck_khybrid_lowk_ztc20k_teee_20261208.csv`
(md5 `b8d7596a…`). All step-3 criterion numbers reproduced: EE/TE `A`, rms, max,
`corr`, signs (EE 1499/1499; TE above the threshold 1491/1491, 8 modes below), TE zeros and
the maximum shift 0.347; EE 30–49 `A = 0.99949`, rms 0.268%, max 0.425%;
TE 30–49 `A = 1.00069`, rms 1.161%, max 1.219%.

One descriptive number in §1.77 did not reproduce: "TE 301/300". The reproducible
values: TE 286/287 (`C_l`), 312/309 (`D_l`); EE 364/364 (`C_l`), 394/394 (`D_l`).
"301/300" is a drafting error, not a criterion; the §1.77 line and the report are corrected.
The step-3 verdict is unchanged: the criterion is sign, phase, amplitude ≤ 5%, and it is met.
The B check is PASS on the criterion; the discrepancy is descriptive and closed. The TT numbers
in B use a different metric (band max|Δ|/max|CAMB|), not the per-mode 0.77% of §1.71; not a discrepancy.
Artifact: `Replication/replication_B_…csv`; `Replication/REPLICATION.md` extended with
the E section. Physics, `z_tc`, grid and `C_l` unchanged.

1.79 — 11b, pre-registration of the k = 0.2–0.3 tail run and of the l > 1000 decision (08.12.2026, 09:45). The TT residual of −0.37% in 1200–1400 (§1.77) is not explained by the quadrature step. Thinning the already computed TH on 0.1–0.2 by two (every second point, C_l recomputed from the same TH) changes the band median at 1200–1400 by −0.083%, at 1400–1500 by +0.020%; thinning 0.15–0.2 by two — by −0.001% and +0.038%; the Richardson correction on refinement is ~+0.03%, an order of magnitude below the residual. The large local spikes (up to 5.8%) occur only where TT C_l ≈ 5·10⁻¹⁶ µK² and do not affect the median. A probe of the §1.77 checkpoint: at l = 1200, 39.7% of TT comes from k > 0.1; at 1300, 79.1%; at 1400, ~100%; the deficit is concentrated in the k tail, not in the step. A CAMB transfer-function estimate (`get_cmb_transfer_data("scalar").delta_p_l_k[0]`, q in Mpc⁻¹, ∫_{0.2}^{0.3}/∫_{0}^{0.2} over dln q): +0.03/+0.05/+0.13/+0.14/+0.21/+0.41/+0.43/+0.66% at l = 800/900/1000/1100/1200/1300/1400/1500. This is not a criterion, only the expected order; the exact value will come from the run. The decisive test is therefore an extension to 0.3, not a doubling of 0.1–0.2.

**Pre-registration (before the run).** Tag `stage1_planck_khybrid_lowk_k03tail_ztc20k` — new, never reused; grid `grid_step1_khybrid_lowk_k03tail_662.npy` (662 points, k = 0.2…0.3, step 1.5128593040847203·10⁻⁴, md5 `9fd894f18115e311407459c43e9f62f3`); the union grid `grid_step1_khybrid_lowk_2267.npy` (2267 points, md5 `f4390335172dde933c0f820a32e3b8d7`) is derived and is not passed to the run. Parameters: z_tc = 20000, a_tc = 1/20001, lmax = 1500, n_uniform = 10000, LSODA, bg_tag = stage1_planck, 16 shards of 41–42 points, the code of the commit containing this entry. The spectra add exactly: C_l(0–0.3) = C_l(0–0.2) + C_l(0.2–0.3), because the trapezoid over the union grid is the sum of the trapezoids over the two segments sharing the node 0.2; the old C_l is the release `stage1-ztc20k-teee` (commit `398c629`, C_l md5 `8d027628…`, checkpoint md5 `9ea9d0e8…`). The tail step 1.5129·10⁻⁴ is practically the same as 1.5140·10⁻⁴ on 0.15–0.2; the last interval of the old grid is shorter (1.3119·10⁻⁴), and the union grid keeps both.

**Continuity.** TH at the shared node k = 0.2 (index 0 of the tail, index 1605 of the old grid) must agree to ≤ 10⁻⁶ relative; 0 is expected. If larger, the run is not merged: diagnose first, no verdict.

**Criterion.** After the addition, A and the medians of δ are computed for the bands 30–1000, 1000–1199, 1200–1400, 1400–1500 by the §1.77 definition (A is the least-squares scale in the band; δ is (own − CAMB)/CAMB). The decision is made on TT:
- |1 − A_TT(1200–1400)| ≤ 0.002 and |ΔA_TT(30–1000)| ≤ 0.0005 → the residual is explained by the k truncation; the l > 1000 zone opens for interpretation, the working k_max = 0.3 (2267 points), and in the family run l > 1000 is computed on this grid;
- |1 − A_TT(1200–1400)| > 0.002 → the residual is fixed as a T systematic, the l > 1000 zone stays closed; no new numerical knobs are introduced in stage 1; the family run stays in 30–1000, where the §1.77 control gives +0.003%.

The 1400–1500 band is an edge, not interpreted in §1.58, but for opening l > 1000 it is checked separately: if after the addition |1 − A_TT(1400–1500)| > 0.002, only 1000–1400 opens and 1400–1500 stays closed; this is fixed in the verdict, not decided afterwards. EE/TE are not the subject: they are recomputed with the same tail and must stay within the step-3 criterion (§1.77); their failure would mean an addition error, not physics.

**Order.** Run → merge → continuity check → addition → band table → numbers into the canon (§1.81) → verdict. Plots and χ² after the numbers; χ² still requires the Planck files. Physics, z_tc, a_tc and the TT reference of §1.75 are unchanged.

1.80 — 11b, clarifications to §1.79 before the tail run (08.12.2026, 10:10).
- **The k = 0.2 seam.** The quadrature is a trapezoid in ln k, not a constant-dk sum; the node 0.2 enters each of the two integrals with half weight, there is no separate term, and it appears once in the union grid. The §1.79 formula and the …_2267.npy grid are unchanged.
- **TE/EE are flags, not a criterion.** The tail shift in TE is expected to be about half the TT shift, and EE at most TT/50; this is a guide for checking the addition, not an A–E outcome. EE/TE are recomputed with the same tail and must stay within the step-3 criterion (§1.77); their failure would mean an addition error, not physics.
- **The 1400–1500 edge.** It remains a non-interpreted §1.58 band and at the same time the §1.79 gate: if |1 − A_TT| > 0.002, only 1000–1400 opens. This is not a new threshold but the condition already written.
- **The 0.03% and 0.37% estimates** remain separate: 0.03% is the step error, 0.37% the current residual; they do not form an interval and do not replace the 0.2% threshold. No new thresholds.

1.81 — 11b, the k = 0.2–0.3 tail run and the l > 1000 verdict (08.12.2026, 16:50). Run `48003131863` (tag `stage1_planck_khybrid_lowk_k03tail_ztc20k`, 16 shards + merge) completed: 662/662, 16/16, slowest shard 6730 s (1 h 52 min 10 s), wall 6786 s (1 h 53 min 6 s, 06:32:56–08:26:02 UTC), merge 52 s. `ks` bitwise equals `grid_step1_khybrid_lowk_k03tail_662.npy` (md5 `9fd894f1…`), `TH`/`EH` (662, 1499), no NaN/Inf, `z_tc = 20000`, `a_tc = 1/20001`, `lmax = 1500`, `n_uniform = 10000`, LSODA. Checkpoint `…_k03tail_ztc20k.npz` (15 885 756 bytes, md5 `fa71047a…`, sha256 `0c227b10…`), `C_l` (16 019 388 bytes, md5 `bf0b35ff…`, sha256 `c30a18fd…`), log `Чекпоинт/…_20261208T082552.md` (3 914 bytes, md5 `558b6930…`, sha256 `5b89d57e…`). The merge line "TT 30–1500: 99.9999%" is the share of the 0.2–0.3 tail in the full `C_l`, not an error; comparison with CAMB is meaningful only after the addition.

**Continuity.** `TH` and `EH` at the shared node `k = 0.2` (index 0 of the tail, 1605 of the old grid) agree bitwise: relative difference 0.0 ≤ 10⁻⁶. The run is merged.

**Addition.** `C_l(0–0.3) = C_l(0–0.2) + C_l(0.2–0.3)`: the old `C_l` of the release `stage1-ztc20k-teee` (md5 `8d027628…`) plus the tail. Recompute from the union checkpoint (2267 points) against the sum: 4.6·10⁻¹⁵ (TT/EE), 1.5·10⁻¹⁴ (TE), so the addition is exact; the node 0.2 enters each integral with half weight (§1.80), no separate term.

**Band table** (`A` is the §1.77 least-squares scale, **not the ratio of sums**: `A = Σ own·CAMB / Σ CAMB²`; δ = (own − CAMB)/CAMB; rms and max are per band, max normalized to max|CAMB| of the band):

| `l` band | n | A_TT before | A_TT after | median δ before | median δ after | TT rms | TT max |
|---|---:|---:|---:|---:|---:|---:|---:|
| 30–1000 | 971 | 1.000027 | 1.000030 | −0.0257% | −0.0024% | 0.289% | 0.564% |
| 1000–1199 | 200 | 0.998321 | 0.999797 | −0.1680% | −0.0131% | 0.101% | 0.323% |
| 1200–1400 | 201 | 0.996726 | 1.000051 | −0.3707% | −0.0072% | 0.087% | 0.162% |
| 1400–1500 | 101 | 0.994759 | 0.999544 | −0.5339% | −0.0405% | 0.066% | 0.138% |

Pointwise max|δ| over 30–1500 is 0.779% at `l = 432` (the tail does not change it); the table gives the band max as in §1.77.

**The §1.79 criterion.** `|1 − A_TT(1200–1400)| = 5.1·10⁻⁵ ≤ 2·10⁻³`; `|ΔA_TT(30–1000)| = 3·10⁻⁶ ≤ 5·10⁻⁴`. The TT residual at high `l` is explained by the k truncation: −0.371% → −0.007% at 1200–1400, −0.534% → −0.041% at 1400–1500, −0.168% → −0.013% at 1000–1199; at 30–1000 `A` did not move (+3·10⁻⁶). The edge gate: `|1 − A_TT(1400–1500)| = 4.56·10⁻⁴ ≤ 2·10⁻³`, so the whole 1000–1500 range opens; the 1400–1500 band itself remains the non-interpreted §1.58 edge.

**TE/EE flags.** The tail shift in TE 1200–1500 is +0.142% ≈ 0.39 of TT +0.368%; in EE +0.012% ≈ TT/30 (the §1.80 expectation: TE ≈ half of TT, EE ≤ TT/50). After the addition `A` for EE 1200–1500 is 1.000019 (worst band 1000–1199 1.000423, 0.042%), for TE 1200–1500 0.999736 (worst 1400–1500 1.001112, 0.111%); rms 0.051%/0.203%, band max 0.101%/0.335%. The step-3 criterion (§1.77, 5%) is met with margin; exceeding it would mean an addition error (§1.80), and there is none. TE `A` is not computed at CAMB zeros (|δ| is undefined there); max is the §1.77 band value.

**CAMB guide** (not a criterion): the median tail contribution is +0.399% at 1200–1400 and +0.474% at 1400–1500 against the transfer-function estimate +0.21…+0.43% and +0.66% at `l = 1500`; the order and the growth towards the edge agree.

**Verdict: the TT residual at `l > 1000` is explained by the k truncation; the `l > 1000` zone opens for interpretation, the working `k_max = 0.3` (the 2267-point union grid), and the family run will be computed on it, including `l > 1000`.** Earlier statements that "the l > 1000 zone is closed" (§1.71, §1.75, §7, §8) are read with this correction. The meaning of verdict E in §1.71 is clarified there: it was a non-coverage by the set A–D, not absence of data; the path §1.79–§1.80 is completed by this verdict.

**Data.** Full `.npz` do not go into git (§1.76); the tail ones are artifacts `final-…_k03tail_ztc20k` (90 days). Git keeps the log, the compact combined-spectrum CSV `Данные-КМВ/cmb11b_cl_stage1_planck_khybrid_lowk_k03_ztc20k.csv` (1499 rows, 161 531 bytes, md5 `38fc3c0c…`) and the manifest `Данные-КМВ/cmb11b_k03_manifest.json` (5 744 bytes, md5 `466f7996…`); `Оптимизация/combine_k03tail.py` reproduces the addition and the table. The release `stage1-ztc20k-teee` and the tag `stage1-ztc20k` do not move. Physics, `z_tc`, `a_tc`, the grids and the §1.75 TT reference are unchanged.

The next step is to define what the family run predicts in 30–1000 and in the now-open 1000–1500 (which numbers and signs are compared) before starting the channel; the channel has not started. Plots and χ² after the numbers; χ² still requires the Planck files.

1.82 — 11b, the EE flag: formal record and the CAMB-tail check
(08.12.2026, 17:15). §1.81 recorded "EE +0.012% ≈ TT/30" but did not
state its relation to the §1.80 pre-registration directly: **the
EE ≤ TT/50 flag is formally violated.** In the §1.81 numbers EE/TT =
0.012/0.368 = 0.033 (TT/31); with one statistic (the median tail
contribution over 1200–1500) 0.0136/0.418 = 0.033 (TT/31); the 0.02
threshold is exceeded 1.6 times. With the least-squares (§1.77) A scale
of the same 1200–1500 band, ΔA_EE/ΔA_TT = 0.0156%/0.369% = 0.0424
(TT/24), the same conclusion. At 1200–1400 the median tail ratio
violates the threshold even for the reference: EE/TT = 0.0219 (TT/46)
for CAMB against 0.0216 (TT/46) for ours — both above 0.02, so TT/50
is physically unattainable in that band for a calculation truncated at
k = 0.2. The TE flag has no formal threshold: TE/TT = 0.34 (§1.81 had
0.39, dividing the TE median by A_TT), CAMB gives 0.27–0.29. The cause
is the order-of-magnitude constants of §1.80, not the computation: the
`k = 0.2` seam is bitwise (0.0), the recompute of the sum from the
union checkpoint is 4.6·10⁻¹⁵ (TT/EE) and 1.5·10⁻¹⁴ (TE), and the
shifts themselves, 10⁻²%, are two orders of magnitude below any
addition error at such a seam.
Independent check: the CAMB tail (0.2–0.3 over 0–0.2, the same transfer
functions; AccuracyBoost 1 and 2 — the numbers do not change) over
1200–1500 gives TT +0.430%, EE +0.0139%, TE +0.118%, i.e. EE/TT = 0.032
(TT/31), TE/TT = 0.27; ours +0.418%, +0.0136%, +0.143% (EE/TT =
0.033, TE/TT = 0.34). In the 1200–1400 and 1400–1500 sub-bands the
individual TT/EE contributions agree within 2–5%; TE changes sign at
the zeros (mean −7% at 1400–1500), so the median TE/TT at the §1.58
edge is not stable. **Outcome: EE ≈ TT/31 is the physical signature
of the k truncation, confirmed by the independent CAMB tail; the
TT/50 threshold was not merely tight but unattainable at 1200–1400
(even CAMB violates it). The flag is recorded as formally violated;
the §1.81 verdict does not change and rests on the §1.79 TT
criterion (5.1·10⁻⁵ ≤ 2·10⁻³; 3·10⁻⁶ ≤ 5·10⁻⁴), not on the flags.**
The CAMB numbers are a diagnostic, not a criterion.

1.83 — 11b, a note for outsiders checking `A` (08.12.2026, 20:37).
`A` is the least-squares scale, **not the ratio of sums**:
`A = Σ C_l^own·C_l^CAMB / Σ (C_l^CAMB)²` over one `l` band, with no
extra weights; `own = A·CAMB` is the model notation, not a formula for
`A`. The ratio of sums `Σ C_l^own / Σ C_l^CAMB` is a different number
and must not be compared with the `A` of the tables. The formula and
the prohibition are added to §1.77 and to the caption of the §1.81
table. The numbers, criteria and verdicts are unchanged.

1.84 — 11b, independent check of 1.81/1.82 from the combined CSV (08.12.2026, 20:46).
System B (Alice AI; container reset, the only data file is
`cmb11b_cl_stage1_planck_khybrid_lowk_k03_ztc20k.csv`, md5 `38fc3c0c…`)
recomputed `A`, median δ, MAD, max|δ|, rms/max and the signs; the check file is
`Replication/replication_B_stage1_planck_khybrid_lowk_k03_ztc20k_20261208.csv`
(4208 bytes, md5 `23662c37…`, phone, not in git). Matched: `A_TT` =
1.000030 / 0.999797 / 1.000051 / 0.999544 and median δ = −0.0024 /
−0.0131 / −0.0072 / −0.0405% (bands 30–1000 / 1000–1199 / 1200–1400 /
1400–1500), the §1.79 criteria and gate: 1200–1400 — 5.13·10⁻⁵,
ΔA(30–1000) = 3.00·10⁻⁶ (B printed `|1−A| = 3.002·10⁻⁵`, a different
quantity; the 5·10⁻⁴ threshold passes either way), edge 1400–1500 —
4.56·10⁻⁴; the first §1.79 outcome (the `l > 1000` zone opens) is
reproduced; signs EE 1499/1499, TE 1499/1499 with 8 modes below the
10⁻⁶·max|CAMB| threshold, no above-threshold mismatches. The seam, the
addition and the TE/EE flags were not recomputed (no `TH`/`EH`) — they
are taken from §1.81/§1.82.
Caveat: the rms and max of B's step-3 table use `own − A·CAMB`, while
§1.77 uses `own − CAMB`; its values 0.2635%/0.3756% (EE 30–49) do not
replace the table's 0.268%/0.425%, and the 5% criterion passes under
either definition. "Verdict A" in the CSV is the first §1.79 outcome,
not the §1.71 verdict E. The numbers, criteria and verdicts are
unchanged.

1.85 — 11b, §2.13-ter: the family run is fixed to compare against the
§2.13 control (`δc = 0`, `h = 0.6706`, `Ωm = 0.3165`), not the Planck
control (`h = 0.6890`); same-h (`h = 0.6733`) is a diagnostic. Two
caveats: zero validation on the new background (criterion 1 of §4.9
before the comparison) and a single CAMB recombination at
`ω_b = 0.02237`, `ω_c(rec) = 0.12` (the field fraction at `z = 1100`
is `2.3·10⁻⁹`). `N_eff` is set explicitly by `Ω_r = 9.15·10⁻⁵` (2.934
at `h = 0.6706`, 2.994 at `h = 0.6733`; the default 3.046 would shift
`r_s` by 0.39%, more than the signal). Prediction: peak shift
`+0.31%`, residual amplitude of
order `0.6%`, TT lower at `l ≲ 30`, TE/EE coherent; `l > 1000` opened
by §1.81, the 1400–1500 edge by the §1.79 gate
(`4.56·10⁻⁴ ≤ 0.002`). An ε-control is introduced (§2.13 background,
coupling off) to separate ε and μ. Criterion 3 of §4.9 is corrected:
at `m/H0 = 30` the CMB scales lie inside the radius (`μ = 1 + 2δc²`),
the screening limit is `m/H0 ≫ 10³`; at `m = 30` the ISW zone is
screened (zero is the expectation, not a bug), for `m = 0.9` at
`l = 2–5` use `μ(k)`, not 1.006; `m = 3000` is regression (a) at a
fixed background. The pilot is `kconv64` + 20 low-`k` points; the
bitwise `δc = 0` is only 64 k (the full-grid reference already exists).
The numbers, criteria and verdicts of §1.81/§1.82 are unchanged.

1.86 — 09.12.2026: §2.13-bis/§4.8, preparation for the pilot. The
`μ(0)` table got a unit: `k = 0.1 h/Mpc = 299.8 H0`; at `k = 0.1 H0`
`μ = 1.000072` — the earlier unitless header is history only. The
pilot regimes are separated: zero is normal only in the `m = 30` ISW
zone; at the peaks `m = 30` is a positive control at 82–99% of the full
`μ − 1` (82% at `l = 200`, 91% at 300, 97–99% at `l ≥ 500`), a zero
there is a units/default bug. The old `k/m ≳ 3`, `k/m ≳ 10` and
76%/33% are marked "history only"; the working numbers are
`χ* ≈ 14150 Mpc`, `k = (l + ½)/χ*`: 43/79/93/98/99% at
`l = 2/5/10/20/30`. `m = 3000` is a zero of the μ-channel within
tolerance, compare with the ε-control; a too-heavy `m` is caught only
by the `m = 30` positive control. `0.6%` is separated from the `C_l`
residual; the ISW/χ sign is marked ⚠️ until settled. Physics and
criteria unchanged.

1.87 — 09.12.2026: hygiene after the audit of "live" references. §4.6:
the bracket `[0,039; 0,090]`, its upper edge `0,090` and the crossing
`0,085` rest on the archived estimate `10,469`; the `≈1,4σ` conclusion
does not depend on it (`Δχ² = 1,92` from the measured `0` and `0,06`);
re-measuring `0,030`/`0,090` is a separate run, after the background
and before the full 2267, not on the critical path. §4.8/§8: QS-ISW
`4…11%` is ⚠️ a diagnostic, not ⛔ (the ⛔ legend is only for a
Bianchi-violating background); the number does not enter the verdict.
§5, machine 8: the ✅ refers to the grid; the `AIC +1,76` conclusion is
BAO-only and not final (§2.6). Physics, numbers and criteria unchanged.

1.88 — 09.12.2026: pilot P1–P6 registered (§2.13-quater). P1: working
convention `χ* ≈ 14150 Mpc`, response 43/79/93/98/99%; zero is normal
only in the `m = 30` ISW zone, for the family a zero is a bug; the
"deficit >20%" threshold does not apply to `l = 2–5`. P2: `α` tightened
to `0.05%` (was `0.1%`), on the pilot only the sign. P3: `0.6%` is
`μ − 1`, the `C_l` residual is of order `0.1–0.3%`, the sign is not
predicted. P4: `m = 30` is a positive control at 82–99% at the peaks,
not "indistinguishable" at `l = 200`; `m = 3000` — a zero against the
ε-control; `m = 10⁻⁴ H0` — a positive control. P5: `0.5625` is `μ`
only; a separate ε-control is needed for `δc = 0.045`, deferred. P6:
`30 < l < 200` — full run only; on 64 k IQR 0.73–1.20. Null and
positive zones are separated; global `assert zero`/`assert nonzero` are
forbidden. Physics and numbers unchanged, except the tightened `α`.

1.89 — 09.12.2026: the 11a sign is closed. The canonical coupling
β = +δc (the same as in §4.8: the field source −a²βρcδc, the fifth
force Ψ + βχ). `perturb.py` is brought to the canon: `bg_family`
returns `beta = +dc`; the earlier version used β = −dc in all three
terms (δc′ = −Θc + βχ′, Euler + (k²/H²)βχ, KG −3βΩcδc). That is
χ → −χ: μ ∝ β², growth and D unchanged — μ(0) = 1,006006, f = 0,51470
at k = 0,1 h/Mpc, D/D_GR(z=1) = 0,998548; χ changed sign and now
χ < 0 at δc > 0 (the field attracts). The QS-ISW of 11a does not
depend on the sign: A = 2(1 − g0/gi) is built from D(a), not χ. The
measured curve (χ* = 14150): +2,3% at l ≈ 1, +2,0% at l = 2, +1,2%
at l = 4, ≈0 at l ≈ 8, −1,2% at l = 15, −2,3% at l = 30, −3,6% at
l = 100, −4,1% at l ≳ 500. The earlier "−4…−11%" is history only;
11% is not reproduced. The sign of the ISW with the field is checked
only by 11b; §2.13-bis remains ⚠️. Control 6 is reformulated at
k = 1e-4 h/Mpc (QS zone, l ≈ 1): 1,0677 versus 1,0701, difference
2,4e-3 < 5e-3 — ✅; the earlier failure 0,8795/0,8709 was an artifact
of k = 0,1 h/Mpc, where z = 300 is no longer QS. Control 4 — at
k = 1e-5…1e-3. Physics unchanged; the sign of χ and the status of
controls 4/6 changed.

1.90 — 09.12.2026: the family background is measured and entered in
§2.13-ter: `Ωm = 0.300200`, `ωc(0) = 0.113721`,
`ωc(rec) = 0.120012`, `ε = +5.5326%`, `z* = 1089.854`,
`χ* = 13895.4 Mpc`, `u(1) = 2.196975`, `x(1) = −0.219327`,
closure `3.33·10⁻¹⁶`. The exact closure `Onu = OR0 − Og` gives
`neff_eff = 2.9827`; recombination stays at the pre-registered
`2.994` (`0.15%` in `Ωr h²`, `0.38%` in `Ων`, `≤3·10⁻⁴` in `H²` at
`z = 1100`). Physics, criteria and the verdict unchanged.

1.91 — 09.12.2026: reproducibility is split into three levels; bitwise
comparison between different GitHub hosts is declared impossible (measured).
The same code was run twice on the `kconv64` grid (16 shards,
`ztc = 20000`, `lmax = 1500`, `n_uniform = 10000`): runs 48230926664 and
48231866942; the third run is the family branch `08918ba`
(run 48230933055), differing from `HEAD` only by the field path.
`cmb11b.py`/`cmb11b_cl.py` did not change between canon 1.89 and 1.90,
so the branches differ only by the family code.

| pair | `TH` | `EH` | TT | EE | TE |
|---|---:|---:|---:|---:|---:|
| same code, different runners | `2.4·10⁻⁷` | `2.3·10⁻⁷` | `2.0·10⁻⁸` | `2.5·10⁻⁷` | `1.9·10⁻⁷` |
| `HEAD` vs family | `2.4·10⁻⁷` | `2.3·10⁻⁷` | `1.6·10⁻⁸` | `2.5·10⁻⁷` | `1.9·10⁻⁷` |
| second `HEAD` vs family | `5.0·10⁻⁸` | `1.2·10⁻⁸` | `4.8·10⁻⁹` | `1.1·10⁻⁸` | `2.4·10⁻⁸` |

The numbers are `max|Δ| / max|ref|` (§3.1). At the zeros of `Θ_l` the raw
relative measure gives `5.786·10⁻⁶` on an element with
`|TH| = 1.5·10⁻⁹` (`2·10⁻⁸` of the maximum) and does not enter the gate.

A platform signature, not a code one: in the "same code" pair 40 of 64
points differ, in the "`HEAD` vs family" pair 20 of 64; the absolute
maxima of `TH`/`EH` in these two pairs agree to the last digit
(`1.806·10⁻⁸` and `1.397·10⁻¹¹`) and sit on the same elements
(`k = 5·10⁻⁴`, `l = 2`); 69.2% of elements are bitwise equal in the
first pair and 84.4% in the second.
The family branch is closer to `HEAD` than a repeat run of the same `HEAD`
on another runner. Reason: hosted runners are different physical CPUs,
glibc selects the `libm` implementation by CPUID (FMA/AVX2/AVX512),
`exp/sin/cos` differ in the last bit, and the adaptive LSODA step switches
to a neighbouring branch at points near the threshold, amplifying `10⁻¹⁶`
to `10⁻⁸`. 44 of 64 points agree exactly.

The old path is textually unchanged (AST, both commits): 16 functions are
identical character for character; `solve_k` and `source_grid` gained only
an early return under `if getattr(b, "family", False)`; `Bg.__init__` only
reads new keys under `if "family" in d.files`; 10 new functions are
family-only. The δc = 0 background has no `family` key, so the same text
executes. The gate "family edits did not touch the old path" is closed by
textual identity, not by a number.

Levels and bounds — §3.2. Consequences: the criterion "shards vs shards
bitwise" is unachievable on hosted runners and is replaced by level B;
merge within one run remains level A; the full 2267 run is not recomputed,
its numbers remain canonical, and `ztc20k` is a level-C cross-check on the
common part of the grid at `l ≥ 30` (low `l` excluded: there the
difference comes from the dead code `523250a2`, §1.59). Artifacts: three
`kconv64` runs in GitHub artifacts (tags
`regress_head_kconv64_20261209`, `regress_head2_kconv64_20261209`,
`regress_family_kconv64_20261209`). Physics, grids, `z_tc`, `a_tc`,
`S(η)` and the criteria of §1.79–§1.81 unchanged.

1.92 — 09.12.2026: the bitwise regression on the phone passed; the seam of
the `ztc20k` archive is localized to 95 points, not 490.

64 `kconv64` points, `δc = 0`, phone, current file with the family off
(`family = False`), against `kconv64_e`: `TH` 95,936/95,936, `EH`
95,936/95,936, `max|Δ| = 0` — **level A PASS** (§3.2). Time 1946 s,
4 workers. The first attempt (6 workers, 62/64) died together with
`/tmp/opencode` when the server restarted; the checkpoint was moved to
`/root/regress`, the run was repeated in full and finished; the result is
`/root/regress/bitwise_result.txt`. Consequence: the old path at
`k ≥ 5·10⁻⁴` did not move by a single bit — the family additions execute
only when `family = True`. The tail `k < 5·10⁻⁴` is not covered by this
test.

**Archive provenance.** `ztc20k` is stitched at row 489 (0–489 —
`523250a2`, 490+ — `08fa3f77`), but the seam does not coincide with the
defect. Comparison with the earlier archives `khybrid` (1511 points) and
`lowk` (96) on the same `k` list (shared point `k = 5·10⁻⁴`,
1511 + 96 − 1 = 1606):

| rows | n | median `\|ΔTH\|/max` | maximum |
|---|---:|---:|---:|
| 490+ (restored code) | 1116 | `1.6·10⁻⁵` | `5.9·10⁻⁵` |
| 95–489 (dead code, `k ≥ 5·10⁻⁴`) | 395 | `5.6·10⁻⁶` | `2.9·10⁻⁴` |
| tail `k < 5·10⁻⁴` | 95 | `4.8·10⁻³` | `2.6·10⁻²` |

Exactly 95 points with `k < 5·10⁻⁴` are crooked; everything above agrees
at the `z_tc` background level (`10⁻⁵…3·10⁻⁴`). The boundary 489 is an
artifact of the crash, not physical. This is consistent with §1.77: 80% of
the `l = 2` shift comes from `k = 4.8·10⁻⁵…2.3·10⁻⁴`. The tag and §1.75 do
not move; the low end `l = 2–29` stays excluded (§1.77); the 95 points will
be recomputed by the full 2267. In the E-run 1606 the low end was already
computed by the restored code: `l = 2` gives `−0.05%` against CAMB versus
`−0.73%` for the archive.

1.93 — 09.12.2026: pilot prepared — 84-point grid, three backgrounds,
workflow inputs.

Grid: `kconv64` (64 points, `5·10⁻⁴…0.15`) plus 20 low `k` — an evenly
spaced subset of the 95 canonical points with `k < 5·10⁻⁴` of the full 2267
grid, indices `round(linspace(0, 94, 20))` = 0, 5, 10, …, 94. All 84 points
are a subset of 2267. File `grid_step1_khybrid_lowk_pilot84.npy`, md5
`22a40d0e…`; low end `1·10⁻⁵…4.7983·10⁻⁴`.

Backgrounds (all three by the §2.13 procedure):

| role | file | parameters | md5 |
|---|---|---|---|
| family | `cmb_bg_family_m09_dc006.npz` | `dc = 0.06`, `ε = +5.53%` | `90575121…` |
| ε-control | `cmb_bg_family_m09_eps.npz` | same background, `dc = 0` in perturbations, `ε = +5.53%` | `93803fd7…` |
| control | `cmb_bg_family_m09_dc000.npz` | `dc = 0`, `Ωm = 0.316500`, `h = 0.6706`, `ε = 0` | `2981a6ab…` |

The control is built by `build_family(dc=0, h=0.6706, om=0.3165,
neff=2.934)`: `Ωm = 0.316500`, `Ωc = 0.266756`, `Ωb = 0.049744`,
`ωc = 0.11996`, `ε = 0`, `η0 = 3.15586`, `χ* = 13828.4 Mpc`,
`∫g = 0.999998`. The ε-control is a copy of the family background with
`dc = 0`: the background (`u`, `x`, `E`, `ρc`, `ε`) is unchanged, only the
perturbation coupling is switched off (§2.13-ter).

Workflow: inputs `bg_tag` (default `stage1_planck`) and `physical_bg`
(boolean, default false) added; shards and merge pass `--bg-tag` and
`--physical-bg`. Old runs are unaffected: with `physical_bg = false` the
driver takes the former `bf_bg` path.

Status: the pilot has not been launched.

1.94 — 09.12.2026: start-time regression moved to shards; 66-point
canary; F1 removed.

The phone run of 1606 points with `a_start = 10⁻⁴` was stopped at 10/1606;
the checkpoint `cmb11b_checkpoint_stage1_planck_astart1e4_ztc5k.npz` is
preserved (`a_start` recorded, no duplicates). At 10 points per ~50 min,
the full 1606 on the phone would take more than a hundred hours.

Canary: `grid_step1_khybrid_lowk_pilot66.npy`, md5 `35efe52b…`, 66 points
`3.9054·10⁻⁴…0.15`, two points below `5·10⁻⁴`; a subset of 2267. Launch:
16 shards, `a_start = 10⁻⁴`, `ztc = 5000`, `bg_tag = stage1_planck`,
`physical_bg = false`, tag `stage1_planck_astart1e4_ztc5k_pilot66`.
Comparison — with the archive `stage1_planck_khybrid_lowk_ztc20k` by
`TH`/`EH` at the same `k`. Canary tolerance: `max |ΔTH/TH|`,
`|ΔEH/EH| ≤ 10⁻³`; `C_l` — `≤ 0.1%` at `l = 30…800`. This is not level
A–C: the start differs, so it tests physical convergence, not bitwise
reproduction. The canary does not cover `k < 3.9·10⁻⁴`; the lowest `k`
are covered only by the full 1606.

Workflow: input `a_start` (default `10⁻⁶`) added; shards and merge pass
`--a-start`; `merge_checkpoint_shards.py` carries `a_start` into the merged
checkpoint (otherwise merge would reject the checkpoints: `load_checkpoint`
checks `a_start`).

F1 (rewriting the field in synchronous gauge) is removed: 11b is in
Newtonian gauge (docstring, `dvc = kΨ − Hvc`; `perturb.py` is Newtonian
too). The "synchronous" test was not a gauge transformation but a different
theory. The growth at `k < 5·10⁻³` is not a gauge artefact; the next field
test is F3 (fitting `χ, χ′` to `ζ = const`), F2 (AI boundary) — a separate
batch.

Status: the canary has not been launched; the full 1606 and the family 2267
follow it.

1.95 — 09.12.2026: the 66-point canary has run; the global start 10⁻⁴
and `ztc = 5000` are closed; the full 1606 — archive settings only.

Run `48344830816`: 16/16 shards `success`, 66/66 points, merge 37 s,
`a_start` in the merged checkpoint. The shard infrastructure is sound;
the data are intact.

The canary could not test `C_l`, and this is a specification defect, not
a data defect. Two reasons.

1. 66 points are not enough for the `C_l` integral. Control: the archive
   `TH` (1606), restricted to the same 66 `k`, recomputed with the same
   code, gives `l = 2` −52%, `l = 30` +19%, `l = 138` −52%, maximum in
   `30…800` +97%. The `dln k` integral aliases: 66 points give ~11 points
   per e-fold, while the period of the `TH` oscillations is ~`1/(kχ)` =
   0.07 e-fold already at `k = 10⁻³`. The gate `C_l ≤ 0.1%` is
   unreachable on such a grid for any data; the threshold is not moved,
   and the canary is declared invalid for `C_l` specifically (valid for
   `TH` at `k ≤ 3·10⁻³` and for the infrastructure).

2. The start `10⁻⁴` cannot be applied to all `k`. At `a = 10⁻⁴`,
   `aH = 0.0215 Mpc⁻¹`, so already `k = 0.15` is inside the horizon at
   the start (`k/(aH) ≈ 7`), and the analytic initial conditions are
   wrong. The `TH` drift relative to the archive: `10⁻³` at
   `k = 4.8·10⁻³`, `10⁻²` at `1.3·10⁻²`, `0.14` at `0.035`, `15` at
   `0.15`. At `k ≤ 2.8·10⁻³` the agreement is ≤ `4·10⁻⁴` (row norm);
   at `k = 3.9·10⁻⁴` — `1.2·10⁻³`.

`ztc` at `a_start = 10⁻⁶` on the exact archive `k`: `ztc = 20000`
reproduces the archive — `k = 0.0506` bitwise, `k = 0.00992` `3.1·10⁻⁸`;
`ztc = 5000` gives `1.8·10⁻⁵`, `3.5·10⁻⁴` and `7.0·10⁻³` at
`k = 0.15`. The global cheap scheme (`a_start = 10⁻⁴`, `ztc = 5000`)
is closed: the high `k` are spoiled by both the start and `ztc`.

Decision: the full 1606 grid — archive settings only
(`a_start = 10⁻⁶`, `ztc = 20000`, `bg_tag = stage1_planck`,
`physical_bg = false`, grid `grid_step1_khybrid_lowk_1606.npy`,
tag `stage1_planck_repro1606_ztc20k`). This is a test of the shards and
of the archive reproduction; the tolerance, fixed before the run:
`max|ΔTH| ≤ 10⁻⁶` (bitwise/level A is expected; if not bitwise,
investigate before acceptance), `C_l` relative to the archive `≤ 10⁻⁵`.
Launch — on command; it is not started before that.

The start `10⁻⁴` remains a diagnostic tool only for `k ≤ 3·10⁻³`
(the low block of the family), with `ztc = 5000`; it is not carried over
to the full grid.

Status: the canary is closed; the 1606 awaits the command; the family
2267 — after F3 (field initial conditions).

1.96 — 11.12.2026: the family CMB run is assembled on 1603 points;
criterion 4 is not closed, the `C_l` numbers are a first pass against a
CAMB proxy.

Three code fixes against 1.95: `q_φ` received the factor `k` (the omission
broke the identity), the friction `−dc·H√6x·v_c` was added to `dv_c`, and
the term `+3E²x²` was added to the IC `v₀` (`Φ_i` 1.188 → 1). The
`family=False` base is untouched: `max|dY| = 0` at `k/H₀ = 4.35` and `43.5`.

Assembly: 1265 points from the shards (12/16 successful; red 5, 7, 8, 9),
point 85 separately (217 s, bitwise), 337 on the phone; 1603 real in total.
87–89 are not computed: 87/88 — `full: Radau`, 89 — `tc: DOP853`, the
refusal is deterministic. 85 (`l ≈ 4.64`) is reproduced bitwise.

Identity `dΦ/dN = Φ_p/ℋ`: residuals `10⁻⁷…10⁻¹⁰`, the methods RK45 /
DOP853 / LSODA / Radau agree to 4 digits; the naive `ζ` is a subhorizon
gauge effect, not a coupling artefact. Boundary `l* = 6`: at `l = 6` the
residual `−8.049·10⁻⁶` does not change with `h` and `rtol` (one point);
below `l = 6` the channel is not falsifiable.

The pole is the line `k = √3·ℋ·|x|`, not the point `√3·H₀`; `k_max` falls
as `a_start` grows (`3.979·10⁻⁴` at `10⁻⁶`, `3.939·10⁻⁴` at `10⁻⁵`,
`3.595·10⁻⁴` at `10⁻⁴`). The flip test of 11.12.2026 confirmed
`k_max(a_start)`: `3.945/3.960·10⁻⁴` fail at `10⁻⁶` and pass at `10⁻⁵`,
`3.930·10⁻⁴` fails at both. The question of regularization beyond the pole
is open and not part of the verdict.

`C_l` against the CAMB proxy: TT max `1.6825%` (`l = 30`), EE `1.2429%`
(`l = 241`), TE `1.8705%` (`l = 40`), corr `0.99998`; medians TT `0.235%`,
EE `0.201%`; `801–1200` — `0.764/0.797/0.760%`; `l = 2–29` — `11.3/20.9%`
outside the verdict. This is **not** criterion 4: `camb_cl` applies `ε` to
`ωc` today (`Ωm = 0.3141`), while the family has `Ωm = 0.3002`; the
`δc = 0` control on the background `Ωm = 0.3165`, `h = 0.6706` has not been
run. The peak shift is not extracted (`D_l` jitters `0.12–0.16%` rms, `α`
from `−0.27%` to `0.00%`), χ² is not computed (no Planck files).

The tail 662 (`k = 0.2–0.3`) is in progress and not part of 1.96. The labels
of the statements are in §2.13-quinta. Next: merge at `k = 0.2`, recompute
`C_l`, the `δc = 0` control, criterion 4 and χ² → 1.97; the nature of the
pole — a separate item after 1.97.

1.97 — 12.12.2026: the tail and the merge are closed, the product has 2267
points; criterion 4 is closed with a **negative** result, the family branch
is frozen on 71 crossing rows, and the product is corrected (`V3`).

The merge at `k = 0.2` was done on 11.12; the product
`cmb11b_cl_recover_k03_20261211.npz` has 2267 points, `k = 10⁻⁵…0.3`,
`excluded = [87, 88, 89]`. It was not part of 1.96.

**Criterion 4 is not met.** No admissible `δc = 0` control exists in the
current gauge: r2 is a forcing `∝ 1/k²` (`max|C|·k² = 2.773·10⁻⁵` on all
71 rows, `x` no longer protects the Poisson denominator), r3 is an
inconsistent linearisation, r4 has decaying `x`. This is a statement about
the gauge, not about physical non-existence of the limit. T1–T6 were not
measured and no threshold was moved. The regularity test passed below is
**separate**: it compares the `δc = 0.06` branch with the same branch
computed algebraically and says nothing about the magnitude of `ε` in the
CMB.

**Family freeze on 71 rows** (`idx 19–89`, `k = 2.187·10⁻⁵…3.905·10⁻⁴`
Mpc⁻¹). Free evolution of `Φ` with the exact projection `C_0 = 0` against the
algebraic etalon computed with the same solver (`DOP853 + Radau`): `TH`
median `1.6·10⁻⁸`, maximum `7.2·10⁻⁷`; `EH` — `7.8·10⁻⁹` / `5.6·10⁻⁸`;
full `C_l` — TT `1.2·10⁻⁸`, EE `1.5·10⁻⁸`, TE `1.9·10⁻⁸`. All 71 rows are
band A (`≤10⁻³`), a margin of three orders. Band B: `TH` of rows `87` and
`88` (`1.30·10⁻³`, `2.65·10⁻³`) — sensitivity to where the projection is
applied; `EH` there is `1.0·10⁻⁴` (A); the third leg on `rtol`
(`10⁻¹²/10⁻¹⁰`) gives `4.7·10⁻⁷` — that is the start point, not the
tolerance. No row is excluded: `87–89` returned under the pre-registered
rule. ⚠️ 1.99 check: `alg71` is free `Φ`, not algebra; this paragraph
measures the projection point; the true numbers and the verdict are in 1.99.

**Two etalons.** The pre-registered test against the canonical checkpoint
(`LSODA`): median `9.7·10⁻⁵`, maximum `4.88·10⁻²` (idx61), C rows `61` and
`81` (`4.88·10⁻²`, `2.10·10⁻²`). The cause is checkpoint reproducibility:
the fresh algebraic run differs from it by the same numbers, while free `Φ`
against the fresh one differs by `1.6·10⁻⁷` and `1.0·10⁻⁸`; a tighter `rtol`
on `61/81` changes nothing bitwise. Both tables stay in the canon: the first
is product quality, the second is the verdict.

**Product `V3`.** `cmb11b_cl_project71_v3_20261212.npz` (2267 points, all 71
rows free unprojected, `excluded = []`; the "algebraic" caption is
corrected in 1.99). The difference from the old product is
confined to `l ≤ 9`, because of a hole `Δln k = 0.1647` out of `2.8825` at
the `TH` peak: TT `l = 4` `+20.96%`, EE `l = 3` `+28.29%`, TE `l = 4`
`+52.42%`; above `l = 10` it is `≤1.8·10⁻⁶`. The `30–800` band is untouched;
`l = 2–5` is the degeneracy zone. Three independent fills — only `87–89`,
all 71 with free `Φ`, all 71 with the fresh algebraic solution — give the
same low end (spread `≤0.21` percentage points). Hence: **low `l` is fixed by
filling, high `l` depends neither on the choice of the fill nor on the fill
itself**; the `21–52%` is the price of the cut window, not a property of the
model. The merge reproduces the canonical product bitwise on untouched rows.

1.97.1 — 12.12.2026: the χ² caption is fixed before the calculation, the
wording of criterion 4 is corrected.

Criterion 4 is **not met**, not "passed": the family regularity test
compares the `δc = 0.06` branch with itself and says nothing about `ε` in
the CMB. Therefore the Planck χ² is a comparison of **model with data**,
not "prediction against control": there is no `δc = 0` control, and χ²
cannot close criterion 4, replace it, or change its status. Any χ² verdict
is worded as "model against data" with an explicit note that the null
branch is not tested. This is a caption under the plot, not a threshold;
no threshold was moved.

1.98 — 12.12.2026: the pole is closed as a removable `0/0`; the Planck
data are fixed before χ²; the term "algebraic etalon" is corrected.

**The pole is removable.** Along the free solution the Poisson constraint
`D·Φ + a²A = 0`, `D = 2(k² − 3a²E²x²)`, holds to solver accuracy, so
`A = −D·Φ/a²`, and as `D → 0` the numerator and the denominator vanish
together: `Φ_alg = −a²A/D → Φ`. This is a degeneracy of the algebraic
elimination of `Φ`, not a physical singularity. The test on all 71 rows
(105 simple roots): `E = |Φ_alg−Φ|/|Φ|`, maximum over `N`, threshold
`10⁻²` registered before the map was read (commit `4e7f436`); `E_max`
median `7.5·10⁻⁷`, 90th percentile `2.7·10⁻⁵`, maximum `1.08·10⁻³`
(idx52), 71/71 below the threshold, margin `9.2×`. The numerator
separately: `|A(root)|/max|A|` median `9.5·10⁻¹⁵`, maximum `1.1·10⁻⁵`
over 105 roots. Report: `Отчёты-расчётов/polyus_priroda_20261212.md`.

**Regular form.** Free `Φ` (`Φ` is a state, `Φ'` from the 0i equation, the
constraint only at `a_start`) does not divide by `D`; this is the regular
representation of the family. The checkpoint failures `87–89` are
crossings at `a_tc`, where the division by `D` is at its worst; the free
form passes them.

**Update 2.2 (13.12.2026).** This holds for the free form of `Φ`; in the
algebraic elimination actually used the pole is **hard**. The trace
`85–90` gives `A = O(1)` (`0.55; 0.66; −1.07; 2.06; −6.93`) and
`Φ = A·a²/|denom|`, so the numerator does not vanish together with the
denominator. "Removable" must therefore not be read as "the working
closure has no pole": the working closure steps over it rather than
regularising it. See §2.2.

**Criterion 4.** Remains **not met**, but the obstacle is not the pole: the
`δc = 0` limit without the `x` coupling decays as `a⁻¹`, the pole line
falls as `a⁻²` and sweeps away the low block (r4). Regularising the pole
does not cure this; a different background branch or a calibration is
needed. The wording "until the pole is regularised" is replaced by "until
the background or the calibration is changed": the family has a regular
representation. T1–T6 were not computed, no threshold was moved.

**Planck data.** **PR3 (Planck 2018)** is chosen, not PR4: the canon is
calibrated on Planck 2018, and the official spectra/likelihood of that
release are PR3. Products: TT full `R3.01`, TE/EE full `R3.01`, TT binned
`R3.01`, TE/EE binned `R3.02`; names and hashes —
`Первоисточники/planck/README.md` and `SHA256SUMS_spectra.txt`. Downloaded
12.12.2026 from the official IRSA mirror (PLA returned 503 on the ftp
backend). χ² is computed **only with the full covariance** from
`COM_Likelihood_Data-baseline_R3.00.tar.gz`; the diagonal is diagnostics,
not a verdict. `plik_lite_v22_TTTEEE` is chosen — the version marginalised
over foregrounds and nuisance parameters (the model has no such
parameters); low-l (`commander`, `simall`) and lensing are not part of the
first χ² — a limitation of the first pass, not a verdict. The χ² assembly
was checked on the official Planck best-fit model: `206.58` over 215 TT
bins (`0.9609` per bin) — ✅ a tool check, not a model result. The
covariance is unpacked and described (`Первоисточники/planck/README.md`);
the model χ² has not been computed yet (first pass — 2.0). χ² is model
against data; it does not close or replace criterion 4.

**Etalon.** The `alg71` run, called "algebraic" in 1.97, is free `Φ` with
`Φ(a_start) = 1` (`family = 1 → solve_k_fam`), not algebra. On the C rows
`61/81` the true algebra (`cmb11b.py`, `DOP853+Radau`) versus the free one
gives `9.7·10⁻⁵`/`2.3·10⁻⁴` (A), and versus the checkpoint
`4.887·10⁻²`/`2.077·10⁻²`: the C triggers are the checkpoint path, not
the family. The full 71-row table and, if needed, `V4` — entry 1.99.
Report: `Отчёты-расчётов/sverka_etalonov_20261212.md`.

**Numbering.** The next entry is `1.99`, then `2.0`; fractional
sub-versions (`1.98.1`) are no longer used. `tools/sync_status.py`
accepts both forms, so the title page will not break.

1.99 — 12.12.2026: the true algebraic etalon on 71 rows (68 computed);
the `C_l` verdict is A; `V4` is not needed, only the `V3` caption is
fixed.

**Run.** `cmb11b.py` (`DOP853+Radau`, same tolerances) on rows `19–89`:
68 computed; `87–89` fail deterministically (`done = False`,
`Required step size is less than spacing between numbers` in `full`/`tc`)
and are excluded under the pre-registration (item 3), not by residual.
Free `Φ` versus algebra: `TH` median `9.71·10⁻⁵`, maximum `9.82·10⁻²`
(idx37, `l = 2`); `EH` — `9.27·10⁻⁵` / `2.99·10⁻²`. Row-wise `TH/EH`:
A — 62, B — 3 (`35`, `39`, `86`), C — 3 (`36`, `37`, `41`); all C at
`l = 2`. This is localisation, not the verdict.

**Verdict.** Pre-registration §4 decides by the full `C_l`. Replacing the
68 `V3` rows with algebra (`V4`): TT `2.65·10⁻⁴` (`l = 3`), EE
`3.97·10⁻⁴` (`l = 2`), TE `6.61·10⁻⁴` (`l = 3`); `l ≤ 10` — the same,
`l > 10` — `≤3.3·10⁻¹⁰`; row-wise `C_l` — 68/68 A, maximum `4.64·10⁻⁴`.
Band A; margin `1.5×` full and `2.2×` row-wise, not "three orders".

**Product.** `6.61·10⁻⁴ < 10⁻³`, so `V3` is not rebuilt as `V4`: the
caption "algebraic" is replaced by "free unprojected, algebraic check of
68 rows". The file `cmb11b_cl_project71_v3_20261212.npz`
(`sha256 2497adda…4add27`) and `excluded = []` are unchanged; `87–89`
remain free in the product.

**What is corrected in 1.97.** The numbers `1.6·10⁻⁸ / 7.2·10⁻⁷` and
`C_l 1.2…1.9·10⁻⁸` are the projection-point test (free `Φ` versus free),
not algebra; "all 71 in A" for `TH/EH` is wrong (62 A, 3 B, 3 C), for
`C_l` it is true on the 68 computed rows; "three independent fills" — two
are independent, `V2` and `V3` differ only by the projection point. The
low-`l` conclusion stands: algebra changes `l ≤ 10` by `≤6.6·10⁻⁴`,
`l > 10` by `≤3.3·10⁻¹⁰`. Erratum 2 —
`Отчёты-расчётов/zamorozka_vetvi_71_20261212.md`; report —
`Отчёты-расчётов/sverka_etalonov_20261212.md`; hashes —
`Данные-КМВ/etalon_20261212/SHA256SUMS_etalon.txt`.

Criterion 4 remains **not met**; the Planck χ² is computed in 2.0 as a
first pass on a partial vector.

2.0 — 12.12.2026: the first χ² of the family model against Planck
plik_lite; a partial vector of 507 of 613 bins; `905.99/507 = 1.787`.

**What is computed.** `V3` (free unprojected, 71 rows; `l = 2…1500`) is
convolved with the same `bweight` windows as the data and compared with
`plik_lite_v22_TTTEEE`
using the full covariance. The model ends at `l = 1500`, so only the 507
bins whose window lies entirely within `l ≤ 1500` are used (TT/TE/EE —
169 each); 106 bins at `l > 1500` are unused. This is a ⚠️ first pass,
not the full 613-bin vector: `χ² = 905.99`, `dof = 507`,
`χ²/dof = 1.787`, rms pull `1.28`, max `|pull| = 4.28` (TT,
`l ≈ 1013`). By block: TT `423.40` (2.505/bin), TE `293.58` (1.737),
EE `180.52` (1.068). By band: 30–500 — `0.925`/bin, 501–800 —
`1.652`, 801–1500 — `2.501`.

**Bug found before the canon.** The first run gave `1019.40/507 =
2.011`; this is a ⛔ artefact: `Cl_uK2[i]` corresponds to `l = i + 2`,
but `bin_model` took `cl[l]` as an index, shifting the model by 2.
After the fix — `905.99`; the check `cl[30] == V3[l=30]` is built into
the script. The `V3` product, the etalon and the `C_l` verdict are
untouched.

**Controls on the same 507 bins.** ΛCDM with the same parameters
without lensing — `994.40/507 = 1.961`; with lensing —
`576.87/507 = 1.138`; the official Planck best fit —
`473.77/507 = 0.934` (✅ tool check on the subset; on all 613 bins —
`584.29/613 = 0.953`, full 613×613). Decomposition of the excess
`905.99 − 473.77 = 432.225`: `+103.097` — the price of fixed parameters,
`+417.536` — lensing, `−88.408` — the family's own difference. The main
source in this decomposition is the absence of lensing (from the ΛCDM
control difference), not the family's own difference: by TT/TE/EE the
family gives
`423.40/293.58/180.52`, unlensed CAMB `447.24/331.47/207.97`. At the
top pulls the family coincides with unlensed CAMB; lensing reduces the
pull by a factor of 1.7–5.4, and the residual is close to the official
best fit's own pull.

**Limits.** The full 613-bin χ² is not computed: extending the model to
`l = 2508` (TT) and `1996` (TE/EE) is a separate run. The lensed family
spectrum is not computed; `lensed CAMB` is a control, not the family
prediction. Therefore the high χ² cannot be read as a verdict against
the family: it compares a linear model with lensed data. Criterion 4
remains **not met**; χ² does not close, replace or change it. Report:
`Отчёты-расчётов/planck_chi2_20261212.md`; numbers:
`Данные-КМВ/planck_lite_model_chi2_20261212.json`,
`planck_lite_controls_20261212.json`.

Open: the full 613-bin χ² (model to `l = 2508`/`1996`); the lensed
family spectrum; the ARM/x86 platform audit; the 16 r3/r4 shards are
forbidden (both configurations rejected). Report:
`Отчёты-расчётов/zamorozka_vetvi_71_20261212.md`; manifest:
`Данные-КМВ/cmb11b_project71_v3_manifest.json`.

2.1 — 12.12.2026: the quadrature at the production `k = 0.3`; the "spikes"
of the relative error are zeros, not a signal; `n_uniform = 10 000` stays
frozen; no convergence order is claimed.

**Occasion.** Before extending the model to `l = 2508` it was necessary to
decide whether the spikes of the relative projection error
(`2.78·10⁻⁴`, `4.93·10⁻⁴`, `3.0·10⁻³`) are real or an artefact of
division by a near-zero. The answer: an artefact. But on the way a larger
error was found — not in the measure, but in `k`.

**The `k` error.** The quadrature benchmark used the default `H0_MPC`
(`h = 0.6890`), while the family driver sets `h = 0.6733` from the
background `cmb_bg_family_m09_dc006_ai1e8.npz`. The ratio
`0.6890/0.6733 = 1.02332`, i.e. `k` is shifted by `2.33%`. With an
oscillatory kernel this is enough to move every zero in `l`. Therefore
the draft's "zeros" — `TT l = 234` (`Θ_l = +3.99·10⁻⁹`) and `EE l = 65`
(`E_l = −1.01·10⁻¹⁶`) — belong to the shifted `k`. In `V3` (row `2266`,
`k = 0.3`) there `Θ_l(234) = +3.255·10⁻⁶` (0.55 of the maximum of the
`30–500` band) and `E_l(65) = +4.353·10⁻¹⁴` (0.12 of the band) — not
zeros. The draft numbers `2.78·10⁻⁴`, `4.93·10⁻⁴`, `3.8·10⁻⁴`, the
ratios `3.69` and `65.3` are ⛔ as production numbers: they refer to the
shifted `k` and do not enter the canon.

**The inoculation.** `cmb11b.py` no longer has a default `H0_MPC`: the
only input is `set_h0(bg_h(bg))`, and a `k` conversion without it fails
with an instruction what to call. The driver, `diag_total` and
`cmb11b_cl` are switched to it (commit `8ffbae8`). Old diagnostics that
do not set `h` now fail — that is the goal, not a regression.

**Phase: `h` confirmed.** A fresh run `k = 0.3`, `n = 10 000`,
`lmax = 1500` against `V3` row `2266`: the shift in `l` in the
`501–1500` band is exactly `0` (correlation `0.99997` TH, `0.99987` EH;
at a shift of `±1` — `0.25–0.26`). A `k` error of `2.3%` would shift the
peaks by `~2.3%` in `l` (at `l = 1000` — by `~23`) and would destroy the
correlation. ⚠️ `h` is closed by phase; this is not a `C_l` verdict.

**The absolute against `V3` did not converge, and this is not `h`.**
`max|ΔTH| = 1.51·10⁻⁷` (`1.63·10⁻²` of the peak `9.22·10⁻⁶`),
`max|ΔE| = 7.96·10⁻¹¹` (`6.96·10⁻¹` of the peak `1.14·10⁻¹⁰`); both maxima
are at `l = 2`. Checked and rejected: projection (`10k → 20k` changes `rms` by
`9.5·10⁻⁵` TH and `1.7·10⁻⁷` EH, a hundred times less), amplitude
(`A = 0.99983` TH / `1.00021` EH), a constant in the source (the `α` fit
gives `2.9·10⁻⁴…−9.0·10⁻⁴` instead of `2.3·10⁻⁵`, changing sign between
bands). The residual is source-level drift, not identified element by
element; the decisive check is the x86 row `2266` from batch B. It does
not affect the quadrature or 2.1; it does affect the comparison with
`V3` in the full vector, and there an explicit "drift" tolerance is
needed, not `10⁻⁶`.

**The zero rule — before the numbers.** `|f| < 10⁻³·A_loc`, where `A_loc`
is the maximum over the window `l−14…l+10`; ranking by `|Δf|/A_band`; at
a zero `rel` is printed but not ranked; the order — only at points that
survive the rule at both `n`. Recorded in
`Отчёты-расчётов/predregistraciya_nulei_20261212.md`, commit `5bcf888`,
before applying it to the profile and before `n = 40 000`.

**Profile at `k = 0.3`.** Fraction of the band maximum, outside zeros; in
parentheses — the `l` of the maximum:

| channel | band | `10→20` | `20→40` | `10→40` |
|---|---|---:|---:|---:|
| TH | 30–500 | `1.57·10⁻⁷` (51) | `1.07·10⁻⁷` (276) | `2.30·10⁻⁷` (77) |
| TH | 501–1500 | `1.66·10⁻⁷` (513) | `1.18·10⁻⁷` (521) | `2.48·10⁻⁷` (504) |
| EH | 30–500 | `1.63·10⁻⁵` (30) | `6.07·10⁻⁷` (34) | `1.59·10⁻⁵` (30) |
| EH | 501–1500 | `1.27·10⁻⁸` (1500) | `2.19·10⁻⁹` (1014) | `1.46·10⁻⁸` (1500) |

No zeros in `30–500`; in `TH 501–1500` — one.

**The zero `TH l = 775`.** `f = +2.77·10⁻¹⁰`, `f/A_loc = 6.3·10⁻⁵`;
`10k→20k` `rel = 3.0·10⁻³`, `20k→40k` `9.1·10⁻⁴` (ratio `3.3`), in
absolute terms `1.4·10⁻⁷` of the band maximum. This was the point of the
former "spike" `3.0·10⁻³`. It behaves as a zero, not as a signal.

**No order is claimed.** At individual points the sequence is
non-monotonic: TH `l = 30` — `8.6·10⁻⁸ → 3.1·10⁻⁷`; TH `l = 1500` —
`5.0·10⁻⁸ → 1.2·10⁻⁷`; EH `l = 40` — `−2.5·10⁻⁴ → +1.4·10⁻⁵` (ratio
`17.4`), at neighbouring points — `5…48`. The envelope falls, the point
wanders: this is pre-asymptotics (`k·h ≈ 0.4` rad per step in `χ`).
Therefore the uncertainty of `n = 10 000` is taken as the `10k → 40k`
spread: `≤ 2.5·10⁻⁷` (TH) and `≤ 1.6·10⁻⁵` (EH) of the band maximum, not
an extrapolation of an order. The wording "converged at `10⁻⁷`" is
withdrawn: for TH the bound is `2.5·10⁻⁷`, for EH — `1.6·10⁻⁵`.

**What this means for the spikes.** Outside zeros the worst relative
difference `10k→20k` is `2.0·10⁻⁵` (EH, `l = 30`). All former spikes
were either zeros of the shifted `k` or the zero `l = 775`. "The spikes
are real" — ⛔ false; only the zero is real, and it is not a signal.

**Tolerance.** There is no pre-registered tolerance: this is a
measurement, not a test. `10⁻³` (§4.9, canary) is used only as a
retrospective scale. Where it comes from: 1.94 (09.12, `7af8c71`) — the
canary `max|ΔTH/TH| ≤ 10⁻³`; the `C_l` pre-registration on 71 rows
(11.12, 20:49, `e39cf86`, before reading 45 of 71 rows) — the upper edge
of band A, "an order above the observed `~10⁻⁴` and an order below the
theory systematic `1.7%` at `l = 30`". The 2.1 measurement is 12.12,
later; it was impossible to tune the number to its result. Tuning would
have been to take `10⁻²` to make the margin look comfortable, or `10⁻⁴`
to declare a failure.

**Limits.** The projection is checked at a fixed `k = 0.3`, not the
convolution over `k`. The draft's numbers for `l > 1500` are withdrawn
together with the shifted `k`; they will be measured on the production
background during the full-vector validation. `V3` stays frozen. The
full 613-bin χ² and the lensed spectrum are separate; the 507-bin χ²
remains ⚠️ partial. Criterion 4 remains **not met**; 2.1 does not touch
it.

**Run.** The extension is split into two index batches (`0…1605` and
`1606…2266`) with the same 16-shard workflow; for a partial batch the
merge does not compute `C_l`, the final assembly is a separate run with
`--reuse-tag` (code `3701dea`). The runs were started before the
`H0_MPC` inoculation; the driver there also sets `h` from the
background, so the numbers are unaffected. The `stage1_l2508` control
and both family batches are running; their numbers are in the next
entry.

2.9 — 14.12.2026: G0(k = 0.3) PASS on 16 Actions shards; G0 passes at
both `k`, the Planck control is unblocked. Criterion 4 is not met: G1–G4
are ahead.

**G0(k = 0.3) PASS** ✅: `max|Δ_ref| = 7.813832·10⁻³`; `n = 10k` —
`2.276·10⁻⁵` at `l = 3` (threshold `10⁻⁴`); `n = 15k` — `3.338·10⁻⁵` at
`l = 3`; the `10k/15k` pair — `2.859·10⁻⁵` at `l = 2` (threshold
`5·10⁻⁴`). At `l ≥ 30` the errors are `≤ 2.6·10⁻⁷`, from `l = 100` —
`≤ 9·10⁻¹³`. `proj_sha256 c538daae…`, `cmb_sha256 610e8c14…`, profile
`a0bf7d60…`; python 3.14.10, numpy 2.5.5, scipy 1.18.1. The numbers come
from 16 `l`-slices (tag `g0_k03_nlog2000_20261213`) merged with
`--merge`: the coverage 2…2708 was checked, no gaps or overlaps. The
threshold and the `n` pair are the ones registered before the run.

**Cross-check: the "bit for bit" prediction failed, the numbers did not.**
The x86 reference against the phone cache (1368 `l`): `max|difference| =
1.544·10⁻¹⁶` at `l = 2` — `1.98·10⁻¹⁴` of `max|Δ_ref|` and `2·10⁻¹⁰` of
the `10⁻⁴` threshold; the maximum relative difference is `9.8·10⁻¹³`.
The cause is different SIMD/`libm` paths of `spherical_jn` on ARM and x86
at the same versions, not a code error (wrong code would give `10⁻³` and
above). The gate does not mix machines: `ref`, `10k`, `15k` all come from
runners. The threshold was not moved; the prediction stays a failure in
the canon, and "bit for bit" between ARM and x86 is no longer claimed.

**The merge step failed on a path, and `tee` hid it.** First run: 16/16
shards succeeded (4.8 KB slices), the merge — `FileNotFoundError:
'shards/g0-shard-*/*.npz'` (after `cd` the relative path is elsewhere);
the job was "success" with an empty log and no JSON because `| tee`
without `pipefail`. The numbers above come from merging the same 16
arrays. `g0-weyl.yml` now uses an absolute path
(`$GITHUB_WORKSPACE`) and `set -o pipefail`; the rerun is for a green run
and `g0_verdict_*.json`, the numbers do not change.

**The green run** (14.12.2026, `49187666317`, commit `9a020a84…`):
16/16 shards, merge — `pass_ = true`; the JSON
`g0_verdict_g0_k03_nlog2000_20261213.json` (`sha256 474288d1…`) was
placed in `диагностика_20261212/` together with the log. Against the
local merge of the first slices: `2.276493495075985·10⁻⁵` (first run)
and `2.2764934950648844·10⁻⁵` (green) — `1.1·10⁻¹⁶` absolute,
`4.9·10⁻¹²` relative: different runners recomputed the slices. The same
background as ARM/x86 in the cross-check; the canon rounds to
`2.276·10⁻⁵`, and that rounding is stable under recomputation.

**cmb-run before the Planck control: the same checkout and the grid hash (14.12.2026).**
`cmb-run.yml` now uses the same checkout as `g0-weyl`
(`git init --object-format=sha256`, sparse: `Оптимизация/`,
`Данные-КМВ/cmb_bg_*.npz`, plus `tools/` in the merge; `--filter=blob:none`,
`--depth=1`, fetch by branch) — 13 MB against the 353 MB tracked tree.
Inputs `shards` and `shard_list` (JSON) were added for a two-point smoke;
the defaults are 16 shards and the full list.

**The `grid_sha256` bug (14.12.2026).** `cmb11b_cl.py` loaded the grid with
`np.load(args.grid_file)` from the cwd but hashed
`Path(M.RUN)/args.grid_file` (`Данные-КМВ/…`); on a runner that is a
`FileNotFoundError` before any computation. Fixed: the hash is of the same
path that is loaded. The value did not change — the `sha256` of
`grid_step1_khybrid_lowk_k03_2267.npy` is `581b22d5…`, and that is what
goes into the checkpoint. For reference: the `sha256` of
`cmb_bg_stage1_planck.npz` is `de5231f9…`, of the family background
`cc0646e5…` (registered).

**The Planck-control napkin (14.12.2026, before the run).** Point timings
from the historical logs (1711 distinct `k`, matched by `k`; the 1606
prefix of the 1606 and 2267 grids is bit-identical) with a `+20 s`
correction for `lmax 2508 → 2708`: median `192 s` per point, `136` core
hours in total, the worst shard at 4 workers `2.23 h`. The spread of the
same `k` across configurations is `2…30 min`, so the timeouts were raised
**before** the launch: `timeout 12600 → 18000`, `timeout-minutes 240 → 330`.
No threshold, gate or number changed. The shard log was added to the
artifact — otherwise the point timings die with the runner; so was
`weyl_zones_<tag>.json`, the G4 classifier input.

**A retracted claim.** I called the 17-minute smoke on `index 0` an
anomaly; that was my error — `k = 10⁻⁵` historically costs 25–31 min
(`1485.1 / 1687.3 / 1889.6 s`). The smoke pair (indices 0 and 1) is the
worst in the grid, and that is my choice, not a hang. At first the driver
was left unpatched: `WARNING ... 'omalauncher'` is the run-log mirror to
the phone; the runner has no binary, the exception is caught, and no
number is affected.

**`omalauncher` removed from the logs (14.12.2026, on request).** In
`cmb11b_cl.py`: `_HAS_PHONE = shutil.which("omalauncher") is not None` at
import. No binary — `sync_to_phone` and the log mirror return silently,
with one line printed once («omalauncher не найден: зеркало журнала и
чекпоинтов на телефон выключено»). If the binary exists and `put` fails,
the old warning stays — on the phone that is a real signal. Verified by
two zero-point runs (range `0…1`, index 0 excluded): without the binary
— 0 `WARNING` and one line; with it — 0 `WARNING`, the mirror ran. The
`cmb11b.py` hashes did not move: `20ba6708… / c538daae… / 610e8c14…`; the
change is in the driver only, which is not hashed into the checkpoint.
The smokes ran on the pre-patch driver; the difference is this guard
alone.

**The Planck-control smoke: the path is walked, the low-`k` cost is measured
(14.12.2026).** `smoke_planck_20261214b` — two points (`index 0`,
`index 1`); `index 1` finished first in `2593.7 s` with
`nfev = 18,901,242` (18.9 million right-hand-side evaluations), while
`index 0` was still running at 60+ min. The shard-1 checkpoint matches the
locks: `bg_sha256 de5231f9…`, `grid_sha256 581b22d5…`,
`th/proj/cmb 20ba6708… / c538daae… / 610e8c14…`, `lmax 2708`,
`n_uniform 10000`, `done [1]`. Lensing is not computed in a shard
(`Shard complete; full C_l calculation skipped`) — it lives in the merge,
as registered.

The price of resolution was measured separately on the phone (indices 400
and 1000): `TH+EE+PH` at `lmax 2708` — `42.9 s` and `161.4 s` against
`33.4` and `150.0` at 1500, i.e. `+10 s`, not minutes. The expensive
43 minutes are the solver with `nfev` in the millions, not `lmax`; at
mid `k` the same code makes `70k` and `377k` evaluations.

**Launch of the Planck control.** 16 shards, tag
`stage1_planck_weyl_l2708_20261213`, `lmax 2708`, `n_uniform 10000`,
`ztc 20000`, `a_start 1e-6`, `--physical-bg`, `--checkpoint-every 5
--no-sync`; the `18000 s` and `330 min` ceilings were raised before the
run. Estimate — `2.3–2.7 h` per shard.

**The smoke found a ceiling: `index 0` killed by `stall-timeout`
(14.12.2026).** An addendum to the note above. Shard 0 of the smoke
`smoke_planck_20261214b` failed after `1 h 07 min`:
`TimeoutError: no completed points for 3601 s (stall-timeout=3600);
unfinished indices=[0]`. No checkpoint was written and the `shard-0`
artifact is empty. So `index 0` (`k = 1.0·10⁻⁵`) on x86 at `lmax 2708`,
`a_start 10⁻⁶` did not fit in an hour; the exact time is unknown and will
be measured on the relaunch with the new ceiling.

**Decision before the relaunch (a technical ceiling, not a threshold).**
`--stall-timeout` became a workflow input `stall_timeout` with the value
`10800` (3 h); the outer `18000 s` and `330 min` were not changed. The
napkin `2.3–2.7 h` per shard stands, but shard 0 now starts at `3 h`.

**The pinning defect is fixed.** The checkout in `cmb-run.yml` fetched
`$GITHUB_REF_NAME`, i.e. the head of `main`, not the launched sha: a push
during a run would have swapped the code under the shards and the merge.
Now `git fetch origin "$GITHUB_SHA"` in both jobs; it was verified
separately that fetching a full sha works in a sha256 repository. Run
`49196569693` was cancelled at `02:18 UTC` so that 15 shards would not go
to the merge without shard 0.

**The smoke point is not compared against earlier files.** `TH` from
`cmb11b_checkpoint_stage1_planck_khybrid_lowk_ztc20k.npz` (`lmax 1500`,
6.12) disagrees with the smoke point not only in scale (`54–62×`) but in
sign, although `ks[1]` and `a_tc` match bit for bit; the family checkpoint
`family_l2508_20261212` gives `+4.217·10⁻⁴` at `l = 2` against
`−2.008·10⁻⁶` for the smoke, but it has a different background, so the
comparison is ambiguous. The cause of the disagreement with the old file
is not established; it does not serve as a reproducibility reference.
**Retracted 14.12.2026:** the cause is established — different background
wrappers were compared (`M.Bg` versus `bf_bg`); the old file is
reproduced on `bf_bg` to `7.65·10⁻⁹`, see below. The
only measured architectural difference is still the one from G0:
`1.544·10⁻¹⁶` (`1.98·10⁻¹⁴` of `max|Δ_ref|`).

**Relaunch and two code checks (14.12.2026).** Run `49196569693` was
cancelled; in its place at `02:24 UTC` we started the production run
`49197766086` (16 shards, same tag, `stall_timeout 10800`, sha `a7b5d1b`)
and the probe `49197785832` — one shard, `index 0` in the same
configuration, to time it separately.

*The code has not moved since 12.12.* The current code on the family
background reproduces `index 400` (`k = 0.0209`) from
`family_l2508_20261212` to `7.49·10⁻¹⁰` (`TH`) and `7.18·10⁻¹⁰` (`EH`),
`nfev = 6485 + 71,465`. So the smoke point's disagreement with the family
checkpoint is not code drift.

*The `l = 2` difference lies outside the gates.* The smoke
(`stage1_planck`) has `TH = −2.008·10⁻⁶`, the family checkpoint
`+4.217·10⁻⁴` — 210 times larger and of the opposite sign, at the same
`k`, `a_tc` and code. The cause is not established; `l = 2` is not part of
G1 (`l ≥ 500`), and the family checkpoint is not a reference for the
smoke.

*Low `l` cannot be checked through CAMB.* At `k = 1.04·10⁻⁵` CAMB returns
`Θ_2 = −2.809·10⁻⁴`, `Θ_3 = −6.155·10⁻⁶`, and exact zeros for `l ≥ 4`:
the transfer functions are degenerate at such `q`. Our `TH` follows CAMB's
sign and shape at `l = 2, 3` with a constant factor `0.007`, so the
comparison runs into normalisation, not shape. Low `l` stays outside the
gates; the registered check is G1 at `l ≥ 500` on increments.

**What `210×` at `l = 2` is: checked against observables (14.12.2026).**
*For the record only, not a result:* the numbers below come from a December
checkpoint without code and background hashes and are not canonical until
the family run. From the family checkpoint (`family_l2508_20261212`,
`2267/2267`, excluding `87–89`) we computed `C_l^TT` and `C_l^TE` and
compared them with CAMB on the Planck background. After integrating over
`k` the `l = 2` difference disappears: `TT` ratios — band `2–9` median
`1.007` (`0.873`–`1.065`), `10–30` — `1.013`, `31–99` — `1.000`,
`100–499` — `0.997`, `500–999` — `1.002`; `TE` medians — `0.956` (`2–9`),
`0.995` (`10–30`), `0.990` (`31–99`), `0.995` (`100–499`), `1.000`
(`500–999`), with the extremes sitting on the zeros of `C_TE`, where the
ratio is meaningless. So `210×` is a property of one mode where SW and ISW
almost cancel, not an excess of power: in `C_l` it is `+6.5%` at `l = 2`
and `−12.7%` at `l = 4`, and a fraction of a percent for `l ≥ 31`.

It was also checked that the extra field does not silently drop out of the
equations: `field_rhs`/`rhs_full` in `cmb11b.py` contain `chi`, `chip`,
`dc`, `m_pert` and couple them to `Dc`, `vc`, `Psi` (lines 282–324). So the
agreement with CAMB is a property of the model, not a silent reduction to
ΛCDM.

⚠️ Status — for the record only. No gate is touched.

**What exactly is predicted, and what is not yet understood (14.12.2026).**
A methodological note, not a result. The channel's equations are closed:
the field `χ` with mass `m = 0.9 H0` and coupling `δc = 0.06` enters in
four places — Poisson (the addition `√6E²xχ′ + m²uχ` and the denominator
`k² − 3a²E²x²`), the dark-matter continuity equation (`δc·H·χ′`), the
dark-matter Euler equation (fifth force `δc·k·χ` and drag), and the
field's own equation sourced by `−3δcΩcDc − 6δcΩcΨ`. So *what* is
predicted is defined: `C_l^TT/TE/EE` and lensing, with the sign and shape
of the deviation registered on 06.12 (TT below the control at `l ≲ 30`,
a smooth peak shift of order `0.6%`, no sign-flipping oscillations, a
signal only if TT/TE/EE agree).

What is not understood is which part of the curve comes from which term.
That needs a control with the same geometry and the coupling switched
off, and there is none: r3 (coupling off in perturbations only) gives
`6.87·10³¹` at `k = 1.39·10⁻⁴` — another theory around a foreign
trajectory; r4 (a self-consistent background without coupling) lets `x`
decay as `a⁻¹`, and the pole sweeps the low block. Hence the numbers
"family versus the Planck background" (`+6.5%` at `l = 2`, etc.) mix `ε`
and `μ` and cannot be attributed to the field. The Planck control answers
a different question — whether the machine is correct (G1), not whether
the model is right. The 06.12 prediction ("TT below the control at
`l ≲ 30`") is not tested by those numbers: their comparison base is
different.

To understand it: (1) an admissible control — another background branch
or calibration; (2) term-by-term ablation on one background; (3) separation
of `ε` and `μ`; (4) a check that the rows `k > 0.2877` do not dominate.

**The `index 0` probe is measured (14.12.2026).** One shard, `index 0`
(`k = 1.0·10⁻⁵`, `lmax 2708`, `a_start 10⁻⁶`): `2689.3 s` (44 min 49 s),
point `nfev` `19,791,489`; the job took `45 min 07 s`. The
`stall_timeout 10800` ceiling leaves a `4.0×` margin; the old `3600` was
25% below the measured time. The lower bound of the napkin for shard 0 is
now measured, not estimated; the upper bound (`2.3–2.7 h` per shard) is
not tested.

**The old 06.12 file is the same code; the `M.Bg` comparison is
retracted (14.12.2026).** *Retraction.* The claim "the old file is a
different projection generation" is wrong: at `index 400`
(`k = 0.0209084`) `M.Bg` (`--physical-bg`) was compared with the old
file computed on `bf_bg` (the Planck-control default). With `bf_bg` the
current code reproduces the old file: `max|TH| = 7.540485·10⁻³`,
`max|Δ| = 5.765·10⁻¹¹` (`7.65·10⁻⁹` of `max|TH|`) at `z_tc = 20000`;
at `z_tc = 5000` — `7.541354·10⁻³`, a `1.15·10⁻⁴` difference (consistent
with 1.51). So `z_tc` is not involved.

*Where `12×` and `54–62×` came from.* They compared `bf_bg` (old file)
with `physical_bg=True` (smoke `49189685675` and probe `49197785832`):
at `index 0` `bf_bg` gives `8.118166·10⁻⁵`, the `M.Bg` probe
`6.811792·10⁻⁶`; at `index 1` the smoke gives `−2.007836·10⁻⁶` versus
`+1.096068·10⁻⁴` in the old file. Different background wrappers, not
code drift. The old file as a `C_l` source (0.77% against
CAMB, 1.71) is not discredited; it still does not serve as a G4 reference
— it has no `EH` and no hashes.

*Configuration error.* The probe journal says `physical_bg=True`; so run
`49197766086` computed the Planck control on `M.Bg`, while the 06.12
baseline and G0 used `bf_bg`; the source at `index 400` differs by
`6.85×` (`S = 1.452852·10²` versus `2.121025·10¹`). The run was cancelled
at `03:51 UTC`; relaunch with `physical_bg=false`, new tag
`stage1_planck_weyl_l2708_bf_20261214`.

**Relaunch (14.12.2026).** Run `49197766086` was cancelled: all 16
shards stopped; 15/16 artifacts had already been uploaded
(`if: always()`), but they are `physical_bg=True` and are not used
(shard 9 did not finish uploading). New run `49208465142` started at
`03:53 UTC` from branch `planck-bf-20261214` (sha `12c411b`, merge fix),
tag `stage1_planck_weyl_l2708_bf_20261214`, 16 shards,
`physical_bg=false`, `stall_timeout 10800`. The configuration check in a
shard journal is `physical_bg=False`; in the checkpoint it is `TH[0]` at
`index 0` equal to `8.118166·10⁻⁵` (`bf_bg`), not `6.811792·10⁻⁶`
(`M.Bg`).

**The merge defect was found by the probe (14.12.2026).**
`upload-artifact` stores shard files with the `Linux` root
(`Данные-КМВ/…`, `Чекпоинт/…`), and `download-artifact` unpacks them into
`shards/shard-N/Данные-КМВ/…`. The glob `shards/shard-*/*.npz` does not
match: `FileNotFoundError`, the probe merge failed in 28 s and the final
files were not uploaded. For G0 the glob worked because the artifact held
a single directory. Fix made before any numbers: `find shards -name
'cmb11b_checkpoint_*.npz'`; tested on the downloaded probe artifact
(1 point, `th 20ba6708…`, `bg de5231f9…`). **Prediction not tested:**
run `49197766086` was cancelled for another reason (the `physical_bg`
error), its merge never ran. The merge fix is required for the relaunch.
Shards and artifacts stay intact on failure; the checkpoint is assembled
locally with the same script (precedent — G0, v1.5b).

**Principle (14.12.2026).** Canonicality, reproducibility, validity are
the three frames; within them there are no other limits. Crystal
transparency: every bug, error or rollback is recorded in the canon,
including our own retracted claims; "noise" and "unexplained" are not
hidden. Any run, configuration or conclusion may be rolled back and
rerun until a correct, reproducible and validated result; time and
runner hours are not an argument within these frames. A result without
provenance (tag, sha, hashes, background) is history, not a result.

**Status.** G0 passes at both `k`. Next: relaunch the Planck control in
16 shards on `bf_bg` (`lmax 2708`, 2267 points), the family run, merge,
G4 and the lensed χ²
over 613 bins. Criterion 4 is not met.

2.10 — 14.12.2026: the Planck control assembled 2267 rows and reproduced
the 0.78% baseline; the merge died in lensing (CAMB `clpp` is
zero-based), fix in the driver. G1–G3 are not computed yet.

**Run `49208465142`** (branch `planck-bf-20261214`, sha `12c411b`, tag
`stage1_planck_weyl_l2708_bf_20261214`, `physical_bg=false`,
`stall_timeout 10800`): 16/16 shards `success`, 2267/2267 points, no
exclusions. Merge assembled the checkpoint from 2267 rows; `PHYS` is
empty in both shards and merge — i.e. `bf_bg`. Unlensed control on
`30–1500`: TT `0.7795%`, EE `0.8326%`, TE `0.9959%` — the
`0.77/0.833/0.995` baseline is reproduced. `weyl_zones`: median
`nfev = 479,618`, p90 `884,318`, stable `39/2267`, `trigger_v2=False`.

**The merge failure is a bug, not physics.** Line 828 of
`cmb11b_cl.py`: `clpp = (lsm*(lsm+1))**2 * Cl_PP_dimless / (2π)`;
`Cl_PP_dimless` is the row `l = 2…2708` (2707 values), while CAMB
`lensed_cls` expects a zero-based `clpp` of length `lmax+1`, with the
index equal to `L`. `ValueError: shapes (2709,) (2707,)`. G1–G3 and the
lensed `C_l` were not computed; artifact `16730026885`
(107,465,625 bytes) contains only the checkpoint, `weyl_zones` and the
journal — no `cmb11b_cl_*.npz`. The lensing path had never reached that
line before: the family `C_l` of 12.12 is unlensed, lensing was added on
13.12.

**Fix:** `clpp = np.zeros(lmax+1)`, filled from `[2:]`; the change is
confined to the driver, `cmb_sha256` (of `cmb11b.py`) does not move.
✅ Verified by the local merge of 14.12.2026, see 2.11.

2.11 — 14.12.2026: the local merge with the `clpp` fix completed; the
0.78% baseline is reproduced, G3 PASS, G1 FAIL, G2 undefined. The cause
of G1 is the k grid ending at 0.3, while lensing at `L = 2500` needs
`k` up to ~3. Criterion 4 is not met; the family run was not started.

**Merge.** Tag `stage1_planck_weyl_l2708_bf_20261214`, checkpoint
2267/2267 (2.10), local merge `--workers 1 --no-sync`, `lmax 2708`,
`lensed-lmax 2508`, `excluded = []`. File
`cmb11b_cl_stage1_planck_weyl_l2708_bf_20261214.npz`, 147,730,324 bytes,
sha256 `695c5dc1c65daeaaece016de83685e127330ffa1a3fc151886702172dc1b5d9b`.
Unlensed control: TT `0.7795%`, EE `0.8326%`, TE `0.9959%` — the 2.10
baseline is reproduced. Provenance: `bg de5231f9…`, `grid 581b22d5…`,
`th 20ba6708…`, `proj c538daae…`, `cmb 610e8c14…`;
`physical_bg=False`. Merge log —
`Отчёты-расчётов/логи_20261214/merge_local_20261214.log`. The `clpp`
fix (zero-based, length `lmax+1`) is confirmed: the merge reached `C_l`
and saved it; G1 did not fail because of it.

**G1 — ⛔ FAIL.** TT `1.8098%` (maximum at `l = 2508`), EE `0.5537%`
(maximum at `l = 2418`) against the `0.2%` threshold. First
exceedances: TT `l = 1858`, EE `l = 1234`; points with error `> 0.2%`:
TT 607, EE 781. Below `l = 1500` the errors are `0.02–0.17%`; the
failure is at high `l`. G1 is measured against the unlensed CAMB from
the same lensed call (`uTT`/`uEE` in `camb_lensed_ref`), not against
`Cl_camb_uK2` from `camb_cl`: these are different CAMB calls with
different accuracy, and the saved `Cl_camb_uK2` is not valid for G1.

**G2 — ⛔ formally FAIL, metric undefined.** TT
`289352.5183%` at `l = 2383`, where `ΔCAMB = −6.8458·10⁻¹⁰`; EE
`1292.0355%` at `l = 1386`; each has 10 zeros of `ΔCAMB` at
`l ≥ 1000`. A ratio to zero is a preregistration defect, not a signal;
the threshold is not changed after the fact, G2 is not PASS. A separate
preregistration of the definition is needed.

**G3 — ✅ PASS.** TE `2.9875% ≤ 5%`; zeros `11/11`; `max Δl = 0.30` at
`l = 548`, median `0.12`.

**Cause of G1 — k truncation, not Φ_W sampling.** `C_L^φφ` ours/CAMB:
`1.0012` (L=2), `0.9950` (100), `0.9534` (300), `0.9085` (500),
`0.8394` (800), `0.7736` (1000), `0.7007` (1200), `0.5843` (1500),
`0.4640` (1800), `0.3860` (2000), `0.3117` (2200), `0.2431` (2400),
`0.2115` (2500). The same integral over CAMB's `delta_p_l_k[2]`,
truncated at `k ≤ 0.3`, gives:

| L | ours/CAMB | CAMB(k≤0.3)/CAMB(full) |
|---:|---:|---:|
| 500 | 0.9085 | 0.9626 |
| 800 | 0.8394 | 0.8923 |
| 1000 | 0.7736 | 0.8257 |
| 1500 | 0.5843 | 0.6147 |
| 2000 | 0.3860 | 0.3944 |
| 2500 | 0.2115 | 0.2125 |

At `L = 2500` the truncation reproduces the deficit to `0.5%`, at
`L = 1500` to `5%`; the rest is a shape error. Cumulative k
contribution (fraction of the full `C_L^φφ` from CAMB's transfer): at
`L = 2500` `k ≤ 0.3` — `21.2%`, `≤ 0.5` — `52.2%`, `≤ 1.0` — `86.0%`,
`≤ 2.0` — `98.5%`, `≤ 2.5` — `99.86%`, `≤ 3.0` — `100.000%`; at
`L = 1500` `≤ 0.3` — `61.5%`, `≤ 1.0` — `95.8%`, `≤ 2.0` — `99.6%`,
`≤ 3.0` — `100%`. The current grid ends at `0.3`; `L = 2508` needs
`k` up to `~3`.

**Residual shape error.** The ratio of our `Cl_PP` to the same CAMB
integral on our k grid: `2.25` at `L = 2…100`, `2.11` at `L = 1000`,
`2.245` at `L = 2500`. The factor `2.25 = 1/0.4444` is the known
normalization difference between `PH` and `delta_p_l_k[2]`, not
physics; its `~6%` variation around `L = 1000` is a separate shape error
to diagnose after extending k. The candidate is `Φ_W`
sampling/quadrature, not confirmed.

**Change of the G1 diagnosis (14.12.2026).** In the first pass the
leading hypothesis was the coarseness of the sampling inside the range:
200 `make_grid` points at `z < 600`. That is a different mechanism, and
it is not confirmed as the cause of G1. The failure is caused by the
absence of the range itself, `k > 0.3`, not by the density of nodes
inside `k ≤ 0.3`. The evidence: the `C_L^φφ` deficit grows monotonically
with `L` (our/CAMB from `1.0012` at `L = 2` to `0.2115` at `L = 2500`);
the same CAMB-transfer integral truncated at `k ≤ 0.3` reproduces our
`C_L^φφ` at `L = 2500` to `0.5%` (`0.2115` versus `0.2125`) and at
`L = 1500` to `5%`; `k > 0.3` carries 79% of the integral at
`L = 2500`, so even perfect sampling inside `k ≤ 0.3` yields at most
21.2% of the full `C_L^φφ`; the header of the lensed spectrum
`cmb11b_cl_stage1_planck_weyl_l2708_bf_20261214_lensed.csv` says
`no high-k tail`. Therefore neither a dense grid in `z` nor a denser
grid in `k` inside `k ≤ 0.3` is decisive for G1: they test the sampling
inside the range, not the missing range. The decisive test is the tail
itself, `k > 0.3`, on the Planck control. The `Φ_W`
sampling hypothesis remains a candidate only for the residual `~6%`
shape error near `L ≈ 1000` after the tail is added, not for the G1
failure. This is a retraction of the first pass, not canon.

**`index 0` confirmed; the 2.9 marker is retracted.** New
`TH[0][0] = 1.8075380417·10⁻⁴`; old 06.12 —
`8.1181657818·10⁻⁵` (`2.2265×`); the 08.12 E-run (`47959809506`, sha
`55695b5`) — `1.8110007382·10⁻⁴`; new/E `= 0.998088`, constant in `l`.
At `index 400` new and E agree to `2.39·10⁻¹¹`, old and new to
`5.78·10⁻¹¹` by `max|TH|` (`7.67·10⁻⁹` relative). `index 400` lies in
the dead segment `0…489`, but the old code's error there is already
below `10⁻⁸`; the `2.23×` discrepancy is concentrated at `index 0` and
low `k`. The 2.9 marker "`TH[0] = 8.118166·10⁻⁵` = correct `bf_bg`" is
**retracted**: the correct configuration is `physical_bg=False` in the
shard log plus hashes; `8.118166·10⁻⁵` is a property of the old file,
not `bf_bg`.

**Low k are not bit-reproducible.** Between the 08.12 E-run and the new
run, 673 of 1606 rows differ by `>10⁻¹⁰`, maximum `0.19%` at low `k`;
at `index 400` — `2.4·10⁻¹¹`. The cause is not established; this is a
reproducibility limitation of superhorizon modes, not an explanation of
G1. It does not affect G1 (`l ≥ 500`), but low `l` in the family
verdict need an explicit tolerance or a repeat.

**Next.** 1) Extend the k grid to `3.0`: the 2267-point block
unchanged + a high-k block `0.3…3.0` with `Δln k ≤ 0.005`; test
`C_L^φφ` convergence in k against CAMB (target `≤ 0.1%` at
`L = 2508`). 2) Test the `weyl_from_profile` quadrature at high k: at
`k = 3`, `n_uniform = 10000` gives `1.4` Mpc per `~2` Mpc period — too
few; test `n = 20k/40k/80k`, increase `n_uniform` if needed. 3) Repeat
the Planck control with 16 shards under a new tag, merge, G1–G3.
4) Only after PASS — the family run, G4, lensed χ². G2 needs a separate
preregistration. Criterion 4 is not met.

**Plan update (14.12.2026).** Items 1–2 above are refined by the frozen
tail preregistration `prereg_weyl_tail_20261214.md`: the 2267-point block
and `TH/EH` are not recomputed; only `PH` is computed separately on 71
points `k = 0.309…2.524` Mpc⁻¹ with `Δln k = 0.03` (`T4`: error
`−0.055%` at `L = 2500`). The hierarchy is
`LMAX(k) = max(120, ceil(1.3·k·η_rec))`, `η_rec = 280.475 Mpc`; the
solver is sparse Radau, the projection uses `n_uniform = 80000`,
`lmax = 2708`. Acceptance tests T1–T3 precede production; T4 is already
done. Additionally, before production, a seam check at
`k = 0.3 / 0.309136` (`prereg_seam_20261214.md`): both implementations at
both ends, threshold `10⁻⁶` at the same `n = 10000`, and `≤ 0.1%` on
`L ∈ [1000, 2508]` for the `n = 10000 → 80000` transition. G2 is computed
by the band preregistration `prereg_g2_band_20261214.md` (bands of 50
multipoles, threshold `5%`). The decisive step for G1 is the tail merge
on the Planck control, followed by G1–G3; only after PASS — the family
run, G4 and the lensed χ² over 613 bins. After the control, the `l` of
the EE maximum is recorded separately; G1 remains `l ≥ 500` only, and
low `l` outside G1 is a separate record, not a redefinition of the gate.
The G0–G4 thresholds are unchanged.

**Status.** G1 FAIL, G2 undefined, G3 PASS. The family run
`family_l2708_20261213` was not started; the G0–G4 thresholds are
unchanged.

2.12 — 15.12.2026: the `k > 0.3` tail was computed and merged on the
Planck control; G1 FAIL, G2 (bands) FAIL, G3 PASS. Criterion 4 is not
met; the family run was not started.

**Run.** `49473638373`, branch `cmb-tail-20261214` = `56b08fe` (after
the relative-path fix), 16/16 shards `success`, merge `success`. Tail:
71/71 points, `k = 0.30914…2.52446` Mpc⁻¹, `Δln k = 0.03`, sha256
`e77b17c6…`, `bg de5231f9…`, `n_uniform 80000`, `hierarchy_lmax 0`,
`factor 1.3`. Artifact `final-stage1_planck_weyl_tail_20261215b` —
110,717,203 bytes; tail checkpoint 4,620,800 bytes. Merge product
149,269,850 bytes, sha256 `996596a5…`; the file name is
`cmb11b_cl_stage1_planck_weyl_l2708_bf_20261214.npz` (the workflow
names the product by `block_tag`; this is a name defect, not a number
defect: the canonical block of 14.12 lies separately and was not
overwritten).

**Gates.** G1: TT `1.0954%` at `l = 2508`, EE `0.4855%` at `l = 2417` —
both above `0.2%`, FAIL. First EE exceedance of `0.2%` — `l = 1549`
(was 1234), 407 points exceed (was 781). G2 by bands
(`prereg_g2_band_20261214.md`, 30 bands of 50): TT `153.78%` in
`[1800,1850)`, EE `14.95%` in `[1200,1250)` — FAIL. G3: TE
`2.2380% ≤ 5%`, zeros `11/11`, `max Δl = 0.30` at `l = 548`, median
`0.11` — PASS. Unlensed EE `0.8928%` at `l = 9` (the baseline did not
move).

**What the tail gave.** `C_L^φφ` ours/CAMB: `0.8429` (1000), `0.7548`
(1500), `0.6784` (2000), `0.6141` (2500) — was `0.7736`, `0.5843`,
`0.3860`, `0.2115`. The direction is right, the magnitude is not:
`≈ 1.0` was expected, because in CAMB `k > 0.3` carries 79% of the
integral at `L = 2500`. The cumulative share of our integral at
`L = 2500`: `k ≤ 0.3` — `34.4%`, `≤ 0.5` — `79.5%`, `≤ 1.0` — `97.6%`;
CAMB — `20.7 / 53.3 / 85.4%`.

**The cause is not the k range.** The ratio of our `PH` to the CAMB
transfer `delta_p_l_k[2]` at `L = 2500` is `1.500` (normalization) at
`k = 0.2…0.3` and falls smoothly with `k`: `1.486` (0.30), `1.33`
(0.43), median `0.83` (0.5–1.0), `0.46` (1–2), `0.34` (2–2.6); the
log-log slope over `0.3…2.6` is `−0.80`. That is, the `k ≤ 0.3` block
agrees with CAMB exactly, and the tail loses amplitude the more, the
larger `k`. The fall starts before the `LMAX` change (already at
`k = 0.309` with `LMAX = 120`). The contribution to `C_L^φφ` in bins of
`k` (phase-independent) shows that the deficit is a smooth function of
`k` alone: at `k > 1` the ratio of contributions is almost independent
of `L` (`0.055…0.084` at `L = 1000…2500`), i.e. the transfer `Φ_W(k)`
is lost, not the late evolution.

The 15.12 diagnostics excluded: source sampling in `χ` (grid `N`
2498 → 9698 changes `PH` by `0.13%` at `k = 0.5` and `0.67%` at
`k = 1.0`; the recombination `Δχ` is `0.11` Mpc — the earlier estimate
"22 Mpc" in that record is wrong), the hierarchy (`LMAX = 120` versus
`183/364`: `0.16%` and `0.72%`) and the quadrature (`n_uniform`
10000 → 20000: no change). The initial condition is verified:
`Φ_init = 1.0000` at all `k`, `kη(a_start) ≤ 1.1`, the modes are
outside the horizon at the start. The test `a_start = 10⁻⁹` is invalid:
the background table starts at `a = 10⁻⁶`, `Hc` is extrapolated wrongly
by `10⁴`, so the scale `0.057` proves nothing.

`get_time_evolution("Weyl")` from CAMB returns `k²Φ`; the integral of it
by `lens_potential_source` reproduces `delta_p_l_k[2]` at `k = 0.2` as
`1.0000`, at `0.5` — `0.78`, at `1.0` — `0.41`, independent of `n` and
`χ*`, which corresponds to Gaussian smoothing `σ ≈ 1.4` Mpc. As a
reference at `k > 0.3` this output is unusable; the projector on the
same source reproduces the direct integral. The cause of the failure is
not established; the thresholds are not changed, the family run is
blocked.

2.13 — 15.12.2026: the CAMB reference was nonlinear; the "PH deficit" is
retracted, the gates recomputed. G1 PASS, G2 TT PASS, G2 EE FAIL, G3
PASS. Criterion 4 is not met.

**Cause.** `_camb_params` called
`set_for_lmax(lmax, lens_potential_accuracy=2 if lensing else 0)`
without `nonlinear`. In CAMB 2.0.5 `nonlinear=None` means not "linear"
but `set_nonlinear_lensing(True)`: `p.NonLinear = NonLinear_lens`
(halofit). The reference `C_L^φφ` and `T2` were nonlinear, our pipeline
is linear. Hence the whole `PH` "failure" at `k > 0.3` and the growing
deficit with `L`.

**Numbers.** `T2_nl/T2_lin` at node `L = 2908`: `1.0000` (k=0.30),
`1.1987` (0.49), `2.3351` (0.99), `3.8904` (1.99). `C_L^φφ` ours /
nonlinear CAMB: `1.0005` (L=2), `0.9960` (100), `0.9023` (500), `0.8429`
(1000), `0.6784` (2000), `0.6141` (2500) — these are the numbers of
2.12. Against linear CAMB: `1.0005 / 0.9995 / 0.9971 / 0.9992 / 0.9980 /
0.9971`. Agreement `0.3–0.5%` over the whole range.

**Fix.** `p.set_for_lmax(..., nonlinear=False)` in `_camb_params` plus
the assert `p.NonLinear == NonLinear_none` in `camb_linear_ref.py`. The
physics of our pipeline did not change: `cmb_sha256 = 610e8c14…` is the
same. `limber_phi_lmin = 100` and `10⁶` give identical `C_phiphi` bit
for bit — Limber does not enter the reference.

**Gates after the fix** (the same merge npz, `gates_band.py`, full log):
G1 TT `0.0224%` at `l = 2202`, EE `0.0550%` at `l = 2358`, no
exceedances of `0.2%` — both PASS. G2 by bands: TT `3.2875%` in
`[1050,1100)` — PASS; EE `6.7847%` in `[2300,2350)` — FAIL. G3
`0.1834%`, zeros `11/11`, `max Δl = 0.30` — PASS. Unlensed EE `0.8928%`
at `l = 9` (unchanged).

**Cause of G2 EE — not lensing.** One operator `lensed_cls`, one
`lmax = 2708`, changing one input at a time (the reference is CAMB with
the same inputs and the same `C_phiphi`): all ours `6.7365%` in
`[2300,2350)`; only TT ours `0.3584%`; only TE ours `0.3584%`; only EE
ours `6.7365%`; all CAMB `0.3584%` (this is the contribution of our
`C_phiphi`). That is, G2 EE catches an error of our unlensed `EE` of
order `10⁻³` (oscillating with the acoustic period), not `C_phiphi` and
not the operator. Our `C_phiphi` at fixed inputs gives `0.36%` — three
times better than the threshold. The band `[2300,2350)` has a reduction
`|S|/Σ|ΔC| = 0.117`, i.e. it amplifies the input error `8.6` times.
Reproduced by `g2_ee_decomposition.py`.

**Tail confirmed.** On the CAMB `EE` (a pure lensing chain, ours only
`C_phiphi`): `14.77%` without the tail → `3.60%` with the tail in
`[2300,2350)`. At `L = 2500` the tail carries `66%` of `C_phiphi`
(`pp_base/pp_full = 0.344`). Without the tail G2 fails even on CAMB
inputs — the tail is mandatory.

**A separate reference file.** The block
`cmb11b_cl_stage1_planck_weyl_l2708_bf_20261214.npz` (147,730,324 bytes,
sha256 `695c5dc1…`) was not overwritten: its `Cl_camb_*` fields were
computed with `NonLinear_lens` and are unusable for the gates. The
linear reference is `Данные-КМВ/camb_linear_ref_l2508_20261215.npz`
(144,842 bytes, sha256 `3de959cc…`, `params_sha256 4dbb33fb…`), fields
`*_linear`, `nonlinear = "NonLinear_none"`, parameters and `bg_sha256`
inside. Check: all seven arrays coincide with the live
`camb_lensed_ref(2508)` bit for bit (`max|Δ| = 0`); `gates_band.py --ref`
reproduces the numbers above. The reference is computed at
`lmax = 2508`, like the live call: at `lmax = 2708` `set_for_lmax`
changes the `k` grid, and `C_phiphi` at `L = 500` shifts by `0.5%`.

**What is retracted.** (1) "The `PH` deficit at `k > 0.3`" — an artifact
of the nonlinear reference; the cause is closed. (2) "`get_time_evolution`
smooths the source with `σ ≈ 1.4` Mpc" — the comparison was against the
nonlinear `T2`; moreover, `delta_p_l_k` in CAMB 2.0.5 is returned on a
sparse `L` grid (2…2908, 98 points: 2…18 step 1, then 21, 23, …, 90,
then 110…2900 step 50), while `PH` is on a dense one, so the pointwise
`PH/T2` in 2.12 compared different `l` and different quantities. Only
the integral `C_phiphi` is valid; it converges at `0.3%`. The conclusion
about smoothing is withdrawn, not refuted: it needs a separate correct
test. (3) The G1/G2 verdicts of 2.12 are withdrawn: they were computed
against the nonlinear reference.

**A limitation for step 5.** Our pipeline is linear. Nonlinear lensing
is real physics: halofit changes `C_L^φφ` by up to `60%` at `L = 2500`
and the lensed `C_l` at `l ≳ 1000`. For the χ² against Planck data this
must either be accounted for (the linear ratio of the family model to GR
on top of a nonlinear GR baseline), or explicitly written into the
limitations of the paper: "comparison in the linear approximation,
nonlinear lensing not included".

**Status.** G1 PASS (TT, EE), G2 TT PASS, G2 EE FAIL (the cause is the
`EE` source, not lensing), G3 PASS. Criterion 4 is not met; the family
run is blocked. The `5%` threshold was not changed; the preregistration
is not edited after the fact. The decision on G2 EE is the user's:
either accept the failure, or redefine the gate in a separate dated
record for the lensing chain with fixed inputs (`0.36%`), leaving the
end-to-end `6.78%` as a measured limitation of the `EE` source.

2.85 — 31.12.2026. Rechecked one-sided error limits from 2.56 and 2.57 with ten equations. Preserved the discrepancy, its causes and a separate index.
2.84 — 30.12.2026. Preregistered a ten-equation recheck of entries 43 and 44 in the 2.81 index.
2.83 — 30.12.2026. Recorded the recovery of δCᵢ without a supplied difference, the C₁ failure for Dc at a5 and a precision limit for the two rounded fields.
2.82 — 30.12.2026. Logged the full IC-Z2 replay and registered a separate input check using binary64 words.
2.81 — 30.12.2026. Error bounds from aᵢ to three epochs across 878 spans. 21,995 derivative entries checked.
2.80 — 30.12.2026. Partial cancellation explained. Uniform bounds on input errors registered in advance.
2.79 — 30.12.2026. Arithmetic, lattice bound and fourth-order forecasts checked. Input rounding test registered.
2.78 — 30.12.2026. Six full-solution intervals lie within direct bounds. Registered binary64 transport.
2.77 — 30.12.2026. Eliminated initial free parameters for B,r, isolated roots and bounded the effect of C after N⋆. Registered a direct test.
2.76 — 30.12.2026. Confirmed 2.73 decisions. Registered all initial pairs, roots and source attribution before computation.
2.75 — 28.12.2026. A wide input enclosure and a shared norm exceeded the 10⁻³⁰ ceiling. Archived the stop and registered the repeat.
2.74 — 28.12.2026. Established path bounds for K,F up to aᵢ and on the finite interval to N⋆. Registered verification to a5.
2.73 — 28.12.2026. Measured K−F, X⋆ substitutions and allowed Uᵢ,Sᵢ errors. Registered continuous bounds.
2.72 — 28.12.2026. Confirmed local order four inside the first sampled Radau step. Registered a three-epoch test for K,F.
2.71 — 28.12.2026. Evaluated K and F at the boundary. Registered the decomposition of the stored velocity discrepancy.
2.70 — 27.12.2026. Derived the kinetic limit for unchanged equations. Registered the two past histories for numerical tests.
2.69 — 27.12.2026. Registered the finite boundary test and two hypotheses for the earlier field history.
2.68 — 27.12.2026. Two distinct polynomials confirmed the bound on the regular branch. Verified the phone copy of IC-Z1. Traced the origin of the zero initial velocity.
2.67 — 27.12.2026. Bounded the regular start. Two series rounded to a single polynomial. Registered a repeat with more digits.
2.66 — 27.12.2026. Obtained upper error bounds from the first knot to a5. Registered a separate test of the regular solution.
2.65 — 27.12.2026. Derived a three-epoch condition independent of the two initial numbers. Registered a separate between-knot error test.
2.64 — 27.12.2026. Tested an exact identity for five small differences under rounding. Registered a test of the local expression for any initial state in the common shift class.
2.63 — 27.12.2026. Obtained bounds for one error in H⋆. Registered criteria for four ways to pass the initial difference and a check of neighboring numbers.
2.62 — 27.12.2026. Identified the leading source of the 5.87 b residual and registered a separate precision test for initial H.
2.61 — 27.12.2026. Separated the contributions of initialization and background history. Registered tests of two evolution laws.
2.60 — 27.12.2026. Sign change on a consistent background, source decomposition and preregistration of the background tests.
2.59 — 26.12.2026. Direct IC-Z1 calculation, failed sensitivity check and protocol to examine the sign change.
2.58 — 26.12.2026. Registered the IC-Z1 equations, two methods and boundary sensitivity rules before new values.
2.57 — 26.12.2026. Checked interpolation consistency on five intervals, separated exact equality from input uncertainty, and restored the archive from the phone.
2.56 — 26.12.2026. Derived input error bounds for U,S and registered the derivative test between knots.
2.55 — 26.12.2026. Registered the test for the contribution of initial U,S errors to χ, π and Dc.
2.54 — 26.12.2026. Recorded the T3 boundary requirements, representability, the π discrepancy, report index and recovery of T-20261224 from the phone.
2.53 — 26.12.2026. Derived a sufficient upper bound for T3. Verified the old eight cases, BDF switches, left derivative and output schedules. Set the rules for formula and rounding checks.
2.52 — 26.12.2026. Recorded three separate failures, the archived left T-a check and the rules for reading the records. Production unchanged.
2.51 — 26.12.2026. Reviewed all three protocols of 24 December and fixed the stopping order before reading results. Added a check of the k→0 initial condition.
2.50 — 24.12.2026. Recorded three separate dated preregistrations: T1–T3 (clean background and `delta_X` at β = 0, spline without ringing at seams, finite-wavenumber correction at β = 0,06), exact state transfer at `a_tc`, and sensitivity to the switching time and grid. No new calculations and no change of verdicts (§4.11).
2.49 — 23.12.2026. Separated three early-start mechanisms on frozen data. At β = 0, identified noise in the background `x`, its transfer through `delta_X`, and quintic-spline ringing at `Radau` seams. Treatment requires a separate preregistration (§4.11).
2.48 — 23.12.2026. Restored eight kits from the phone. Recorded an index, combined report, reproduction commands and scope (§4.11).
2.47 — 23.12.2026. Reproduced distance differences from summation order and initial offsets. IC-S3 R, K, U, L PASS and Z FAIL. Recorded scope and next steps (§4.11).
2.46 — 23.12.2026. Recorded D and K PASS, M FAIL for IC-S2. Set tests for the origin and scale of χ discrepancies before counting differences (§4.11).
2.45 — 23.12.2026. IC-S1 symbolic check passed. Registered IC-S2 geometry tests before building selection masks (§4.11).
2.44 — 23.12.2026. Verified seven kits from IC1 to IC-L6. Defined a symbolic comparison of two systems at a single point without integration (§4.11).
2.43 — 23.12.2026. Reproduced 324 first outputs and verified the decomposition in two ways. The timing explanation alone passed in 2 of 12 groups (§4.11).
2.42 — 23.12.2026. Defined two separate tests for the first output discrepancy before reading step coefficients (§4.11).
2.41 — 23.12.2026. F, R and Q passed. The early module ran without prepared states. Measured the difference between the supplied vector and the first output (§4.11).
2.40 — 23.12.2026. Verified saved inputs and both copies of the canon on resuming IC-L5. There were no IC-L5 results before the pause (§4.11).
2.39 — 22.12.2026. Before the fresh-input test, freeze exact comparisons of initial states, outputs and counters and a separate constraint check on output nodes (§4.11).
2.38 — 22.12.2026. Band checked on 270 matrices and 324 solves. RHS calls reduced by 66.30%. The prediction missed by 313 calls (§4.11).
2.37 — 22.12.2026. Before the banded test, specified structure and accuracy checks, cost predictions and a separate exact replay test (§4.11).
2.36 — 22.12.2026. W, P and A2 passed within scope. Regressions, cost and limits of the explanation preserved. Four trajectories incurred Jacobian costs (§4.11).
2.35 — 22.12.2026. Preregistered IC-L3 component weights on 18 known and 144 new cases, a test of the first proposed step and a second-order error estimate (§4.11).
2.34 — 22.12.2026. Completed ×1000 diagnostics and verified both interrupted records. Separated the first-step forecast from subsequent accumulation. Component weights checked on 18 cases (§4.11).
2.33 — 22.12.2026. Preserved the second incomplete diagnostic snapshot and verified the 40 common solutions. The 2.30 rules stand (§4.11).
2.32 — 22.12.2026. Recorded the ×1000 result, independent recount and technical interruption of the separate diagnostic. Repeat the diagnostic only with the same rules (§4.11).
2.31 — 22.12.2026. Connected sources to claims in §§4.10–4.11 and specified how to record external material. IC-L2 limits unchanged.
2.30 — 22.12.2026. Registered the ×1000 criteria, a prediction for the first step and a separate tolerance intervention before the new data (§4.11).
2.29 — 22.12.2026. Recorded 486 IC-L solutions, the separate error budgets, 35 repeats without dense output and the failure of all three LSODA settings (§4.11).
2.28 — 22.12.2026. Registered an LSODA test on the same 162 initial states at three tolerance levels before computation (§4.11).
2.27 — 22.12.2026. B3 completed on 54 modes. Five meshes, observed orders, forecast errors, independent recount and scope recorded (§4.11).
2.26 — 22.12.2026. B2b results, observed orders and h/16 prediction before testing (§4.11).
2.25 — 22.12.2026. B2 failure recorded at its first point. Follow-up on h/2, h/4, h/8 registered in advance (§4.11).
2.24 — 22.12.2026. B1 tested on 180 synthetic states. Accumulated numerical defect and B2 protocol before results (§4.11).
2.23 — 22.12.2026. IC1b passed 162/162. Derived an early constraint bound and registered B1 before results (§4.11).
2.22 — 22.12.2026. IC1 stopped on the uncoupled control. Analysis and IC1b protocol before rerun (§4.11).
2.21 — 22.12.2026. Local initial state protocol IC1 (§4.11) before results. C0 remains FAIL.
2.20 — 22.12.2026. C0 starting time FAIL (§4.10). Digests, independent recount, diagnosis and preservation of the negative result. C1/C2 were not run.
2.19 — 22.12.2026. Audit, backup repairs, preparation and launch of the C0 starting time check (§4.10). The §4.9 verdict stands.
2.18 — 18.12.2026: the dc=0 control is closed on the full block `2267/2267` and
the `71/71` tail; P1-dc0 PASS on the full 2267 rows; the official lensed χ²
verdict `PASS` (`Δχ²` full `−656.819644`, linear `−433.120203`, nonlinear
`−219.299301`, `lmax≤1500 −569.903281` with no threshold); P3 PASS, A/B
validation PASS; P2 failed forever; P1-family
`NOT_APPLICABLE_NO_SAME_PHYSICS_CAMB_REF`; criterion 4 is closed in the wording
"compatibility, not proof". The thresholds, 50-bands, domains, 613 bins, the
definitions of P1–P3 and the references were not changed.

**The dc=0 block (run `50352039693`).** ✅ `success` 18.12.2026
18:24:00 UTC: shards 7, 8, 9 and `merge` — `success`, block
`2267/2267`, `excluded=[]`, `TH/EH/PH` finite, no zero rows, `ks`
bitwise equal to the grid. Metadata: `solver=cand_R9_tc1e11`,
`lmax=2708`, `n_uniform=10000`,
`a_tc=4.999750012499375·10⁻⁵`, `a_start=10⁻⁶`,
`cmb_sha256=ded97d94…`, `bg_sha256=5fb6e479…`,
`grid_sha256=581b22d5…`; full log 1541 lines sha256
`a5d40de6…`. Artifact `final-dc000_l2708_20261218`: checkpoint
`cmb11b_checkpoint_dc000_l2708_20261218.npz` (147,326,863 B, sha256
`bf409ad5…`), block product without the tail
`cmb11b_cl_dc000_l2708_20261218.npz` (147,731,362 B, sha256
`94e67e2c…`), `weyl_zones_dc000_l2708_20261218.json` (sha256
`be653eca…`), run-md sha256 `3d6dd401…`.

**The dc=0 tail (run `50360907850`).** ✅ 16/16 `tail-shard` jobs —
`success` (last at 20:04:14 UTC); merge attempt 1 — `failure` due to a
GitHub network error (`Failed to connect to github.com port 443 after
60 ms`, exit 128), not because of physics; only the merge was rerun
(`gh run rerun 50360907850 --failed`), attempt 2 (`databaseId
155423047847`) — `success` 20:07:22 UTC, run completed 20:07:23 UTC.
Tail `71/71` (`k=0.309136…2.524460`, `Δln k=0.03`,
`LMAX(k)=max(120, ceil(1.3·k·η_rec))`, merge without
`--allow-incomplete`). Final artifact
`final-dc000_l2708_tail_20261218`: `cmb11b_cl_dc000_l2708_20261218.npz`
(149,269,854 B, sha256
`2ab5ecd691daf5c930260cb41f27fc650d9ec7e30c27562ea6cebb2c50147302`),
tail checkpoint `cmb11b_checkpoint_dc000_l2708_tail_20261218.npz`
(4,620,776 B, sha256 `b4032867…`), run-md sha256 `168c6d71…`;
`nk=2267`, `lmax=2708`, `lmax_lensed=2508`,
`tail_tag=dc000_l2708_tail_20261218`, `tail_sha256=b4032867…`,
`excluded=[]`, `PH_tail.shape=(71,2707)`. Full logs:
`логи_20261218/run_50360907850_full.log` (3276 lines, sha256
`1d9e9c38…`) and `…_attempt2_full.log` (3672 lines, sha256
`6849d2d1…`); merge rerun log sha256 `ae6b2ae2…`.

**P1-dc0 — PASS.** `check_dc000_product_20261217.py` (sha256
`52cdb9a7…`), JSON `dc0_check_product_20261218.json` (sha256
`393130d2…`), log sha256 `4f205aec…`: `problems=[]`,
`formula_rel_diff=6.661338147750939·10⁻¹⁶`, `block_done=2267`.
Against the same-physics CAMB reference
`camb_linear_ref_dc000_l2508_20261217.npz` (sha256 `52126116…`, md5
`d0227d22…`) on the full 2267 rows with no exclusions: `D1` `0.368102%`
(threshold `0.5%`), `D2` `0.042900%` (threshold `1.0%`), pointwise
`0.495688%` (low, threshold `1.0%`) and `0.047089%` (high, threshold
`1.5%`), maximum at `L=502`; `R_2500=0.99952911 ∈ [0.99;1.005]`; 5 sign
changes (`L=229,268,337,561,2215`); `failed_bands=[]`. The diagnostic
variant with `[87,88,89]` excluded — `numeric_pass=false`
(`D1=1.807228%` in the band `[2,50)`, `pt_low=2.514228%` at `L=2`,
6 sign changes); this is not the main verdict. **P1-family** —
`NOT_APPLICABLE_NO_SAME_PHYSICS_CAMB_REF`
(`p1_family_camb_applicable=false`): for `δc=0.06` there is no admissible
same-physics CAMB reference; the defective historical
`camb_linear_ref_family_l2508_20261216.npz` (sha256 `4f2a6028…`,
actually ΛCDM `w=−1`) is not rewritten.

**The official χ² verdict — PASS.** `lensed_chi2_verdict_20261217.py`
(sha256 `225e99b2…`), started 20:10:13 UTC: `final_code=PASS`,
JSON `lensed_chi2_verdict_20261218.json` (sha256 `6435e89e…`), log
sha256 `92d4d380…`; family product
`cmb11b_cl_family_l2708_20261216_r2.npz` (sha256 `1a29aab6…`), inputs
verified. χ² over `plik_lite_v22_TTTEEE` (613 bins, full covariance,
`dof=613`) against the frozen control of the same pipeline `GR,NL`
(`χ²=1278.097187`):

| domain | bins | χ²(A) | Δχ² = χ²(A)−χ²(GR,NL) | PASS/TENSION thresholds | status |
|---|---:|---:|---:|---|---|
| `full_613` | 613 | 621.277544 | **−656.819644** | +88 / +175 | **PASS** |
| `linear_lmax_le_1000` | 342 | 288.683415 | **−433.120203** | +65 / +131 | **PASS** |
| `nonlinear_lmax_gt_1000` | 271 | 330.795706 | **−219.299301** | +58 / +116 | **PASS** |
| `lmax_le_1500` | 507 | 492.957840 | **−569.903281** | no threshold | **NO_THRESHOLD** |

`χ²(A)/613=1.013503`, `rms_pull=0.970947`, `max|pull|=3.393679`
(TT bin 54, `l=464`); TT block `237.565/Δ−305.336`, TE
`195.532/Δ−232.518`, EE `195.442/Δ−110.628`; bands 30–500
`153.586/Δ−56.482`, 501–800 `99.457/Δ−152.823`, 801–1500
`241.373/Δ−369.747`, 1501–2508 `124.314/Δ−72.343`. Flags:
`preference_family_over_GR_full_lt_-175=true`, `p1_numeric_pass=true`,
`p1_dc0_numeric_pass=true`, `p1_family_camb_applicable=false`,
`p2_numeric_pass=false`, `p3_pass=true`, `ab_ok=true`,
`ab_operator_ok=true`, `ab_chi2_robustness_ok=true`,
`ee_rule_trigger=false`. P3 PASS (`α_lensed` TT `+0.7342%`, EE
`+0.7400%`, within `[0.64;0.84]%`, local windows agree); A/B
`ab_ok=true`: operator `GR_lin` TT `0.01684%`/EE `0.01803%`/TE
`0.00107%`, `CAMB_family_linear_input` TT `0.01699%`/EE `0.01813%`/TE
`0.00109%` (threshold `0.5%`), χ² statuses of A/B agree in all domains,
`EE_rule_trigger=false`; the old multiplicative metric (EE
`0.91063% > 0.5%`) is a diagnostic; `Δχ²(B)−Δχ²(A)`: full `−31.6056`,
linear `+2.2928`, nonlinear `−33.9977`, lmax≤1500 `−15.6017`.
**P2** — `p2_numeric_pass=false` forever: TT PASS (`D1`
`pt_max 0.7462%@383`, band `0.0582%`; `D2` `pt_max 0.2508%@1065`,
band `0.0691%`), EE special PASS (`D1` `0.9783%@243`, band
`0.3369%`; `D2` `0.2322%@1764`, band `0.1548%`), TE PASS false
(`D1 2.0696%`, `D2 0.4195%`, 2 sign mismatches; zeros `11/11`,
`max|Δα|=0.0674%` from `α_TT`). The verdict wording — "the model
survives the strongest available CMB test; compatibility, not proof".
The paper caveat: comparison in the linear approximation, nonlinear
lensing not included (hybrid A with the GR nonlinear kernel; the linear
prediction B at `l>1000` failed). Criterion 4 is closed.

2.18 addendum — 18.12.2026: the release `criterion4-l2708-20261218`
(commit `9d1c5d2`,
https://github.com/chevig666-jpg/Field-Exhale/releases/tag/criterion4-l2708-20261218)
has been published. Assets: `cmb11b_cl_dc000_l2708_20261218.npz`
(149,269,854 B, sha256 `2ab5ecd6…`), `cmb11b_cl_family_l2708_20261216_r2.npz`
(149,269,894 B, sha256 `1a29aab6…`), the tail checkpoint
`cmb11b_checkpoint_dc000_l2708_tail_20261218.npz` (4,620,776 B,
sha256 `b4032867…`), `SHA256SUMS_criterion4_l2708_20261218.txt`
(1,348 B, sha256 `02c11a64…`). Each asset digest was verified through
the GitHub API; `check` run `50422693976` — `success` in 22 s. The
numbers, thresholds, domains, 50-bands, 613 bins and the definitions of
P1–P3 were not changed; the verdict is "compatibility, not proof". The
full table — `Отчёты-расчётов/релиз_критерий4_l2708_20261218.md`.

2.17 — 18.12.2026: run `50025797528` of the dc=0 control ended in `failure`
(9/16 shards, 21 indices, `Factor is exactly singular` in Radau); the cause is
the adaptive `num_jac` on the structurally zero columns `Db`/`Dc`; the exact
pattern `jac_pattern_family` (13 groups) and an explicit sparse Jacobian were
introduced; all 21 failed indices and `idx=131` pass, the dc=0.06 physics is
reproduced; the full dc=0 block was restarted as run `50287540779` (tag
`dc000_l2708_20261218`); 16/16 shards `success`, but `merge` — `failure`
because of the 18000 s timeout on shards 7–9 (25 rows); the recovery run is
`50352039693` (`shard_list=[7,8,9]`, `resume_run_id=50287540779`).
Criterion 4 is not met.

**dc=0 control: failure of run `50025797528`, diagnosis and fix (18.12.2026).**
⛔ Run `50025797528` (`cmb-run`, created 17.12.2026 09:56:10 UTC,
`headSha=300a867…`) — `failure`: 9/16 shards (0,3,4,5,8,9,12,13,14),
merge skipped, 21 indices `131…165` (`k = 2.0897·10⁻³…4.0580·10⁻³` Mpc⁻¹);
full log 4259 lines sha256 `d92f2fd7…` (`логи_20261217/run_50025797528_failed.log`).
The error — `RuntimeError: Factor is exactly singular` in Radau
(`LU_real = self.lu(MU_REAL/h·I − J)`), preceded by overflow in
`delta_f = rg·Dg + rn·Dr + rb·Db + rc·Dc` and `−3·dc·Oc·Dc`.
Diagnosis: `rhs_full_fam` is linear (`max|f(y1)−(J y1+f0)|=5.629·10⁻¹³` at
`max|f|=4.327·10⁻²`); the adaptive `num_jac` of scipy on the structurally zero
columns `Db` (always) and `Dc` (at `dc=0`) inflates `factor` to `inf`
(`1.4901161·10³⁰⁸`, columns `[121,123]`; at `dc=0.06` — column 123);
the old `jac_pattern(LMAX,3)` is a dense superset (6911 nnz, 368 groups
at `LMAX=120`), and zeroing the columns in the pattern does not help.
✅ Fix (commit `307aa0f`, workflow branch `fix-radau-jac-20261218`,
`a1a4a7b9…`): `jac_pattern_family(lmax)` is the exact structural pattern
(1143 nnz, 13 groups at `LMAX=120`; actual nonzeros 1022 at `dc=0`,
1025 at `dc=0.06`), `make_sparse_family_jac` is an explicit sparse Jacobian
by grouped finite differences with a unit perturbation
(`f(t,e_group)−f(t,0)`), `solve_k_fam` passes `jac=` instead of
`jac_sparsity=`; the tolerances of `cand_R9_tc1e11` were not changed
(`tc 10⁻¹¹/10⁻¹⁶`, Radau `10⁻⁹/10⁻¹⁷`). Hashes: `cmb11b.py` `ded97d94…`,
`cmb11b_cl.py` `f06f24ac…`, `cmb11b_tail.py` `19e5c03b…`.
The pattern was checked against the dense Jacobian: 48/48 points, `maxdiff=0`;
`idx=131`: `nfev_tc=317`, `nfev_full=24604`, `max|Y|=127.0727`, differences
from `ref_R10` `TH 6.29·10⁻¹¹`, `EH 1.47·10⁻¹⁵`, `PH 3.42·10⁻¹⁰`, from BDF
`TH 2.55·10⁻¹¹`, `EH 1.62·10⁻¹⁵`, `PH 2.55·10⁻¹¹`; all 21 failed indices —
`failed=0/21`, `nfev_full=24604…38853`; at dc=0.06 five control indices
reproduce the r2 checkpoint: `TH≤6.15·10⁻⁹`, `EH≤2.69·10⁻¹¹`,
`PH≤6.16·10⁻¹³`. Report —
`Отчёты-расчётов/диагностика_и_фикс_dc0_radau_якобиан_20261218.md`.
Full restart: run `50287540779` (`cmb-run`, branch
`fix-radau-jac-20261218`, created 18.12.2026 11:39:02 UTC),
`tag=dc000_l2708_20261218`, 16 shards, inputs unchanged; on 18.12.2026
11:44 UTC 16/16 `in_progress`. ⏳ No dc=0 product yet.

**Addendum 18.12.2026 17:46 UTC (⚠️ merge failure; recovery run ⏳).**
Run `50287540779` completed at 16:40:14 UTC: 16/16 shards `success`, job
`merge` — `failure`: `incomplete block [0, 2267): 25 rows missing`
(`[2136, 2151, 2152, 2153, 2167, 2168, 2169, 2183, 2184, 2185, 2199, 2200,
2201, 2215, 2216, 2217, 2231, 2232, 2233, 2247, 2248, 2249, 2263, 2264,
2265]`). The cause is `timeout 18000` in shards 7, 8, 9 (134/133/134 of
142 completed, last indices 2135/2120/2137), not a numerical failure; all
16 artifacts are intact, the local merge with `--allow-incomplete` gives
2242/2267, the missing rows are zero, the `/tmp` file has sha256
`c61578d5…`. Full log of job `merge` —
`логи_20261218/run_50287540779_merge_job.log` (379 lines, sha256
`0743b82c…`); report — `диагностика_провала_merge_50287540779_20261218.md`.
Recovery run `50352039693` was launched (`cmb-run`, branch
`fix-radau-jac-20261218`, created 17:40:53 UTC): the same frozen inputs,
`shard_list=[7,8,9]`, `resume_run_id=50287540779`; at 17:41:25 UTC
shards 7, 8, 9 were `in_progress`; the merge job of the new run requires
the complete block 2267/2267. Thresholds, tolerances and references were
not changed.

2.16 — 16–17.12.2026: the numerical mode `cand_R9_tc1e11` is chosen,
G4-r2 PASS; the 71/71 tail is assembled, the family product 2708 r2 and the
linear `C_φφ` are fixed; the gates on the linear reference `@2508` — G1 PASS,
G2-chain PASS (TT, EE), G3 PASS; the first pass of the lensed χ² —
formally `WITHHELD_AB`; the P1 and A/B amendments are formalized as dated
files; the dc=0 control is launched and running. Criterion 4 is not met.

**Numerical mode and the `10⁻⁸` stop.** ✅ Mode selection
(`Отчёты-расчётов/выбор_режима_и_стоп_2508_20261216.md`): on the fixed
20-index test the references `ref_R9` and `ref_R10` converge to
`TH 3.82·10⁻⁹`, `EH 1.05·10⁻¹⁰`, `PH 3.91·10⁻¹²`; the weakest of the
converged is chosen — `cand_R9_tc1e11` (full Radau stage
`10⁻⁹/10⁻¹⁷`, tc DOP853 `10⁻¹¹/10⁻¹⁶`, sparse Jacobian):
`TH 4.07·10⁻⁹@37`, `EH 1.63·10⁻¹⁰@101`, `PH 5.46·10⁻¹¹@213`,
1160.1 s for 20 points; `M.DEFAULT_FAMILY_MODE = "cand_R9_tc1e11"`.
⛔ The pre-registered stop `10⁻⁸` on the shared columns with the 2508
archive triggered: the converged number differs from
`cmb11b_checkpoint_family_l2508_20261212.npz` by more than `10⁻⁸` on 18
of 20 indices (maximum `2.589·10⁻³`, i=86), i.e. the 2508 archive is
numerically unsound; a dated G4-r2 amendment is drawn up.

**G4-r2.** ✅ PASS on 16.12.2026 20:37:53 UTC
(`поправка_G4_после_режима_20261216.md`): on the checkpoint
`cmb11b_checkpoint_family_l2708_20261216_r2.npz` (147 326 879 B,
sha256 `8c503722…`) against the frozen `ref_R10`:
`TH max_rel = 4.071408199053056·10⁻⁹` (i=37), `EH =
1.6778256804679074·10⁻¹⁰` (i=101), `PH =
5.456070913307208·10⁻¹¹` (i=213); block `2267/2267`,
`excluded=[87,88,89]`; metadata and hashes match. Recovery run
`49885767425` (`cmb-run`) — `success`, 16/16 shards, merge
20:28:21–20:29:36 UTC; full log 6525 lines, sha256 `72b6ae8a…`.

**Linear `C_φφ`.** ✅ After G4-r2 the linear `Cl_PP_dimless` of the block
is saved as a separate file
`Данные-КМВ/cmb11b_linear_ClPP_family_l2708_20261216_r2.npz` (51 008 B,
sha256 `bd695bf767821f69d5796fb34a61c3a7dda5460284a6e8185a97ba79c538122a`,
md5 `6654637ad22bb98f2ab223d5d6901bcc`; manifest sha256 `6a3ebd11…`);
the old nonlinear array is not overwritten.

**Tail and product 2708 r2.** ✅ Run `49899304603` (`cmb-tail`,
created 16.12.2026 20:38:25 UTC) — `success`, 16/16 shards, merge
22:40:24–22:41:07 UTC; artifact `final-family_l2708_tail_20261216_r2`
(id `17057675738`, zip 110 792 440 B, sha256 `d7b90666…`). Product
`Данные-КМВ/cmb11b_cl_family_l2708_20261216_r2.npz` — 149 269 894 B,
sha256 `1a29aab686e9ea13d18b8b16a3dfaac9e5ed2fa6bd209d9a023f85fcec722407`,
md5 `14e8e4d6ea6e5d36ffcd58bd28d053d8`, `lmax=2708`, `lmax_lensed=2508`,
`excluded=[87,88,89]`. Tail 71/71 (`k = 0.309136360186055…2.524460043432043`),
`PH_tail=(71,2707)`, all finite, zero rows 0; `TH/EH/PH` match the
block checkpoint; `Cl_PP_dimless` (2707) is reproduced by the formula with
87–89 excluded and `PH_tail` added; the tail contribution `final/block`:
`1.0000 / 1.0865 / 1.2838 / 1.7386 / 2.8519` at `L=2/1000/1500/2000/2500`;
the pre-registration test `2.8519` in `[2.3; 3.6]` and in `2.94 ± 0.30` — PASS.
Full log `run_49899304603_full.log` — 3739 lines, sha256 `17ca1a3f…`.

**Gates on the linear reference `@2508`.** ✅ Reference
`camb_linear_ref_l2508_20261215.npz` (sha256 `3de959cc…`). G1 PASS: TT
`0.0224%` (`l=2202`), EE `0.0550%` (`l=2358`); G2-chain PASS
(`g2_chain.py`): TT `2.1394%`, EE `0.2857%`; G2-end-to-end
(source measurement, not a gate): TT `3.2875%` in `[1050,1100)` PASS,
EE `6.7847%` in `[2300,2350)` FAIL; G3 PASS: TE `0.1834%`, zeros `11/11`,
`max Δl = 0.30`. `C_φφ` against linear CAMB: `1.0005 / 0.9995 /
0.9969 / 0.9971 / 0.9994 / 0.9992 / 0.9987 / 0.9980 / 0.9971` at
`L=2/100/300/500/800/1000/1500/2000/2500`, pointwise maximum `0.8465%`
(`L=506`).

**First pass of the lensed χ² (⚠️, not canon).**
`lensed_chi2_verdict_20261216.py` (sha256 `2e72686a…`), 16.12.2026
22:49:17 UTC, `final_code = WITHHELD_AB`: A/B in the linear domain
`l=30…1000` TT `0.290665%` PASS, EE `0.910626%` (`[850,900)`) FAIL,
TE `0.048426%` PASS; rule §2 correctly withheld the verdict. χ²(A):
full `621.277544` against `GR,NL` `1278.097187`, `Δχ² = −656.819644`;
linear `288.683415` against `721.803618`, `Δ = −433.120203` PASS;
nonlinear `330.795706` against `550.095007`, `Δ = −219.299301` PASS;
`lmax≤1500` `492.957840` against `1062.861121`, `Δ = −569.903281`
NO_THRESHOLD; `χ²(A)/613 = 1.013503`, rms pull `0.970947`, max `|pull|
= 3.393679` (TT bin 54, `l=464`); the EE rule did not trigger. χ²(B):
full `589.671943`, `Δ = −688.425244`; linear `290.976209`; nonlinear
`296.798042`; `lmax≤1500` `477.356131`. P1 against the frozen reference
`camb_linear_ref_family_l2508_20261216.npz` formally failed
(`bandmax 6.937835%`, `pointmax 7.759296%`, `R_2500 = 1.01311998`,
`numeric_pass=False`); P2 failed forever (`numeric_pass=False`,
TE `amp_D1 = 2.0696%`); P3 PASS (`+0.7342% / +0.7400%`). Direct
validation of our `lensed_cls` against CAMB `DoLensing=True`
(`diag_summary.py`, sha256 `575cfcf6…`; JSON sha256 `5d933338…`):
TT/EE bandmax `0.01684%/0.01803%` (GR) and `0.01699%/0.01813%` (FAM),
TE `0.00107%/0.00109%`.

**Defect of the old P1 reference and the P1 amendment (✅).** Established
from the code: `camb_linear_ref_family_l2508_20261216.npz` (sha256
`4f2a6028…`) and the built-in `camb_cl`/`camb_lensed_ref` merge compute
ΛCDM `w=−1` with `omch2 = Oc·h²·(1+ε) = 0.12001236` at `h=0.6733`,
because `_camb_params` does not call `DarkEnergy.set_w_a_table` /
`use_tabulated_w`; the old reference is historical and is not overwritten.
`Отчёты-расчётов/амендация_P1_эталон_и_dc0_контроль_20261217.md`
(sha256 `df66de55…`, 17.12.2026 10:20 UTC) records: for `dc=0.06` there
is no admissible same-physics CAMB reference (`cs2=0` gives a plateau
`~0.955`, `cs2=1` — growth to `~1.24`, at `L=2, k=0.3` to `~1.92`); P1 is
checked on the `dc=0` control against the new separate reference
`Данные-КМВ/camb_linear_ref_dc000_l2508_20261217.npz` (254 800 B, sha256
`5212611687d23a2ad697a9cef5a48bb16765b7d1a946196b4f01e438d9607450`,
md5 `d0227d22…`, JSON sha256 `c8d69e19…`, `params_sha256 e332039a…`) with
the same 50-bands, domains and thresholds; on FAIL — stop and diagnose;
P1 of the family is only G4-r2/finiteness/PH completeness/the
`Cl_PP_dimless` formula, the CAMB comparison is inapplicable; P2 failed
forever, P3 PASS.

**A/B amendment (✅).** `Отчёты-расчётов/амендация_AB_прямая_валидация_20261217.md`
(sha256 `c50ea08b…`, 17.12.2026 10:12 UTC): the unattainability of
`0.5%` for hybrid A is proved (`ab_systematics_20261217.py/.out`,
`A` vs `B` EE `0.910626%`; even with the exact operator and GR `C_φφ`
`B_grpp` vs `A_lin` EE `0.927063%` in `[850,900)`; `B` vs `B_grpp`
≤ `0.0386%`). The new A/B procedure: (1) direct validation of the operator
on the two frozen CAMB inputs against CAMB with the former `0.5%`
threshold; (2) χ² robustness: the statuses of all domains and of the EE
rule must match between A and B, `Δχ²(B)−Δχ²(A)` is printed without a
threshold; A remains official, B is the robustness check.

**dc=0 control and the pole.** ✅ The clean tabulated `w(a)` from the
background fields (`w=(x²−y²)/(x²+y²)`, `y²=m_bg²u²/(6E²)`, `m_bg=0.9`,
`n=5334`, `w∈[−0.9999999999999377, −0.8828840704944063]`); the noisy
stored table (`w_raw∈[−1.0911, −0.1060]`, 671 clamped) rejected;
`nnu=neff=2.994` reproduces the CAMB background better than `neff_eff`.
New reference: `z*=1089.29971290`, `r*=146.35930310`, `rdrag=149.05962124`,
`chi*=14058.12402`; `PP` at `L=2/10/100/500/1000/2000/2500` =
`8.449210589·10⁻⁹ / 5.337908100·10⁻¹¹ / 5.966412875·10⁻¹⁵ /
1.681515709·10⁻¹⁸ / 3.236534882·10⁻²⁰ / 5.171206135·10⁻²² /
1.320281881·10⁻²²`. The pole `k_pole(a)` runs over
`1.504039562·10⁻¹⁴…0.3506002239647887` and crosses all 2267 rows exactly
once (`crossings_sum=2267`, `uniquidx=True`); the regular form with a
transported `Φ` contains no division by `D`. Eight test points
`0,40,80,87,88,89,1133,2266` completed: all finite, zero rows none;
at medium/high `k` the selected `our/ref` ratios at `L≥3` lie in
`1.000014…1.001050`; at `L=2` at `k≈0.13–0.3` — `1.06–1.57` (small
reference T). Pre-registration `dc0_kontrol_prereg_20261217.md` (sha256
`7172b3e8…`, 17.12.2026 09:55 UTC); run `50025797528` (`cmb-run`,
created 09:56:10 UTC, `headSha=300a867…`) — on 17.12.2026 10:51 UTC
16/16 shards `in_progress`, ⏳ no full product yet.

**New verdict script.** `lensed_chi2_verdict_20261217.py` (sha256
`eff40f01…`) with `calc_p1_amended` and `calc_ab_amended`; the old script,
JSON and log are not overwritten. Preliminary check on the family
product: operator `ok`, χ² A/B robustness `ok`, statuses of A and B match;
the full rerun awaits the dc=0 product. Criterion 4 is **not met**.

2.15 — 15.12.2026: the preregistration of the lensed spectrum and χ² is
frozen before the numbers are opened; criterion 4 is still not met.

**What is frozen.** `Отчёты-расчётов/prereg_lensed_chi2_20261215.md`,
15.12.2026, 10:55 UTC, run `49517474300`, 0/16 shards. The subject is only
what cannot be checked while the run is in progress: the integrity of the
2708 block, the tail merge, our own `C_φφ`, the lensed spectrum,
`α_lensed`, and the χ² over 613 bins. `α`, `ε`, `C_φφ@2508`, and G0–G3
are input, not subject; P2 is not re-tested.

**The run.** G4: the 13.12 thresholds are unchanged, PASS expected
(`r_i ≤ 10⁻⁶`; the single-point test `1.13·10⁻¹¹`). The shared `TH/EH`
columns (2508 vs 2708) must match the archive to `10⁻⁸` (expected
`10⁻¹²`); larger — stop before G4. Tail: `C_φφ(2500)` of the full product
to the block-only one `2.94 ± 0.30`; outside `[2.3, 3.6]` — stop.

**Theory.** `C_φφ/GR = 1 ± 0.5%` in 50-wide bands up to `L = 2000` and
`1 ± 1%` up to `2500` (pointwise `1%/1.5%`; the control already shows
`0.85%` at `L = 506`); the lensed `ΔC_l/C_l` — `≤ 0.2%` in bands and `≤ 1%` pointwise at
`l ≤ 1000`, `≤ 1%/2%` at `l > 1000`; `α_lensed = +0.74 ± 0.10%`; TE/EE —
the same phase, no sign changes. `A` and `B` in the linear domain must
agree in bands to `0.5%`.

**χ².** Variant A — the linear family-to-GR ratio on top of the nonlinear
GR CAMB (halofit) baseline at the control background `h = 0.6706`; TE is
additive because it is sign-changing. Variant B — our linear lensing; its
failure at `l ≳ 1000` is expected and is not read against the theory.
613 bins, full covariance, the same windows as in 2.0/2.3. The
`χ²(GR,NL)` control is computed before the family number is opened. The
thresholds from `σ = √(2N)`: 613 — PASS `Δχ² ≤ +88`, TENSION `≤ +175`,
FAIL `> +175`; 342 (linear domain) — `+65/+131`; 271 (`l > 1000`) —
`+58/+116`. A negative `Δχ²` is not a failure. The prediction is
`Δχ²(A) = −160…+40`. The absolute `χ²` is not predicted: the verdict is
on the difference.

**What it gives.** A failure in the linear domain excludes the point
`m = 0.9, δc = 0.06` and closes criterion 4 negatively; a failure only at
`l > 1000` excludes the hybrid, not the linear theory; PASS is
compatibility, not proof. If the linear domain is failed by EE alone
(`> 80%` of the excess with TT/TE passing), the verdict is "the EE source
limits" (`prereg_ee_source_20261215.md`), not model exclusion. The
thresholds and domains are not moved after the result, and bins are not
removed.

**Status.** The block is running; there are no 2708 numbers. Criterion 4
is not met.

2.14 — 15.12.2026: G2 is split into chain and end-to-end; the 5%
threshold is unchanged. G1 PASS, G2-chain PASS (TT, EE), G3 PASS;
criterion 4 is not closed until G4.

**Decision.** G2 is no longer one test. Over the same 30 bands
`[1000,1050)…[2450,2500)` and both spectra two numbers are computed:

- **G2-chain** — reference inputs (CAMB), only our `C_L^φφ` is free; the
  threshold is the old one, `5%`; this is a gate.
- **G2-end-to-end** — our inputs and our `C_L^φφ`; the number is recorded
  as a measurement of the source, not a gate.

The reason is the decomposition (`g2_ee_decomposition.py`): in the band
`[2300,2350)` replacing only `EE` lowers `6.74%` to `0.36%`, replacing
`TT` or `TE` changes nothing; the band reduces the sum of increments by
`1/0.117 = 8.6` times. The gate was meant as a test of the chain, but
with our inputs it measured the input.

**Numbers.** The chain is `g2_chain.py` on the frozen `@2508` reference,
the same one as in G1 and G2-end-to-end; the end-to-end is the frozen
gate log `@2508`:

| test | TT | EE |
|---|---|---|
| G2-chain `@2508` | `2.14%` `[2350,2400)` PASS | `0.29%` `[1050,1100)` PASS |
| G2-end-to-end `@2508` | `3.29%` `[1050,1100)` | `6.78%` `[2300,2350)` |
| G1 (unchanged) | `0.0224%` (l=2202) | `0.0550%` (l=2358) |
| G3 (unchanged) | — | `0.1834%`, zeros `11/11` |

The same chain comparison gives three numbers depending on the
reference: `2.14%/0.29%` on the frozen `@2508`, `2.74%/0.36%` on the
operator reference (CAMB inputs, CAMB `C_phiphi`, the same `lensed_cls`)
and `2.50%/3.60%` against native `@2708` (`get_lensed_scalar_cls` in the
same call). All three PASS. The spread is not physics: the bands
`[2350,2400)` (TT) and `[2300,2350)` (EE) reduce the sum of increments
(`f_b = 0.46` and `0.117`), so a `0.01–0.02%` pointwise reference
difference in these bands gives `3–5%` in the ratio. The difference native `@2708`
versus the frozen `@2508` (`4.87%` TT, `3.47%` EE) is two CAMB runs with
different `lmax`, not a signal. The canonical number is on the frozen
`@2508`: it is the same reference for G1, G3 and the end-to-end test,
and it is a file with a sha256. Log —
`Отчёты-расчётов/g2_chain_20261215.log`.

`f_b = |ΣΔC|/Σ|ΔC|`: `0.117` (EE `[2300,2350)`), `0.125` and `0.118`
(TT `[1050,1100)` and `[1800,1850)`); `f_b < 0.2` — `[1050,1100)` and
`[1800,1850)` in TT, `[2300,2350)` in EE.

**A correction to 2.13.** The phrase "three times better than the
threshold" referred to the `1%` variant, not to `5%`: against `5%` the
chain `0.36%` is better by `14×`. The number `0.36%` is the operator
reference; on the frozen reference the same comparison gives `0.29%`.

**Why not a 1% threshold.** The chain on TT gives `2.14%` (`2.74%` on
the operator reference), not `0.36%`: the band `[2350,2400)` amplifies a
sub-percent `C_phiphi` difference several times (`f_b = 0.46`), and this
is above CAMB's convergence. A `1%` threshold lies below the
measurability floor of the band and would turn PASS into FAIL. So the
threshold stays `5%`; only the object of measurement changed. The rule
"exclude bands with strong cancellation" is rejected: it would exclude
`[1050,1100)` in TT, where the end-to-end maximum lives, and keep
`[2350,2400)`, where the chain maximum lives; it is a free parameter
chosen after the result.

**Why this is not tuning.** The end-to-end numbers remain forever:
`3.29%` (TT), `6.78%` (EE). G1 was not changed and still tests the
end-to-end increment pointwise at `0.2%`; it passes at
`0.0224%`/`0.0550%`. The end-to-end test is not cancelled but is
performed by a stricter pointwise test; G2-end-to-end is another
weighting of the same data. The numbers `6.7847%` (gate, frozen `@2508`)
and `6.7365%` (decomposition, operator reference) differ by `0.05` p.p.
— a different reference, not different physics; both live in the canon
with that note.

**The source limit.** Our unlensed `EE` against linear CAMB: pointwise
max `5.6·10⁻³` (`l=546`), median `5.6·10⁻⁴`, in 50-wide bands max
`1.1·10⁻³` (`[2450,2500)`); `TT` — `4.8·10⁻³` / `6.9·10⁻⁴` /
`2.1·10⁻³`. The fit `fr = a + b·dlnC/dl` explains `94%` of the `EE`
variance at `l>2000` (`δl ≈ 0.11`, i.e. `ε ≈ 5·10⁻⁵` in scale), `52%`
at `l=1000…1500` and no more than `19%` below `l=1000`. The
second-derivative fit explains nothing (`rms/sig = 0.94…1.00`). That
is, the high-frequency part looks like a scale shift, the low-frequency
part is neither a shift nor smoothing; the nature below `l=1000` is not
established (`prereg_ee_source_20261215.md`).

**The family-signal zone.** In 50-wide bands the error at `l=200…1000`
is `≤7.2·10⁻⁴` (EE) and `≤3.6·10⁻⁴` (TT) against the signal `~6·10⁻³`
— a margin of `8–17×`. At `l=1000…2500` — `1.1·10⁻³` and `2.1·10⁻³`
(margin `3–5×`). Pointwise at `l≈550` the `EE` error `5.6·10⁻³` is
comparable to the signal: pointwise claims about the family signal are
not allowed there, comparison only in bins.

**The chain cannot be assembled from the `@2508` reference.** When the
inputs and `C_phiphi` are truncated at 2508, even the reference's own
`C_phiphi` gives `140%` (TT) and `35%` (EE) in the bands: the lensing
operator needs inputs up to `2708`. Therefore the inputs and `C_phiphi`
are computed by the live CAMB `@2708`, and `@2508` serves only as the
comparison reference.

**A rule for the future.** `f_b` is computed from the reference before
the run; bands with `f_b < 0.2` are marked input-sensitive in the
preregistration; a chain verdict is always computed with fixed inputs.
Added to PROMPT §9.

**Status.** G1 PASS, G2-chain PASS (TT, EE), G2-end-to-end registered,
G3 PASS. The block on the family run is lifted; criterion 4 is not
closed until G4. The G0–G4 thresholds were not changed.

2.8 — 13.12.2026: Weyl pass; gates G0–G4 registered; G0(k = 0.02) PASS,
G0(k = 0.3) FAIL and the quadrature fix; criterion 4 is not met.

**What is being built.** Our own lensing pipeline: `Φ_W = (Φ+Ψ)/2` →
`Δ_φ(l,k)` → `C_L^φφ` → lensed `C_l`. Lensing is applied by the CAMB
operator `camb.correlations.lensed_cls` (`use_lensing_template=True`),
`C_L^φφ` from `get_lens_potential_cls(...)[:,0]` with `raw_cl=True`; our
own convolution operator comes later, as a cross-check.

**Gates registered before the run** (`prereg_weyl_gate_20261213.md`,
amendments v1.1–v1.4 before a single `r_i` exists):

| | rule |
|---|---|
| G0 | `max|Δφ(10k) − Δφ(15k)|/max|Δφ| ≤ 5·10⁻⁴` |
| G1 | `|ΔC_l^ours − ΔC_l^CAMB|/C_l^unl ≤ 0.2%`, `l ≥ 500`, TT and EE |
| G2 | increment ratio `≤ 5%`, `l ≥ 1000` |
| G3 | TE: `max|Δ| ≤ 0.05·max|ΔCAMB|`, zeros `Δl ≤ 2` |
| G4 | 2267 `TH` points: `r_i ≤ 10⁻⁶` PASS; `10⁻⁶ < r_i ≤ 10⁻⁴` FLAG only in the stiff zone (`nfev > 3·median`) and with `δ_tol ≥ r_i/3`; otherwise FAIL; > 113 flags FAIL |

The point's `nfev` is `nfev_tc + nfev_full`; the run writes
`Данные-КМВ/weyl_zones_<tag>.json` (median, p90, stiff-zone fraction,
per-point array) right after the checkpoint and **before** any `r_i`; the
verdict script reads that file. The run uses `--lmax 2708` (= CAMB
`Max_l` for a 2508 output), `--lensed-lmax 2508`, 16 shards,
`ubuntu-latest`, `--workers 4`.

**Normalization closed: 0.4444 = 4/9 = (2/3)²** ✅ — a convention
conversion `Φ0 = 1` (our solve) versus `R = 1` (CAMB). `16π/9` is correct
for our `PH`; fed with CAMB's `delta_p_l_k[2]`, the formula
`C_L^φφ = 4π·A_s·∫dlnk (k/K0)^{n_s−1} Δ_φ²` gives the ratio
`1.000011 / 0.999996 / 0.999964 / 0.999990 / 0.999999 / 1.000003 /
1.000068` at `L = 2 / 3 / 10 / 29 / 90 / 300 / 1000`. No normalization
code was changed; `get_time_evolution('Weyl')` returns `k²Φ_W` and is
unusable for a comparison without calibration (step 0, §2.7).

**Operator validated** ⚠️: `1.54·10⁻⁵` (TT) and `1.58·10⁻⁵` (EE) at
`l ≥ 500` against CAMB. Convolution truncation measured: cut 2508 →
`0.0411% / 0.0873%` (TT/EE), 2551 → `0.0134% / 0.0414%`, 2708 →
`0.0008% / 0.0003%`; hence `lmax` 2708.

**G0(k = 0.02) PASS** ⚠️: before the fix the 10k/15k pair gave `7.69·10⁻⁶`.
After the fix, against the n = 200000 reference: `1.021·10⁻⁵` at `l = 2`
(threshold `10⁻⁴`), `5.271·10⁻⁶` at n = 15k; the 10k/15k pair —
`4.944·10⁻⁶` (threshold `5·10⁻⁴`); the old scheme against the same
reference — `1.364·10⁻⁵`. Errors at `l = 10 / 30 / 100` —
`5.3·10⁻¹² / 1.7·10⁻¹¹ / 3.4·10⁻¹²`. The numbers are from
`gate_g0_fix2.log` (real profile `k = 0.02`,
`max|Δ_ref| = 2.339334·10⁻²`).

**G0(k = 0.3) FAIL recorded** ⚠️: `1.101·10⁻³` at `l = 2` (threshold
`5·10⁻⁴`). The cause is quadrature, not the model: an uncovered
log/uniform seam (`1.9·10⁻⁵` in `χ`) plus an `O(h)` weight at the joint
node; invisible at `k = 0.02` because `j₂(kχ_split) = 3.5·10⁻⁵`, while at
`k = 0.3` `j₂ = 0.20`. The threshold and the `n` pair were not moved; the
failure is kept.

**Fix registered before the re-run** (v1.3/v1.3a): a continuous grid
(`χ_split` belongs to the log part, the uniform part starts at the next
node) and a step-consistent joint
`χ_split·Δlnχ = (χ_rec − χ_split)/(n_uniform − n_log)`. On a synthetic
profile `Φ_W = −1`, `k = 0.3`: 10k `1.11·10⁻⁵`, 15k `1.75·10⁻⁵`,
10k vs 15k `2.9·10⁻⁵` against `1.4·10⁻³` for the old scheme. After the
fix G0(k = 0.02) PASS; G0(k = 0.3) on the saved real profile is ⏳ (the
n = 200k reference takes ~60 min, computed in blocks with a pulse and a
cache).

**G4 on a single point** ⚠️: index 393 (`k = 0.02`), `lmax = 2708`
against archive row 2508 — `r = 1.133·10⁻¹¹` over 2507 columns,
`nfev_tc = 6737`, `nfev_full = 69688`; repeated after the flagger change,
same `r`. That is a measurement, not an assurance: the v1.3 quadrature
fix does not touch `TH`.

**Provenance locked by hashes (AST, not text)** ✅: archive `th_sha256`
`f8e28a79…6941e` (every 12.12 commit gives the same one), current code
`20ba6708…744f2`; the difference is the `stats` counters and the
`rtol1/atol1` parameters with unchanged defaults, and the numbers were
measured not to move. The parameters were added for the G4 flagger
(re-solving FLAG points with `rtol1 = 10⁻¹²`); the change was made
**before** the Planck run so that the Planck and family runs carry one
`th_sha256`, not two. `proj_sha256`: `68452b77…` before the fix →
`c538daae…` after; `PH` from these two epochs is not comparable
(difference up to `1.1·10⁻³` at `k = 0.3, l = 2`), so the Planck control
and the family run must carry the same `proj_sha256`. `proj_sha256` is not
part of G4-meta: the archive holds no `PH`, so equality is impossible by
construction; it locks the comparability of `PH` between the Planck
control and the family run, not the G4 base. `cmb_sha256` is the
categorical "not that code". The 12.12 archive carries no hashes; its
`th_sha256` is restored from git and registered as the pair
`f8e28a79` / `20ba6708`; any third hash stops the verdict before `r_i`.

**Invalid** ⛔: the first G0 measurement on the real profile fed `k` in
Mpc⁻¹ while `χ` was in `H0⁻¹`; its numbers never entered a verdict. Also
recorded: the end-to-end `Cl_TT/Cl_CAMB = 0.9985` (median 500–2000) is the
**unlensed** TT of the production path, independent of `PH` and untouched
by the fix.

**Status.** Criterion 4 is **not met**. G1–G3 have not been run: the
16-shard Planck control waits for G0(k = 0.3). The family `l2708` run
follows it; then the merge, the 2267-point G4 and the lensed χ² over 613
bins. A gate failure is a bug, not a signal; no threshold is softened.

**G0(k = 0.3), first run stopped — a diagnostic bug (13.12.2026).**
`gate_g0_fix_k03_20261213.py` used `n_log = 400` for the reference too,
while the registered criterion (v1.3) requires `n_log = 2000` for the
reference and `400` only for `n = 10k / 15k`. Comparing 400 against 400
hid the log-grid error; the numbers never entered a verdict. The run was
cut at `l = 1321` (`done = 1320`, 20.2 min) with no traceback; a probe of
the next block gives a peak RSS of `90 MB` and `1.5 s` per `l`, so the
cause is neither memory nor quadrature, and it is not established. The
cache `g0_ref_k0.3_n200k.npz` is marked
`..._nlog400.invalid.npz` and is not used. The script is fixed: reference
`n_log = 2000`, projections `400`; rerun from scratch. The threshold and
the `n` pair were not moved.

**G0(k = 0.3): the phone does not keep a process for ~20 min — sharded run (14.12.2026).**
The second run with the fixed `n_log = 2000` started 13.12 at 19:55:38,
reached `l = 1369` (1186 s, `RSS 114 MB`, a pulse every `~38 s`) and
vanished at 20:15:36 — 19.97 min, no traceback. This is the third death
around the 20th minute (the first — `l = 1321`, 20.2 min; before it —
`SIGRTMIN`, `exit 163`, ~22 min without a pulse). A probe of the next
block: `90 MB`, `1.5 s/l` — so it is neither memory, nor quadrature, nor
silence, but a lifetime limit for a process on the phone. The second
reason for the machine switch, named by the user: the venv lives in
`/tmp/opencode`, and Android may wipe `/tmp` together with the metadata.
G0(k = 0.3) is computed by 16 `l`-shards on GitHub Actions
(`g0-weyl.yml`, tag `g0_k03_nlog2000_20261213`, python `3.14.10`,
numpy `2.5.5`, scipy `1.18.1`). A shard is exact: the `χ`-grid depends
only on `n`/`n_log`, the spline only on the profile; shard `0/16`
(`l = 2…170`) matched the phone cache **bit for bit**
(`max|difference| = 0`). The criterion, `n_log` (2000/400) and the
thresholds (`10⁻⁴`, `5·10⁻⁴`) were not moved; the numbers — after the
merge, with `proj_sha256`, `cmb_sha256` and the profile sha from
`g0_verdict_<tag>.json`. The phone cache (1368 `l`) stays as a
cross-check: a divergence is a bug, not a signal. G0(k = 0.3) — ⏳ until
the merge.

**Actions and the sha256 repository (14.12.2026).** The first `g0-weyl`
run failed on all 16 shards in `actions/checkout` (`fetch-depth: 1`):
`fatal: couldn't find remote ref 75532a3a…` — a 64-hex OID. The cause:
a depth-1 checkout asks GitHub for a single object, and upload-pack does
not serve it for a sha256 repository; a fetch by branch name with the
same `--depth=1` works. `g0-weyl.yml` now uses, instead of checkout:
`git init --object-format=sha256`, sparse (`Оптимизация/` +
`cmb_bg_stage1_planck.npz`), `--filter=blob:none`, `--depth=1`, fetch by
`$GITHUB_REF_NAME`; the probe — `2.8 MB` and `2.8 s` against ~120 MB of
the full tree. `check.yml` is untouched: it uses `fetch-depth: 0` and
checks out.

**Status pages caught up with the canon (14.12.2026).** `README.md`,
`Linux/README.md`, `ТИТУЛ.md`, `ТИТУЛ.txt` said "2.1" while the canon was
2.8; that is why `tools/sync_status.py --check` failed in `check` (not
the code). The pages were updated to 2.8 by the same tool; the canon
version did not change and no numbers were touched.

**Drafts removed (13.12.2026).** `_черновик-2.8.md` is deleted — its
content is entirely in this entry (gates, G0 status, hashes, the G4-meta
rule); `_архив-черновик-1.96.md` is moved to
`Отчёты-расчётов/архив-канона-1.96.md`. The reason is written in "How to
use": the canon is a trusted source, not a shop window; a record exists so
that a position can be justified later. This event, too, is recorded here
and not in a separate file.

2.7 — 13.12.2026: the scope of P2 and of the per-peak numbers is written
down explicitly. No new numbers, no threshold moved.

- P2 remains a **permanent pre-registration failure**. The source of
  `1.00307` has not been found; if it is, a single line "error source
  found" is added and the verdict does not change. A second reason for
  non-executability: the registered r3 control on the family background
  is blocked by the hard pole.
- P2 is a failure of the pre-registration act, **not evidence against the
  model**; it must not be cited as an argument against the theory.
- Per-peak comparability: the floor is set by the measured residual of
  the smooth fit, `0.172%` (TT) / `0.196%` (EE), not by the `0.1–0.3%`
  estimate (⚠️). The mean of the three peaks, `0.813%`, exceeds the
  global α by `0.074%` with a standard error of `0.194%` — not
  significant.
- The first-pass status (§2.13-quinta) now carries a pointer to
  §2.13-sexta.

2.6 — 13.12.2026: the peak shift is measured; P2 is not met; criterion 4
is still not met.

**Numbers.** α_TT = +0.7391%, α_EE = +0.7444% (window 150–1000, degree-4
polynomial, residual 1.72·10⁻³ and 1.96·10⁻³). Locally: 380–650 —
+0.7397%, 700–1000 — +0.7475%; the 150–320 window hits the estimator
bound ±1% and is not a measurement. TT peaks: +0.973% (221.41/219.28),
+0.428% (535.33/533.05), +1.039% (816.97/808.57). TE zeros: +0.117%
(52.68/52.61), then +0.673, +0.678, +0.766, +0.736, +0.747, +0.745%.

**P2.** The pre-registration requires `|α − 0.31%| ≤ 0.05%`; measured
+0.739% and +0.744%, a deviation of 0.43% — 8.6 times the band. P2 is
**not met**. The T1 number `1.00307` is not reproducible from the stored
backgrounds: the `d_A` ratio is 1.004975, `l_A = π d_A/r*` is 1.007170,
`l_A` with `r_drag` is 1.007145. The 0.31% target is unreachable for any
spectrum built on these backgrounds; this is a pre-registration defect,
recorded as a failure, not rewritten after the fact.

**Corrected comparison.** The +0.717% target was fixed on 13.12 before the
α measurement (`geometry_peak_shift_20261213.json` was written before
`peak_shift_alpha_20261213.json`): deviations 0.022% (TT) and 0.027% (EE),
inside 0.05%. This is agreement with the geometry of the model's own
backgrounds; it does not close P2.

**Uniformity.** The peaks give 0.43…1.04%, the TE zeros (except the first)
0.67…0.77%. The 0.6% peak scatter is an order of magnitude above the 0.05%
tolerance, but it is not a uniformity test: the family/control shape
differences (0.9845 at `l = 500`) shift a distorted peak apex by
0.1–0.3%. At the 0.05% level uniformity is **not measured**.

**Etalon bug.** A `w(a)` table clipped exactly at −1 breaks the CAMB
fluid dark energy (division by `1 + w`): the control `C_l` comes out
48 times above the family at `l = 150`. Clipped at −0.999 the background
is the same (`χ* = 13825.06`, `r* = 145.0033`) and the spectrum matches
ΛCDM. The first α is discarded as a bug. Details in §2.13-sexta.

2.5 — 13.12.2026: the convention of the best-fit control is checked.
`584.29/613 = 0.953` is computed over the full 613×613 covariance, the same
way as `1240.56`; the sum of independent submatrices would give
`590.64/613 = 0.964`. No recomputation is required.

2.4 — 13.12.2026: in the decomposition of the 613-bin χ² the intermediate
terms are given with ellipses (`707.619910…` etc.), so that rounding does not
create false arithmetic; the exact values are in
`Данные-КМВ/chi2_block_decomposition_20261213.json`. The numbers,
normalization, bin set and verdict do not change.

2.3 — 13.12.2026: the decomposition of the full 613-bin χ² is clarified. The
channel numbers `686.38/324.33/227.35` are independent submatrices
`d_b^T C_bb^{-1} d_b`; they are not additive. The row-split of the full form
is `680.66/330.25/229.65`, sum `1240.56`. The difference `2.4932` comes from
cross-channel covariance and the separate inversion of submatrices, not from
bins `l = 2–29`: in `plik_lite` all 613 bins have `l ≥ 30` (`l_min = 30`,
`l_max = 2508`, zero bins below `30`). The band table is of the same type; the additive values are
`0.926/1.660/2.534/3.100` per bin. Normalization, the bin set and the verdict
do not change; criterion 4 remains not met.

2.2 — 13.12.2026: the production `lmax = 2508` vector assembled; the full
613-bin χ²; the hard pole `λ = 1`; the scope of bitwise reproducibility.

**What was computed.** The family `family_m09_dc006_ai1e8` on the full
grid of `2267` points: A2 (`0…1605`, x86, 16 shards, the longest
`103.8 min`), B2 (`1606…2266`, x86), and five phone fills
`3, 13, 73, 85, 86` (ARM, `--physical-bg`, `lmax = 2508`). Fill times:
`3` — `107.8 s`, `13` — `117.0 s`, `73` — `142.7 s`, `85` — `164.3 s`,
`86` — `312.6 s`. All five: `done`, finite, `physical_bg=True`. Rows
`87–89` are excluded. The assembled checkpoint
`cmb11b_checkpoint_family_l2508_20261212.npz` has `done = 2264`, holes
exactly `87–89`; block B is bitwise, block A matches A2 everywhere except
the five replacements, each fill is bitwise against its file. The product
`cmb11b_cl_family_l2508_20261212.npz`: TT to `l = 2508`, TE/EE to `1996`
(array to `2508`), `excluded = [87, 88, 89]`.

**B2 is valid.** The log has `physical_bg=True`, `661/661` rows. Row
`2266` against the phone physical run: `max|ΔTH| = 5.76·10⁻¹⁵`,
`max|ΔEH| = 3.77·10⁻²⁰`; rows `1606/1800/2000/2266` against `V3` —
`10⁻²⁰…2·10⁻¹⁵`. The invalid B (`bf_bg`) gave `1.61·10⁻²` and `229%`;
it does not enter the canon.

**The pole `λ = 1` is hard.** Trace `85–90` (LSODA, physical bg):

| idx | `k`, Mpc⁻¹ | `min\|1−λ\|` | `Φ` at the minimum | `A` | outcome |
|---|---:|---:|---:|---:|---|
| 85 | `3.3123·10⁻⁴` | `4.96·10⁻⁹` | `1.0097` | `0.5541` | ok, stepped over |
| 86 | `3.4516·10⁻⁴` | `2.93·10⁻⁹` | `1.0214` | `0.6589` | ok, stepped over |
| 87 | `3.5967·10⁻⁴` | `3.09·10⁻¹³` | `−6647.18` | `−1.0657` | failed, crossed |
| 88 | `3.7479·10⁻⁴` | `3.52·10⁻¹²` | `336.44` | `2.0643` | failed, not crossed |
| 89 | `3.9054·10⁻⁴` | `3.71·10⁻¹⁴` | `−9512.96` | `−6.9343` | failed tc, not crossed |
| 90 | `4.0696·10⁻⁴` | `4.41·10⁻²` | `1.0000` | — | ok |

The relation `Φ = A·a²/|denom|` gives `A = Φ·|denom|/a²`; all measured
`A` are `O(1)` (`0.55; 0.66; −1.07; 2.06; −6.93`), so this is not `0/0`.
The failure corridor is `|1−λ| = 3.1·10⁻¹³…3.5·10⁻¹²`; the passes are at
`2.9·10⁻⁹…5.0·10⁻⁹`. `85/86` pass by **stepping over**, not by
convergence. `87` crossed the pole (`min λ = 0.9999942`), `88/89` did not
(`min λ = 1 + 3.52·10⁻¹²` and `1 + 3.71·10⁻¹⁴`) yet failed: crossing is
not necessary for failure, the trigger is the proximity of the sampled RHS
point, not the crossing itself. A solver-kernel swap does not remove the
pole, it only steps over it; it is exploratory until pre-registered and
cannot be a silent canon change. `k_max = 3.9789·10⁻⁴` (`l ≈ 5.57`); the
χ² band `l ≥ 30` relies on `k ≥ 2.1·10⁻³`, pole-free; `l = 2–29` is
outside §8.

**Bitwise reproducibility is a property of the environment and the step
sequence, not of `lmax`.** Fills at `2508` against the phone
`recover_1606` (`1500`, same settings):

| idx | `max\|ΔTH\|` | at `l` | `max` at `l ≥ 31` |
|---|---:|---:|---:|
| 3 | `3.95·10⁻¹¹` | 2 | `4.3·10⁻⁷⁷` |
| 13 | `1.96·10⁻¹⁰` | 2 | `2.0·10⁻⁷¹` |
| 73 | `2.05·10⁻⁷` | 2 | `1.5·10⁻³⁷` |
| 85 | `0` | — | `0` |
| 86 | `1.425·10⁻⁴` | 3 | `1.1·10⁻²⁶` |

At `l ≥ 31` all five rows are bitwise or accurate to `10⁻²⁶` or better;
the low `l` behaviour is a property of the row, not of `lmax`. `86` is
the only row with a visible low-frequency shift (`0.22%` at `l = 3`),
outside the χ² band `l ≥ 30`. A full-row match exists only for `85`. On
x86 `85` failed on 10.12, so "bitwise" always means: the same
environment, the same `lmax`, the same step sequence. x86 versus ARM on
row `2266` is `5.76·10⁻¹⁵`, not bitwise but a `~6·10⁻¹⁰` relative
tolerance.

**High `l`: a code check.** The δc = 0 control `stage1_l2508` (Planck
background, same code and k grid) against CAMB: `max|Δ/T|` = `0.779%`
(TT), `0.833%` (EE), `0.995%` (TE) over `30…2508`; over `1501…2508` —
`0.271/0.167/0.429%`. This is a code check, not a family verdict. The
δc = 0 control on the **family** background is still not run.

**Family against the old product** (`recover_k03`, also without
`87–89`): `l = 2–10` — `8.0·10⁻⁴` (TT), `8.1·10⁻⁴` (EE), `2.5·10⁻³`
(TE); `l = 11–29` — `≤1.8·10⁻⁸`; `l ≥ 30` —
`4.2·10⁻⁹/1.3·10⁻⁹/1.1·10⁻⁷`. Low `l`: TT/EE band A, TE band B
(`2.5·10⁻³`), and that is stated honestly. `V3` is a reference only at
`l ≥ 30`; it fills `87–89`, so at `l = 2–10` it differs by construction
(`17/22/34%`) and is not a reference there.

**The full 613-bin χ².** The model is convolved with the same `bweight`
windows and compared with `plik_lite_v22_TTTEEE` over the full covariance:

| quantity | value |
|---|---:|
| `χ²` | `1240.56` |
| `dof` | `613` |
| `χ²/dof` | `2.024` |
| TT / TE / EE, independent submatrices `d_b^T C_bb^{-1} d_b` | `686.38 / 324.33 / 227.35`; sum `1238.07`, **not** the full χ² |
| TT / TE / EE, row-split of the full form `d_b^T (C^{-1} d)_b` | `680.66 / 330.25 / 229.65`; sum `1240.56` |
| bands 30–500 / 501–800 / 801–1500 / 1501–2508, independent submatrices | `0.925 / 1.652 / 2.485 / 2.976` per bin; sum `1215.35`, **not** the full χ² |
| the same bands, row-split of the full form | `0.926 / 1.660 / 2.534 / 3.100` per bin; sum `1240.56` |
| rms pull | `1.283` |
| max \|pull\| | `4.275` (TT, `l ≈ 1013`) |
| best-fit control | `584.29/613 = 0.953` (full 613×613; independent submatrices — `590.64/613 = 0.964`) |

**The `2.4932` decomposition is not low `l`.** In `plik_lite_v22_TTTEEE` all
613 bins have `l ≥ 30`: `l_min = 30`, `l_max = 2508`, zero bins at
`l = 2–29`. The numbers `686.38/324.33/227.35` are
`d_b^T C_bb^{-1} d_b`: each submatrix is inverted separately, so they need
not add up to the full χ². The full form decomposes as: block-diagonal part
`707.619910… + 378.207745… + 243.725232… = 1329.552888…`; cross terms
`TT–TE −60.843385…`, `TT–EE +6.920510…`, `TE–EE −35.069282…`, sum
`−88.992156…`; total `1240.560731…` (residual `≤2.1·10⁻¹²`). The row-split
is `680.658472… + 330.251412… + 229.650846… = 1240.560731…` (residual
`1.8·10⁻¹²`). The difference `2.493186…` is the sum of `+91.485342…`
(moving from independent submatrices to the block-diagonal part of the full
`C^{-1}`) and `−88.992156…` (the cross terms). The agreement of the
independent-submatrix sum with the full χ² to `2.49` is an accidental
cancellation, not a missing block of bins. Normalization and the bin set did not change; the band table was
computed the same way and is therefore also not additive. The decomposition
numbers are in `Данные-КМВ/chi2_block_decomposition_20261213.json`.

The high `χ²` is a comparison of a linear model with lensed data; the
lensed family spectrum is not computed. **Criterion 4 remains not met**:
the Planck χ² compares the model with data and neither closes nor replaces
the criterion; the first-peak shift is not extracted, and the sign of ε in
the spectrum is not matched to the background `5.5%`.

**Limits.** 2.2 does not change the family physics and does not move
`V3`. Open: the lensed family spectrum; the δc = 0 control on the family
background; the first-peak shift and the sign of ε; a formulation change
of the closure (2.3+), if the pole is to be removed rather than stepped
over.

**How to use:** this is the only file where the answer should be looked for, but it does not need to be read in full. Addressed navigation and showing a section:

    python Канон/kanon_nav.py list
    python Канон/kanon_nav.py show 4.9

Then read the semantic bundle: a number — together with its definition and status; a protocol — together with the machine and blockers; a verdict — together with §8.
If the question is about numbers — section 2; about contradictions — 3; what to do — 4; what to compute with — 5–6;
what is missing — 7; a brief verdict — 8.

**There are no drafts in `Канон/`.** Only the canon lives here: `KANON.md`,
its English mirror `kanon_en.md`, and the navigator. Every event — a
failure, a win, a code change, a refused run, a hash change — is written
here as a record with a date and a reason. This is not reporting for a
shop window: the record exists so that a position can be justified later
and the same argument is not had twice. A record that is not in the canon
does not exist; a draft sitting next to the canon does not exist even more.

## Path map (Cyrillic ↔ English)

| Cyrillic path | Meaning |
|---|---|
| `Канон/` | Canon (single source of truth) |
| `Расчётные-машины/` | Computing machines (solvers, drivers) |
| `Расчётные-машины/Оптимизация/` | Optimization (parallel workers, CMB) |
| `Отчёты-расчётов/` | Computation reports |
| `Данные-КМВ/` | CMB data (checkpoints, spectra) |
| `Чекпоинт/` | Checkpoints (run logs, snapshots) |
| `Конспект-теории/` | Theory notes (public-facing essay) |
| `Первоисточники/` | Primary sources (history, protocol) |
| `Сторонний-наблюдатель/` | Independent observer (external replication) |

**Status legend:**

| Tag | Meaning |
|---|---|
| ✅ CANON | verified, independent of the sign of the exchange; safe to use |
| ⚠️ RECOMPUTE | depends on δc / the sign of the exchange; the numbers are stale, do not use |
| ⛔ FORBIDDEN | obtained on a Bianchi-violating background; for history only |
| 🔧 TOOL | code; its status is stated separately |
| 🔄 RECOMPUTED | recomputed on the new basis; the numbers are valid from the stated date |
---

## 1. What this project is (the minimum of context)

Two parts that must not be mixed:

1. **The philosophical hypothesis "time = expansion."** Refuted by the very files: expansion is defined through time (a circle); Milne and the static de Sitter give time without expansion. Its living descendants: expansion as the general orientation of time, the entropic arrow, emergent time. There are no direct observational tests of the hypothesis.
2. **The cosmological model** (what is actually computed): a massive canonical scalar field with a potential ½m²φ² and a conformal coupling only to dark matter, with a coefficient δc. The family of parameters (M, δc); Ωc0 is not a free parameter but a function of (M, δc) through early matching.

The equations (canon):

    Q_c = (δc/M_Pl)·ρc·φ̇,        Q_φ = −Q_c
    ρ̇c + 3Hρc = Q_c
    φ̈ + 3Hφ̇ + V,φ = −(δc/M_Pl)·ρc

The sign follows rigidly from the action: it cannot be changed "at will" — otherwise the Bianchi identity breaks.

---

## 2. Canonical numbers

### 2.1. The ΛCDM base (✅ verified by the run of 02.12.2026)

`machine.py` after the patch: 14/14 anchors, the worst deviation 4,7·10⁻³ (the rounding of the reference 0,0096).

| Quantity | Value | Note |
|---|---|---|
| r_pure | 0,637484 | growth ratio |
| u(rec) | 0,818033 | growth slope at recombination |
| r_norad | 0,778997 | without radiation |
| r_mat_init | 0,691552 | init u=1 from rec |
| r_floc_init (the old slope) | 0,660264 | init u=0,8947 |
| f_loc(rec) = u*(rec) | 0,889514 | quasi-static |
| P(rec), Q(rec) | 0,374906; 1,124719 | background |
| E(a_eq), E(rec) | 0,708271; 0,501011 | an auxiliary E ∝ 1/(a²H), **not** H/H₀ |
| E(today) | 0,009555 | the reference 0,0096 is rounding |
| phases ED→eq, eq→rec, ED→rec, rec→today | 0,344928; 0,346199; 0,691127; 3,959553 | ∫P dN |

Growth on this background: f(0) = 0,5128, γ ≈ 0,555, f(rec) = 0,8180.

### 2.2. DESI DR2 (✅ verified by the run of `machine2.py`, ⚠️ the base recomputed on 02.12.2026)

| Quantity | Value |
|---|---|
| ΛCDM best-fit | Ωm = 0,2975, H0·rd = 10 154 km/s |
| χ² (the full block covariance) | **10,27** (dof = 11, χ²/dof = 0,934) |
| χ² (diagonal) | 11,20 |
| without Lyman-α | Ωm = 0,2991, Δχ² = −0,09 |
| the normalization control | Ωm = 0,2943 → H0·rd = 10 179 → H0 = 69,20 |
| data | 13 components: BGS D_V + 6 bins (D_M, D_H); z = 0,295…2,33 |
| the worst pull | −1,97 (D_M, z = 0,51) |

The data and the covariance are **official** (`CobayaSampler/bao_data/desi_bao_dr2`, the files in `Расчётные-машины/desi_dr2/`). The old numbers (Ωm = 0,3012, χ² = 17,56) were obtained with a **flipped sign of r_MH**: in the official covariance the D_M–D_H correlation is negative (−0,35…−0,49), while in `machine2.py` it was positive (+0,40…+0,50). The sign was fixed on 02.12.2026; χ² fell from 17,56 to 10,27 and matched the published DESI DR2 BAO-only ΛCDM. **The protocol reference of 17,74 is also wrong** — it was cross-checked against the same flipped correlation.

⚠️ **Consequence:** the numbers of §2.3 (M\* = 1,11 ± 0,21, Δχ² = −3,4) were obtained on the old covariance and **were recomputed on 02.12.2026** — see §2.3 below (Δχ² = −1,374, 1,17σ; the reason for the discrepancy with −3,4 is analyzed there as well).

### 2.3. The family at δc = 0 (🔄 RECOMPUTED 02.12.2026 on the official covariance)

> ⚠️ **All numbers of this section are at Ωm = 0,300 (Ωφ(0) = 0,70, Ωb = 0,05),**
> **i.e. at a normalization incompatible with Planck.** They are valid as computations but are not a verdict. The Planck-consistent result is §2.12: Δχ² = −0,313 at m = 0,60. The section is kept as a historical point and as a bin decomposition, which does not depend on the normalization.

A direct χ² over the 13 components of DESI DR2, profiled over mass (`profile_m.py`, 23 nodes, 0,35…2,30; the pipeline self-check — ΛCDM reproduces 10,271 / 0,2975 / 29,5246):

| Quantity | Value |
|---|---|
| the profile vertex | m* = 0,901 → **M\* = 1,516** |
| χ²_min (dof = 11) | **8,897** (exactly 8,89699) |
| ΛCDM, Ωm free | 10,271 (exactly 10,27104) |
| **Δχ²** | **−1,374** (exactly −1,37405) (1 dof) |
| significance | **1,17σ** one-sided (p = 0,12) |
| 1σ in m | **[0,383; 1,217]** |
| 1σ in M | [0,644; 2,046] |
| w_eff(0) at the vertex | −0,618 |
| A = c/(H₀·rd) | 30,041 |
| the family background | Ωm = **0,300** (Ωφ(0)=0,70, Ωb=0,05) |

The lower 1σ edge (0,383) is **not censored by the grid**: extending the profile to m = 0,25 gives a growing χ² (9,971 / 10,075 / 10,166 at m = 0,35 / 0,30 / 0,25), i.e. the minimum is internal. Below m = 0,25 shooting finds no bracket — this is a solver limitation, not one of the data.

The decomposition by blocks (χ² of the family − χ² of ΛCDM):

| block | ΛCDM | family | difference |
|---|---:|---:|---:|
| z = 0,295 (BGS) | 0,267 | 0,079 | −0,188 |
| z = 0,510 | 4,210 | 3,608 | −0,602 |
| **z = 0,706** | 3,815 | 2,562 | **−1,253** |
| z = 0,934 | 0,825 | 1,136 | **+0,311** |
| z = 1,321 | 0,415 | 0,282 | −0,133 |
| z = 1,484 | 0,666 | 0,673 | +0,007 |
| z = 2,330 (Lyα) | 0,073 | 0,556 | **+0,483** |
| total | 10,271 | 8,897 | −1,374 |

*The sum of the rounded blocks gives 8,896 and −1,375; the exact values are 8,89699 and −1,37405. The discrepancy of 0,001 is the rounding of the terms, not different backgrounds. The canon uses the exact values: χ²_min = 8,897, Δχ² = −1,374.*

The whole gain is **a single bin, LRG2 at z = 0,706**. In two bins the family loses (z = 0,934 and Lyα). "Smeared over the mid-z block" (the old wording) — ⛔ wrong.

#### Where "Δχ² = −3,4" came from: a different normalization of the background

`hystory.md` (2c-3.3.1) records verbatim: *"the χ² machine held the background fixed (Ωm = 0,314, h = 0,68)"*. The same profile in that configuration (Ωφ(0) = 0,6859, `profile_om314.py`):

| Quantity | Value |
|---|---|
| ΛCDM, Ωm = 0,314 (the protocol background) | **13,737** |
| ΛCDM, Ωm = 0,2975 (the best) | 10,271 |
| the family at Ωm = 0,314, the vertex m = 1,20 (M = 2,02) | **8,747** |
| Δχ² versus ΛCDM(0,314) | **−4,99** |
| Δχ² versus ΛCDM(the best) | **−1,52** |

13,737 − 10,271 = **3,47**. That is the "−3,4": the family **erases the penalty for the shifted Ωm = 0,314** and returns to the level of the ΛCDM optimum. So −3,4 answers the question "does the field heal a bad normalization of the background", not "is it better than ΛCDM".

**What is robust:** the absolute χ² of the family (8,75…8,90) is below ΛCDM (10,27) under **both** normalizations; the honest gain is −1,37…−1,52 (≈1,2σ). The vertex changes (M = 1,52 at Ωm=0,300; M = 2,02 at Ωm=0,314), not the depth.

⛔ **The former "M\* = 1,11 ± 0,21, Δχ² = −3,4, 1,5σ" is not a reference.** The central value falls inside 1σ, but **the precision ±0,21 is not reproducible**: the measured 1σ in M units is [0,64; 2,05], 2,5 times wider.

The track in the CPL plane (✅ recomputed 03.12.2026, `cpl.py`, §4.5):

One takes the w of the **field**, w_φ = (x²−y²)/(x²+y²), not the full w_eff = Ωr/3 + x² − y² (the full one goes to 0 in the matter era and is unfit for CPL). An LMS projection over a ∈ [0,3; 1]:

| Node | w0 | wa | w0 + wa | rms | distance to the ellipse |
|---|---:|---:|---:|---:|---:|
| Planck, δc = 0, m = 0,60 | −0,9497 | −0,0734 | −1,023 | 0,0014 | 3,58σ |
| Ωm = 0,300, δc = 0, m = 0,90 | −0,8871 | −0,1645 | −1,052 | 0,0032 | 4,50σ |

**The structural property is confirmed:** w0 + wa ≈ −1 (a deviation of 2–5% is the price of the linear approximation, rms 0,001–0,003); no phantom: w_φ ≥ −1.

⛔ **The former table ("M = 1,50 → −0,571 / −0,429", the distances 8,2 / 7,7 / 6,8σ) is dead, for two independent reasons:**

1. **The input was taken from the wrong object.** There stood the numbers of the full w_eff (≈ −0,57 on the old background), not the w of the field. For the node m = 0,89 the canonical background gives (−0,887, −0,165), not (−0,571, −0,429).
2. **The ellipse basis is not reproducible.** By the numbers published below, the Mahalanobis for ΛCDM (−1, 0) gives Δχ² = 21,18, i.e. **4,60σ**, not the stated 3,1σ. So the "3,1σ" was measured with a different ellipse, and the "distance" column is not comparable either with ΛCDM or between rows. Incidentally, the conclusion "in the CPL metric the family is worse than ΛCDM" also falls: with this basis the family (3,58σ) is **closer** than ΛCDM (4,60σ), but both numbers are large and are not cited as a measurement.

The DESI+CMB ellipse (published numbers, ⚠️ the basis not cross-checked): w0 = −0,752 ± 0,057, wa = −0,86 ± 0,22, ρ = −0,975, the center w0+wa ≈ −1,61.

**A direct CPL fit to DESI DR2 (✅ 03.12.2026, instead of the ellipse).** (Ωm, w0, wa), A profiled, 13 components:

| Ωm | 0,29 | 0,30 | 0,32 | 0,34 | 0,36 | **0,38** | 0,40 | 0,42 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| χ² | 9,41 | 8,85 | 7,68 | 6,67 | 5,97 | **5,64** | 5,71 | 6,15 |
| w0 | −0,937 | −0,886 | −0,754 | −0,595 | −0,421 | **−0,240** | −0,054 | +0,133 |
| wa | +0,130 | −0,112 | −0,662 | −1,261 | −1,881 | **−2,508** | −3,140 | −3,776 |

The minimum 5,640 is at Ωm = 0,38 / w0 = −0,240 / wa = −2,508. Against ΛCDM (10,271): Δχ² = −4,63 for +2 parameters; the AIC is 13,64 versus 14,27 (+0,63 in favor of CPL — statistically empty). **This is a valley, not a point:** along it χ² changes by 0,3 for a shift of Ωm by 0,02. The best point lies 10,65σ away from the ellipse above — meaning that ellipse includes CMB (and/or SN), not the BAO alone.

**Conclusion:** the CPL metric is not a discriminator until the ellipse basis is cross-checked; "CPL kills the family" — ⛔ not established. Details — `Отчёты-расчётов/report_cpl.md`.

### 2.4. The structural algebra (✅ CANON, independent of the data)

| Fact | Formula |
|---|---|
| the attractor of the matter era | x* = −(2/√6)·δc·Ωc (at Ωc→1: −(2/√6)δc) |
| the dilution of DM | ρc ∝ a^(−3−2δc²) |
| w_eff on the attractor | (2/3)δc² |
| the accumulated dilution of DM by recombination | Δ_c = e^(−2,073·δc²) − 1, i.e. 2δc²·ln(a_eq/a_rec) |
| at δc = 0,1 | Δ_c ≈ −2,05% |
| the constraint from acceleration today | m/H0 ≲ 2,1 (at 2,1: w_eff = −0,27) |
| the potential normalization | √2·m²φ² ≡ ½·M²φ², M = 2^(3/4)m, m = 2^(−3/4)M ≈ 0,5946M |

⚠️ **Two different "transfers", which must not be confused.** The Δ_c row is the **accumulated change of the dilution of DM** over the matter era (a consequence of ρc ∝ a^(−3−2δc²)); it is negative and quadratic in δc: at δc = 0,1 it is −2%. The excursion transfer, which enters the CMB channel, is another quantity: ε = e^(δc·Δu) − 1, where Δu = u(a_rec) − u(1) is computed by the solver; it is **positive** and linear in δc: +1,74% at δc = 0,03, +5,53% at 0,06, ≈ +14% at 0,1 (§2.11; the exact value depends on m and on the background point — in the joint fit of §2.13 at δc = 0,1 it comes out as +14,14% versus +14,18% in the table of §2.11). Confusing these two quantities gives the wrong sign of the effect.

### 2.5. Conventions to be treated as frozen (✅)

- Step 1 was already in the canonical normalization ½m²φ²: m=1 gives −0,60 versus the canon −0,599. The anomaly is the number −0,49 from 2б-2.3, not step 1. A recomputation of the CPL table "in a unified normalization" is not needed.
- The ISW baseline: 0,6375 is the honest growing mode; 0,779 is the approximation without radiation; 0,6914 is contaminated by the decaying mode. The controls of f: 0,6927 and 0,7718 (the literature 0,6925/0,7716).
  ✅ Recomputed in §4.7: A(ΛCDM) = 0,725033, A(0,78) = 0,442005; the old anchor understates the ISW by a factor of 1,640.
- R(0) = 3,000000 — a mandatory test of every background. A violation (3,10/2,94) = an energy leak.
- **Recombination: z_rec = 1100, a_rec = 1/1100** (frozen on 03.12.2026, as in `machine.py`). The earlier runs of §2.13 ran at 1/1101: ε = 5,533% versus 5,527% — a shift of 0,006 pp, below the quoting precision. One control point was recomputed at 1100 (see §2.13) so that the convention is verified, not merely stated. Other values of a_rec are forbidden: otherwise the next computation will record a "discrepancy" where there is none.
- **The sign of the ISW contribution of the channel is undetermined.** It may act **against** ε, so all numbers with the transfer are an upper bound, not a prediction (see §7, blocker 7). The same limitation is recorded in §2.13 and §4.3.

### 2.6. The family at δc ≠ 0 (🔄 RECOMPUTED 02.12.2026 — by BAO alone the channel is not supported)

> ⚠️ **The numbers of this section are at Ωm = 0,300 (not Planck).** The specific χ² values are valid only in this configuration. But the conclusion "by BAO the channel does not pay for itself" **is not final**: at the Planck normalization the channel has a different job — it removes the tension with Planck (§2.13), and there it pays off. Here only the BAO price of the extra parameter was measured.

A grid of 4 masses × 4 δc × 2 branches = 28 nodes, 17,6 min on the phone (`grid_mdc.py`, `grid_post.py`; for dc = 0 only branch B is computed). The official DESI DR2 covariance.

| Quantity | Value |
|---|---|
| the best node | m = 0,90, δc = 0,03, branch B |
| χ²_min | **8,657** |
| ΛCDM (Ωm free) | 10,271 |
| Δχ² versus ΛCDM | **−1,614** |
| the best node at δc = 0 | m = 0,90, χ² = **8,897** |
| **the gain from turning on δc** | **−0,240 for +1 parameter** (p = 0,62) |

**The δc channel does not pay for itself.** It buys 0,24 χ² and costs 2,0 by AIC:

| model | χ² | k | AIC | BIC |
|---|---:|---:|---:|---:|
| ΛCDM (Ωm, A) | 10,271 | 2 | 14,271 | 15,401 |
| **the family δc = 0 (m, A)** | **8,897** | 2 | **12,897** | **14,027** |
| the family δc ≠ 0 (m, δc, A) | 8,657 | 3 | 14,657 | 16,352 |

By AIC and BIC the ordering is: **the family δc=0 beats ΛCDM, and δc≠0 loses to both**. That is, the only thing supported by the data is the family background without the channel.

The profile over δc (the minimum over m and branch) — flat near zero:

| δc | 0 | 0,03 | 0,06 | 0,10 |
|---|---:|---:|---:|---:|
| χ²_min | 8,897 | **8,657** | 8,678 | 9,536 |
| Δχ² | +0,240 | 0 | +0,021 | +0,879 |

**δc = 0 lies within 0,5σ of the vertex** — the data do not argue with the canon. A rough 1σ upper bound from the grid: **|δc| ≲ 0,11** (with a step of 0,03 and 4 masses this is an estimate, not a measurement).

The χ² map (Δχ² versus the best node, the minimum over branches):

| m \ δc | 0 | 0,03 | 0,06 | 0,10 |
|---|---:|---:|---:|---:|
| 0,60 | +0,703 | +0,648 | +0,832 | +1,349 |
| **0,90** | +0,240 | **0** | +0,021 | +0,886 |
| 1,20 | +1,097 | +0,504 | +0,204 | +0,879 |
| 1,60 | +6,746 | +5,266 | +4,178 | +4,090 |

m = 1,6 is excluded at any δc (+4,1 and worse).

**Branch A is cut off by the data.** On all 12 nodes with δc ≠ 0 branch A is worse than B, and the gap grows with mass: at m = 1,2, δc = 0,06 — 10,808 versus 8,862; at m = 1,6 — 18,147 versus 12,836. So the branch prior does not affect the result even at equal weights of 1/2. The phase-space measure confirms this (`branch_prior.py`): |J_A|/|J_B| = 0,98…0,92, weights 0,49–0,52. The blocker is removed by two independent methods.

**The old "bimodality" was a pair of branches.** The former modes (M = 1,18; δc = 0,05) weight 57% and (M = 0,95; δc = 0,22) weight 43% are the branches A and B of the same node, not two physical solutions. As soon as one sees that A is worse by 1–3 units of χ², the bimodality disappears: one minimum remains.

What happened to the old numbers:

| What | Old number | Status 02.12.2026 |
|---|---|---|
| the bimodality (M, δc) | (1,18; 0,05) 57% and (0,95; 0,22) 43% | ⛔ these are branches A/B; A is cut off by the data |
| MCMC, DESI+CMB | Δχ² = −2,7; w_eff(0) = −0,53 ± 0,03 | ⛔ one-way coupling; the grid gives −1,61 |
| + SN | Δχ² = −1,9; weights 48/52; the SN block +1,0 | ⚠️ not recomputed (no SN data in the files) |
| the full CMB | Δχ² = −2,1; weights 63/37; AIC +3,9 | ⚠️ the spectrum not computed; the transfer of ρc to recombination implemented on 02.12.2026 (§2.13), but that is a background, not a spectrum |
| growth | Δχ² = +7,9; weight <5%; δc = 0,05 ± 0,03 | 🔄 recomputed: δc=0 gives −0,29 by fσ8 (see §2.10) |
| the full stack | Δχ² = −0,5; AIC +3,5; lnZ −1,5 | ⛔ the base of 17,56 is invalid |
| "σ8 only upward" | a property of the mechanism | ⚠️ not tested: the σ8 of the family is 0,743 versus 0,750 |

The canonical branch values at δc = +0,1 are **recomputed, the sign label corrected** (see contradiction 9; the solver `solver.py`, R(0) = 3,000000 at all nodes):

| Node | Branch | w_eff(0) | x0 | Old (was at the label δc = −0,1) |
|---|---|---:|---:|---:|
| m=1,5; δc=0,1 | B | **−0,4397** | −0,8836 | −0,5153 |
| m=1,5; δc=0,1 | A | **−0,5086** | +0,7577 | −0,4327 |
| m=2,0; δc=0,1 | B | **−0,2688** | −1,1373 | −0,3563 |
| m=2,0; δc=0,1 | A | **−0,3482** | +1,0273 | −0,2610 |

**The ordering of the branches by magnitude is inverted:** earlier B was below A, now above. The old −0,48 and −0,30 — ⛔ an artifact of the one-way coupling (R_int(0) = 3,10/2,94).

### 2.7. ⛔ FORBIDDEN (for history only)

- The whole table 3.1б: m = 1…4, w0/wa, distances, ISW/ΛCDM, χ²_RSD, Δχ² (−5,1…+18,2).
- ISW/ΛCDM = 2,1–4,5 (normalized to 0,78 — the approximation without radiation).
  ✅ The baseline recomputed in §4.7: 0,78 is an artifact, the honest mode is 0,6375;
  the old numbers rescale into 1,28–2,74. The family ISW is machine 11.
- χ²_RSD, Δχ² = 1,6…24,9, a suppression of σ8 by 8–18%, a bound m/H0 ≤ 3.
- "The best variant within 0,15 of DESI".
- "The transfer of +16%", Δφ_rec ≈ 1,5 M_Pl.
- The wording "CMB untouched".

### 2.8. The arithmetic of the protocol (✅ verified independently)

| Claim | Check |
|---|---|
| "+1,5σ BAO" | Δχ² = 3,4 at 1 dof → 1,51σ one-sided ✔ |
| "growth ~3σ" | Δχ² = 7,9 at 1 dof → 2,58σ (not 3) |
| δc = 0,05 ± 0,03 | 1,67σ from zero |
| lnZ = −2,2 | BF(family/ΛCDM) = 0,111 → ΛCDM ahead 9:1 |
| lnZ = −1,5 | BF = 0,223 → ΛCDM ahead 4,5:1 |
| AIC +3,9 / +4,1 / +3,5 | at k=2 it must be +1,9 / +2,1 / +3,5 ✘ (an error of +2 in two rows) |

### 2.9. The machine-time budget (measured on this phone)

8 ARM cores, Radau on a stiff system; ρc spans 15 orders of magnitude, so the step is fractional. The numbers below are not estimates but measurements.

| What | Nodes | Time |
|---|---:|---|
| one node, δc = 0 | 1 | 8–20 s |
| one node, δc ≠ 0 | 1 | 19–36 s |
| the acceptance battery `--selftest` | 28 | 11 min |
| the grid for the fit of 9 m × 5 δc × 2 branches | 90 | ~40 min |
| the dense grid of 41 m × 11 δc × 2 branches | 902 | ~6,5 h |

**The main consequence:** a direct MCMC on the background solver is impossible. 10⁵ likelihood calls × 25 s = 29 days. A surrogate is needed: compute E(a) on the grid once (a night), interpolate by a spline, and run MCMC on it — there a single call becomes microsecond-scale. This must be built into module 8, otherwise it will "hang" not on physics but on arithmetic.

**Measurement 02.12.2026:** a grid of 4 m × 4 δc × 2 branches = 28 nodes, 17,6 min (an average of 38 s/node on a loaded machine). Extrapolation to 90 nodes — ~57 min, to 902 — ~9,5 h.

*Note 03.12.2026: the rows of the table above are estimates before the measurement (≈25 s/node on a free machine); the current numbers are in the measurement below (38 s/node under load). Plan grids by the measurement.*

**Measurement 02.12.2026, the joint fit (§2.13):** one evaluation of the system (node + χ²) — 25–30 s on a free machine and **~50 s under load**; one Newton step costs 3 evaluations. So a root — 3 steps ≈ 7–8 min, and the control check at δc = 0 (mandatory) — about the same again. Plan the joint fit as "10 min per node", not "2 min".

### 2.10. The growth of structure fσ8 (✅ RECOMPUTED 02.12.2026)

> ⚠️ **Computed at Ωm = 0,300 (not Planck), m = 0,90.** At the Planck normalization the vertex moves to m = 0,60 and Δχ² must be recomputed; the direction ("not worse than ΛCDM") does not depend on the normalization, the magnitude does.

A BAO-independent observable of the same model. Data: Sagredo, Silva Lafaurie & Sapone 2018 (arXiv:1808.05660), Table 2 — **22 points**, z = 0,02…1,94; the covariance blocks of WiggleZ (3 points) and SDSS-IV (4 points) included, the diagonal cross-checked against the tabular σ (`fsigma8_data.py`).

The GR growth equation (for δc = 0 the channel does not enter the equations of motion):

    δ'' + (2 + dlnH/dN) δ' − 1,5 Ωm(a) δ = 0,   Ωm(a) = Ωm0 a⁻³ / E²(a)

σ8,0 enters linearly and is fitted analytically; the prediction is divided by the reference-cosmology correction `fac(z) = [H d_A]/[H d_A]_ref` (eq. 29 of the paper).

| Model | χ²(fσ8), dof 21 | σ8,0 |
|---|---:|---:|
| ΛCDM, Ωm = 0,2975 | 13,717 | 0,7535 |
| ΛCDM, Ωm = 0,300 | 13,719 | 0,7501 |
| the family δc = 0, m = 0,90 | **13,431** | **0,7425** |
| Δχ² of the family | **−0,288** | |

**The correction `fac` is not cosmetics.** Without it ΛCDM gives 13,132 and σ8 = 0,765: a difference of 0,585 in χ². That is exactly the scale on which "−1,37 versus −3,4" is discussed, so `fac` is mandatory and the reference cosmology must be the same for all models.

**The pulls of the family without structure** (−1,56…+1,51): the model does not heal any point but traces the curve slightly differently. At δc = 0 the δc channel does not enter the growth at all, so this is a test of the background, not of the coupling.

**A caveat about the data:** the three points at z = 0,02 (0,428 ± 0,047; 0,398 ± 0,065; 0,314 ± 0,048) disagree with each other at 1,7σ — different surveys, different reference cosmologies. This is a permanent additive term in χ² that no model removes; the absolute 13,7 must not be read as "good/bad", only differences.

**The sum of the two observables** (the same number of parameters: Ωm is fixed for the family, free for ΛCDM):

| | BAO | fσ8 | total |
|---|---:|---:|---:|
| ΛCDM | 10,271 | 13,719 | 23,990 |
| the family δc = 0, m = 0,90 | 8,897 | 13,431 | **22,328** |
| Δχ² | −1,374 | −0,288 | **−1,662** (≈1,3σ) |

Both observables favor the family; the direction is consistent, but the magnitude is 1,3σ. This is still a trend, not a signal.

⚠️ **Read only differences, not absolutes.** χ²(fσ8) = 13,43 is **not** "good": the three points at z = 0,02 give a permanent floor of ~1,7σ that no model removes. Comparing 13,43 with 13,72 is fine; reading 13,43 as a quality score is not. Otherwise a future reader will decide the model "agrees with the growth", whereas it is merely "not worse than ΛCDM on data with a known defect".

### 2.11. The CMB channel: the transfer of ρc to recombination (⚠️ FIRST PASS, 02.12.2026)

The formula from the log (§2a, verified by two independent paths):

    Δρc/ρc = e^{δc·(φ_rec − φ_0)/M_Pl} − 1 ≡ ε

`(φ_rec − φ_0)/M_Pl = u(a_rec) − u(1)` — the same `u` that stands in the potential `m²u²/6`, so it is computed from the solver without extra integration (`cmb_transfer.py`).

| m | δc | branch | Δφ/M_Pl | ε |
|---:|---:|---|---:|---:|
| 0,9 | 0 | B | +0,266 | 0 |
| 0,6 | 0,03 | B | +0,490 | +1,48% |
| **0,9** | **0,03** | **B** | **+0,580** | **+1,75%** |
| 1,2 | 0,03 | B | +0,673 | +2,04% |
| 0,6 | 0,03 | A | +0,138 | +0,41% |
| 0,9 | 0,03 | A | +0,047 | +0,14% |
| 1,2 | 0,03 | A | −0,048 | −0,14% |
| 0,9 | 0,06 | B | +0,896 | +5,52% |
| 0,9 | 0,06 | A | +0,362 | +2,19% |
| 0,9 | 0,10 | B | +1,326 | +14,18% |
| 0,9 | 0,10 | A | +0,789 | +8,21% |

It agrees with the log (at δc = 0,1 it was ~10–16%; here 14,2%). The physics: the coupling **doubles the crawl** (0,27 → 0,58 at δc = 0,03); branch A at small δc is nearly frozen (the field turns around and returns), so ε there is ~0.

#### A found problem: the background is not normalized to Planck

With the `h` inferred from the BAO fit (A = c/(H₀r_d) = 30,041, r_d = 147,09 Mpc → h = 0,6785):

| | ω_c | ω_b |
|---|---:|---:|
| the model (Ωb = 0,05, Ωm = 0,300) | 0,11503 | 0,02302 |
| Planck 2018 | 0,1200 ± 0,0012 | 0,02237 ± 0,00015 |
| the discrepancy | **−4,1σ** | **+4,3σ** |

The `ω_b/ω_c` of the model is 0,2001 versus the Planckian 0,1864 — **+7,3% baryons per unit of DM**. The background was tuned to BAO, not to Planck, and this must be fixed before any CMB computation. It has nothing to do with the δc coupling: baryons are not coupled.

#### ⛔ The table "the required Ωc(0)" is moved to §10.1 — but the direction of the effect survived

In the first pass there stood here a table "the required Ωc(0) at fixed h = 0,6785", on whose basis it was written "the channel may remove the BAO↔Planck tension". **The table is wrong by method**: h is not a free quantity; at the Planck normalization both h and Ωm are functions of m, while the table turned Ωc at a frozen h — i.e. it probed a direction that does not exist in the parameter space of the model. It is moved to history (§10.1) with the status ⛔.

**But the conclusion itself returned from a correct computation.** At δc = 0 (no transfer) the channel does not remove the tension — Ωm = 0,3165, BAO worse (§2.12). But at δc = 0,06 the joint fit of §4.3 gives Ωm = 0,3002, χ² = 8,700 and satisfaction of the Planckian condition at recombination (§2.13). So the table guessed the sign without having the right to claim it — and it was the fit, not the table, that confirmed it.

#### The precision caveat about ε

ε is computed from the difference φ_rec − φ_0 of the **background**. This is an upper estimate: for a real CMB one also needs the modified growth of perturbations and the ISW contribution of the channel, which are absent here. The order of magnitude is right (it agrees with the log), but this is not a ready prediction for Planck.

**The main point:** the only live application of the δc channel is precisely the CMB, not BAO. By BAO it does not pay for the extra parameter (§2.6). So if the channel is to be tested, it is here, and only by the joint fit.

### 2.12. The renormalization of the background to Planck — the result of step 1 (02.12.2026)

Executed per the protocol of §4.1, written down in advance. `background_planck.py`, `background_planck_scan.py`. The fixed point: Ωb/Ωc = 0,1864 (Planck), Ωb = 0,157126·Ωm, Ωc = 0,842874·Ωm, Ωφ(0) = 1 − Ωm − Ωr; one solves for Ωm with ω_c = Ωc·h² = 0,1200, where h = c/(A·r_d), r_d = 147,09 Mpc.

#### The machine control passed

| | Ωm | h | ω_c | χ²_BAO |
|---|---:|---:|---:|---:|
| ΛCDM, a free BAO fit | 0,2975 | 0,6903 | 0,11949 | 10,2710 |
| **ΛCDM, the fixed point** | **0,2999** | **0,6890** | **0,12000** | **10,3484** |
| the Planck price for ΛCDM | | | | **+0,077** |

One expected Ωm ≈ 0,299, h ≈ 0,690, a price of ~0 — it matched. So the machine is right, and the large price of the family will be its own property, not a general problem of the method.

⚠️ In the row "a free BAO fit" the ω_c = 0,11949 was obtained by **dividing** ω_m by the Planckian ratio (ω_c = ω_m/1,1864). The BAO fit itself does not determine the split of ω_m into baryons and DM (verified: χ² does not change under a shift of Ωb by 0,03%, because both scale as a⁻³). At Ωb = 0,05 it would be ω_c = 0,11793. The row shows that the free fit by itself gives an ω_c 0,4σ from the Planckian one — but this statement holds **at the chosen split**, not a measurement of ω_c.

⚠️ **On the precision of quoting.** Near Ωm = 0,3165 the slope dχ²/dΩm ≈ 306 (verified: 10,5818 / 10,5956 / 10,6125 at Ωm = 0,316500 / 0,316545 / 0,316600). The fourth digit of Ωm is worth **0,014 χ²**, i.e. more than the last digit in the tables. Therefore Ωm = 0,3165 and χ² = 10,596 are inconsistent at 0,01: χ² = 10,596 corresponds to Ωm = 0,31655. In the tables below Ωm is given to 4 digits, χ² to 3; the last digit of χ² must not be treated as significant. This is not a computation error but a different precision of the two quantities.

#### The intermediate point m = 0,9: the sign flips

| | Ωm | h | χ²_BAO | the Planck price |
|---|---:|---:|---:|---:|
| ΛCDM | 0,2999 | 0,6890 | **10,348** | +0,077 |
| the family δc = 0, m = 0,9 | 0,3165 | 0,6706 | **10,596** | **+1,70** |

| | the BAO fit at Ωm = 0,300 | at the Planck normalization |
|---|---:|---:|
| ΛCDM | 10,271 | 10,348 |
| the family m = 0,9 | 8,897 | 10,596 |
| **Δχ²** | **−1,374** | **+0,247** |

**The mechanism.** To fit BAO, the family needs h ≈ 0,6785. To hit the Planckian ω_c, one needs h ≈ 0,689. It cannot do both at once: the family drifts to Ωm = 0,3165 (above the ΛCDM 0,2999), there h falls to 0,6706, and the BAO fit worsens by 1,7.

⚠️ This is **not** the final conclusion: m = 0,9 is not the profile vertex at the Planck normalization. The full scan (below) puts the vertex at m = 0,60, where the sign is opposite. The row is needed as a control of the mechanism, not as a verdict.

⚠️ **A methodological error of the first run (fixed).** The mass profile was computed at a single Ωm = 0,3165, found for m = 0,9, and gave "m = 1,2 → 9,110", i.e. "the family beats ΛCDM". **This number is invalid:** h depends on m (0,6760 / 0,6706 / 0,6631 at m = 0,6 / 0,9 / 1,2), so each mass has its own fixed point. With an honest computation m = 1,2 gives **13,015** — 3,9 worse than ΛCDM, not 1,2 better. The difference between "9,110" and "13,015" is exactly the price paid for a wrongly frozen quantity.

#### The mass profile at the Planck normalization (each m has its own point)

| m | Ωm | h | χ² | Δχ² versus ΛCDM(Planck) |
|---:|---:|---:|---:|---:|
| 0,20 | — | — | **no bracket** | — |
| 0,25 | 0,3013 | 0,6873 | 10,278 | −0,070 |
| 0,30 | 0,3019 | 0,6867 | 10,234 | −0,115 |
| 0,35 | 0,3026 | 0,6859 | 10,187 | −0,161 |
| 0,40 | 0,3034 | 0,6851 | 10,141 | −0,207 |
| 0,50 | 0,3052 | 0,6830 | 10,065 | −0,284 |
| **0,60** | **0,3075** | **0,6805** | **10,035** | **−0,313** |
| 0,70 | 0,3101 | 0,6776 | 10,087 | −0,261 |
| 0,80 | 0,3131 | 0,6743 | 10,260 | −0,088 |
| 0,90 | 0,3165 | 0,6706 | 10,596 | +0,247 |
| 1,05 | 0,3223 | 0,6646 | 11,499 | +1,151 |
| 1,20 | 0,3289 | 0,6579 | 13,015 | +2,667 |
| 1,35 | 0,3362 | 0,6507 | 15,291 | +4,943 |
| 1,50 | 0,3442 | 0,6431 | 18,466 | +8,117 |

The minimum is **internal, at m = 0,60**: χ² = 10,035 versus 10,348 for ΛCDM.

#### The lower bound in mass (protocol §4.2 executed)

| m | 0,20 | 0,25 | 0,30 | 0,35 | 0,40 |
|---|---:|---:|---:|---:|---:|
| χ² | no bracket | 10,278 | 10,234 | 10,187 | 10,141 |

χ² **grows monotonically** when moving down, toward the analytic limit χ²(m → 0) = χ²_ΛCDM = 10,348. This is criterion (b) of §4.2: the trend is unambiguous, the extrapolation lands in the known limit. **The solver wall at m = 0,20 is not a property of the data, and a second bracket is not needed.** The minimum is internal.

Separately: the expectation that at the Planck normalization the wall would come earlier was not confirmed — it is in the same place, between 0,20 and 0,25.

#### The outcome of step 1

| | Ωm=0,300 (not Planck) | the Planck normalization |
|---|---:|---:|
| χ²_min of the family | 8,897 (m = 0,90) | **10,035 (m = 0,60)** |
| χ² ΛCDM | 10,271 | 10,348 |
| **Δχ²** | **−1,374** (1,17σ) | **−0,313** (0,56σ) |
| the vertex | m = 0,90 | m = 0,60 |
| AIC (ΛCDM / family) | — | 12,35 / **14,03** |
| BIC (ΛCDM / family) | — | 12,91 / **15,16** |

**The advantage shrank 4,4-fold and became statistically empty.** 0,56σ for one extra parameter: by AIC ΛCDM wins by 1,69, by BIC by 2,25.

**The vertex moved by 33%** (0,90 → 0,60). This is not a refinement but a sign that the mass is not determined: Δχ² < 1 over the whole interval m ∈ [0,4; 0,9], and the profile is flat (from 0,40 to 0,70 χ² changes by 0,1).

**Conclusion.** The family background, at a Planck-consistent normalization, is **not better than ΛCDM**: −0,31 χ² for +1 parameter is a draw with a tilt toward ΛCDM. The −1,374 was bought by a normalization that Planck does not allow: the family needs h ≈ 0,6785 for BAO, while Planck requires h ≈ 0,689, and they can be reconciled only by pushing Ωm up, where the BAO fit worsens.

**This is variant B, the lower bound.** Here ω_c is compared **today** and there is no transfer. If one compares at recombination (variant А), the tension is removed by the channel itself: §2.13. So the table "the outcome of step 1" must not be quoted as a property of the model — it is a property of the model **without the channel**.

### 2.13. The joint fit BAO + Planck with the transfer ε (02.12.2026) — the channel returns the model to the game

Executed per the protocol of §4.3. `joint_cmb.py`. Planck measures ω_c **at recombination**, so ω_c(0)·(1 + ε) = 0,1200, while baryons are not transferred: ω_b(0) = 0,02237. A system of two equations in (Ωm, h); ε is recomputed from the node at every step.

**The control passed exactly:** at δc = 0, §2.12 is reproduced — Ωm = 0,3165, h = 0,6706, χ² = 10,5957.

| δc | ε | Ωm | h | ω_c(0) | χ²_BAO | Δχ² versus ΛCDM (10,348) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0,3165 | 0,6706 | 0,12000 | 10,596 | +0,247 |
| 0,03 | +1,74% | 0,3124 | 0,6702 | 0,11794 | 10,171 | −0,178 |
| 0,045 | +3,37% | 0,3072 | 0,6713 | 0,11609 | 9,374 | −0,974 |
| **0,06** | **+5,53%** | **0,3002** | **0,6733** | **0,11371** | **8,700** | **−1,648** |
| 0,10 | +14,14% | 0,2739 | 0,6822 | 0,10513 | 12,940 | +2,592 |

δc = 0,045 was added by a refinement run and **is not between 0,03 and 0,06 in quality**: 10,171 → 9,374 → 8,700 — the descent is monotonic, i.e. the minimum is not at 0,045 but closer to 0,06. On the other hand, 0,10 is already worse by 4,2, so the vertex is narrow: δc* ≈ 0,06, and the bounds 0,045…0,10 bracket it.

**The channel does exactly what a renaming could not:** at δc = 0,06 it simultaneously
(a) satisfies Planck in ω_c **at recombination**,
(b) returns Ωm to 0,3002 — i.e. **to the BAO optimum of 0,2975** (a deviation of +0,0027),
(c) preserves the BAO gain: χ² = 8,700 versus 10,348 for ΛCDM.

So the 4σ tension of the background (§2.12) **does not necessarily have to be healed by renormalization**: the channel heals it, and then the old normalization Ωm ≈ 0,300 turns out not to be an error but a consequence of δc ≠ 0. This is the first result of the day **in favor** of the model.

#### The price: two extra parameters

| model | k | χ² | AIC |
|---|---:|---:|---:|
| ΛCDM (Ωm fixed by ω_c, A free) | 1 | 10,348 | **12,35** |
| the family δc = 0 (m, A) | 2 | 10,035 | 14,03 |
| **the family δc = 0,06 (m, δc, A)** | 3 | **8,700** | 14,70 |

By AIC the channel **does not pay for itself**: +0,67 versus the family without the channel and +2,35 versus ΛCDM. By BIC it is worse (a penalty of ln 13 = 2,56 per parameter). So the precise wording is:

> The channel removes the tension with Planck and restores the BAO gain, but it does so at the price of two parameters, so AIC/BIC still prefer the simpler models. The model **stops being excluded** (it was 4σ) but **does not become preferred**.

This differs strongly both from "confirmed" and from yesterday's "not confirmed".

#### The mass dependence: the profile recomputed on 05.12.2026

The full profile of §4.4 was rerun over the grid m = {0,60; 0,75; 0,90} × δc = {0; 0,045; 0,060; 0,075}, branch B, variant A, `a_rec=1/1100`. `report_profile_m_dc_20261205.md` contains the command, the inputs, the control, the log and the full table. All 12 points converged; the ΛCDM control reproduced.

| m | δc* | ε | Ωm | h | ωc(0) | χ² | Δχ² versus ΛCDM (10,348) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,60 | 0,045 | +2,97% | 0,2982 | 0,6825 | 0,11654 | 9,259 | −1,090 |
| 0,75 | 0,060 | +5,26% | 0,2953 | 0,6795 | 0,11401 | 8,860 | −1,489 |
| **0,90** | **0,060** | **+5,53%** | **0,3002** | **0,6733** | **0,11371** | **8,700** | **−1,648** |

**Conclusion:** the minima decrease with mass, but this is a weak trend, not a determination of a preferred mass. The minimum at m = 0,90 lies on the upper edge of the tested grid. The minimum at m = 0,60 equals 9,259: it does not reach the refutation threshold of ≤8,80 and is slightly above the softening interval up to 9,20. However, the confirmation criterion fails over the whole range of δc: at δc = 0,045 the point m = 0,60 beats m = 0,90 by 0,116, and the minima of m = 0,75 and 0,90 differ by only 0,160. So the profile does not confirm a robust preference for the heavy mass and does not refute it; m and δc remain degenerate. This is a discrete map, not a posterior and not a search for the global minimum beyond the grid.

**A historical record before the run of 05.12.2026.** Before the full report appeared, the profile was marked as unverified; `grid_report.md` describes a different configuration, and `report_joint_cmb.md` confirms only individual points. The previous table and interpretations are kept below as an archive for the provenance of claims; the operative conclusion is given above and in §4.4.

#### The archived table of the former profile (kept for history)

The full profile — §4.4 (three masses × four δc). The minima over δc recorded earlier:

| m | δc* | ε | Ωm | h | ω_c(0) | χ² | Δχ² versus ΛCDM (10,348) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,60 | 0,045 | +2,97% | 0,2982 | 0,6825 | 0,11654 | 9,259 | −1,090 |
| 0,75 | 0,060 | +5,26% | 0,2953 | 0,6795 | 0,11401 | 8,860 | −1,489 |
| **0,90** | **0,060** | **+5,53%** | **0,3002** | **0,6733** | **0,11371** | **8,700** | **−1,648** |

**An archived interpretation, not the current result.** Without the channel the vertex was recorded on the light field (m = 0,60, χ² = 10,035), and m = 0,90 was losing 0,56 (§2.12). **With the channel the opposite**: m = 0,90 is better by 0,56–0,72 depending on whether δc is optimized.

The reason is visible in ε: at m = 0,6 the transfer is only 2,97% at its own optimum δc = 0,045 (and 4,98% at 0,06); at m = 0,9 it is 5,53%, because Δu grows with the mass. **m and δc are degenerate:** a light field needs a smaller δc. Therefore δc = 0,06 is the optimum at m = 0,90, not a joint constraint; the honest wording is δc = 0,045…0,06 depending on m (§4.4).

The former estimate "at δc ≈ 0,045 for m = 0,6, Ωm will approach 0,297" was confirmed (0,2982, a deviation of +0,0007), but the gain grew to 1,09 instead of staying below 0,93 — i.e. the direction was guessed, the magnitude was not. One more reason not to quote estimates without a run.

**The former practical conclusion (not confirmed):** the channel is not "yet another correction"; it changes which field is preferred. This is the second place in a day where δc ≠ 0 reverses a conclusion obtained at δc = 0 (the first was the very normalization of the background).

#### A cross-check

The grid of §2.6 at Ωm = 0,300 gave for (m = 0,9, δc = 0,06) χ² = 8,678. Here at Ωm = 0,3002 it is 8,700. The discrepancy of 0,02 is explained by two things: a shift of Ωm by 2·10⁻⁴ (the slope is ~60–100) and the fact that at δc ≠ 0 the coupling is proportional to **ρc**, while the split of Ωm into baryons and DM here is different (ω_b fixed, Ωb = 0,04935 instead of 0,05). For δc = 0 the split does not matter at all (verified: χ² agrees to 10⁻⁶).

#### Caveats without which the number must not be read

- **Variant A is an upper bound.** ε is computed from the background; the modified growth of perturbations and the ISW contribution of the channel are not included. A real CMB spectrum was not computed.
- **δc is fitted, not predicted.** The channel gives the shape ε(δc), but the amplitude is set by a free δc. So this is a consistency check, not a prediction.
- **The same bin.** The gain still sits in LRG2 at z = 0,706; in the bins z = 0,934 and Lyα the family loses (§2.3).
- **The profile is discrete:** in §4.4, δc = 0,045/0,060/0,075 were tested with a step of 0,015; the continuous minimum is not localized. For m = 0,90 the minimum is also not localized, since this is the upper edge of the tested grid.

---

### 2.13-bis. The prediction of the family CMB spectrum (pre-registration, 06.12.2026)

Status: a qualitative prediction recorded **before** the family run; the numerical profile of `ΔC_l` is appended after the pilot on `kconv64`. The family Boltzmann channel in `cmb11b.py` is not yet implemented; the prediction refers to the model after its implementation; the "μ-toy" is a separate hypothesis. Frozen snapshot of the text:
`Отчёты-расчётов/prediction_family_cmb_20261206.md`,
md5 `0063e6361437a1305a24fd33b4930da6`.

1. **ISW, `l ≲ 30`.** We expect the family TT below the δc = 0 control:
   `μ > 1` strengthens clustering, the potentials decay more slowly, the late ISW contribution weakens. ⚠️ **09.12.2026: the coupling sign is
   closed** (`β = +δc`, §4.8), but 11a cannot test it: its QS diagnostic
   is built from `D(a)` and is even in `β`. The measured curve is +2,3%
   at `l ≈ 1`, +2,0% at `l = 2`, +1,2% at `l = 4`, ≈0 at `l ≈ 8`,
   −1,2% at `l = 15`, −2,3% at `l = 30`, −4,1% at `l ≳ 500`; it is the
   growth part, not the full ISW. Therefore 11a does not decide the
   sign in the zone `l ≲ 30`; the prediction remains ⚠️, the verdict is
   only the full 11b. This is a check of sign and coherence, not of
   per-pixel significance: at `l ≲ 30` the cosmic variance is large.
2. **The peaks, `l ≈ 200–1000`.** We expect a smooth, not patchy change of the relative peak amplitudes (against the δc = 0 control) of order
   `Δμ = 2δc²Ωc/Ωm ≈ 0,6%` at `δc = 0,06`; without sharp alternating-sign oscillations. If the family background includes the transfer of `ρc`
   (`ε = +5,5%` at `δc = 0,06`), a shift of the peak positions is also allowed; the pilot must separate the contributions of `ε` and `μ`.
3. **`l > 1000`.** The zone is closed to interpretation until the residual drift of `+0,8%` at `l = 1200–1400` is resolved. Any agreement there does not count as a signal.
4. **The signal criterion.** Only a systematic deviation in zones 1–2, consistent between TT, TE and EE, counts as a signal
   (TE/EE — after step 3 of §4.9). A win in unpredicted bins does not count as a signal.

**Caveats, recorded together with the prediction.**
- The `μ` of 11a is the force felt by dark matter; for the CMB one needs the contribution of the field to the metric, not a ready-made `μ` substitution. So the "μ-toy" cannot be considered a test of this prediction.
- `Δμ ≈ 0,6%` is an order of magnitude; the response coefficient of `C_l` is unknown and is checked by the pilot.
  ⚠️ **09.12.2026:** `0.6%` is `μ − 1` (the growth enhancement), not a measured `C_l` residual; the `C_l` response coefficient is unknown (see §2.13-bis) and is checked by the run. Do not quote 0.6% as the expected `C_l` residual.
- The transfer of `ρc` changes the background, so the δc = 0 control and the family run may have different `S(η)`; that is part of the signal, not an error.
- The residual drift of `+0,8%` at `l = 1200–1400` is probably numerical (the `z_tc` test); zone 3 will open after its resolution, not at will.

**After the pre-registration (06.12.2026, 21:00).** The `z_tc` test at the exact point `k = 0,0999417` produced a signature: `z_tc = 20000` lowers the smoothed `Θ_l²` by about 1% in the broad band `l = 300–1200` (1,04% at 1300, 1,36% at 1400), which agrees with the `+0,8%` drift in sign and order but is not a confirmation: `C_l` is an integral over `k`. Item 3 unchanged: the zone is closed until the run with `z_tc = 20000`; the numerical profile of `ΔC_l` — after the pilot; the comparison criterion — 1.53.

**Addendum 11.12.2026, 07:30 MSK; r3 — 11:15 MSK; control stop —
12:05 MSK (the control numbers were not opened).**
The r2 control `family_dc000_k03_20261211` (run 48711712876, 2267 points,
background `family_m09_dc000`) is rejected by the pole. In `metric_fam`
the denominator is `2(k² − 3H_conf²x²)`, `H_conf = aH_phys`, so
`k_pole = √3·H_conf·|x|`: for r2 it runs `7,65·10⁻¹⁵ → 0,3444` (code
units) and crosses the low block `k/H₀ < 0,3444` — 51 rows,
`k < 7,91·10⁻⁵` Mpc⁻¹, not the whole grid; `C_l` is `4,2·10⁵³` at
`l = 2`. This violates M4 of r2 — a stop, not a signal. Correction to the
earlier "whole grid" wording: the early values were taken with `H_phys`
and were too large by `1/a`; the verdict is unchanged, the low rows
dominate `l = 2` (report `report_control_dc000_failure_20261211.md`, §6).

The r3 control `family_dcpert0_k03_20261211` (family background, `dc = 0`
in the perturbations) is rejected by the sanity points: point 64
(`k = 1,395·10⁻⁴`) gives `max|TH| = 6,87·10³¹` at `l = 2` with `LSODA`
and `Radau` bit for bit — inconsistent linearisation (background solved
with `dc = 0,06`, perturbations with `dc = 0`), a zero mode grows. The r4
control (a `dc = 0` background with `x(a_start) ≠ 0`) is also rejected:
without the coupling `x` decays as `a⁻¹`, and the pole
`√3·H_conf·|x|` falls as `a⁻²`, sweeping the low block from above.
**Criterion 4 is structurally blocked** until the pole is regularised or
the gauge is changed; T1–T6 were not computed and the thresholds did not
move. Report:
`Отчёты-расчётов/report_control_dcpert0_failure_20261211.md`.

**Definition of the `δc = 0` control (11.12.2026; refined).** In this
model the limit `δc → 0` is not "the same theory with the coupling term
switched off" and not a branch replacement in one sector. Without the
coupling `x` is not held up: in the radiation era it decays as `a⁻¹`
(⚠️ diagnostic: `x(10⁻⁶) = −1,067·10⁻⁴`, `x(10⁻³) = −5,1·10⁻⁸`), so the
field dies out, and the limit is an asymptotic with `x → 0`, not a
neighbouring branch with the same `x(a)`. Consistency is **necessary but
not sufficient**: r2 (a full run) and r4 (by construction) are consistent,
but r2 is rejected by the pole sweep in `C_l` and r4 by the same sweep at
the background level before the perturbation run. The control must be a
**consistent and regular limit**: background and perturbations solved with
the same `δc`, and the limit must admit a regular representation. r3
(family background, `δc = 0` only in the perturbations) violated
consistency from above; r4 (a `δc = 0` background with `x(a_start) ≠ 0`)
is consistent by construction but irregular already at the background
level: the decay of `x` drags the pole. The pole crossing itself is
not fatal — the family crosses it in 71 rows (⚠️) and remains healthy;
what is fatal is inconsistent sectors or an irregular representation,
not the passage through the denominator. Regularity is checked at **all**
crossing points, not at a single sanity point. The window is fixed at
`ΔN = 1` around every root of `D(a) = k² − 3H_conf²x² = 0`; the initial
transient is not excluded by a label — it simply does not fall inside the
window. Pilot of 11.12.2026 (6 family rows, ⚠️): the window residuals
span `2,6·10⁻⁶…6,2·10⁻³`; the `10⁻³` residual threshold **fails** at
`k/H0 = 1,0` (`6,2·10⁻³`), while `C_l` there agrees with the algebraic
reference to `1,2·10⁻⁴`. The residual is therefore a diagnostic, not a
threshold. The proposed regularity criterion (pre-registration) is the
relative agreement of `C_l` with the algebraic reference on every
crossing row (`≤10⁻³`); where the algebraic reference is singular (the
control), it is the stability of `C_l` under tolerance/window refinement.
The full 71-row run is **done** (✅ 1.99): the true algebra is computed
on 68 rows (`87–89` — `done = False`); `TH` median `9.7·10⁻⁵`, maximum
`9.8·10⁻²` (idx37, `l = 2`), `EH` — `9.3·10⁻⁵` / `3.0·10⁻²`; row-wise
`TH/EH` — 62 A, 3 B, 3 C. The pre-registration verdict is the full `C_l`:
`2.65·10⁻⁴` (TT), `3.97·10⁻⁴` (EE), `6.61·10⁻⁴` (TE), `l > 10` —
`≤3.3·10⁻¹⁰`; row-wise `C_l` — 68/68 A. Against the canonical `LSODA`
checkpoint — two C rows (`61`, `81`), fully explained by the checkpoint
drift, not the family. Both tables are in 1.99 and
`Отчёты-расчётов/sverka_etalonov_20261212.md`; Erratum 2 —
`Отчёты-расчётов/zamorozka_vetvi_71_20261212.md`. In the current gauge the
consistent `δc = 0` limit has **no regular representation found**; this
is a statement about the gauge, not a proof that the physical limit does
not exist. Without regularisation or a gauge change the control is not
computed. The definition extends to an **ε-control**: it lives on the
same `δc = 0` trajectory and inherits the same requirements; an
ε-control with finite `ε` is a family member, not a control, and only
`ε → 0` tests the limit. A separate attempt to introduce it by the old
logic is closed by this rule in advance.

Frozen snapshot:
`Отчёты-расчётов/prediction_family_cmb_20261211_addendum_r3.md`,
md5 `93ee3f312290dd89df0a5b83074ba47b`; r1/r2 remain history. The file of
06.12 (`0063e636…`) is not touched. r2 corrects T2 (the plateau, not all
`l ≲ 30`), T3 (this is P1, not the μ-toy) and T5 (a minimum/sign change,
not an exact zero); r3 corrected the control definition and M4/M5, and
left T1–T6 unchanged, but the r3 control itself was rejected before the
numbers.

The canon version is 1.97: the pre-registration is closed, criterion 4 is
closed with a negative result, and the family branch is frozen on 71 rows
(§1.97).

Labels: **M** — machine (violation = bug/stop), **T** — theoretical
(violation = the theory loses), **Σ** — long knowledge. This is not the
global legend ✅/⚠️/⛔.

**Assessment of the six submitted.**
- **M1** — an invariant already passed, not a prediction: regression (a),
  `δc = 0` on 64 `kconv64`, `max|Δ| = 0`, level A (09.12.2026,
  §1.92); cross-platform — the §1.76 thresholds (`TH` rms ≤ `1,3·10⁻⁷`,
  `C_l` rms ≤ `4,6·10⁻⁷`). The error: it compares the `δc = 0` reference
  on `kconv64`, not the family spectrum of 2267; bitwise equality holds
  only on one platform.
- **M2** — this is P4. The error: the tolerance is not "of the tail" but
  ≤5% of the full `μ − 1` at `k = 0,15`; the comparison is with the
  ε-control at `δc = 0,06`. A zero on the peaks at `m = 30` is a bug,
  the response is 82/91/97/99%.
- **M3** — this is P1/P6. The error: `m = 30` in the ISW zone is a
  **null** control, not a 1–9% response; 1–9% is the residual of
  `m = 30` at `l = 10–30` (0,07% at `l = 2`, 9,3% at `l = 30` of the
  full `μ − 1`), not the family response.
- **T1** — P2 plus something new: the uniformity of the shift of the
  first/third peaks and of the TE zeros, ±0,05% between them. The
  absolute P2 is not "the theory loses" directly: at
  `|α − 0,31%| > 0,05%` one first looks for an error of the
  ε-procedure/channel. On the current `D_l` the threshold is
  unreachable (`α` from −0,27% to 0,00%, jitter 0,12–0,16% rms); the
  check is on the family/control ratio, otherwise "not measured".
- **T2** — a bet, not a conclusion: `β = +δc` closes the sign of the
  coupling, but the sign of the full ISW is not determined (§2.13,
  §4.3); the QS curve is even in `β` and does not include the field in
  the metric. The bet: in the plateau `l = 10–30` the family is below
  the control; the plateau, not all `l ≲ 30`: the QS curve is positive
  at `l = 2–5`, and the full sign at `l < 10` is not predicted. A loss
  breaks the naive chain, not the coupling sign.
- **T3** — this is P1 of the family channel, not the μ-toy: the
  ladder 43/79/93/98/99% at `m = 0,9` is derived from
  `k²/(k² + m²)`; the constant 1,006 is the μ-toy, a separate
  hypothesis, not a test. A flat residual refutes the P1 shape. T5 is
  another quantity (the sign of the full response).

**New machine ones (violation = bug/stop).**
- **M4.** Control 2267/2267, `excluded = []`, `TH`/`EH` finite;
  `x ≈ −4,6·10⁻¹⁹`, `dc = 0`, no pole. A red point/exclusion is a
  bug, not physics.
- **M5.** Indices 87–89 (`k = 3,5966555/3,7478547/3,90541·10⁻⁴`) are
  real in the control, not zeros; in the family run they were stubs.
  A zero there is a stub leak, a bug.
- **M6.** A repeat of point 1133 (`k = 0,12885999285920263`) on the
  phone: `max|ΔTH| = max|ΔEH| = 0` on one platform; cross-platform —
  the §1.76 thresholds for `TH`/`EH` (`C_l` is not built from one
  point).

**New theoretical ones (violation = the theory loses).**
- **T4.** After removing the `+0,31%` shift the TT family/control
  ratio in the bins 200–300, 300–500, 500–800 is >1, amplitude
  0,1–0,3%; EE of the same sign, TE follows `C_TE`. A bet: P3 does not
  predict the sign, the different `Ωm` of the background may give the
  other sign; the QS curve gives `−4,1%` at `l ≳ 500`, and T4 bets that
  the background/geometry overrides it.
- **T5.** The family/control ratio at `l = 2–30` follows the QS shape:
  positive at `l ≲ 5`, a minimum near `l ≈ 8` (`|R − 1| ≤ 0,5%`),
  negative at `l ≳ 15`; the magnitude — the §2.13-ter curve (`+2,0%` at
  `l = 2`, `−2,3%` at `l = 30`). What is checked is the sign change and
  the minimum, not the absolute. The zero is a crossing of the full
  response, not the "zero response" of P1 (field off/units); a flat
  zero at all `l` of the zone remains a bug.
- **T6.** At `l = 1201–1500` the ratio is smooth, with no new
  oscillations >`0,5%` peak-to-peak; the threshold is tied to the
  current TT residual `0,453%` and marked ⚠️: if the control noise is
  larger — "not measured".

**Long knowledge.** **Σ = 1** at `μ > 1` — already §4.8 (`Φ = Ψ`, the
`δρ_φ` contribution is suppressed by `(H/k)²`). Future CMB lensing
against growth: lensing as in ΛCDM with enhanced growth;
desynchronisation — a signal. There is no number now, it does not enter
the verdict.

**Rules.** M-rows: a violation is a bug/stop, not a signal; do not
average or silently exclude. T-rows: a violation means the theory
loses; record it, do not tune. The thresholds are pre-registered and do
not change post hoc; if a threshold is unmeasurable — "not measured".
`camb_cl` is a proxy, not a control; the real comparison is with the
`δc = 0` control (run 48711712876).

### 2.13-ter. The family run: control, recombination and prediction (pre-registration, 08.12.2026)

Status: the comparison is fixed **before** the implementation of the
channel and before the pilot. The numbers below are the background and
geometry; the response of `C_l` is checked by the run. §2.13-bis is not
rewritten; this section fixes what the family spectrum is compared
with and how.

**Node.** `m = 0.9`, `δc = 0.06`, branch B, variant A, `a_rec = 1/1100`.
Background §2.13: `Ωm = 0.3002`, `h = 0.6733`, `ω_b = 0.02237`,
`ω_c(0) = 0.11371`, `ω_c(rec) = 0.1200`, `ε = +5.53%`.

**Family background: measured numbers (09.12.2026).** The background
is built by `cmb11b_bg.py::build_family` and saved to
`Данные-КМВ/cmb_bg_family_m09_dc006.npz` (6001 points in `a`).
Checked: `Ωm = 0.300200`, `Ωc = 0.250854`, `Ωb = 0.049346`,
`Ωγ = 5.45493·10⁻⁵`, `Ων = 3.69507·10⁻⁵` (the sum with radiation is
`0.3002915`); `ωc(0) = 0.113721`, `ωc(rec) = 0.120012` (rounded to
`0.1200` in the pre-registration), `ε = +5.5326%`;
`E0 = 0.99999999998`, `R0 = 3.000000`, `closure_drift = 3.33·10⁻¹⁶`;
`η0 = 3.183840 H0⁻¹`, `z* = 1089.854`, `r* = 144.697 Mpc`,
`rdrag = 147.359 Mpc`, `∫g dη = 0.999998`; `χ*(z*) = 13895.4 Mpc`
(at `a_rec = 1/1100` — `13897.2 Mpc`; the difference is `0.013%`).
The field today: `u(1) = 2.196975`, `x(1) = −0.219327`, `3x² = 0.1443`;
at `a = 10⁻⁵`, `u = 3.208268`, `x ≈ −1.1·10⁻⁸`;
`ρc(1) = 0.752563` in units of `3Ωc`, `Hc(1) = 0.99999999998`.
The `E²` reconstruction from `ρc/3`, `m²u²/6` and `1−x²` closes to
`≤1.0·10⁻⁶` (spline). The working convention `χ* ≈ 14150 Mpc`
remains only for `l ↔ k` estimates (§2.13-quater); the spectrum is
computed on the exact background.

**`N_eff`: closure versus recombination.** The exact closure
`Onu = OR0 − Og` gives `neff_eff = Onu/(0.2271·Og) = 2.9827`. The
CAMB recombination in the pre-registration uses `neff = 2.994`, which
corresponds to `Ωr h² = 4.1544·10⁻⁵`, i.e. `Ωr = 9.164·10⁻⁵` —
`0.15%` above `9.15·10⁻⁵`. The difference in `Ων` is `0.38%`; the
effect on `H²` at `z = 1100` is `≤3·10⁻⁴`, below criterion 1. The
perturbation background takes the exact `Onu = 3.69507·10⁻⁵` from the
npz; the recombination stays at `2.994` so the pre-registration is not
changed. This records a `0.15%` inconsistency in `Ωr`, not a
background fit; a separate run with `2.9827` is made only if the tail
shows `>1%`.

**Control.** The primary control is `δc = 0` with the same §2.13
procedure: `Ωm = 0.3165`, `h = 0.6706`, `ω_b = 0.02237`,
`ω_c(0) = ω_c(rec) = 0.1200`. Only then is the difference between the
family and control spectra an effect of `δc`, not of the `h`/`Ωm`
difference from the BAO fit. The Planck control §2.12 (`h = 0.6890`)
is not used as the primary one: the comparison with it gives −1.82%
and includes the `h` shift from the BAO fit. The comparison at the
same `h = 0.6733` (`Ωm = 0.3140`) gives −0.01% and remains a
**diagnostic** of the pure channel response, not a verdict.

**Caveat 1: zero validation on the new background.** The `δc = 0`
control at `h = 0.6706`, `Ωm = 0.3165` is a new background; it is not
ΛCDM at the same `Ωm`/`h`, but a field with `w(a)`: `w(1) = −0.885`,
`w(0.5) = −0.973`, `w(0.1) = −0.9997`. The §1.71/§1.77 validation at
`h = 0.6890` does not automatically carry over. The reference is CAMB
on the same background (the tabulated field `w(a)` at `δc = 0`), not
CAMB at other `Ωm`/`h`. The reference CAMB uses the same
`Ω_r = 9.15·10⁻⁵`; `N_eff` is set explicitly and depends on `h`,
because the solver fixes `Ω_r`, not `Ω_r h²`: `N_eff = 2.934` at
`h = 0.6706` (control) and `2.994` at `h = 0.6733` (family). The
physical `N_eff = 3.046` gives `Ω_r = 9.29·10⁻⁵` and shifts `r_s` by
−0.39% (CAMB 2.0.5: 144.996 → 144.433 Mpc), i.e. the peaks move by
+0.39% in `l` — more than the predicted +0.31% signal; substituting
the CAMB default is not allowed. The agreement of `E(a)` with the
solver over `z = 0…1100` is ≤3·10⁻⁴, checked before the run. Before the comparison with the family, the control must pass
criterion 1 of §4.9 on this background: TT ≤1% at 30–800 and ≤3% up
to 1500, TE/EE — sign, phase, amplitude ≤5%. If it does not pass, the
family comparison is not made; the background/line-of-sight is fixed
first.

**Caveat 2: recombination.** A single recombination is fixed for the
control and the family — CAMB at `ω_b = 0.02237`,
`ω_c(rec) = 0.1200`, `T_CMB = 2.7255` and `N_eff` matched to
`Ω_r = 9.15·10⁻⁵` (2.934 at `h = 0.6706`; the family's exact 2.994
differs by 0.8% in `Ω_r h²` and 0.2% in `H²` at `z = 1100`, below
criterion 1); the CAMB default 3.044/3.046 is not used. No separate
recombination is introduced for the family. Reason: at `z = 1100` the
field energy fraction is `ρφ/ρ_tot = 2.3·10⁻⁹`, the field is frozen,
and `ω_b` and `ω_c(rec)` coincide with the control; the changed family
background enters the line-of-sight, not the recombination
microphysics. After matching `Ω_r`, the residual `H(a)` difference at
`z = 1100` is within the ≤3·10⁻⁴ agreement; the 0.4% in `H²` would
appear only with the physical `N_eff = 3.046` instead of the matched
value — that is why `N_eff` is set explicitly. If the tail shows >1%
unexplained by the channel, the decision is revisited with a separate
run, not by tuning.

**Prediction (before the run).**
- Geometry: `d_A(family)/d_A(§2.13 control) = 1.00307`, i.e. the peaks
  shift towards larger `l` by **+0.31%** (`Δl/l`). This is the
  response to `ε = +5.53%` with a single fit procedure; the sign is
  positive.
  ⚠️ **13.12.2026 (canon 2.6).** The number `1.00307` is not reproducible
  from the stored backgrounds: the `d_A` ratio is `1.004975`, `l_A =
  π d_A/r*` is `1.007170` (+0.717%). The entry is kept as the
  pre-registration act; the measurement and the verdict are in
  §2.13-sexta.
- Amplitude: after removing the shift, a smooth change of the relative
  amplitudes of order `Δμ = 2δc²Ωc/Ωm ≈ 0.6%` remains (this is `μ − 1`,
  not a measured `C_l` residual; clarified in 1.86); without
  alternating-sign oscillations. The sign of the residual is not
  predicted — the run measures it; the §11a expectation: `μ = 1.0060`,
  growth to `z = 1` +0.15…0.39%. The QS-ISW of 11a is ⚠️ a diagnostic
  and does not depend on the coupling sign (it is built from `D(a)`,
  not `χ`): +2,3% at `l ≈ 1`, +2,0% at `l = 2`, +1,2% at `l = 4`,
  ≈0 at `l ≈ 8`, −1,2% at `l = 15`, −2,3% at `l = 30`, −4,1% at
  `l ≳ 500`. That is the growth part, not the full ISW; the earlier
  "−4…−11%" is history only.
- `l ≲ 30`: 11a does not test the sign (its QS curve is even in `β`
  and excludes the field from the metric). The growth part is **above**
  the control at `l ≲ 7` and **below** at `l ≳ 10`, zero near `l ≈ 8`;
  the full sign comes from 11b. A coherence check, not per-pixel
  significance. The earlier "below in the whole zone" is history only.
- TE/EE: the same geometric shift; the signs do not change above the
  `10⁻⁶·max|CAMB|` threshold; the amplitude response of EE is not
  predicted, but must be coherent with TT (no opposite sign). No new
  alternating-sign oscillations.
- `l > 1000`: the zone is open per §1.81
  (`A_TT(1200–1400) = 1.000051`); the prediction is the same
  shift/scale, with no new features. The 1400–1500 edge enters by the
  §1.79 gate: with `|1 − A_TT(1400–1500)| = 4.56·10⁻⁴ ≤ 0.002`,
  1000–1500 is interpreted; otherwise only 1000–1400.

**Criteria (pre-registered).**
1. The run is 2267/2267, the same grid, the `k = 0.2` seam bitwise,
   without NaN/Inf.
2. TT: the measured shift `α` in 30–1000 has the sign of `ε` (positive,
   peaks towards larger `l`); the quantitative check is
   `|α − 0.31%| ≤ 0.05%` (tightened 09.12.2026: was `0.1%`; before the
   run, 0.05% is 6 times below the signal and above the numerical floor
   ~0.01–0.02%). If larger, the difference belongs to the perturbation
   response of the channel, not the background; this is a result, not a
   tuning.
3. After removing `α`, the residual is smooth, without
   alternating-sign oscillations; TE/EE have the same sign of the
   shift, without sign changes above the threshold.
4. `l > 1000`: the same shift/scale in 1000–1400; 1400–1500 is
   interpreted only if `|1 − A| ≤ 0.2%` at the edge (§1.79),
   otherwise only 1000–1400.

**Addendum to §2.13-bis (08.12.2026, before the family numbers).**
- Item 3 of §2.13-bis is rewritten: the `l > 1000` zone is open. The
  conditions of §1.79/§1.80 are met:
  `|1 − A_TT(1200–1400)| = 5.1·10⁻⁵ ≤ 0.002`,
  `|ΔA_TT(30–1000)| = 3·10⁻⁶ ≤ 5·10⁻⁴`, the edge
  `|1 − A_TT(1400–1500)| = 4.56·10⁻⁴ ≤ 0.002`; therefore 1000–1500 is
  interpreted. In the family comparison the gate is the same: if the
  residual edge background is `|1 − A| > 0.2%`, only 1000–1400 is
  interpreted. The frozen file is not rewritten; the correction is
  dated.
- The pilot must separate `ε` and `μ` (item 2 of §2.13-bis). For this,
  the **ε-control**: the §2.13 background (`E(a)`, `ρc(a)` with
  `ε = +5.53%`), perturbations with `δc = 0` (the coupling is off).
  Then "family − ε-control" is the pure μ effect at fixed geometry,
  and "ε-control − §2.13 control" is the background `ε`. The
  ε-control is a diagnostic, not a model: at `δc = 0` and
  `ωc(0) ≠ ωc(rec)` the background is not consistent with the
  perturbation equations; it does not enter the verdict.
- Criterion 3 of §4.9 in the form "`m/H0 = 30` → ΛCDM" does not hold:
  the radius `1/(30H0) ≈ 100 Mpc/h`, the CMB scales lie inside it
  (`k ≫ m`), so `μ = 1 + 2δc²`, not 1 — the same correction as in
  §4.8 (03.12.2026). The screening limit is `m/H0 ≫ k_max/H0 ≈ 10³`;
  the "channel off" limit is the ε-control. The pilot checks both
  limits; convergence at `m/H0 = 30` would be an error.
  At `m = 30` the ISW zone (`l ≲ 30`) is screened:
  `k_ISW ≲ 0.0022 Mpc⁻¹`, `m = 0.0067 Mpc⁻¹`, `k/m ≲ 0.32`, the
  response `(k/m)²/(1+(k/m)²)` is 1% at `l = 10` and 9% at `l = 30`
  (3–4% on average); the expected TT effect is of order `10⁻³…10⁻²%`,
  the zero level. Therefore the `m = 30` pilot checks only the peak
  zones; there `k/m = 2.1` at `l = 200`, `3.2` at `l = 300`, `5.4` at
  `l = 500`, `10.8` at `l = 1000`, the response is 82/91/97/99% of the
  full `μ − 1 = 0.006` (**not** "the full μ" at `l = 200`). Positive
  control: a zero at the peaks at `m = 30` is a units/default bug, not
  normal. This run does not check the ISW prediction of §2.13-bis; that
  is checked by the family run `m = 0.9`, where `k/m = 0.9 (l = 2) …
  11 (l = 30)`, and one must use `μ(k)`, not the constant 1.006.
- The pilot expectation is fixed in advance: zero ISW at `m = 30` is the
  correct result **only in the ISW zone** `l ≲ 30`; a zero at the peaks
  at `m = 30` is a units/default bug, not normal. For the family
  `m = 0.9` the lowest modes are at the boundary: in the working
  convention `χ* ≈ 14150 Mpc`, `k = (l + ½)/χ*` —
  `k/m = 0.9 (l = 2)`, `2.0 (l = 5)`, `3.8 (l = 10)`, `11.0 (l = 30)`,
  the response 43/79/93/99% of the full. The earlier `k/m ≈ 1.8` at
  `l = 5` and `≈ 0.7` at `l = 2`, response 76% and 33%, were obtained
  at `k = l/χ*`, `χ* = 13833 Mpc` (`h = 0.689`) — **history only**;
  when checking the family ISW zone, use `μ(k)` from `perturb.py`, not
  the constant 1.006, otherwise the amplitude at `l = 2–5` is
  overestimated by 1.3–3 times.
- **`m = 3000` in the pilot is regression (a).** The background is fixed
  to the family's tabulated `w(a)` (`m = 0.9`), `m = 3000` enters only
  the perturbations; the expected `μ − 1 ≈ 1.2·10⁻⁴` at
  `k = 0.1 Mpc⁻¹` (and ≤10⁻³ at the worst point `k = 0.3`), the
  spectrum must coincide with the ε-control within the tail tolerance.
  The `μ`-channel at `m = 3000` is zero within tolerance (≤5% of the
  full `μ − 1` at `k = 0.15`); `family − control` is not zero because
  of `ε`, so compare with the ε-control only. This zero does not catch
  a too-heavy `m`; the `m = 30` peak positive control does. Variant (b) —
  a new cosmology (freezing at `z ≈ 200–300`, a different `ε(m)`, its
  own background/CAMB/fit) — is separate work, not a regression.

**Order.** First the channel regressions:
(a) bitwise `δc = 0` on the stage-1 background, grid `kconv64`
(64 points, `k = 5·10⁻⁴…0.15`); the `δc = 0` branch does not integrate
the field and must reproduce the corresponding rows of the current
combined spectrum bitwise. The full 2267 grid is not run for the
bitwise regression: the full-grid reference already exists; if any of
the 64 points is not bitwise, the regression is expanded, and only then
the full grid. (b) criterion 2 of §4.9 (`δc = 0`, any `m`: the spectrum
does not depend on `m`); (c) criterion 3 in the corrected form (above).
Then the ε-control and the pilot on `kconv64` + 20 low-`k` points
(`1·10⁻⁵…5·10⁻⁴`), then the full 2267-point run. The pilot is a code
check, not a verdict: `C_l` on 64 k does not converge at 30–300
(medians 0.95–0.99, IQR 0.73–1.20, §1.76), there is no verdict for
`l < 100`, and `k < 5·10⁻⁴` is absent from `kconv64`, so without the
low `k` the ISW at `l = 2–5` cannot be checked; the numbers `α`, 0.6%
and ISW come only from the full run. The channel is not started before
the regressions.

**Condition of item 3 of §2.13-bis.** Met and extended above: §1.81
opened `l > 1000` (`A_TT(1200–1400) = 1.000051`, `|1−A| = 5.1·10⁻⁵`,
edge `4.56·10⁻⁴`); the frozen file
`prediction_family_cmb_20261206.md` is not rewritten.

### 2.13-quater. Pilot: criteria P1–P6 (pre-registration, 09.12.2026)

Status: the criteria are written **before** the pilot. The pilot is a
code and limit check, not a `C_l` verdict: on 64 k `C_l` does not
converge at 30–300 (medians 0.95–0.99, IQR 0.73–1.20, §1.76), so the
numbers `α`, amplitudes and ISW come only from the full 2267 run.
Below, each item says what is checked on the pilot, what on the full
run, and which outcome is a bug.

1. **P1. ISW, `l ≲ 30`.** Working convention `χ* ≈ 14150 Mpc`,
   `k = (l + ½)/χ*`; at `m = 0.9` the Yukawa response
   `k²/(k² + m²)` is 43%
   (l=2), 79% (5), 93% (10), 98% (20), 99% (30) of the full `μ − 1`.
   Pilot: 20 low `k` added; check that the response in the ISW zone is
   not zero and not flat. ⚠️ The direction (below/above the control) —
   after the §4.8 sign is closed; until then only the presence and the
   order are checked, not the sign. Full run: sign and amplitude. The
   anomaly threshold "deficit >20%" does **not** apply to `l = 2–5`:
   a large response (43–79%) is predicted there, an expectation, not an
   anomaly; the threshold applies only to the plateau `l = 10–30` or to
   a sign flip. A zero in the family ISW zone is a bug, not normal.
2. **P2. Peak positions.** `α` is the measured shift of the peak
   positions (in units of `l`); the residual after subtracting the
   predicted `+0.31%` is `|α − 0.31%| ≤ 0.05%` (was `0.1%`; tightened
   before the run). Justification: 0.05% is 6 times below the 0.31%
   signal, 2 times stricter than the former 0.1%, and above the
   numerical floor ~0.01–0.02% (seam/grid). The pilot does not check
   this: 64 k do not give a precision better than ~0.1–0.2% in the peak
   position; on the pilot — only the sign of the shift (positive). If
   the full run gives more — look for an error of the ε procedure or the
   channel, not a signal.
3. **P3. Peak amplitudes.** `0.6%` is `μ − 1`, not a `C_l` residual;
   the expected TT response is of order 0.1–0.3% (order of magnitude),
   the sign is not predicted. Pilot: does not measure the amplitude;
   checks that the response is not zero and does not oscillate with
   alternating sign. Full run: the median in the 200–1000 bands and
   smoothness; the number — from the run. A zero at the peaks is a bug.
4. **P4. Mass discrimination.** `m = 30` is a positive control, not
   "the second ΛCDM": at the peaks the response is 82/91/97/99% of the
   full `μ − 1` at `l = 200/300/500/1000`, `k/m = 2.1/3.2/5.4/10.8`;
   at `l = 200` `m = 30` and `m = 0.9` are **not** indistinguishable
   (82% versus ~100%), "indistinguishable" only at `l ≥ 500` (97–99%).
   Pilot: `m = 30` is not zero at the peaks; a zero is a units/default
   bug. `m = 3000` is a zero of the μ-channel within tolerance (≤5% of
   the full `μ − 1` at `k = 0.15`), compare only with the ε-control:
   `family − control` is not zero because of `ε`. The light limit
   `m = 10⁻⁴ H0` is a positive control of the full `μ`, including ISW;
   it catches a too-heavy `m`.
5. **P5. Separating `ε` and `μ` at `δc = 0.045` — deferred.** The scale
   `0.5625 = (0.045/0.06)²` applies only to `μ`; `family − control`
   includes `ε`, and `ε(0.045) = 3.37%` versus `0.5625·5.53% = 3.11%`.
   Without a separate ε-control at `δc = 0.045` (background with
   `ε = 3.37%`, coupling off) the `ε`/`μ` decomposition is mixed. P5 is
   not in the pilot; the pilot's ε-control is at `δc = 0.06`.
6. **P6. Structure `30 < l < 200` — full run only.** On 64 k this band
   is not checked for smoothness: IQR 0.73–1.20 (§1.76), "any
   structure — stop" would give a false stop. The pilot checks only
   gross bugs: NaN/Inf, zeros in positive zones, sign changes above the
   threshold. On the full run, smoothness at 30–200 is a quality
   criterion (a warning), not an automatic stop; a stop is only NaN/Inf,
   a bitwise `δc = 0` mismatch and a zero in a positive zone.

**Null and positive zones (for the code).** A global `assert nonzero`
is forbidden: it fails in the null zones. A global `assert zero` is
forbidden: it hides a dead channel. The checks are placed by zone:
- `assert_zero`: `δc = 0` bitwise on 64 `kconv64`; `m = 3000` — the
  μ-channel within tolerance against the ε-control; `m = 30` — the ISW
  zone `l ≲ 30`.
- `assert_nonzero`: `m = 30` — peaks (82–99%); `m = 0.9` — ISW zone
  (43–99%); `m = 10⁻⁴ H0` — the full `μ`, including ISW; the family —
  peaks.
- `assert_ordered`: the ISW response grows towards low `l`; `μ ≥ 1` at
  `δc > 0`.

**What is not in the pilot.** The numerical `C_l` verdict at `l < 100`
(no convergence), the 0.6% amplitude, `α` 0.05%, P5. They are the full
2267 run only.

---

### 2.13-quinta. The family CMB run: first pass, the pole and the boundary `l* = 6` (11.12.2026)

**Status of the section.** This is a **first pass**, not the closure of step 4 of §4.9.
Criterion 4 is not closed: `C_l` is compared with a CAMB proxy, not with the
pre-registered `δc = 0` control on the same background; the first-peak shift is not
extracted; χ² is not computed (⚠️ 2.0: first pass on the partial vector 507/613, `905.99/507 = 1.787`). Labels: ✅ — canon (verified and independent of the open
items), ⚠️ — first pass (numbers exist, not in the verdict; in this section it does not
mean the "recompute" of the legend), ⛔ — not a canon number (rejected or not extracted),
⏳ — in progress.

**Update 2.2 (13.12.2026).** The full `lmax = 2508` vector is assembled
(§2.2): `2264` rows, `87–89` excluded; the 613-bin χ² is
`1240.56/613 = 2.024`. The table below is a snapshot of the first pass of
11.12.2026; it is kept as history and is not rewritten.

| What | Label | Basis |
|---|---|---|
| Code fixes: `q_φ` ×`k`, friction `−dc·H√6x·v_c`, `+3E²x²` in the IC | ✅ | the identity of §5 holds; the `family=False` base is bitwise `max|dY| = 0` at `k/H₀ = 4.35` and `43.5` |
| 1603 real points (1265 shards + point 85 + 337 phone) | ✅ | checkpoint, reproduction of 85, exclusion of 87–89 |
| Identity `dΦ/dN = Φ_p/ℋ` | ✅ | residuals of level B/C, the methods agree |
| Boundary `l* = 6` | ✅ | `h`/`rtol` test at one point; indirect for the other `k` |
| Pole `k = √3·ℋ·|x|`, `k_max(a_start)` | ✅ | analytics and the flip test; the question beyond the pole is open |
| `C_l` against the CAMB proxy | ⚠️ | not the same background; not the pre-registered control |
| Peak shift `α` | ⛔ | the fit is unstable, the `0.05%` threshold is unreachable |
| χ² | ⚠️ | first pass 2.0: partial vector 507/613, `905.99/507 = 1.787`; the full 613-bin value — 2.2, `1240.56/613 = 2.024` (§2.2); model against data, not against a control (1.97.1) |
| Tail 662 (`k = 0.2–0.3`) | ✅ | merged on 11.12; 2267-point product, 1.97 |
| Pilot percentages | ⛔ | "rejected variant versus new" |

#### 1. What was fixed in the code against 1.95 (`f3de944`)

Three fixes, all in the family branch (`rhs_tc_fam` / `rhs_full_fam` /
`metric_fam` / `field_rhs`):

1. `q_φ = k·E√6·x·χ/a` — the factor `k` added. In the code `q ≡ (ρ+p)θ/k`
   (the same for `qg`, `qr`, `vc`), while the field formula gave `T⁰ᵢ/(−ik)`.
   This was the cause of the identity violation.
2. Friction `−dc·H√6·x·v_c` in `dv_c` (missing in 1.95).
3. IC `v₀`: the term `+3E²x²` added to the denominator — `Φ_i` goes from
   `1.188` to `1`.

Rejected, not in the code: the load `+dc·H√6x(Dc−2Ψ)` in `dDc`
(double counting). The term `−6dcOcΨ` in the field source is retained.

**The base is untouched.** At `family=False` the fix changes nothing: bitwise
`max|dY| = 0` at `k/H₀ = 4.35` and `43.5`. Therefore no published number
changes, and the decision "the old archive is legacy below `l*`" has lost its
subject — there is nothing to declare legacy.

#### 2. The label on the pilot percentages (mandatory)

`1.8·10⁻²` at `l = 30` and `6·10⁻³` at `l = 100` are **the rejected variant
versus the new one** (load + no friction), **not** canon 1.95 versus the new
one. A comparison with 1.95 will give different numbers and is measured
separately. Without the label these numbers do not enter the canon.

The full 34-point pilot (`dc006`, `lmax = 200`, `n_uniform = 4000`), medians
of `|ΔTH/TH|` by band — also **rejected versus new**: `6.4·10⁻²` (2–5),
`4.5·10⁻²` (5–10), `2.4·10⁻²` (10–30), `1.3·10⁻²` (30–60), `8.5·10⁻³`
(60–100), `6.0·10⁻³` (100–150), `4.5·10⁻³` (150–199). The shape correlation
at `l > 60` is `0.999`, i.e. the shift is almost purely amplitude. The sign
flips with `k` (`13/31` points below unity at `l = 50`) — but that is a
property of the rejected variant, not a conclusion about the new code.

Qualitative marker: at `l = 2` the rejected variant gives TT `2.6·10³` times
above CAMB, the new one `0.59`. This is not a shift but a divergence; the load
`+dc√6x(Dc−2Ψ)` was not a small error but a destruction of the low `l`. The
label of the section is ⛔: the pilot numbers remain in history as rejected,
not in the verdict.

#### 3. The composition of the numbers: 1603 real points

| Block | Points | What it is |
|---|---:|---|
| shards, run `48485569590` | 1265 | 16/16 launched, 12 successful; red 5, 7, 8, 9 |
| point 85 separately | 1 | `k = 3.3123106·10⁻⁴` (`l ≈ 4.64`), 217 s |
| phone, `recover_337` | 337 | exactly the missing points after the merge |
| **total real** | **1603** | 1606 minus 87, 88, 89 |

Merge: 16 shard artifacts were merged manually into
`cmb11b_checkpoint_recover_1606.npz`; it has 1269 `done`, of which 1266 are
real (1265 shards + point 85) and 3 are stubs 87–89; 337 rows are not yet
computed. The phone run filled exactly those 337; the final
`cmb11b_checkpoint_recover_337_20261210.npz` contains all 1606 `done`, of
which 1603 are real. 87–89 remain zeros and are excluded.

The red shards are a fact of the infrastructure, not of the data: their points
entered the 337 and were computed on the phone. The cause of the shard
failures does not affect the numbers, but the shard defect itself is not
closed; the next series must verify that 16/16 again give the full set.

The `C_l` integral over `ln k` is computed over segments without zero dips:
87–89 are not interpolated and not replaced by neighbours. The `C_l` file
stores `excluded = [87, 88, 89]`.

#### 4. The failures 87–89 and why they are not numbers

87 and 88 fail in the full phase (`full: Radau`), 89 in tight coupling
(`tc: DOP853`). All three reproduce singly, deterministically; the batch run
and the BLAS threads are not the cause. The integrator refusal is
`Required step size is less than spacing between numbers`.

85 (`l ≈ 4.64`) is computed and reproduced bitwise both with the first run and
with the final checkpoint. 87–89 (`l = 5.04…5.47`) are not computed. Label:
⛔ for 87–89 — these are not numbers of the model but a solver refusal.

#### 5. The identity `dΦ/dN = Φ_p/ℋ`

Numbers of the new code: `dc000`, `k = 4.35`: `R = +1.35·10⁻⁷` (`N = −5`),
`+4.99·10⁻⁸` (`N = −3`), `−2.75·10⁻⁷` (`N = 0`). At `k = 43.5`:
`+1.05·10⁻⁷`, `+3.14·10⁻⁸`, `≈2·10⁻¹⁰` (floor). The start `10⁻⁴` gives the
same numbers to 5 digits.

Method cross-check: RK45 / DOP853 / LSODA / Radau — agreement to 4 digits, no
stiff stage. `h`-convergence: at `N = −7` the residual falls as `h²` (this is
the finite-difference error), at `N ≥ −5` it is stable.

Label: ✅ — this is a closure check of level B/C, not a physical prediction.
The discriminator is the identity `dΦ/dN = Φ_p/ℋ`, not `ζ`.

**The naive `ζ`.** The growth of `ζ = −Φ − Hδρ/ρ′` was observed in the
**naive** definition, identically for `dc000` and `dc006` and at both starts.
This is a gauge/subhorizon effect, not a coupling artefact. The
superhorizon definition is a separate line after the run; it is not part of
the 1.96 verdict.

#### 6. The boundary of applicability of the family channel: `l* = 6`

`R` grows towards low `k` together with `χ`: `1.6·10⁻⁴` (`l ≈ 0.14`),
`8·10⁻⁶` (`l ≈ 6`), `4.3·10⁻⁷` (`l ≈ 14`), `1.6·10⁻¹⁰` (`l ≈ 140`). Level B
(`10⁻⁵`) holds from `l ≈ 6`; below `l = 6` the channel is not falsifiable at
this level, `l ≥ 6` is falsifiable. The zone `l = 2–5` is a zone of
degeneracy: there the residual is comparable to the signal, and no conclusion
about the channel is drawn.

**Integrator test: `l = 6`, three `h`, two `rtol`** (`k/H₀ = 1.8`,
`χ = −0.157`, `x = −0.219`): `R = −8.049·10⁻⁶` at `h = 10⁻⁴, 10⁻⁵, 10⁻⁶`
and at `rtol = 10⁻¹⁰` and `10⁻¹²` — agreement to four digits; `Φ` is stable
to the fifth (`0.68971 → 0.68970`). So the residual is **not numerical**: it
is a property of the closure at `l = 6`. Label: ✅.

**Limits of this check.** It was performed **at one point** and does not
extend to the whole grid. For the other `k` the conclusion relies on indirect
arguments — the monotonicity of `R` in `k` without outliers and the smoothness
of `Φ` (`0.690` at `l = 6`, `0.671` at `l = 14`); this is a degree of
confidence "consistent", not "proven". A direct `h`/`rtol` test at other `k`
was not performed.

The exponent of `R` in `χ` (and in `χ²`) is **not identified**: `R/χ` is
`5.1·10⁻⁵` at `l = 6` and `5.1·10⁻⁶` at `l = 14`, there is no constant; the
exponent does not enter the canon (⛔).

#### 7. The pole `k_pole = 3.98·10⁻⁴ Mpc⁻¹` (`l ≈ 5.5`)

The pole is not the point `√3·H₀` but the line `k = √3·ℋ·|x|` in `(k, N)`,
where `ℋ = aH` is the conformal Hubble rate (`Hc` in the code); `x < 0`, the
Poisson denominator contains `x²`, so `|x|` is used. Label: ✅ as a property
of the closure; the question beyond the pole is open.

In the computation the pole is reachable only at
`k < k_max = √3·ℋ(a_start)·|x(a_start)|`: `3.979·10⁻⁴` at
`a_start = 10⁻⁶` (`l ≈ 5.57`), `3.939·10⁻⁴` at `10⁻⁵`, `3.595·10⁻⁴` at
`10⁻⁴`. The conversion to `l` is `l ≈ k·χ₀` with `χ₀ ≈ 14 000 Mpc`,
background-dependent, not an observation.

**The flip test of 11.12.2026.** `k = 3.945·10⁻⁴` and `3.960·10⁻⁴` fail at
`a_start = 10⁻⁶` and pass at `10⁻⁵`; `k = 3.930·10⁻⁴` fails at both — this is
predicted, the point is below `k_max` at both starts. "Failure" is the
integrator refusal `Required step size is less than spacing between numbers`,
either in tight coupling (`tc`, DOP853) or in the full phase (`full`, Radau).

Above `k_max` the pole is not crossed, so `l ≥ 6` is always computed; the upper
boundary of the failure zone is physics, the lower one is a solver property.
85 (`l = 4.64`) is computed and reproduced bitwise; 87–89 (`l = 5.04…5.47`)
are not computed.

The coincidences of `3.98·10⁻⁴` with `√π·H₀` and `√3·H₀` at `h = 0.689` are
random: `√π/√3 = 1.0233` coincides with `0.689/0.6733`. Label: ✅ — this is
arithmetic, not physics.

**Scaling.** In the radiation era `x ∝ a`, `ℋ ∝ a⁻¹`, therefore
`ℋ|x| ≈ const` (`1.023 → 1.013` at `a = 10⁻⁶ → 10⁻⁵`, `−9%` over the next
decade). This is understanding for the canon, not a separate statement.
Label: ✅.

**Open question.** Whether the pole can be passed by regularization and
whether the solution beyond it is physical; this is not part of the 1.96
verdict (⏳). A separate item after 1.97 — the diagnostics of the nature of
the pole: the condition number of the Jacobian and which variable diverges.

#### 8. `C_l`: the first pass against the CAMB proxy

Configuration: `family_m09_dc006_ai1e8`, `lmax = 1500`,
`n_uniform = 10000`, `ztc = 20000`, `a_start = 10⁻⁶`. Background:
`h = 0.6733`, `Oc = 0.250854`, `ε = 0.055327`, `neff = 2.994`.
File: `Данные-КМВ/cmb11b_cl_recover_337_20261210.npz`.
The label of all numbers in this item is ⚠️ first pass.

| Band | TT | EE | TE |
|---|---|---|---|
| 30–800 | median `0.235%`, max `1.6825%` (`l = 30`) | median `0.201%`, max `1.2429%` (`l = 241`) | max `abs(Δ)/max(abs(C)) = 1.8705%` (`l = 40`), corr `0.99998` |
| 801–1200 | median `0.267%`, max `0.764%` (`l = 1038`) | median `0.270%`, max `0.797%` (`l = 876`) | max `0.760%` |
| 2–29 | median `1.95%`, max `11.3%` (`l = 4`) | median `0.34%`, max `20.9%` (`l = 3`) | — |

The band `l = 2–29` is outside the verdict: low `k` and ISW, not the same gate
as `30–800`. The sign of TE and the shape agree; the correlation `0.99998` is
a coincidence of shape, not of amplitude.

**The main caveat.** `camb_cl` is only a **proxy**: it applies `ε` to `ωc`
today (`omch2 = 0.120012`), giving `Ωm = 0.3141`, while the family has
`Ωm = 0.3002`. This is not the same background. The pre-registered control is
`cmb_bg_family_m09_dc000.npz`: `δc = 0`, `Ωm = 0.316500`, `h = 0.6706`,
`Ωc = 0.266756`, `ωc = 0.11996`, `ε = 0`, `w(1) = −0.885`. The comparison
with it has **not** been made. Therefore `1.68%` is "family versus CAMB proxy",
not "family versus control"; criterion 4 is not closed.

**The first-peak shift is not extracted** (⛔). `D_l` near `l ≈ 220` jitters by
`0.12–0.16%` rms; quadratic fits over different windows give `α` from `−0.27%`
to `0.00%`. The `0.05%` threshold is unreachable on this grid. The
single-window `220.55` versus `220.70` is diagnostics, not a canon number. The
predicted background shift `+0.31%` is not tested by this run.

**χ² is not computed** (⛔): there are no official Planck TT/TE/EE files.
Substituting the CAMB-proxy comparison for χ² is forbidden.

#### 9. What this means

The first pass says: the family spectrum is close to the proxy, but it is
**not a test of ε**. There is no control on the same background, no peak shift,
no χ². Therefore the result of §2.13 remains an "indication", not a
"measurement"; the verdict of §8 does not change.

The failures are recorded explicitly: 4 red shards, 3 uncomputed points, the
pole. None of them is hidden or replaced by interpolation. The tail 662
(`k = 0.2–0.3`) is in progress and is not part of the 1.96 numbers; its
contribution to `l ≤ 1500` is a truncation control, not new numbers, because
`k = 0.2` corresponds to `l ≈ 2800`.

Next: after the tail finishes, merge with `combine_k03tail.py` at the node
`k = 0.2`, recompute `C_l`, cross-check `TH`/`EH`/`C_l`; then the `δc = 0`
control run on the background `Ωm = 0.3165`, `h = 0.6706`; close criterion 4
and χ² → 1.97. A separate item after 1.97 — the diagnostics of the nature of
the pole.

---

### 2.13-sexta. Peak shift: measurement of α (13.12.2026; criterion 4 not closed)

**Status.** The first measured answer to P2 (§2.13-quater). The comparison
is the family `cmb11b_cl_family_l2508_20261212` against the CAMB 2.0.5
etalon on the control background `cmb_bg_family_m09_dc000` (δc = 0,
`h = 0.6706`, Ωm = 0.3165, tabulated field `w(a)`, `N_eff = 2.934`). The
δc = 0 control on the family background is still unavailable (hard pole),
so this is a geometry diagnostic, not a closure of criterion 4.

**Numbers.** α_TT = **+0.7391%**, α_EE = **+0.7444%** (window
`l = 150…1000`, degree-4 polynomial in ln l; residual 1.72·10⁻³ and
1.96·10⁻³). Local windows: 380–650 — +0.7397%, 700–1000 — +0.7475%; the
150–320 window hits the ±1% estimator bound and is not a measurement. TT
peaks: +0.973% (221.41/219.28), +0.428% (535.33/533.05), +1.039%
(816.97/808.57). TE zeros: +0.117% (52.68/52.61), then +0.673, +0.678,
+0.766, +0.736, +0.747, +0.745% (mean of the six — +0.724%).

**Estimator.** Injecting +0.717% into the control returns +0.7167%
(ratio 0.9995); the peaks of the recovered model are +0.718% each. The
spread over the polynomial degree is 0.7358…0.7404%, over the etalon
variant (`w` table start 10⁻⁴/10⁻³, `AccuracyBoost` 2/3) 0.0007%, between
windows 2–3 0.008%. The numerical floor of α is ≤ 0.02%.

**Geometry.** From the same backgrounds: `d_A(family)/d_A(control) =
1.004975` (+0.498%), `r*(control)/r*(family) = 1.002184`, `l_A = π d_A/r*`
— `1.007170` (**+0.717%**). The sign is positive, as predicted. CAMB on
the control background reproduces the model `χ*` to 0.011% and `r*` to
0.007%; the CAMB family etalon (ΛCDM at the family Ωm and h) gives an
`l_A` ratio of 1.007211 (0.004% from the model).

**P2 verdict.** The pre-registration requires `|α − 0.31%| ≤ 0.05%`.
Measured +0.739% (TT) and +0.744% (EE): a deviation of **0.43%**, 8.6
times the band. **P2 is not met.** The T1 number `1.00307` from addendum
r3 is not reproducible by `d_A` (1.00498), by `l_A` (1.00717) or by `l_A`
with `r_drag` (1.00714); it is not equal to the `d_A` ratio either, so it
cannot be explained by a single misplaced factor. This is a
pre-registration defect, not a property of the model: the 0.31% target is
unreachable for any spectrum built on these backgrounds.

The source of `1.00307` has **not been found**; if it is found, a single
line "error source found" is added and the verdict does not change. A
second reason for non-executability: the registered r3 control
(`family_dcpert0_k03_20261211`, family background, δc = 0) is blocked by
the hard pole, so P2 as written cannot be executed, and the comparison
that was executed — against the CAMB etalon on the `dc000` background —
is a different test. Both circumstances strengthen the failure rather
than soften it.

**Corrected comparison** (the +0.717% target was fixed on 13.12 **before**
the α measurement: `geometry_peak_shift_20261213.json` was written before
`peak_shift_alpha_20261213.json`): deviations 0.022% (TT) and 0.027% (EE)
— inside 0.05%. This is agreement of the diagnostic with the model's own
background geometry; it does not close P2, because the target changed
after the χ².

**Uniformity.** T1 required the same shift for the peaks and the TE zeros
with a 0.05% tolerance between them. The peaks give 0.43…1.04%, the TE
zeros (except the first) 0.67…0.77%. The 0.6% peak scatter is an order of
magnitude above the tolerance, but it is not a uniformity test: the
family/control ratio has its own 1–1.5% shape differences (0.9845 at
`l = 500`, 1.0017 at `l = 220`), which shift a distorted peak apex by the
scale of the measured smooth-fit residual — `0.172%` rms (TT) and
`0.196%` (EE). The `0.1–0.3%` estimate is ⚠️, not a measurement. The mean
of the three peaks is `0.813%`, the sample standard deviation `0.335%`,
the standard error `0.194%`; the excess over the global α, `+0.074%`,
is 0.38 SE — not significant. Therefore uniformity at the 0.05% level is
**not measured** rather than refuted; the global α is the only statistic
comparable with the 0.05% band.

**Etalon bug.** The first control run gave a `C_l` 48 times above the
family at `l = 150` and up to 2·10⁴ at `l = 1500`. The cause: the `w(a)`
table was clipped exactly at −1, and the CAMB fluid dark energy divides by
`1 + w`. Clipped at −0.999 the background is unchanged (`χ* = 13825.06`,
`r* = 145.0033`) and the spectrum matches ΛCDM (`C_l(150) = 1.2196`
versus 1.2116). The first α is discarded as a bug, not a signal; an exact
−1 in the `w` table is forbidden.

**Status.** Criterion 4 is **not met**: there is no lensed family
spectrum and no δc = 0 control on the family background. The peak shift
is a geometry diagnostic, not a closure.

### 2.13-septima. The family block 2708 r2, the lensed spectrum and χ²: the dc=0 control and the official verdict (16–18.12.2026)

**Status.** ✅ canon: G4-r2 PASS (16.12.2026 20:37:53 UTC), the product
2708 r2 with the 71/71 tail, separate linear `C_φφ`, G1/G2-chain/G3
on the linear reference `@2508`, P1 and A/B amendments; ✅ the dc=0
control (run `50352039693`, 2267/2267) and the tail `50360907850` (71/71),
P1-dc0 PASS, the official lensed χ² verdict `PASS` (18.12.2026
20:10:13 UTC). P1-family — `NOT_APPLICABLE_NO_SAME_PHYSICS_CAMB_REF`;
P2 failed forever (`p2_numeric_pass=false`); P3 and A/B PASS.
Criterion 4 was closed on 18.12.2026 in the wording "compatibility, not
proof" with a caveat about nonlinear lensing. Thresholds, the 50-bands,
domains, 613 bins and the definitions of P1–P2–P3 were not changed.

#### 1. Numerical mode and G4-r2

Mode selection — `выбор_режима_и_стоп_2508_20261216.md`. On the fixed
20-point test `ref_R9` and `ref_R10` converge to `TH 3.82·10⁻⁹`,
`EH 1.05·10⁻¹⁰`, `PH 3.91·10⁻¹²`; `cand_R9_tc1e11` is chosen
(Radau `10⁻⁹/10⁻¹⁷`, DOP853 tc `10⁻¹¹/10⁻¹⁶`, sparse Jacobian;
1160.1 s for 20 points), `TH 4.07·10⁻⁹@37`, `EH 1.63·10⁻¹⁰@101`,
`PH 5.46·10⁻¹¹@213`. The pre-registered stop `10⁻⁸` against the 2508
archive triggered (18/20 indices, maximum `2.589·10⁻³`, i=86): the 2508
archive is numerically unsound. The dated amendment
`поправка_G4_после_режима_20261216.md` defined G4-r2 against `ref_R10`.
G4-r2 — **PASS** on 16.12.2026 20:37:53 UTC:

| quantity | max_rel | index | threshold |
|---|---:|---:|---:|
| `TH` | `4.071408199053056·10⁻⁹` | 37 | `10⁻⁸` |
| `EH` | `1.6778256804679074·10⁻¹⁰` | 101 | `10⁻⁸` |
| `PH` | `5.456070913307208·10⁻¹¹` | 213 | `5·10⁻⁴` |

Block `2267/2267`, `excluded=[87,88,89]`, metadata/hashes match;
recovery run `49885767425` — `success` (16/16 shards, merge
20:28:21–20:29:36 UTC, log 6525 lines sha256 `72b6ae8a…`).

#### 2. The product 2708 r2, the tail and linear `C_φφ`

- block checkpoint: `cmb11b_checkpoint_family_l2708_20261216_r2.npz`,
  147 326 879 B, sha256 `8c503722…`;
- tail `cmb-tail` run `49899304603`: `success`, 16/16 shards, merge
  22:40:24–22:41:07 UTC, `71/71` points `k = 0.309136…2.524460`;
  `PH_tail=(71,2707)` finite, zero rows 0; the `final/block` contribution —
  `1.0000 / 1.0865 / 1.2838 / 1.7386 / 2.8519` at
  `L = 2 / 1000 / 1500 / 2000 / 2500`; the pre-registration test
  `2.8519` in `[2.3; 3.6]` and in `2.94 ± 0.30` — PASS;
- product: `cmb11b_cl_family_l2708_20261216_r2.npz`, 149 269 894 B,
  sha256 `1a29aab6…`, md5 `14e8e4d6…`, `lmax=2708`,
  `lmax_lensed=2508`, `excluded=[87,88,89]`; `TH/EH/PH` equal the block;
  `Cl_PP_dimless` (2707) is reproduced by the formula with 87–89 excluded
  and `PH_tail`; full log 3739 lines sha256 `17ca1a3f…`;
- linear `C_φφ` — separate
  `cmb11b_linear_ClPP_family_l2708_20261216_r2.npz`, 51 008 B, sha256
  `bd695bf7…`, md5 `6654637a…`, manifest sha256 `6a3ebd11…`; the old
  nonlinear array is not overwritten.

#### 3. Gates on the linear reference `@2508`

Reference `camb_linear_ref_l2508_20261215.npz` (sha256 `3de959cc…`).
Intrinsic `C_φφ` against linear CAMB: `1.0005 / 0.9995 / 0.9969 /
0.9971 / 0.9994 / 0.9992 / 0.9987 / 0.9980 / 0.9971` at
`L=2/100/300/500/800/1000/1500/2000/2500`; pointwise maximum `0.8465%`
(`L=506`).

| gate | TT | EE | verdict |
|---|---:|---:|---|
| G1 | `0.0224%` (`l=2202`) | `0.0550%` (`l=2358`) | PASS |
| G2-chain | `2.1394%` | `0.2857%` | PASS |
| G2-end-to-end (source measurement) | `3.2875%` (`[1050,1100)`) | `6.7847%` (`[2300,2350)`) | TT PASS, EE FAIL; not a gate |
| G3 | TE `0.1834%`, zeros `11/11`, `max Δl = 0.30` | — | PASS |

#### 4. First pass of the lensed χ² (⚠️, not canon)

`lensed_chi2_verdict_20261216.py` (sha256 `2e72686a…`), 16.12.2026
22:49:17 UTC; all input hashes matched. `final_code = WITHHELD_AB`:
A/B in the linear domain `l=30…1000` — TT `0.290665%`, EE `0.910626%`
(`[850,900)`), TE `0.048426%`; EE is above `0.5%`, so rule §2 correctly
withheld the verdict. The old multiplicative metric remains a diagnostic.

| domain | bins | χ²(A) | χ²(GR,NL) | Δχ²(A) | status A | Δχ²(B) (diag.) |
|---|---:|---:|---:|---:|---|---:|
| full | 613 | 621.277544 | 1278.097187 | −656.819644 | PASS | −688.425244 |
| linear `l≤1000` | 342 | 288.683415 | 721.803618 | −433.120203 | PASS | −430.827409 |
| nonlinear `l>1000` | 271 | 330.795706 | 550.095007 | −219.299301 | PASS | −253.296965 |
| `lmax≤1500` | 507 | 492.957840 | 1062.861121 | −569.903281 | NO_THRESHOLD | −585.504990 |

`χ²(A)/613 = 1.013503`, rms pull `0.970947`, max `|pull| = 3.393679`
(TT bin 54, `l=464`); the EE rule did not trigger (`TT_block=True`,
`TE_block=True`, `share_EE=None`, `block_diag_share=0.2163`,
`trigger=False`); `χ²(B)` full `589.671943`.

P1–P3 of the first pass: P1 against the frozen family reference formally
failed (`bandmax 6.937835%`, `pointmax 7.759296%`, `R_2500 = 1.01311998`,
`bands_failed=42`, `numeric_pass=False`); P2 failed forever
(`numeric_pass=False`; TE `amp_D1=2.0696%`); P3 PASS
(`α_lensed(TT)=+0.7342%`, `α_lensed(EE)=+0.7400%`). Direct validation of
the operator on the two CAMB inputs: TT/EE bandmax `0.01684%/0.01803%`
(GR) and `0.01699%/0.01813%` (FAM), TE `0.00107%/0.00109%`
(`diag_summary.json`).

#### 5. P1 and A/B amendments (✅)

**P1** (`амендация_P1_эталон_и_dc0_контроль_20261217.md`, sha256
`df66de55…`): the old reference `camb_linear_ref_family_l2508_20261216.npz`
(sha256 `4f2a6028…`) and the built-in `camb_cl`/`camb_lensed_ref` merge
compute ΛCDM `w=−1` with `omch2 = Oc·h²(1+ε) = 0.12001236`, `h=0.6733`
(no calls of `set_w_a_table`/`use_tabulated_w`), so the formal P1-FAIL is
a difference of backgrounds, not a physical verdict. For `dc=0.06`
there is no same-physics CAMB reference: `cs2=0` — a plateau `~0.955` at
`L≥3`, `cs2=1` — growth to `~1.24` and `~1.92` at `L=2, k=0.3`
(`compare_ph_camb_dc006.out`). P1 is checked on the dc=0 control against
the new separate reference `camb_linear_ref_dc000_l2508_20261217.npz`
(254 800 B, sha256 `52126116…`, md5 `d0227d22…`, JSON sha256
`c8d69e19…`, `params_sha256 e332039a…`) with the same 50-bands,
domains `L≤2000` / `2000<L≤2500`, pointwise tolerances `1.0%/1.5%`
and `R_2500 ∈ [0.99; 1.005]`; on FAIL — stop and diagnose. P1 of the
family is only G4-r2, PH finiteness/completeness and the `Cl_PP_dimless`
formula; P2 failed forever; P3 PASS.

**A/B** (`амендация_AB_прямая_валидация_20261217.md`, sha256
`c50ea08b…`): `ab_systematics_20261217.py/.out` proves the
unattainability of `0.5%` for hybrid A: `A` vs `B` EE `0.910626%`, even
with the exact operator and GR `C_φφ` `B_grpp` vs `A_lin` EE `0.927063%` in
`[850,900)` (`[750,800)` `0.541207%`, `[900,950)` `0.491214%`);
`B` vs `B_grpp` ≤ `0.0386%`. The new procedure: (1) direct validation of
the operator on the two frozen CAMB inputs against CAMB
`DoLensing=True` with the former `0.5%` threshold; (2) χ² robustness —
the statuses of all domains and of the EE-rule trigger must match between
A and B, `Δχ²(B)−Δχ²(A)` is printed without a threshold; A remains
official, B is the robustness check. The old JSON/script are not
overwritten.

#### 6. dc=0 control and the pole (✅)

Pre-registration `dc0_kontrol_prereg_20261217.md` (sha256 `7172b3e8…`,
17.12.2026 09:55 UTC). The clean tabulated `w(a)` from the background
fields `cmb_bg_family_m09_dc000_ai1e8.npz` (sha256 `5fb6e479…`):
`w=(x²−y²)/(x²+y²)`, `y²=m_bg²u²/(6E²)`, `m_bg=0.9`, `a≥10⁻⁴`,
`n=5334`, `w∈[−0.9999999999999377, −0.8828840704944063]`; the noisy
stored table (`w_raw∈[−1.0911,−0.1060]`, 671 clamped) rejected;
`nnu=neff=2.994` is better than `neff_eff`. Reference:
`z*=1089.29971290`, `r*=146.35930310`, `rdrag=149.05962124`,
`chi*=14058.12402`; `PP` at
`L=2/10/100/500/1000/2000/2500` — `8.449210589·10⁻⁹ / 5.337908100·10⁻¹¹ /
5.966412875·10⁻¹⁵ / 1.681515709·10⁻¹⁸ / 3.236534882·10⁻²⁰ /
5.171206135·10⁻²² / 1.320281881·10⁻²²`. The bug of
`diag_p1_scan_dc000.py` (`table_from_bg`: `stored` and `3oc` both give
`3Oc·a⁻³`) is noted in the diagnostics; the dc000 rows on the noisy table
are historical diagnostics only.

Pole: `k_pole(a)` from `1.504039562·10⁻¹⁴` (`a=7.625894·10⁻⁶`) to
`0.3506002239647887` (`a=1`), `x∈[−0.202419, +3.223·10⁻¹⁵]`, one sign
change; it crosses all 2267 rows exactly once
(`crossings_sum=2267`, `uniquidx=True`). The regular form with a
transported `Φ` contains no division by `D`. Eight test points
(⚠️ diagnostics): `0,40,80,87,88,89,1133,2266` — all finite, zero rows
none; `nfev_full` `7249/8945/11888/12763/12931/13009/1010911/2284157`;
selected `our/ref` at `L≥3` for medium/high `k` — `1.000014…1.001050`,
at `L=2` at `k≈0.13–0.3` — `1.06–1.57`.

Run `50025797528` (`cmb-run`, created 17.12.2026 09:56:10 UTC,
`headSha=300a867…`): `tag=dc000_l2708_20261217`,
`bg_tag=family_m09_dc000_ai1e8`, `physical_bg=true`, `lmax=2708`,
`n_uniform=10000`, `ztc=20000`, `num_mode=cand_R9_tc1e11`, 16 shards,
`excluded` empty; it ended in `failure` (9/16 shards, 21 indices
`131…165`, `Factor is exactly singular` in Radau; full log
`логи_20261217/run_50025797528_failed.log`, sha256 `d92f2fd7…`).
The cause is the adaptive `num_jac` on the structurally zero columns
`Db`/`Dc`; on 18.12.2026 the exact pattern `jac_pattern_family` (13 groups;
1143 nnz at `LMAX=120`) and the explicit sparse Jacobian
(`make_sparse_family_jac`) were introduced, the tolerances not changed;
locally `idx=131` passes (`nfev_full=24604`, `max|Y|=127.0727`, differences
from `ref_R10`/BDF in TH/EH/PH ≤ `3.42·10⁻¹⁰`/`2.43·10⁻⁷`/`7.80·10⁻¹⁰`
rel.) and all 21 failed indices pass (`failed=0/21`); the dc=0.06 physics on
5 indices matches r2 to `6.15·10⁻⁹` (TH). Report —
`диагностика_и_фикс_dc0_radau_якобиан_20261218.md`, commit `307aa0f`.
Full restart of the dc=0 block: run `50287540779` (`cmb-run`, branch
`fix-radau-jac-20261218`, created 18.12.2026 11:39:02 UTC),
`tag=dc000_l2708_20261218`, 16 shards, the same inputs; on 18.12.2026
11:44 UTC 16/16 `in_progress`. Run `50287540779` completed at 16:40:14 UTC:
16/16 shards `success`, but `merge` — `failure` (shards 7–9 stopped by
`timeout 18000`, 25 rows missing; locally 2242/2267, file sha256
`c61578d5…`). Recovery run — `50352039693` (`cmb-run`, branch
`fix-radau-jac-20261218`, created 18.12.2026 17:40:53 UTC,
`shard_list=[7,8,9]`, `resume_run_id=50287540779`), at 17:41:25 UTC
shards 7, 8, 9 `in_progress`; report —
`диагностика_провала_merge_50287540779_20261218.md`, logs —
`логи_20261218/`. The full product, `check_dc000_product_20261217.py`,
the dc000 tail and the rerun of `lensed_chi2_verdict_20261217.py` are
ahead; ⏳.

**The dc=0 final (18.12.2026).** ✅ Run `50352039693` — `success`
18.12.2026 18:24:00 UTC: block `2267/2267`, `excluded=[]`, `TH/EH/PH`
finite, no zero rows, `ks` bitwise equal to the grid; full log 1541 lines
sha256 `a5d40de6…`; metadata `solver=cand_R9_tc1e11`
(`cmb_sha256=ded97d94…`), `lmax=2708`, `n_uniform=10000`,
`bg_sha256=5fb6e479…`, `grid_sha256=581b22d5…`,
`a_tc=4.999750012499375·10⁻⁵`, `a_start=10⁻⁶`. The dc=0 tail
(`50360907850`) — 16/16 `tail-shard` `success` (last at 20:04:14 UTC),
merge attempt 1 — a GitHub network error (`exit 128`), not physics; only
the merge was rerun — attempt 2 `success` 20:07:22 UTC, run completed
20:07:23 UTC; 71/71 (`k=0.309136…2.524460`, `Δln k=0.03`,
`LMAX(k)=max(120, ceil(1.3·k·η_rec))`), merge without
`--allow-incomplete`. Final product
`cmb11b_cl_dc000_l2708_20261218.npz` (149,269,854 B, sha256
`2ab5ecd6…`), tail checkpoint `cmb11b_checkpoint_dc000_l2708_tail_20261218.npz`
(sha256 `b4032867…`), `tail_tag=dc000_l2708_tail_20261218`,
`PH_tail=(71,2707)`; full logs `run_50360907850_full.log` (3276 lines,
sha256 `1d9e9c38…`) and `…_attempt2_full.log` (3672 lines, sha256
`6849d2d1…`). P1-dc0 — **PASS** (`check_dc000_product_20261217.py`,
JSON `dc0_check_product_20261218.json` sha256 `393130d2…`): `problems=[]`,
`formula_rel_diff=6.66·10⁻¹⁶`, `block_done=2267`; against the
same-physics reference `camb_linear_ref_dc000_l2508_20261217.npz`
(sha256 `52126116…`) on the full 2267 rows: `D1=0.368102%` (≤0.5%),
`D2=0.042900%` (≤1.0%), pointwise `0.495688%` (≤1.0%) and `0.047089%`
(≤1.5%), maximum at `L=502`, `R_2500=0.99952911`, 5 sign changes
(`229,268,337,561,2215`), `failed_bands=[]`; the diagnostic variant with
`[87,88,89]` excluded — `numeric_pass=false`, not the main verdict.
P1-family — `NOT_APPLICABLE_NO_SAME_PHYSICS_CAMB_REF`
(`p1_family_camb_applicable=false`): there is no admissible same-physics
CAMB reference for δc=0.06; the defective historical
`camb_linear_ref_family_l2508_20261216.npz` (actually ΛCDM `w=−1`) is not
rewritten. The official χ² verdict — **PASS** (`lensed_chi2_verdict_20261217.py`,
JSON `lensed_chi2_verdict_20261218.json` sha256 `6435e89e…`, started
20:10:13 UTC): `full_613` `621.277544` versus `GR,NL` `1278.097187`
(`Δχ²=−656.819644`), `linear_lmax_le_1000` `288.683415`
(`Δχ²=−433.120203`), `nonlinear_lmax_gt_1000` `330.795706`
(`Δχ²=−219.299301`), `lmax_le_1500` `492.957840`
(`Δχ²=−569.903281`, no threshold); `p1_numeric_pass=true`,
`p1_dc0_numeric_pass=true`, `p1_family_camb_applicable=false`,
`p2_numeric_pass=false`, `p3_pass=true`, `ab_ok=true`,
`ab_operator_ok=true`, `ab_chi2_robustness_ok=true`,
`ee_rule_trigger=false`, `preference_family_over_GR_full_lt_-175=true`.
P2 failed forever; P3 PASS (`α_lensed` TT `+0.7342%`, EE `+0.7400%`);
A/B PASS (operator `GR_lin` `0.01684%/0.01803%/0.00107%`,
`CAMB_family_linear_input` `0.01699%/0.01813%/0.00109%`; χ² A/B statuses
agree). The verdict — "the model survives the strongest available CMB
test; compatibility, not proof"; nonlinear lensing is not included — a
declared limitation of the paper (hybrid A with the GR nonlinear kernel;
the linear prediction B at `l>1000` failed). Criterion 4 is closed;
record — `запись_финала_dc0_хвост_P1_chi2_20261218.md`.

---

## 3. Contradictions and how they are resolved

| # | Contradiction | Verdict |
|---|---|---|
| 1 | The protocol "closed" vs "all δc≠0 under recomputation" | The full profile of §4.4 closed on 05.12.2026; the conclusion — a weak trend without a robust preference for a mass |
| 2 | "The track exactly on w0+wa=−1" vs "residuals up to 0,21" | Both are true for different things: the exact track of the model = −1,00; the CPL fit of distances gives −1,03…−1,21 |
| 3 | 6,4σ vs 6,8σ vs 6,0σ | **Closed on 03.12.2026, all three dead:** 6,8σ — the track on the old background; 6,4σ — family/min. approach; 6,0σ — step 1 by Mahalanobis; the ellipse basis is not reproducible (ΛCDM gives 4,60σ instead of 3,1σ), and the input was taken from the full w_eff, not the w of the field. The replacement is the direct CPL fit (§2.3, §4.5) |
| 4 | "The field gains energy, x crawls upward (x≈δ)" vs the canon B (x0<0) | The v3 phrase mixes branch A (x0>0) with the direction of the energy of branch B. The canon B: DM gives away, the field gains, x0<0 |
| 5 | Normalization: to recompute or not | Do not recompute: step 1 is already the canon; the anomaly −0,49 is in 2б-2.3 |
| 6 | ISW 0,64/0,69/0,78 | Resolved: 0,6375 is the honest mode, 0,779 without radiation, 0,6914 contaminated by the decaying mode |
| 7 | "σ8 only upward" | Not necessarily: it depends on the sign/branch; under recomputation |
| 8 | The definition of s is missing | The identity s′ = 2sḢ cannot be rigorously verified while s is undefined |
| 9 | **The table Р‑2 (δc≠0) is not reproducible on the recorded equation.** All its rows come out only at δc of the opposite sign (δc = −0,1 instead of +0,1) | Resolved: the system is invariant under (u, x, δc) → (−u, −x, −δc). The numbers of Р‑2 are valid, but **the δc sign label in them is flipped**, and branches A/B stand in the reverse order. The Bianchi identity holds in both conventions (R(0)=3,000000), so the closure check does not catch this shift — only the physics catches it: with the recorded sign the field rolls downward, while in Р‑2 branch B goes from +0,461 to +1,273, i.e. upward |
| 10 | **The sign of r_MH in `machine2.py` is flipped:** +0,46 instead of −0,45. χ² ΛCDM = 17,56 instead of 10,27 | Fixed on 02.12.2026 against the official DESI DR2 files. Physics: at a fixed D_V the estimates of D_M and D_H anticorrelate. **The protocol reference of 17,74 inherited the same error**, so all Δχ² cross-checked against it must be re-verified |
| 11 | **Two different background normalizations in adjacent steps.** 2c-3.3.1 computed χ² at a fixed Ωm = 0,314; the reconstructed solver holds Ωm = 0,300 (Ωφ(0)=0,70, Ωb=0,05). Hence "Δχ² = −3,4" and "−1,37" are not different answers but different questions | Recorded 02.12.2026. −3,4 = the return of Ωm=0,314 to the ΛCDM optimum (13,74 → 10,3); −1,37 = the gain at Ωm=0,300. **Updated 02.12.2026: neither of these normalizations is Planck-consistent (§2.12); at the Planck normalization and δc = 0 the value −1,374 shrinks to −0,313 (m = 0,60), i.e. to 0,56σ, and loses to ΛCDM by AIC/BIC. At δc = 0,06 (the channel) −1,374 comes back (8,700) together with consistency with Planck — but at the price of two parameters (§2.13).** The former vertex M\* = 1,11 is also not reproduced: at Ωm=0,300 the vertex is M = 1,52; at Ωm=0,314 it is M = 2,02; the 1σ of the profile is [0,64; 2,05] |
| 12 | **The row order of Lyα.** In the official DESI DR2 file Lyα goes as (D_H, D_M), while all other bins go as (D_M, D_H); in `machine2.py` Lyα was written as (D_M, D_H) | Caught only by per-entry pulls: feeding the `machine2.py` vector into the field read in the file's order gives χ² = 132 074 with otherwise normal components. Rule: build predictions by the rows of the file (`qty`), not by the list of bins |
| 13 | **The "bimodality" (M, δc) is a pair of branches A/B, not two solutions.** The modes (M=1,18; δc=0,05) 57% and (M=0,95; δc=0,22) 43% | Verified 02.12.2026: on all 12 nodes of the grid with δc≠0 branch A is worse than B by 0,3…5,3 units of χ². Once this is seen, the bimodality disappears — one minimum remains. The phase-space measure gives weights 0,49–0,52, i.e. the branch-selection rule does not affect the result |
| 14 | **"Δχ² = −2,7 by DESI+CMB" is not reproduced.** The grid on the official covariance gives −1,61 at δc=0,03, and even that does not pay for the extra parameter (AIC +1,76) | The cause — the one-way coupling (R(0)=3,10/2,94) and the old covariance. **What is true:** by BAO alone the channel does not pay for itself, and δc = 0 lies within 0,5σ of the vertex. **What changed on 02.12.2026:** at the Planck normalization the channel has a different job — it removes the 4σ tension of the background (§2.13), and there it nearly pays for itself (Δχ² = −1,896 at a threshold of −2). So "not supported" refers to BAO, not to the model as a whole |

### 3.1. A general numerical rule: interpolation in oscillator integrals

**The rule.** If an interpolated function enters an integral with an oscillating kernel (`∫ S(χ) j_l(kχ) dχ`, line-of-sight, filters, etc.), the interpolant must be twice continuously differentiable (C²) over the whole integration interval. Piecewise-linear and PCHIP interpolations are not allowed: their second derivative jumps at every node, and the oscillating kernel turns these steps into a spurious high-frequency contribution. As the number of nodes grows, such an error decreases more slowly than that of a C² spline, and on a working grid it can exceed the error of a smooth interpolant by orders of magnitude.

**How to check.** Compare against a dense reference grid by the absolute error normalized to the global maximum of the function, not only by the relative error at the nodes: near the zeros of `Θ_l` the relative error is meaningless. Agreement of two runs with each other only confirms the absence of step noise; it does not verify the correctness of the source `S(χ)`.

**The special case of §4.9.** At `k = 0,02` and `n = 10000` PCHIP gives a relative error of max 5,9 (at a node near a zero of `Θ_l`), an rms of 0,15 and an absolute error of 5·10⁻⁴ of the global maximum; `CubicSpline` — 1,2·10⁻², 4,5·10⁻⁴ and 5·10⁻⁶ respectively. Therefore `CubicSpline` is used in the projection: this is a consequence of the rule, not a separate choice of 11b.

### 3.2. Reproducibility: three tolerance levels

**The rule.** "Bitwise" and "within tolerance" are different checks, and
the level is chosen by the pair of runs, not by convenience.

| Level | Pair of runs | Criterion |
|---|---|---|
| A | one machine, one binary: repeat, merge versus one process, phone versus phone | `array_equal`, exactly 0 |
| B | one architecture, different hosts: x86 shard versus x86 shard | `max\|Δ\| / max\|ref\| ≤ 1·10⁻⁵` |
| C | different architectures: ARM (phone) versus x86 (shards) | `max\|Δ\| / max\|ref\| ≤ 1·10⁻⁴` |

The measure is the absolute difference normalized to the global maximum of
the array (§3.1): `Θ_l` and `C_l^TE` cross zero, and a relative measure
there is meaningless. `C_l^TE` at `l > 800` is diagnostic only; the gate
for TE is `l = 30–800`.

**Basis (measured, §1.91).** The same code on two hosted runners gives
`2.4·10⁻⁷` in `TH` and `1.9·10⁻⁷` in `TE`; the same code on the same host
gives exactly 0. The reason is different CPUs and different `libm`
implementations selected by glibc via CPUID; the adaptive LSODA step
amplifies the last-bit difference to `10⁻⁸`. So level B is the physical
limit of the platform, not a relaxation for convenience: it is 42 times
above the measured noise and 10 times below the numerical floor `10⁻⁴`.
Level C rests on the lower bound of the floor, `0.01%`: it cannot be
relaxed further — `2·10⁻⁴` is already the upper bound of the floor, and
`10⁻³` (0.1%) would not distinguish a real shift from noise.

**Scope.** The tolerance is an execution-equivalence criterion, not a
physical one: numbers enter the canon from the run itself, and carrying
`C_l` between runs "by tolerance" is forbidden. The word "bitwise" applies
only to level A. Exceeding the tolerance means stop and diagnose the cause,
not raise the threshold. The cross-check against `ztc20k` uses level C and
only at `l ≥ 30`: low `l` is determined by the dead code (§1.59), not by
the platform. The gate is executed by `tools/compare_runs.py --level A|B|C`:
it prints `max|Δ|/max|ref|` per `l` band and returns 1 on excess.

---

## 4. What must be done (in order, with criteria)

**Rule:** do not start a computation until the conventions are frozen. Otherwise the numbers will "drift" again.

1. **Freeze the conventions.** The sign (Q_c = +δcρcφ̇/M, Q_φ = −Q_c), the normalization (½m²φ², m = 2^(−3/4)M), the branch prior A/B, the phase convention for oscillating nodes.
   *Criterion:* one paragraph in this file, marked "frozen", and no computation violates it.
2. **Build the canonical background solver.** The variables (x, y, u, Ωr, Ωb, Ωc), the exchange from the very start, shooting over φ_i onto Ωφ(0) = 0,7, both branches.
   *Criterion:* R(0) = 3,000000 at every node; the closure 10⁻¹⁴; convergence 10⁻¹¹.
3. **Recompute the δc≠0 rows.** w_eff(0), branches A/B, the distances D_M, D_H.
   *Criterion:* reproduce the canonical **−0,4397 / −0,2688 (B)** and **−0,5086 / −0,3482 (A)** — already done, `solver.py` (§2.6). The old −0,5153/−0,3563 and −0,4327/−0,2610 — ⛔ the label of the other sign of δc.
4. **A direct 13-component χ² on the canons** (the main verdict):
   4a — ✅ **DONE 02.12.2026** (`profile_m.py`): the profile over M at δc=0 gives M* = 1,52, χ²_min = 8,896, Δχ² = −1,374 (1,17σ) on the base of χ²_ΛCDM = 10,27.
   ⚠️ **At Ωm = 0,300.** At the Planck normalization Δχ² = −0,313 at m = 0,60 (§2.12) — that is the verdict.
   The protocol's 1,11 ± 0,21 and −3,4 are not reproduced (contradictions 10–11);
   4b — ✅ **DONE 03.12.2026** per the protocol of §4.4: the grid (m, δc), branch B, variant A;
   the profile re-verified on 05.12.2026 and formally closed (§4.4); the branch weights taken — A is cut off by the data at all nodes (§7, blocker 3).
   *Criterion:* for §4.4 — the mass criteria of §4.4.
5. **CPL — only an illustration.** The main verdict is the direct χ². A CPL fit with a valley profile (χ²≤1) and the Mahalanobis; fix a single object of comparison.
6. **Growth and RSD on the canonical backgrounds.** D″ + (2+Ḣ/H)D′ = 1,5Ωm·μ(δc)·D.
   *Criterion:* δc→0 reproduces the ΛCDM growth to 10⁻⁴; the direction of σ8 is determined, not postulated.
7. ✅ **ISW on the honest base of 0,6375**: the baseline closed (§4.7: EdS 0, ΛCDM 1, matter+Λ 0,610); the full k-weighting with the survey kernel and the family ISW — machine 11.
8. **Evidence.** AIC/BIC and lnZ; fix the AIC arithmetic (k=2).
9. **The Bianchi identity to the end.** Define s, verify s′ = 2sḢ in sympy; the FD residual — on three grids.
10. **Re-assemble the protocol** — only after 2–8, with new numbers and without the old ones.

### 4.1. Protocol: the renormalization of the background to Planck (✅ DONE 02.12.2026; the protocol written BEFORE the computation)

Written in advance so that the change of the canon is traceable, not "it just happened".

**What changes.** Currently the background is set by hand: Ωb = 0,05, Ωφ(0) = 0,70 → Ωm = 0,300. After the step the background is set by Planck: ω_b = 0,02237, ω_c = 0,1200, and Ωb, Ωc, Ωφ are derived from them.

**How it is computed (the fixed point).** The parameter is Ωm. For each Ωm:

1. Ωb = 0,157126·Ωm, Ωc = 0,842874·Ωm — this fixes ω_b/ω_c = 0,1864 (Planck);
2. Ωφ(0) = 1 − Ωm − Ωr — the solver normalization;
3. `solver.node(0.9, 0, B)` → E(a) → a BAO fit by a single constant A = c/(H₀r_d);
4. r_d = 147,09 Mpc (Planck), h = c/(A·r_d);
5. ω_c = Ωc·h²; one solves for Ωm at which ω_c = 0,1200.

There is one equation because the ratio ω_b/ω_c is fixed by step 1: ω_c = 0,1200 automatically gives ω_b = 0,02237.

**The machine control.** The same code on ΛCDM must give Ωm ≈ 0,299, h ≈ 0,690 and a χ² differing from the free BAO fit (10,271) by no more than 0,1 — for ΛCDM the ω_c prior costs almost nothing. **Not** 0,3153: the Planckian Ωm = 0,3153 also relies on the distance to last scattering, which this fixed point does not have. If the control gives 0,3153 — the Planckian Ωm has leaked into the code by accident; if it gives something far from 0,299 — the error is in the fixed point, not in the model.

**Criteria.**

- ✅ the step is accepted if the fixed point converges (|ω_c − 0,1200| < 1e−5) and the ΛCDM control passes;
- ⚠️ "the Planck price for BAO" = χ²_BAO at the new normalization minus 8,897 (the family δc = 0 at Ωm = 0,300). This number enters the canon as a separate row;
- ⛔ if the fixed point does not converge at Ωm ∈ [0,28; 0,36] — the model is incompatible with Planck at any Ωm, and this is recorded as a result, not bypassed by tuning.

**What will be rewritten if the step passes:** §2.1 (a row "the Planck normalization" added), §2.3 (the vertex and χ² on the new background), §2.11 (the column "the required Ωc(0)" becomes exact), §7 blocker 2 (closes), §8 (the verdict).

**What does not change:** the structural algebra (§2.4), the conventions (§2.5), R(0) = 3, the sign of r_MH, the profile over Lyα. They do not depend on the background normalization.

### 4.2. Protocol: the lower bound in mass (✅ DONE 02.12.2026; the protocol written BEFORE the computation)

**The problem.** At Ωm = 0,300 shooting loses the bracket between m = 0,20 and 0,25 (`no bracket: m=0.2`). At the Planck normalization Ωm and h depend on m nonlinearly, so the wall may come earlier or later — not known in advance.

**What is known analytically, not from the computation.** As m → 0 the field decouples, and the family degenerates into ΛCDM. So the limit is known exactly:

    χ²(m → 0) = χ²_ΛCDM = 10,348   (the Planck normalization)

This makes the second bracket **unnecessary in substance**: we know where the profile is heading.

**The criterion of a "sufficiently small mass".** m_suff is the smallest mass for which at least one of the following holds:

- **(a)** |χ²(m) − 10,348| < 0,05 (within rounding), or
- **(b)** the trend is monotonic over three consecutive nodes, and a linear extrapolation to m → 0 lands in 10,348 ± 0,05.

If (a) or (b) is met — the absence of a bracket below is a solver limitation, not one of the data, and the mass verdict is closed: the minimum is internal, the boundary understood.

**If neither (a) nor (b) is met before the wall** — this is recorded as an open question, and the mass verdict is bounded below ("m is no smaller than such-and-such"), not declared final.

⛔ **Forbidden:** declaring the minimum a boundary one merely because the computation stopped. The solver wall is not a property of the data.

**The result (02.12.2026).** Criterion (b) is met: χ² = 10,278 / 10,234 / 10,187 at m = 0,25 / 0,30 / 0,35, monotonically toward the limit of 10,348; below m = 0,20 shooting loses the bracket. The minimum is internal (m = 0,60), the boundary understood, the second bracket not needed. The numbers — §2.12.

### 4.3. Protocol: the joint fit BAO + Planck with the transfer ε(δc) (✅ DONE 02.12.2026; the protocol written BEFORE the computation)

**The question.** Planck measures ω_c **at recombination**, not today. If the δc channel raises ρc toward recombination by ε, then the Planckian ω_c = 0,1200 corresponds to a today's ω_c(0) = 0,1200/(1 + ε), i.e. a **smaller** one. That is exactly what was missing: at Ωm = 0,300 the model gives ω_c(0) = 0,11503 (−4,1σ).

The key difference from §10.1: there h was wrongly frozen and Ωc turned. Here what is frozen is not h but the Planckian **ω_c(rec)**, and Ωm is solved through it — this is a legitimate equation, because ω_c(rec) is a measured quantity, not a model parameter.

**Two bounds, both mandatory.**

| variant | how it is compared with Planck | status |
|---|---|---|
| **B** (conservative) | ω_c(0) = 0,1200, no transfer | the lower bound of the effect; already computed (§2.12) |
| **A** (with transfer) | ω_c(0)·(1 + ε) = 0,1200 | the upper bound of the effect; computed now |

⛔ Variant A **must not** be quoted as a result without the words "an upper bound":
ε is computed from the background, without the modified growth and the ISW.

**How it is computed (two Planckian constraints, not one).** The channel couples only ρc, so **baryons are not transferred**: ω_b(0) = ω_b(rec) = 0,02237. Only ω_c is transferred. So the ratio ω_b/ω_c **today is no longer Planckian** — it is 0,1864·(1 + ε). Freezing it, as in §4.1, is not allowed here: that would give ω_b = 0,02237/(1 + ε) = 0,0212 at ε = 5,5%, i.e. −7,8σ.

For each pair (m, δc) a system of two equations in (Ωm, h) is solved:

1. Ωb = 0,02237/h², Ωc = Ωm − Ωb, Ωφ(0) = 1 − Ωm − Ωr;
2. the solver node → E(a) and ε = e^{δc·Δu} − 1 from the same node;
3. a BAO fit over A → h_BAO = c/(A·r_d), r_d = 147,09 Mpc;
4. the equations: **(ω_c(0)·(1 + ε) − 0,1200 = 0)** and **(h − h_BAO = 0)**.

The second equation is needed because h enters Ωb = 0,02237/h²: BAO and Planck must yield the same h. The system is solved by Newton's method with a numerical Jacobian (2 extra nodes per iteration, ~5 iterations).

**The control:** at ε = 0 the system must reduce to §2.12 — there the ratio ω_b/ω_c = 0,1864 and ω_b = 0,02237 hold simultaneously, so the solutions coincide. That is the check that the two constraints do not conflict in the limit δc = 0.

**An error of the first edition of the protocol caught (before the first result).** Initially it said here "Ωb = 0,157126·Ωm, as in §4.1" — i.e. the ratio ω_b/ω_c was frozen **today** while only ω_c was transferred. That would have given ω_b(0) = 0,02237/(1 + ε) = 0,0212 at ε = 5,5%, i.e. **−7,8σ** from Planck. The error is that the channel couples only ρc; baryons are conserved and cannot be transferred. Fixed before the launch; the computation was stopped and rewritten. The fifth case of one class in a day: a quantity taken in one configuration survived a change of configuration.

ε depends on Ωm weakly (it is the field excursion), but freezing it is **forbidden** — that is exactly the error of §10.1. So ε is recomputed from the same node at **every** step of the root search: the equation is solved self-consistently from the start, without external iterations. More expensive (6–8 nodes per root instead of 2), but leaves no room for "a frozen quantity that survived its own computation".

**The machine control.** At δc = 0 it must be ε = 0 and a reproduction of §2.12: m = 0,9 → Ωm = 0,3165, h = 0,6706, χ² = 10,596. If it does not match — the error is in the implementation of the transfer, not in the model.

**Criteria.**

- ✅ the channel is justified if, at the Planck normalization, it gives Δχ² ≤ −2 versus variant B (the AIC threshold at +1 parameter) **and** Ωm returns to the BAO optimum of 0,2975 ± 0,005;
- ⚠️ if −2 < Δχ² < 0 — "it eases but does not pay for itself", recorded as a trend;
- ⛔ if Δχ² ≥ 0 — the channel does not help even by CMB, and this is a final negative verdict on the only live application.

**What was rewritten per the result:** §2.11 (the status and the direction table), §2.13 (variant A added), §8 (the CMB verdict), §10.1 (the table stays ⛔, but its conclusion returned through the legitimate route). The CMB blocker remains: the spectrum has not been computed.

**What this step does not do:** it does not compute a real CMB spectrum. It is a test of direction and magnitude through a single transfer, not a replacement of the Boltzmann code. The full spectrum is a separate module (machine 11), and without it the CMB verdict stays an "indication", not a "measurement".

#### The result (02.12.2026, `joint_cmb.py`, `joint_cmb_m09.log`)

The control converged exactly: δc = 0 → 0,3165 / 0,6706 / 10,5957.

| m | δc | Ωm | h | ε | ω_c(0) | χ² | Δχ² versus B |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,90 | 0,03 | 0,3124 | 0,6702 | +1,74% | 0,11794 | 10,171 | −0,425 |
| 0,90 | 0,045 | 0,3072 | 0,6713 | +3,37% | 0,11609 | 9,374 | −1,222 |
| **0,90** | **0,06** | **0,3002** | **0,6733** | **+5,53%** | **0,11371** | **8,700** | **−1,896** |
| 0,90 | 0,10 | 0,2739 | 0,6822 | +14,14% | 0,10513 | 12,940 | +2,344 |

**By the protocol criteria: ⚠️ "it eases but does not pay for itself."** Both conditions are met except the threshold: Ωm returns to the BAO optimum (0,3002 versus 0,2975, a deviation of +0,0027 — inside ±0,005), the tension with Planck is removed, but Δχ² = −1,896 **falls short of −2 by 0,10**. This is not nitpicking: −2 is exactly the price of one parameter by AIC, and the channel does not work it off.

**What this means and what it does not.** The criterion was written before the computation, and the result landed in the middle column, not in ✅. It must not be recorded as "the channel confirmed"; recording it as "refuted" is also wrong (this is not ⛔). The precise wording — in §2.13 and §8: the model stops being excluded but does not become preferred.

### 4.4. Protocol: the two-dimensional profile (m, δc) (CLOSED 05.12.2026; the criteria written BEFORE reading the result)

**The question.** §2.13 claims that the channel "flips the mass preference upward": at δc = 0,06 the heavy field beats the light one (8,700 versus 9,420). But this is a comparison of two points, not a profile. For m = 0,60 only δc = 0,06 was searched. If the light field has its own optimum δc ≈ 0,045, which gives χ² ≈ 8,8–8,9, the claim would weaken to "the mass is not determined even with the channel".

**What is computed.** A grid m ∈ {0,60; 0,75; 0,90} × δc ∈ {0,045; 0,060; 0,075}, branch B, variant A (with the transfer), the machine `joint_cmb.py`. Plus the already-known rows of δc = 0 at the same masses. Before the run, 8 new nodes were expected (~8 min each); the control repeat of 05.12 recomputed all 12 rows of the profile.

**The criteria (before the result).**

- ⛔ **"it pulls the mass upward" refuted** if the min over δc at m = 0,60 gives χ² ≤ 8,80 (i.e. within 0,10 of 8,700). Then the mass is not determined, and the "flip" is an artifact of having searched only one point for the light field.
- ⚠️ **weakened** if the min at m = 0,60 falls into 8,80…9,20: the direction exists but within 0,5 χ².
- ✅ **confirmed as a direction** if the min at m = 0,60 > 9,20 and the gap between the masses is > 0,5 χ² over the whole range of δc.
- In any outcome, the δc optimum is recorded separately at each mass: if it shifts with the mass, then δc and m are degenerate, and §2.13 must say so.

**What the protocol does not do.** It does not turn the grid into a posterior: AIC is computed at each point with k = 3 (m, δc, A); ln Z is not computed. The profile over (m, δc) is a map, not a proof.

#### The result (05.12.2026; `report_profile_m_dc_20261205.md`)

The full profile computed by the current version of `joint_cmb.py` with two workers on CPU 6–7. The command and the SHA-256 of the sources/inputs are recorded in the report. The ΛCDM control: Ωm = 0,3165, h = 0,6706, χ² = 10,5957; all 12 rows converged.

| m | δc | Ωm | h | ε | χ² | Δχ² versus ΛCDM | ΔAIC versus ΛCDM (k=3) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,60 | 0 | 0,3075 | 0,6805 | 0,00% | 10,036 | −0,313 | +3,687 |
| 0,60 | 0,045 | 0,2982 | 0,6825 | +2,97% | 9,259 | −1,090 | +2,910 |
| 0,60 | 0,060 | 0,2913 | 0,6850 | +4,98% | 9,420 | −0,929 | +3,071 |
| 0,60 | 0,075 | 0,2827 | 0,6884 | +7,53% | 10,817 | +0,468 | +4,468 |
| 0,75 | 0 | 0,3116 | 0,6760 | 0,00% | 10,154 | −0,195 | +3,805 |
| 0,75 | 0,045 | 0,3023 | 0,6773 | +3,17% | 9,118 | −1,231 | +2,769 |
| 0,75 | 0,060 | 0,2953 | 0,6795 | +5,26% | 8,860 | −1,489 | +2,511 |
| 0,75 | 0,075 | 0,2867 | 0,6826 | +7,90% | 9,608 | −0,741 | +3,259 |
| 0,90 | 0 | 0,3165 | 0,6706 | 0,00% | 10,596 | +0,247 | +4,247 |
| 0,90 | 0,045 | 0,3072 | 0,6713 | +3,37% | 9,374 | −0,974 | +3,026 |
| **0,90** | **0,060** | **0,3002** | **0,6733** | **+5,53%** | **8,700** | **−1,648** | **+2,352** |
| 0,90 | 0,075 | 0,2915 | 0,6760 | +8,26% | 8,792 | −1,556 | +2,444 |

The `ΔAIC` in the map uses the k = 3 prescribed by the protocol for the profile (m, δc, A), including in the δc = 0 rows. For a separate nested model with δc strictly fixed at zero, k = 2; its profile minimum has AIC = 14,04 (§2.13). These two comparisons must not be mixed.

**Applying the criteria.** At m = 0,60 the minimum is 9,259: above the refutation threshold of 8,80 and slightly above the softening interval up to 9,20. The confirmation condition fails: at δc = 0,045, m = 0,60 beats m = 0,90 by 0,116; the minima of m = 0,75 and 0,90 differ by 0,160. So a robust gap of >0,5 over the whole range of δc is absent. By the pre-registered thresholds the outcome fell into neither the positive nor the negative category: **not refuted, but not confirmed either; the mass is not determined by this grid**. The grid minimum is at m = 0,90, its upper edge; the global minimum is not established. δc* shifts from 0,045 at m = 0,60 to 0,060 at m = 0,75 and 0,90, pointing to a degeneracy of m and δc.

At the best point Δχ² = −1,648 versus ΛCDM, but ΔAIC = +2,35 versus ΛCDM; the χ² gain does not make the family preferred. This is a discrete profile, not a posterior.

#### The archived table before the full recomputation (kept for provenance)

Until 05.12.2026 there was no report on the full profile, so the values below were not used as current results. The state was corrected by the report `report_profile_m_dc_20261205.md`; the table is kept as a historical record. The nodes δc = 0,030 and 0,100 for m = 0,90 were taken from the separate computations of §4.3 and are not part of the new grid of §4.4.

#### The preserved historical values (not a result)

χ² over BAO at the Planck normalization; bold — the minimum over δc at the given m.

| m \ δc | 0 | 0,030 | 0,045 | 0,060 | 0,075 | 0,100 | min |
|---:|---:|---:|---:|---:|---:|---:|---:|
| **0,60** | 10,035 | — | **9,259** | 9,420 | 10,818 | — | **9,259** |
| **0,75** | 10,154 | — | 9,118 | **8,860** | 9,608 | — | **8,860** |
| **0,90** | 10,596 | 10,171 | 9,374 | **8,700** | — | 12,940 | **8,700** |

**The historical interpretation (before the full recomputation):** earlier it was recorded from this table that the channel "pulls the mass upward". It was replaced by the conclusion of the table above: the direction is not robustly confirmed.

**The archived caveat (not the current conclusion):** the former reading of the table called the mass conclusion "a confirmation on the edge". It is not the current verdict; see the application of the pre-registered criteria above.

#### The Gaussian prior and the 1σ interval over δc at m = 0,90 (✅ DONE 05.12.2026)

**Status.** The archived numbers of §4.6 reproduced and recorded in `Отчёты-расчётов/report_joint_cmb_prior_20261205.md`; the protocol — §4.6. The ΛCDM control with the prior: `χ²_total = 10,3276` versus the archived `10,3274`, the prior term `0,0087 < 0,01`. The node `m = 0,9, δc = 0,06`: `8,678` versus the hard `8,700`, a change of `−0,022 < 0,1`. The hard equality did not distort the vertex.

| δc | χ² (prior, min over Ωm/A) | Δχ² versus the best (8,678) | source |
|---:|---:|---:|---|
| 0 | 10,596 | 1,92 | a hard row, the prior ≈0 |
| 0,030 | 10,171 | 1,49 | an archived estimate, not recomputed |
| 0,045 | 9,187 | 0,51 | **measured** |
| **0,060** | **8,678** | **0,00** | **measured** |
| 0,075 | 8,745 | 0,07 | **measured** (the archived estimate 8,72 replaced) |
| 0,090 | 10,469 | 1,79 | an archived estimate, not recomputed |

The 1σ interval: conservative edges over the grid **δc ∈ ≈[0,039; 0,090]**; exact crossings of Δχ² = 1 — ≈[0,037; 0,085]. The edges are interpolated between the points; at 0,045/0,060/0,075 the prior minima were computed by `joint_cmb_prior.py`, at 0,030/0,090 — archived estimates.

**Edge hygiene (09.12.2026).** The upper edge `[0,039; 0,090]` and the crossing `0,085` rest on the archived estimate `10,469` at `δc = 0,090`; the hard grid of §2.13 has no `0,090` node (it has `0,100`). The `≈1,4σ` conclusion **does not depend** on the edge: it follows from the measured `χ²(0) = 10,596` and `χ²(0,06) = 8,678`, `Δχ² = 1,92`. The interval is therefore quoted as a **bracket**, not as a closed result. Re-measuring `0,030`/`0,090` is a separate run (`joint_cmb.py` for the hard centres + `joint_cmb_prior.py`), in a separate directory, so as not to overwrite the §2.13 hard grid on which the family run stands. The window is after the background and before the full 2267 run; the re-measurement is not put on the critical path.

**The substantive conclusion.** δc = 0 is not a "lower bound outside the interval" in any grand sense but at a distance of ~0,05 (≈0,9χ²) from the best. "The channel is needed" is a ≈1,4σ statement, not a major win. The interval [0,039; 0,090] is wider than the expected 0,05–0,06; the upper edge is derived from the profiled prior, not from the single point δc = 0,06. For m = 0,60 the interval is wider still — δc = 0 there gives Δχ² = 0,78 < 1, i.e. the light field with the transfer is not "justified" even at 1σ.

**What this changes in §2.13.** The conclusion "the channel flips the mass preference upward" is confirmed by the profile; the conclusion "δc = 0,06" remains "δc = 0,045…0,06 depending on m". The step in δc (0,015) is sufficient to see the shift of the vertex; the 1σ interval was obtained by a linear/quadratic interpolation of χ²(δc) at fixed m.

### 4.5. Protocol: the CPL projection and the distance to the ellipse (✅ DONE 03.12.2026; the criteria written BEFORE the computation)

**The question.** In §2.3, before the recomputation, there stood a table "the CPL distances of the track to the DESI+CMB ellipse" (6,8σ for M = 1,68) marked ✅. But its input — the (w0, wa) of the model, taken from the old background — was there, while the ellipse basis itself was never cross-checked. One must obtain the number anew and check what it even means.

**What is computed (`cpl.py`, without a solver call at each step).**

1. **The exact track.** From the solver node one takes w_eff(a) = −1 − (2/3)·dlnH/dlna on the grid a ∈ [0,3; 1]. This is not a fit but an identity for the background.
2. **The CPL projection.** w(a) = w0 + wa(1−a) is fitted to w_eff(a) by a weighted least squares over the same interval. One gets the (w0, wa) point of the model — and the projection residual, which shows how well CPL describes this track at all.
3. **The projection control.** For ΛCDM the projection must give exactly (−1, 0) with a zero residual. If not — an error in the sign or the weights.
4. **The distance to the ellipse.** The Mahalanobis with the published numbers of §2.3 (w0 = −0,752 ± 0,057; wa = −0,86 ± 0,22; ρ = −0,975), σ = √Δχ².
5. **The own valley.** Independently of the published ellipse — a direct CPL fit to the same 13 points of DESI DR2: (Ωm, w0, wa), E²(z) in closed form. Control: at (w0, wa) = (−1, 0) it must reproduce 10,271 / 0,2975 / 29,5246.
6. **A single object.** One object of comparison is fixed: "the track of the family at the Planck normalization, the vertex over m" — not the M = 1,68 of the old table.

**Criteria.**

- ✅ the table of §2.3 is confirmed if the Mahalanobis distance of ΛCDM reproduces the stated 3,1σ (±0,2) and the distance of the track — 6,8σ (±0,3);
- ⚠️ if ΛCDM does not give 3,1σ, the ellipse basis in §2.3 is not the one used for measuring; then the whole "distance" column is marked ⛔, and only the direct fit of item 5 counts;
- ⛔ "CPL kills the family" is not considered established while the distance is measured to an ellipse whose center itself is not reproduced on ΛCDM.

**What the protocol does not do.** CPL is a **projection** (a two-parameter approximation), not a model. The distance to the ellipse measures how much the track resembles a CPL variant of ΛCDM and says nothing about the quality of the family by BAO.

#### The result (03.12.2026, `cpl.py`, `report_cpl.md`)

- **Control 1 passed:** at (w0, wa) = (−1, 0), χ² = 10,27106, A = 29,5255.
- **Control 2 failed:** ΛCDM gives 4,60σ to the ellipse of §2.3, not 3,1σ.
- **The track projection:** Planck m = 0,60 → (−0,9497, −0,0734), the sum −1,023, rms 0,0014; Ωm = 0,300 m = 0,90 → (−0,8871, −0,1645), the sum −1,052, rms 0,0032. The structural w0 + wa ≈ −1 confirmed.
- **The direct fit:** a valley with a minimum χ² = 5,640 at Ωm = 0,38, w0 = −0,240, wa = −2,508; the AIC better than ΛCDM by 0,63 (empty).
- **By the criteria: ⚠️ the second criterion fired** — the ellipse basis is not the one used for measuring. The "distance" column of §2.3 → ⛔; "CPL kills the family" → not established. The table of §2.3 rewritten with the numbers above.

**A side finding (for unification).** In `profile_m.chi2_lcdm` and `desi_dr2_check.py` radiation enters as a **constant** Ωr = 2,469·10⁻⁵, not as Ωr(1+z)⁴. Physically the latter is right, but it gives the control 10,2747 instead of 10,27104. The difference of 0,004 does not affect the conclusions, but `cpl.py` was brought to the constant so that the control converges; at some point this should be unified.

---

### 4.6. Protocol: Planck as a Gaussian prior instead of a hard equality (✅ DONE 05.12.2026: the archived numbers reproduced; the criteria written BEFORE the computation)

**The objection to §2.13.** The system requires ω_c(rec) = 0,1200 **exactly**, while Planck gives σ(ω_c) ≈ 0,0011 (≈ 1%). A hard equality is a zero error of Planck, and it makes the vertex over δc **sharper than it is**: the narrow interval 0,045–0,10 is partly bought not by the data but by the absence of an error. This is exactly the class of error as contradiction #11: a quantity (the σ of Planck) thrown out and its place taken by a point.

**What changes.**

1. The constraint becomes a Gaussian prior for **both** models:

       χ²_total = χ²_BAO(A) + ((ω_c(0)·(1+ε) − 0,1200)/0,0011)²,

   where for ΛCDM ε = 0 (no transfer) and for the family ε comes from the same node.
2. **The parameters are (Ωm, A), not (Ωm, h).** Under the hard equality h was tied to A via h = h_BAO; under the prior there is no root, and a free h together with a profiled A would be a double count of the same normalization. So A is a parameter, and h = c/(100·A·r_d) is **derived**, with ω_c(0) = (Ωm − ω_b/h²)·h² computed from it. This makes the system self-consistent at every point, not only at the root.
3. **The parameter count for AIC.** With the prior, Ωm is no longer determined by an equality, so k_ΛCDM = 2 (Ωm, A), k_family = 4 (m, δc, Ωm, A). The difference k_family − k_ΛCDM = 2 is the same as before (3 − 1), so **the AIC difference is comparable with the old one, but the absolute values are not**.

**The recombination convention is fixed here: z_rec = 1100, a_rec = 1/1100** (as in `machine.py`). `A_REC` in `joint_cmb.py` and `cmb_transfer.py` brought to 1/1100. The former numbers of §2.13 were computed at 1/1101: there ε is 5,533% versus 5,527% — a shift of 0,006 percentage points, below the quoting precision (ε is given to 0,01%). One control point is recomputed at 1100 so that this claim is verified, not merely stated.

**Criteria.**

- ✅ the prior is accepted if ΛCDM pays ≈ 0 (χ² 10,348 + prior term < 0,01) and the χ² of the family changes by less than 0,1: then the conclusion of §2.13 did not depend on the hardness;
- ⚠️ if the χ² of the family **falls** by more than 0,5 — the hard equality did distort the vertex, and §2.13 must be rewritten with the new numbers;
- the interval of δc is given by Δχ² = 1 (1σ) from the profile over δc at fixed m; the width of the interval is the main result of this step;
- ⛔ if the 1σ interval of δc includes 0, the wording "the channel is needed" is withdrawn regardless of the AIC.

**The results (05.12.2026; the report `report_joint_cmb_prior_20261205.md`).**

- ✅ The first criterion: ΛCDM with the prior `χ²_total = 10,3276` (the archive `10,3274`), the prior term `0,0087 < 0,01`; the family `m = 0,9, δc = 0,06` — `8,678` versus the hard `8,700`, a change of `−0,022 < 0,1`. The hard equality did not distort the vertex; the conclusion of §2.13 stands.
- ✅ The 1σ interval: conservative edges `δc ∈ ≈[0,039; 0,090]`, exact crossings `≈[0,037; 0,085]`; `Δχ²(δc = 0) = 1,92` → "the channel is needed" at the level of ≈1,4σ.
- The profile: 0,045 — 9,187; 0,06 — 8,678; 0,075 — 8,745 (measured; the archived estimate 8,72 replaced); 0,030/0,090 — archived estimates.

**The fixed bug of the `lcdm` mode.** `joint_cmb_prior.py` started from `hard_center(0.9, 0.0)` — the family row `m = 0,9, δc = 0`, not ΛCDM. The local optimizer stayed nearby and gave `χ²_BAO ≈ 54`, `χ²_total ≈ 69,9`. Starting from the canonical `h = 0,6890` returns `10,3276`. The fix is one line; the physics unchanged; the diff is in the report.

**What the protocol does not do.** It does not replace the CMB spectrum: the prior is still one number (ω_c at recombination), not TT/TE/EE. The sign of the ISW contribution of the channel is undetermined and may act **against** ε (see §7, blocker 7), so all numbers with the transfer remain an upper bound.

#### The control (03.12.2026; reproduced 05.12.2026)

ΛCDM with the prior: Ωm = 0,2992, h = 0,6895, ω_c(0) = 0,11989, χ²_BAO = 10,3173, the prior term 0,0101, **χ²_total = 10,3274**. Against the hard 10,348 — a price of 0,02. The first half of the criterion ✅: ΛCDM barely feels the prior.

The reproduction of 05.12.2026 after fixing the start: Ωm = 0,2993, h = 0,6895, ω_c(0) = 0,11990, χ²_BAO = 10,3189, the prior 0,0087, **χ²_total = 10,3276**.

**Why this is not a tautology.** In the hard solution ω_c(rec) = 0,1200 by construction, so the prior term there is zero, and the minimum with the prior can only be **below** the hard χ². The magnitude of this gain is the answer to the question of whether the hard equality distorted the vertex: if it is < 0,1 — it did not (✅); if > 0,5 — it did (⚠️, rewrite §2.13). An order-of-magnitude estimate: a 1σ shift by the prior (Δω_c = 0,0011) corresponds to Δh/h ≈ 0,5% and ΔA ≈ 0,15; the BAO curvature in A is about 290, i.e. a 1σ excursion costs ~3 units of χ². So the optimum sits deep inside 1σ, but the gain may well be 0,1–0,5 — that is computed, not guessed.

#### The result: a check at m = 0,9, δc = 0,06 (03.12.2026)

A minimum over (Ωm, A) with the prior, `joint_cmb_prior.py`, z_rec = 1100:

| | the hard §2.13 | with the prior |
|---|---:|---:|
| Ωm | 0,3002 | 0,2996 |
| h | 0,6733 | 0,6737 |
| ε | 5,53% | 5,53% |
| ω_c(0) | 0,11371 | 0,11360 |
| χ²_BAO | 8,700 | 8,668 |
| the prior term | 0 (by construction) | 0,01 |
| **χ²_total** | **8,700** | **8,678** |

A gain of 0,022 < 0,1 → **✅ the hard equality did not distort the vertex.** The shifts of Ωm (−0,0006) and h (+0,0004) are within the grid step. So Planck could have been taken by equality, but now this is **verified**, not assumed.

**Incidentally, the convention was also checked.** The same node at z_rec = 1100 gives ε = 5,53% (5,527%); at 1101 it was 5,533% — a shift of 0,006 pp, χ² unchanged. The claim of §5 "below the quoting precision" confirmed by a number.

### 4.7. Protocol: ISW (computationally-methodological) (✅ DONE: the baseline 03.12.2026;
the family ISW — machine 11; the criteria written BEFORE the computation)

**The question.** How much ISW contribution does the family (a massive field + the δc transfer) add to the ΛCDM channel, and how does this ISW/ΛCDM relate to ΛCDM — especially to EdS. The numbers "ISW/ΛCDM = 2,1–4,5" of table 3.1б are invalid: they were computed on an un-settled baseline Φ₀/Φ_rec (0,64 / 0,69 versus the anchor 0,78) — **§7 blocker-6; the closure deferred this** ("the open ISW tail — not a recomputation but a deferred step 4").

**What is computed.**
- the full ISW and the k-weighted ISW with the survey kernel — separated;
- tests on the backgrounds EdS and matter+Λ;
- normalization to the baseline Φ₀/Φ_rec = 0,6375 (the honest growing mode; the controls of f: 0,6927 / 0,7718 — the literature), the variant 0,78 — without radiation (the approximation on which the old 2,1–4,5 was normalized).

**The boundaries of the module.** Module 7 is responsible only for the baseline (EdS / matter+Λ / ΛCDM); the contribution of the family requires the modified growth of perturbations and is computed in machine 11. A number "the ISW of the family" from module 7 — ⛔.

**The conventions (frozen here):** the baseline Φ₀/Φ_rec = 0,6375; the old normalization (2,1–4,5) — to 0,78 — is recorded as an artifact. The modified growth of perturbations and the ISW contribution of the channel in the spectrum are machine 11, not 7.

**Criteria.**
- ✅ EdS: Φ₀/Φ_rec = 1,000000 **and** ISW_EdS = 0 — these are two different controls: the normalization of the potential (D ∝ a → Φ = const) and the physical absence of ISW; "ISW/ΛCDM = 1" mixed them;
- ⚠️ if the ISW×galaxies cross-correlation agrees with ΛCDM at 10–20%, and the 2× enhancement gives 5–10σ — a serious constraint, but only after the baseline is settled (that is why module 7 was opened after it, not before);
- ⛔ if, after the recomputation, the number 2,1–4,5 disappears from the "honest" base — "ISW is the main tension" falls out of our reach.

**What the protocol does not do.** It does not measure directly; it computes the predicted ISW ratio on specific backgrounds and clusters and compares with EdS.

#### The result (03.12.2026, `isw.py`, `report_isw.md`)

**First — a machine revision.** The first version of `isw.py` took `state_at(...)[0]` — the background field u, not the metric potential Φ — and formulated the EdS control as "ISW/ΛCDM = 1". This mixed the normalization Φ₀/Φ_rec with the physics: in EdS D ∝ a, Φ = const, hence ISW_EdS = 0. The machine rewritten: Φ ∝ D(a)/a, the integral ∂Φ/∂t, the backgrounds EdS / matter+Λ / ΛCDM.

| background | Φ0/Φrec = r | A = 2(1−r) | A/A_ΛCDM |
|---|---:|---:|---:|
| EdS | 1,000000 | 0,000000 | 0,000000 |
| matter+Λ (0,78) | 0,778997 | 0,442005 | 0,609635 |
| **ΛCDM (the honest mode)** | **0,637484** | **0,725033** | **1,000000** |

**Controls.** EdS: r = 1,000000, A = 0 — ✅; ΛCDM: r = 0,637484 — ✅; matter+Λ: r = 0,778997 versus 0,77901 — ✅; the total-variation integral agrees with 1−r to 4,3e-10 (ΛCDM) and 4,3e-15 (matter+Λ).

**The artifact of 0,78.** A(0,78)/A(ΛCDM) = 0,610, i.e. the old normalization understated the ISW by a factor of 1,640; the old 2,1–4,5 on the honest base rescale into 1,28–2,74. This is a normalization shift, not a computation of the family.

**The boundaries.** The family ISW (δc ≠ 0) is not computed: one needs δφ, δc, Φ, Ψ — machine 11. The k-weighted ISW requires the survey kernel and P(k); not computed here. The full ISW is single-mode, without a projection.

**The verdict.** ✅ The baseline closed; module 7 closed as the methodological base. The family ISW and the CMB spectrum — module 11. The external replication of this base — §5.11: EdS and matter+Λ confirmed; the ΛCDM row of the replication is not independent.

### 4.8. Protocol: the perturbations of the coupled system — μ(k,a), Σ(k,a), growth (machine 11a)
(⏳ 03.12.2026; the criteria written BEFORE the computation)

**The question.** Does the channel (δc ≠ 0) change the growth of DM perturbations and the potential, on which scales and by how much; does it enhance or suppress σ8 and ISW.

**Why a separate protocol.** Module 11 in §6 was recorded as a single item "TT/TE/EE + the modified growth". These are two different machines with different controls: the perturbations of the coupled system (11a) and the spectrum (11b). Mixing them in one run means having no verifiable stage at all. So 11 is split, with the criteria below.

**What is computed (11a).** A linear system in the Newtonian gauge, conformal time: the field χ = δφ/M_Pl, DM (δc, θc), baryons (δb, θb) uncoupled, the metric (Φ, Ψ). The coupling β = δc in units of M_Pl; the source of the field is −a²βρcδc — the sign is consistent with the background (□φ − V,φ = +βρc gives in FRW φ̈ + 3Hφ̇ + V,φ = −βρc, which is what stands in `solver.py`); the fifth force enters the Euler equation of DM as Ψ + βχ. The derivation of the equations — in the report; the canon carries the result.

**The coupling sign (closed 09.12.2026).** The canonical coupling is β = +δc. The `solver.py` background gives φ″ + 3φ′ + V′ = −δc ρc and dlnρc/dN = −3 + √6 δc x, whence δc′ = −Θc + βχ′, Θc′ = … + (k²/H²)βχ, χ″ = … − 3βΩcδc at β = +δc. At positive β and δc the field source is negative, χ < 0, the force correction (k²/H²)βχ < 0 — attraction. The earlier `perturb.py` used β = −dc in all three terms: that is χ → −χ, so μ ∝ β² and the growth did not change, while χ changed sign. Fixed 09.12.2026. The QS-ISW of 11a does not depend on the sign (A is built from D(a)); the sign of the ISW with the field is checked in 11b.

**Approximations (fixed).** Quasi-static: k ≫ aH and k ≫ H; the terms with Φ′ and the metric in the field equation omitted. For growth and σ8 this is standard; for the ISW on the horizon it is not, so the ISW of 11a is tagged "quasi-static" and does not enter the verdict (the honest ISW is 11b).

**The output.** μ(k,a) = G_eff/G, Σ(k,a) (lensing), D(k,a), f(k,a), the ratio of σ8 to ΛCDM, QS-ISW.

**Readiness criteria (all mandatory).**
1. δc = 0 at any m: D(k,a) matches `growth.py` to 1e-3; Φ₀/Φ_rec = 0,637484 (§4.7).
2. The heavy field: m/H₀ = 300, k = 0,001 h/Mpc (k ≈ 4,3 H₀): μ = 1 ± 1e-3 — the field does not manage to respond on scales beyond the Yukawa radius 1/(am).
   *A correction of 03.12.2026, before the physical run:* the first edition said "m/H₀ = 30, k ≤ 0,1", but that is deep **inside** the radius 1/(30H₀) ≈ 100 h/Mpc, where μ must be 1+2β², not 1. The test showed exactly that (1,0113 at β = 0,1). The error was in the criterion, not in the code.
3. m → 0, k ≫ aH: μ = 1 + 2δc² ± 1e-3 (Damour–Nordtvedt); at δc = 0,1 this is 1,020.
4. k → 0: D(k, a = 0,5) reaches a plateau — on superhorizon scales there is no growth in k (compare the two smallest k; D(1) = 1 by definition and unfit for this).
5. δc > 0 ⇒ μ ≥ 1 at all k: the fifth force attracts. A violation is a sign error, not physics; the run in that case is invalid.

**Criterion 6 (the stability of QS-ISW).** Added 03.12.2026. In the first edition it was **not met**: 0,8795 (normalized at z = 1000) versus 0,8709 (z = 300), 0,86% at a threshold of 0,5%. The reason is not physics but the k-conversion of the test: k = 0,1 h/Mpc at z = 300 is no longer quasi-static, so g(300) = 1,36 versus 1,57 for `machine.py`. On 09.12.2026 the criterion was reformulated in the QS zone, k = 1e-4 h/Mpc (l ≈ 1): 1,0677 versus 1,0701, difference 2,4e-3 < 5e-3 — ✅. Criterion 4 (the plateau) was also moved to k = 1e-5…1e-3. Consequence: QS-ISW remains ⚠️ a diagnostic not because the criterion failed, but because it is the quasi-static growth part, not the full ISW; the honest ISW on the horizon is only 11b.

**The boundaries.** 11a gives neither TT/TE/EE nor an honest ISW on the horizon (that is 11b). The numbers of 11a must not be quoted as a CMB constraint.

#### The result (03.12.2026, `perturb.py`, `report_perturb.md`)

A system of 6 equations (§4.8) solved for three nodes; the coupling sign β = +δc (closed 09.12.2026), the enhancement μ ∝ β², so it does not depend on the sign of δc.

**Controls 1–6 — all ✅ (11/11, 09.12.2026):** δc = 0 against `growth.py` (max|ΔD| = 1,9·10⁻⁴); m = 300 → μ = 1 (0,999991); Ωb = 0, m → 0 → μ = 1 + 2δc² (1,005003 versus 1,005; 1,020011 versus 1,020); the plateau of D(0,5) at k = 1e-5…1e-3; μ ≥ 1 at δc > 0; control 6 — 1,0677 versus 1,0701, difference 2,4e-3 < 5e-3.

| m/H₀ | δc | μ(0), k = 0.1 h/Mpc (= 299.8 H0) | 1 + 2δc²Ωc/Ωm | f(0) | f(0), β = 0 | D_family/D_GR (z=1) | A_QS/A_GR |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,6 | 0,06 | 1,006012 | 1,00600 | 0,51505 | 0,51349 | 0,99853 | 0,958 |
| 0,9 | 0,06 | 1,006006 | 1,00600 | 0,51470 | 0,51315 | 0,99855 | 0,959 |
| 1,5 | 0,10 | 1,016684 | 1,01667 | 0,51827 | 0,51405 | 0,99614 | 0,893 |

**The unit of k (09.12.2026).** The earlier header `μ(0), k = 0.1` without units is history only; the numbers above are at `k = 0.1 h/Mpc = 299.8 H0`. At `k = 0.1 H0` (2998 times smaller) `μ(0) = 1.000072`, the Yukawa factor `k²/(k²+m²) = 0.0122`; the table does not imply `k`-independence at `k ≲ m`.

**What this means.**
- The fifth force gives +0,6% (δc = 0,06) and +1,7% (δc = 0,1) to the force on DM; this is exactly 2β²Ωc/Ωm and does not depend on k on RSD scales `k ≥ 0.01 h/Mpc` (the field is light). At `k ≲ m` the Yukawa suppression turns on: `μ(0, k = 0.1 H0) = 1.000072`; do not quote 1.006006 as the value at `k = 0.1 H0`.
- D(1)/D_GR(1) = 1 **by construction** (D is normalized at a = 1); the ratio is meaningful at z > 0: at a fixed amplitude today, the family grew stronger by 0,15…0,39% over z = 1…0.
- For module 6 (§5.7) this is a correction of 0,15…0,39% at z = 1 — 20 times smaller than the data errors; Δχ² changes by less than 0,01. No recomputation needed.
- QS-ISW (⚠️ a diagnostic): from `D(a)` the curve runs from +2,3% at `l ≈ 1` to −4,1% at `l ≳ 500`, zero near `l ≈ 8`; that is the growth part, not the full ISW. The magnitude and the sign with the field do not enter the verdict — 11b checks them.
- Σ = 1 is a prediction of the model (Φ = Ψ, the δρ_φ contribution suppressed by (H/k)²), not a number.

**The boundaries.** TT/TE/EE — 11b. The background is the solver one (Ωφ(0) = 0,7, Ωm = 0,2999), not the Planckian fit of §2.13 (Ωm = 0,3002): the numbers do not transfer here.

### 4.9. Protocol: CMB TT/TE/EE (machine 11b) (✅ step 0 on 05.12.2026; ✅ step 1 on 06.12.2026; ✅ step 2 — TT δc=0, criterion 1 — 06.12.2026; ✅ step 3 — TE/EE δc=0, criterion — 08.12.2026; ✅ G4-r2 16.12.2026 and tail 2708 r2; ✅ dc=0 control 2267/2267 + tail 71/71, P1-dc0 PASS, official lensed χ² PASS 18.12.2026, P3/A–B PASS; criterion 4 closed (compatibility, not proof; P2 failed forever, P1-family N/A, nonlinear lensing not included); P1 and A/B amendments ✅; the criteria BEFORE the computation)

**The question.** What is the spectrum of the family (δc ≠ 0) in TT/TE/EE, and does the channel change the sign and magnitude of ε versus the background estimate of §2.13.

**The base.** An intrinsic hierarchy: photons (T, E), baryons, DM, massless neutrinos; tight coupling up to z_tc, then the full hierarchy; line-of-sight. At stage 1 δc = 0: the field does not enter the perturbations, the coupling of DM to the field is off. The field and the coupling terms — step 4 (the family run). The control — CAMB 2.0.5 (a ready aarch64 wheel), on the same cosmology. The virtual environment lives outside the folder and disappears when the server restarts; it is recreated:

    python -m venv --system-site-packages /tmp/opencode/venv
    /tmp/opencode/venv/bin/python -m pip install --no-cache-dir camb

The system python 3.14 is under PEP 668, so install only inside the venv.

**Stage 1 — a TT/TE/EE control at δc = 0 (first TT, then TE/EE; the protocol before the run).**

- The control cosmology is the Planckian ΛCDM fixed point of §2.12: ω_b = 0,02237, ω_c = 0,1200, h = 0,6890, Ω_m = 0,2999. The historical Ω_m = 0,300 and the protocol Ω_m = 0,314 are not to be used here.
- CAMB 2.0.5 supplies the background and recombination (`H(a)`, η, x_e, opacity, visibility, τ); the intrinsic hierarchy and line-of-sight use these arrays as a fixed input. This isolates the test of the hierarchy/integration; it is **not** a test of a self-consistent recombination of the coupled model. For the family runs one needs one's own, or separately calibrated, recombination.
- The control initial parameters: A_s = 2,1·10⁻⁹, n_s = 0,965, k₀ = 0,05 Mpc⁻¹, τ = 0,054, T_CMB = 2,7255 K, N_eff = 3,046; massless neutrinos, as in the intrinsic hierarchy. This is a consistency test of the implementation, not a claim about full Planck modeling with a neutrino mass of 0,06 eV.
- The intrinsic and CAMB TT are compared for one control cosmology, identical initial parameters, no lensing, and in one convention: raw C_l in µK². If the intrinsic integrator returns a dimensionless C_l, it must be converted to µK² via T_CMB; comparing C_l with D_l, or a dimensionless C_l with µK², is forbidden.
- The mode normalization and C_l are fixed explicitly. `initial_tc` sets Φ₀ = 1 (`Dg = −2`, `Dc = −1,5`, `Dr = −2` at `a = 10⁻⁶`); this is a normalization to a unit initial potential, not to curvature. The chain is closed analytically: `C_l = (2/π)∫dk·k²·P_Φ·|Θ_l^{Φ=1}|²`, `P_Φ = (4/9)P_ζ`, `P_ζ = (2π²/k³)·A_s·(k/k₀)^{n_s−1}`, whence `C_l = (16π/9)·A_s·∫dlnk·(k/k₀)^{n_s−1}·|Θ_l^{Φ=1}|²`. The multiplier `8π²/9 = (16π/9)/(2/π)` is the transition `P_ζ → P_Φ`, not a discrepancy. CAMB defines `Weyl = (Φ+Ψ)/2`; the CAMB `Δ_l` is normalized to curvature (`ζ = 1`), so `|Δ_l^{CAMB}| = (2/3)|Δ_l^{Φ=1}|` and one must compare `|Θ_l^{Φ=1}|` with `(3/2)|Δ_l^{CAMB}|` (the sign — by convention), not with the `Weyl` from `get_time_evolution` without a separate calibration.
- First run a diagnostic computation, then a convergence check of the k-integral on a successive refinement of the grid. The readiness criteria below apply only after the numerical error of the grid is below the comparison tolerance. Family spectra, χ² and conclusions about the transfer are not computed at this stage.
- Run the computation only from the copies in `Расчётные-машины/Оптимизация/`, by two worker processes over independent k (not a multithreading of one ODE). After each completed k, atomically save the intermediate transfers and sync the checkpoint into `Linux/Данные-КМВ/`; every `.npz` from `Данные-КМВ/` and every `.npz` the computation reads or writes must be copied into `Linux/Чекпоинт/` under the same names, with the md5 of the copy and the original cross-checked — literally all of them, not only the ones needed by the current run (the registry: `Чекпоинт/INDEX.md`); after a restart, restore the latest checkpoint. If the grid or lmax do not match the checkpoint, stop and pick a new tag instead of overwriting the data. A sync error must be shown explicitly; the local computation and the checkpoint are not discarded. On an unexpected worker termination, repeat the remaining points with one worker; never relax the ODE tolerances automatically. Do not touch the original machines.
- The integrator must not store a dense interpolant of the whole ODE trajectory: output values are requested via `t_eval` only on the line-of-sight grid and at the stage boundaries. The accuracy is defined by the given rtol/atol and grid controls; memory savings do not change the physical system.
- A diagnostic lower tier (not for a C_l verdict):

      cd /tmp/opencode/Linux/Расчётные-машины/Оптимизация
      /tmp/opencode/venv/bin/python cmb11b_cl.py --nk 32 --lmax 1500 \
          --workers 2 --tag stage1_planck_diag --bg-tag stage1_planck

  The tag `stage1_planck` is an invalid archive; do not use it for a new computation.

**Readiness criteria** apply after steps 0–1 of the plan below: without an explicit normalization and a k-convergence they carry no force.
1. δc = 0: TT against CAMB ≤ 1% at 30 ≤ l ≤ 800 and ≤ 3% up to l = 1500; TE/EE — sign and phase, amplitude ≤ 5%.
2. δc = 0, any m: the spectrum does not depend on m (the field is uncoupled).
3. m/H₀ = 30: the family converges to the ΛCDM spectrum.
4. The family run: ΔC_l/C_l and the shift of the first peak; the sign of ε in the spectrum is compared with the background ε = 5,5% (§2.13).
5. χ² against Planck — only by the official TT/TE/EE files (when available, downloaded into `Первоисточники/planck/`); otherwise only ΔC_l/C_l, without substituting χ².

**Boundaries.** Without the Planck files χ² is not computed. "CMB untouched" — ⛔, until 11b is closed.

#### The current state (08.12.2026; steps 0–2 closed, the TT δc=0 merged, criterion 1 met; step 3 closed, the TE/EE criterion met (§1.77); the family channel ⏳)

**Status 08.12.2026 (E).** `E_l_uniform` is implemented; `cmb11b_cl.py` writes `EH`, `Cl_EE`, `Cl_TE` and the CAMB comparison. The 64-k pilot and the GitHub Actions smoke test passed; the numbers, conventions and data policy are in §1.76. The full 1606-k E run `47959809506` completed (1606/1606, 16/16) and the step-3 criterion is met; the numbers and the verdict are in §1.77. There is no family channel in the hierarchy.

**What was done.**
- `cmb11b_bg.py` — the background and visibility from CAMB (`x_e`, `opacity`, `visibility`) plus the conformal age η. The working file `Данные-КМВ/cmb_bg_stage1_planck.npz`: z* = 1089,90; r* = 144,450 Mpc; r_drag = 147,110 Mpc; η₀ = 3,242664; η* = 0,064469; Δη = 3,178194 (in units of H₀⁻¹); ∫g dη = 0,999998. In the code k is converted into H₀ units: k_code = k/H₀ = 87,03 at k = 0,02 Mpc⁻¹, so x* = k_code·Δη = 276,574. Substituting k in Mpc⁻¹ directly into η gives 0,064 — that is not x*. χ* = Δη·c/H₀ ≈ 13,83 Gpc — the distance to the last-scattering surface; r* = 144,45 Mpc is the sound horizon, and substituting r* for χ* is forbidden (a spurious x* ≈ 2,9).
- `cmb11b.py` — the intrinsic hierarchy in the Newtonian gauge: tight coupling up to z = 1200 (the working copy; in the step-0 diagnostics — up to z = 5000), then the full system (photons T/E, baryons, DM, massless neutrinos, lmax = 120), line-of-sight with analytic derivatives.
- `cmb11b_cl.py` — the TT spectrum by the formula `C_l = (16π/9)·A_s·∫dlnk·(k/k₀)^{n_s−1}·|Θ_l|²` (k in Mpc⁻¹), multiprocess. The formula corresponds to `Θ_l` at `Φ₀ = 1`; the derivation of the prefactor — in the step-0 protocol. On 08.12.2026 the driver also computes `EH`, `Cl_EE` and `Cl_TE` (§1.76); the full run and the step-3 verdict are in §1.77.
- `Данные-КМВ/cmb_bg_stage1_planck.npz` exported into `Чекпоинт/cmb_bg_stage1_planck.csv`: 6000 rows × 24 columns; an exact round-trip conversion verified.

**What was established (diagnostics, not a C_l verdict).**
- The background and visibility: `g-err = 1,97·10⁻⁶`, `∫g dη = 0,999998`; the background is fit as a fixed input.
- The metric at k = 0,02: the ratio `(Φ+Ψ)/Weyl_CAMB = 846,312` with a spread of `7,38·10⁻⁵` over z = 100…2000. CAMB defines `Weyl = (Φ+Ψ)/2` (`camb/symbolic.py`: `Phi_N + Psi_N − 2·phi = 0`), so the ratio of the intrinsic amplitude `(Φ+Ψ)` to the CAMB `(Φ+Ψ)` is 423,156. This is a diagnostic of the `get_time_evolution` output, not a mode rescaling: at k = 0,005/0,01/0,02/0,04 the same ratio is 973,7/1237,6/418,4/−132,3, i.e. it is not a constant. The ISW shape at k = 0,02 matches (a correlation of 0,999997), but the amplitude ratio of 424,2 is also not a universal factor. The mode normalization is closed analytically (see the protocol above), not via 423.
- The source at k = 0,02: `S/T_CAMB = 727,643` with a spread of `8,90·10⁻²` where g > 2% max. This is a ratio of source to source in different units (`S` in H₀, `T_CAMB` in Mpc⁻¹); `727,643·H₀ = 0,16725` — a dimensionless scale close to the transfer ratio of 0,144–0,168. A residual of ~10–15% is the difference in the composition of the source (monopole, ISW, Doppler, quadrupole), not a normalization factor of `C_l`. **A correction of 05.12.2026:** after `A_TC = 1/5000` the residual at `k = 0,02` is 0,28%; the number 727,643 remains a diagnostic of units, not a physical residual.
- The transfer at k = 0,02: the best constant ratio `Θ_l/Δ_l^CAMB = 0,1616`; the correlation 0,941; the residual after the constant 30,7% of the rms. After cutting `|Δ_l| > 0,2 max`, the medians over the bands are `0,1438` (l = 2–30), `0,1391` (30–100), `0,1770` (100–200), `0,1676` (200–300); the relative spread within the bands 0,50/0,44/0,40/0,06. A drift of ~23%; one constant cannot describe the transfer within 2%. **A correction of 05.12.2026:** this number was obtained by a trapezoid on a non-uniform ODE grid and is not a physical residual. On a uniform χ-grid with `η0 = b.eta0` the residual at `k = 0,02` is 0,28% after starting the full hierarchy at `z = 5000`; see the status of 05.12.2026 below and `report_step0_kscan_20261205.md`.
- The transfer at different k: the ratio `Θ_l/Δ_l` changes and flips sign; the old medians over different l bands (`0,01587` at k = 0,002; `0,12082` at k = 0,01; `−0,00750` at k = 0,035; `−1,28107` at k = 0,08) confirmed this but mixed k and l. A clean test at a fixed z = 1000: the metric ratio 973,7/1237,6/418,4/−132,3 at k = 0,005/0,01/0,02/0,04. The root cause of the discrepancy not established. **A correction of 05.12.2026:** the old medians mixed k and l and were a projection artifact; after the uniform χ-grid and `A_TC = 1/5000` the ratio at a fixed k is constant (`c = −1,50`), see the status of 05.12.2026 below.
- The hypothesis of a missed cross term in `g''` checked and rejected: `Bg.vis` contains `op1`, `op2` and the formula `op·e^{−τ}(op²−3·op·op1+op1²+op·op2)`; this specific error does not explain the discrepancy.
- The three ratios — 846/423 (the metric), 727 (the source) and 0,144 (the transfer) — belong to different objects. Step 0 showed: the mode normalization is set
  analytically (`Φ₀ = 1`, `P_Φ = (4/9)P_ζ`, the prefactor `16π/9`), not by the ratio of 423; 423 is a diagnostic of the `get_time_evolution` output, which is not `Δ_l^{Φ=1}`. For the CAMB `Δ_l` (`ζ = 1`) the proper comparison is `|Θ_l|` against `(3/2)|Δ_l|`; the observed ratio of 0,14–0,18 instead of 1,5 remains an open discrepancy of the implementation, not a normalization constant.
- The only valid checkpoint after the fixes: `Данные-КМВ/cmb11b_checkpoint_stage1_planck_losfix.npz`, 3/32 (indices 0, 1, 2; k = 10⁻⁵…1,94·10⁻⁵), `max|Θ_l| = 1,36·10⁻⁵`. This is a superhorizon tail (kχ* ≈ 0,14–0,27), not a spectrum; no C_l was built.

**What is invalid.**
- The full run of 32/32 and its `C_l` — an archive. After the discovery of two errors of the LOS source (the visibility derivatives; E₂), its `Θ_l` and `C_l` are not a measurement of the model and are not quoted in the canon. The files `cmb11b_checkpoint_stage1_planck.npz` and `cmb11b_cl_stage1_planck.npz` remain in `Данные-КМВ` only as an archive.
- The 32-point grid `k = 10⁻⁵…0,3` is diagnostic, not a basis for a C_l verdict. At `Δlnk = 0,333` the phase of the projection kernel `j_l(kχ*)` changes by `x*·Δlnk` ≈ 92 rad per step at k = 0,02 (about 15 periods) and ≈ 460 rad at k = 0,1; the kernel is unresolved. The acoustic period of the source in `ln k`, `2π/(k r*)`, gives 6,5 points at k = 0,02, 1,3 at k = 0,1 and 0,44 at k = 0,3; above k ≈ 0,05 it is unresolved too. The k-integral is unresolved; the convergence not tested.
- Criterion 1 on the corrected code **was not tested**. The wording "failed" refers to the invalid run and does not enter the current status.
- On 06.12.2026 TE/EE were not computed: `cmb11b_cl.py` had only TT. On 08.12.2026 the E transfer and TE/EE are implemented, the pilot and the smoke test passed (§1.76), and the full spectrum was computed and met the step-3 criterion (§1.77). χ² was not computed: there are no Planck TT/TE/EE files in `Первоисточники/`.

**The final computation of 11b** is a valid TT/TE/EE spectrum for δc = 0 passing criterion 1, plus the family `ΔC_l/C_l` and the first-peak shift for δc ≠ 0; χ² — only with the official Planck files available. The TT/TE/EE control at δc = 0 now exists: the full E run is closed and the step-3 criterion is met (§1.77); there is no family channel in the hierarchy; below is the plan by which the rest is obtained.

**Technically.** The old default `--tag stage1_planck` points at an invalid checkpoint. For the `losfix` branch, specify `--tag stage1_planck_losfix --bg-tag stage1_planck` explicitly; for the new steps — a new tag, without overwriting the archive.

#### The action plan before the first valid spectrum

**Step 0. The normalization audit (no grid, one k = 0,02).**
- Write out the chain `S → Θ_l → C_l` with explicit coefficients: the definition of `S`, `Θ_l = ∫S j_l dη`, the prefactor of `C_l`, the convention for `A_s` and `Φ₀`.
- Fix the factor 2: CAMB `Weyl = (Φ+Ψ)/2`; check what exactly `get_time_evolution("Weyl")` returns and compare `Φ+Ψ` with `2·Weyl` (or with `Weyl` if the output is already doubled).
- The mode normalization: `initial_tc` sets `Phi0 = 1`. The explicit translation: `P_Φ = (4/9)P_ζ`, `C_l = (2/π)∫dk·k²·P_Φ·|Θ_l^{Φ=1}|²` `= (16π/9)·A_s·∫dlnk·(k/k₀)^{n_s−1}·|Θ_l^{Φ=1}|²`. The multiplier 423,156 must not be used for this: it is not a constant in k.
- The prefactor `16π/9` is derived: `(2/π)·(4/9)·2π² = 16π/9`; `8π²/9 = 8,77` is the ratio `(16π/9)/(2/π)`, i.e. the transition `P_ζ → P_Φ`, not a discrepancy. For the CAMB `Δ_l` (`ζ = 1`) the equivalent formula is `C_l = 4π·A_s·∫dlnk·(k/k₀)^{n_s−1}·|Δ_l|²`; comparing with `16π/9` gives exactly `4/9`.
- Compare `Θ_l` with `Δ_l` in one normalization: `|Δ_l^{CAMB}| = (2/3)|Δ_l^{Φ=1}|`, i.e. `|Θ_l^{Φ=1}|` against `(3/2)|Δ_l^{CAMB}|` (the sign — by convention). The `Weyl` from `get_time_evolution` is unfit for this check without a separate calibration.
- Compare `Θ_l` with the CAMB `Δ_l` at k = 0,02 over l bands; decompose the contributions of `monopole`, `ISW`, `Doppler`, `quadrupole` separately, not only the total `S`.
- **Criterion:** `Θ_l/Δ_l` — a single constant within 2% over a reliable range of l after an explicit normalization, or a specific term found that produces the discrepancy. No `C_l` at this step: for it one needs a k grid (step 1).
- **If not met — do not launch the grid.**
- **Status 04.12.2026:** the chain written out and closed analytically; the constancy criterion not met: `Θ_l/Δ_l` = 0,144–0,177, a residual of 30,7%; the ISW at k = 0,02 gives 424,2 relative to CAMB, the monopole at l = 200 is about 0,18 of CAMB. The cause of the implementation discrepancy not established; do not launch the grid.

**Item 3. The self-consistent evolution of the metric and the initial conditions (04.12.2026; the protocol before the computation).**
- Check whether the turnaround of `Φ` is a consequence of the initial state: compute the residual `dΦ/dN − Phi_p/Hc` at `a = 10⁻⁶` for (a) the current `initial_tc`; (b) a state in which one variable (the CDM density) is expressed from the Poisson constraint while `Φ` evolves by (0-i); (c) the state after back-shooting from `a = 10⁻³`.
- If the residual does not vanish, resolve the coupling as differential-algebraic: exclude one variable (the CDM density) from the Poisson constraint and integrate the rest together with `Φ` by (0-i). This is a diagnostic variant: it does not replace the full system but checks whether a constant-`Φ` trajectory exists.
- The intermediate criterion: `|dΦ/dN − Phi_p/Hc| < 10⁻⁶` and `Φ = 1 ± 10⁻³` over `a = 10⁻⁵…10⁻⁴`.
- After that, repeat step 0 at `k = 0,02` and check `Θ_l/Δ_l` by the 2% criterion.
- Do not launch the k grid or steps 1–2 until the criterion is met.

- **Status 04.12.2026 (item 3, after the computation):** (a) with the current `initial_tc` and the NPZ background the residual is `−15,692`; the cause is the mismatch of `H_conf` and the sum of the NPZ densities by `2,2·10⁻⁴`. (b) A DAE with `Dc` excluded from the constraint (the NPZ background): `Φ` reaches `1,0466`, `Dc` reaches `−8,04`; the criterion not met. (c) on the background `3H² = a²(ρ + 3Ω_Λ)` (the `BF` background) the residual is `−3,7·10⁻¹¹`, i.e. `< 10⁻⁶`; no DAE needed. `Φ = 1 ± 10⁻³` over `a = 10⁻⁵…10⁻⁴` is not achieved: tuning the common velocity gives `Φ(10⁻⁵) = 1` but `Φ(10⁻⁴) = 0,95695`; this is a horizon crossing (`k/H ≈ 0,8`), and the CAMB `Weyl/k²` itself falls to `0,9697`. The shape of `Φ` agrees with CAMB within `1,3%`. A rerun of step 0 at `k = 0,02`: the amplitude of `Θ_l/Δ_l` rose from `0,144–0,177` to `−1,43…−1,58` (the expected `−3/2`), but the shape residual stayed at **30,7%**. Conclusion: the inconsistency of `Φ`/IC produced an amplitude suppression but does not explain the step-0 residual; the cause is in the source (`monopole`, `ISW`, `Doppler`, quadrupole). The criterion `Φ = 1 ± 10⁻³` over `10⁻⁵…10⁻⁴` is proposed to be replaced by a comparison of the shape `Φ/Φ_CAMB` within `2%` down to `10⁻⁴`, or to restrict `a ≤ 3·10⁻⁵`. Do not launch the grid or steps 1–2.

- **Status 05.12.2026 (step 0 closed):** the 30,7% was an artifact of the ODE-grid trapezoid, not a physical residual; a separate variant with origin `η[-1]` gave 9,38%. On a uniform χ-grid with `η0 = b.eta0` the residual at `k = 0,02` is 1,82% before the fix and 0,22% after starting at `z = 1500`. The cause of the low-k residual is the quadrupole: the full hierarchy started at `z = 1200` with `Pg = E0 = 0`, although `g(1200) = 0,335 g_max`; starting at `z = 1500` removes the missed source over `z = 1200…1500` (the quadrupole at `k = 0,005`: 79,5% → 2,17%). A start at `z = 1500` proved insufficient at high k: the closing of the first tight-coupling stage (`Db = 0,75 Dg`, `vb = 0,75 qg`) carries an error `O(k/opacity)`; at `k = 0,08` and `z = 1500` `k/opacity = 0,096`, which gives ≈7% to the acoustic amplitude (`c = −1,588`) with matching `Φ/Ψ` and `g` (0,01%). The final start is `z = 5000` (`k/opacity ≤ 0,008` for `k ≤ 0,08`). The final k-scan `0,005…0,08`: `c = −1,499…−1,502` (a spread of ≈0,20%), residuals of 0,11–0,58% at `LMAX = 120`; a re-projection of the saved sources up to `l = 300` — 0,11–0,56%, all bands ≤ 0,75%; `k = 0,08`, `l = 2–3` — 0,51% at `BessIntBoost = 10` (at `boost = 5` the `l = 2` mode has not yet converged). The CAMB reference — `BessIntBoost = 5`: at `boost = 2` the `l = 2` mode is truncated and flips sign for `k ≥ 0,03`; a manual projection of `T_source` confirms `boost = 5`. `LMAX = 400` does not change the result. The step-0 criterion met; the former blocking of the k grid and steps 1–2 lifted. The edit `A_TC = 1/5000` applied to the working copy after the diagnostics (monkey-patch in the runs). Report: `Отчёты-расчётов/report_step0_kscan_20261205.md`.

**Step 1. Convergence in k.**
- At fixed l = 200, 500, 800 compute `C_l` on 2–3 grids (e.g., 32 → 64 → 128 points in k, same range).
- Estimate the density by the kernel phase: four points per half-period of `j_l` require `Δlnk ≲ π/(4x*)`; at k = 0,02 this is 0,0028 (about 3,6·10³ points over the whole range), at k = 0,1 — 5,7·10⁻⁴ (about 1,8·10⁴). So 32 → 64 → 128 is only a first test, not a guarantee. If convergence is not achieved, replace the trapezoid in k by an adaptive or analytic integration of `j_l`, or restrict the range of k where the contribution to `C_l` is significant.
- The interpolation of the source in the projection — only C² (`CubicSpline`); PCHIP and linear are forbidden by the general rule §3.1.
- **Criterion:** the relative change of `C_l` between the last grids is below the comparison tolerance (1% at 30 ≤ l ≤ 800, 3% up to 1500). Only then does criterion 1 carry force.
- Fix the minimal density and range of k; keep the 32-point grid only as a diagnostic.
- **Status 06.12.2026 (working, step 1):** the log-uniform 128-point run (`5·10⁻⁴…0,15`, `Δln k = 0,0449`) stopped at 70/128 (`k = 0,0110868`; the checkpoint intact, no final `C_l`, the run reversible). The cause — quadrature aliasing: the kernel period `2π/χ* = 4,54·10⁻⁴` is constant in k, while the log-grid step `k·Δln k` grows, so the points per period `2π/(χ* k Δln k)` are 0,91 at `k = 0,0111`, 0,51 at `0,02`, 0,10 at `0,1`; above `k ≈ 0,01` the kernel is unresolved. The working grid is `grid_step1_var_pp6_3_kmax02.npy` (1511 points; `dk = 7,57·10⁻⁵`, 6 points per kernel period, up to `k = 0,02`, then `1,51·10⁻⁴`, 3 points, up to `0,2`); the 64 points of `kconv64` added. A free test against CAMB: 30–800 — median 0,1385%, p90 0,2699%, max 0,4360%; 800–1500 — 0,2312/0,4707/0,6158%; the criterion met. The run `stage1_planck_khybrid`; the worker count: **8 on cores 0–7 — the working mode by the user's decision; the reason — the load is not critical for the system** (the system outside the launcher is stable, active cooling, memory normal). At nearly the same `k` a point on 8 workers is not slower (a median of 191,4 s versus 201,8 s on 6); the throughput is higher by 20–40%; 6 — the reserve. The watchdog — 3600 s without a completed point, not a per-point timeout. The low end `k < 5·10⁻⁴` — a separate run (96 points, `10⁻⁵…5·10⁻⁴`; the boundary `5·10⁻⁴` shared with the main grid), the merge — `step1_merge.py`. Report: `Отчёты-расчётов/report_step1_workers_20261206.md`. **The outcome of the main run (06.12.2026, 13:42).** `stage1_planck_khybrid` completed: 1511/1511, 18 pool breaks, 0 hangs, 0 duplicates, no quarantine; the final `cmb11b_cl_stage1_planck_khybrid.npz` (18 184 268 bytes) and CSV (1499 rows, `l = 2…1500`) saved. The md5 of the inputs match the control (`cmb11b.py 523250a2…`, the background `5ab5d33f…`, the grid `09b3735a…`, the json `07cd221d…`). Cross-check with CAMB: max `|ΔC_l/C_l|` = 0,8752% at 30 ≤ l ≤ 800 and 1,0073% up to 1500 — criterion 1 met on the main grid; after merging the low end it must be checked again. `l = 2` and `5` give −58,6% and −45,8% (expected: the low end `k < 5·10⁻⁴` not computed), `l = 10` — 0,4%, `l = 30` — 0,6%. **The low end `k < 5·10⁻⁴`.** A separate block `stage1_planck_lowk` (96 points, LSODA, 8 workers) launched at 17:31; the low-end points take 884–1093 s; points 0–4 did not complete within 18 min. Stopped by the operator at 4/96 (indices 5, 6, 7, 95; the boundary `5·10⁻⁴` imported), the checkpoint intact; a marker "stopped by the operator, not a machine failure" added to the log. Relaunched under the same tag at 18:43 from 92/96. Radau at `k = 1,2286·10⁻⁵`: 992,0 s versus 1092,9 s (9% faster), but `max_rel` over `Θ_l` = 0,243, the criterion of 10⁻⁶ not met; at the seam `5·10⁻⁴` Radau reproduces the boundary bitwise but is 1,6 times slower than LSODA (21,3 versus 13,1 s). Decision — stay on LSODA, do not mix solvers, no second seam. The cost of the block recalculated from the measured `t(k)`: α = 2,572; scenarios of 5,0/17,0/24,0 CPU hours and 0,7/2,3/3,3 wall hours, realistically ~1,5 h. The expectation model for watchdog v2 — the measured `t(k)`, deadlines by p99 in bins. **The hierarchy closure.** Established: above `LMAX = 120` the hierarchy truncates to zero (`Jp[-1] = Gp[-1] = Ep[-1] = 0`), there is no closure `l/(2l−1)·(k/H)·Θ_{l−1}`. The hypothesis of a contribution of the truncation to the damping tail tested at `k = 0,1`: `LMAX 120→180` changes `Θ_l` by ≤0,1% at `l = 800` and ≤0,001% at `l ≥ 1000`; `n_uniform 10000→20000` — ≤0,001%. The truncation and the χ-projection resolution do not explain the 0,8% drift. The tight-coupling transition measured on 06.12 at the exact point `k = 0,0999417`: `z_tc = 20000` lowers the smoothed `Θ_l²` by about 1% in the band `l = 300–1200` (1,04% at 1300, 1,36% at 1400; the baseline `z_tc = 5000` reproduces `TH` bitwise). This is a signature at one `k`, agreeing with the `C_l` drift of +0,8% at 1200–1400 in sign and order, but not a confirmation: `C_l` is an integral over `k`. Confirmation or refutation will come from the comparison of the old and new `C_l` on the shared 1606 points (the criterion — 1.53); the zone `l > 1000` stays closed until that comparison. Reports: `report_step1_workers_20261206.md`, `report_step1_lowk_20261206.md`. **The low-end finish and the merge (06.12.2026, 19:41).** The block `stage1_planck_lowk` completed 96/96 in 3482,7 s (58 min) on 8 workers; 0 pool breaks (the kill at 17:51 — operator action, not a failure), 0 hangs, 0 duplicates, no quarantine. `step1_merge.py` added 95 points, the boundary `5·10⁻⁴` deduplicated, 1606 points in total, `k = 10⁻⁵…0,2`. Cross-check with CAMB: `l = 2/3/5` — −0,063%/−0,057%/+0,162% (before the merge −58,6%/−45,8%); 30–800 — max 0,8752%, median 0,1394%, p90 0,3482%; 30–1500 — max 1,0073% (`l = 1295`), median 0,2858%, p90 0,7632%. Criterion 1 met over the whole range. The residual drift of +0,8% at `l = 1200–1400` — a diagnostic (LMAX and `n_uniform` rejected in 1.48; the `z_tc` test in 1.51: `z_tc = 20000` lowers `Θ_l²` by 0,99–1,36% at `l = 800–1400`; the likely cause — the numerical tight-coupling transition; a run with `z_tc = 20000` launched 06.12.2026 22:12 MSK (tag `stage1_planck_khybrid_lowk_ztc20k`, 1606 points, 8 workers, ~10–12 h), see 1.52). Files: `cmb11b_cl_stage1_planck_khybrid_lowk.npz` (19 322 580 bytes, md5 `c6058ea9…`) and CSV (1499 rows) in `Данные-КМВ`, a mirror on the phone.

**Step 2. TT at δc = 0.**
- On the converged grid compute TT, convert to µK², compare with CAMB.
- **Criterion 1:** ≤1% at 30 ≤ l ≤ 800; ≤3% up to l = 1500.
- **Status 06.12.2026:** the TT δc=0 computed and merged; criterion 1 met (max 0,8752% at 30 ≤ l ≤ 800, 1,0073% up to 1500).

**Step 3. TE/EE.**
- Implement the E source and the TE/EE spectra; check the sign, phase and amplitude.
- **Criterion:** sign and phase match; amplitude ≤5%.
- **Status 08.12.2026:** the full 1606-k run (`47959809506`) is closed; the criterion is met: EE `A = 1.00006`, rms `0.165%`, max `0.442%`; TE `corr = 0.99999`, `A = 0.99949`, rms `0.392%`, max `0.991%` (30–1500); band 30–49: EE max `0.425%`, TE max `1.219%`, sign 100%. The numbers and the verdict are in §1.77.

**Step 4. The family run δc ≠ 0.**
- Assemble the coupled system: `cmb11b.py` is currently δc = 0; `perturb.py` gives the field + DM but not the photon hierarchy. The coupling terms are needed in the photon–baryon hierarchy, not a flag switch.
- Compute `ΔC_l/C_l`, the first-peak shift, the sign of ε; compare with the background ε = 5,5% (§2.13).
- **Criterion 4:** the sign and magnitude of ε in TT/TE/EE consistent with the background estimate; the peak shift stated as a number.
- **Status 11.12.2026 (first pass, criterion 4 not closed ⚠️).** The family
  run `family_m09_dc006_ai1e8` (`lmax = 1500`, `n_uniform = 10000`,
  `ztc = 20000`) is assembled on 1603 points: 1265 from the shards + point
  85 separately + 337 on the phone; 87–89 are excluded (a deterministic
  integrator refusal). `C_l` is computed; against the CAMB proxy TT max
  `1.6825%` (`l = 30`), EE max `1.2429%` (`l = 241`), TE max
  `|Δ|/max|C| = 1.8705%` (`l = 40`), corr `0.99998` over 30–800. This is
  **not** criterion 4: `camb_cl` applies `ε` to `ωc` today and gives
  `Ωm = 0.3141`, while the family has `Ωm = 0.3002`; the pre-registered
  `δc = 0` control (`cmb_bg_family_m09_dc000.npz`, `Ωm = 0.3165`,
  `h = 0.6706`) has not been run. The first-peak shift is not extracted
  (`D_l` jitters `0.12–0.16%` rms, `α` from `−0.27%` to `0.00%`); χ² is
  not computed (no Planck files). The numbers, the composition of the
  points, the pole and the boundary `l* = 6` — §2.13-quinta.

- **Update 2.2 (13.12.2026).** The full `lmax = 2508` vector is
  assembled: `2264` rows, `87–89` excluded (§2.2). The 613-bin χ² —
  `1240.56/613 = 2.024`, TT/TE/EE `680.66/330.25/229.65` (row-split;
  independent submatrices — `686.38/324.33/227.35`, not additive), max
  `|pull| = 4.275` (TT, `l ≈ 1013`); best-model control
  `584.29/613 = 0.953` (full 613×613; independent submatrices —
  `590.64/613 = 0.964`). Criterion 4 is still **not met**:
  the δc = 0 control on the family background has not been run, the peak
  shift is not extracted, the lensed spectrum is not computed. χ² remains
  a comparison of model with data and does not close criterion 4.

- **Update 16–17.12.2026 (G4-r2 ✅, tail ✅, first pass ⚠️,
  criterion 4 not closed).** By the 20-point test the mode
  `cand_R9_tc1e11` is chosen (`выбор_режима_и_стоп_2508_20261216.md`);
  the pre-registered stop `10⁻⁸` against the 2508 archive triggered (18/20),
  and the dated G4-r2 amendment is drawn up
  (`поправка_G4_после_режима_20261216.md`). G4-r2 PASS 16.12.2026
  20:37:53 UTC on the block `2267/2267`: `TH 4.071408199053056·10⁻⁹`
  (i=37), `EH 1.6778256804679074·10⁻¹⁰` (i=101),
  `PH 5.456070913307208·10⁻¹¹` (i=213). Linear `C_φφ` is saved as a
  separate `cmb11b_linear_ClPP_family_l2708_20261216_r2.npz`
  (sha256 `bd695bf7…`), the old nonlinear array is not overwritten.
  The tail 71/71 (`run 49899304603`) is assembled into the product
  `cmb11b_cl_family_l2708_20261216_r2.npz` (sha256 `1a29aab6…`,
  `excluded=[87,88,89]`, `PH_tail` finite, zero rows 0; the tail test
  `2.8519` PASS). On the linear reference `@2508` — G1 PASS
  (`0.0224%`/`0.0550%`), G2-chain PASS (`2.1394%`/`0.2857%`),
  G2-end-to-end (`3.2875%`/`6.7847%`, source measurement), G3 PASS
  (`0.1834%`, zeros `11/11`). The lensed spectrum is computed; the first
  pass of χ² is formally `WITHHELD_AB` (A/B EE `0.910626% > 0.5%`),
  P1 formally failed against the defective reference, P2 failed forever,
  P3 PASS. Details and tables — §2.13-septima.

- **Update 18.12.2026 (2.18, dc=0 ✅, criterion 4 closed).**
  The dc=0 control (`50352039693`) — 2267/2267, the tail `50360907850` —
  71/71; P1-dc0 PASS on the full 2267 rows (`D1=0.368102%`,
  `D2=0.042900%`, `R_2500=0.99952911`, 5 sign changes), P1-family
  `NOT_APPLICABLE_NO_SAME_PHYSICS_CAMB_REF`, P2 failed forever
  (`p2_numeric_pass=false`), P3 PASS, A/B PASS; the official lensed
  χ² verdict `PASS` (`Δχ²` full `−656.819644`, linear `−433.120203`,
  nonlinear `−219.299301`, `lmax≤1500` `−569.903281` with no threshold).
  Criterion 4 is closed in the wording "compatibility, not proof";
  nonlinear lensing is not included — a declared limitation of the paper
  (the comparison is linear: hybrid A with the GR nonlinear kernel, the
  linear prediction B at `l>1000` failed). Details — §2.13-septima and
  the record `запись_финала_dc0_хвост_P1_chi2_20261218.md`.
- **Update 18.12.2026 (2.18, dc=0 tail ✅).** The tail of run
  `50360907850` — 16/16 shards `success`; merge attempt 1 — a GitHub
  network error (exit 128), only the merge was rerun — `success`
  20:07:22 UTC; 71/71, merge without `--allow-incomplete`. Product
  `cmb11b_cl_dc000_l2708_20261218.npz` (149,269,854 B, sha256
  `2ab5ecd6…`), tail checkpoint sha256 `b4032867…`, `nk=2267`,
  `lmax_lensed=2508`, `excluded=[]`. P1-dc0 PASS; P1-family N/A;
  criterion 4 is closed.

**Step 5. χ².**
- Only by the official Planck TT/TE/EE files in `Первоисточники/planck/`.
- **Criterion 5:** χ² with the dof and covariance stated; without the files — only `ΔC_l/C_l`, without substituting χ².
- **Caption (1.97.1, before the calculation):** χ² is a comparison of **model with data**, not "prediction against control": there is no `δc = 0` control (criterion 4 is not met), so χ² does not close criterion 4, does not replace it and does not change its status. The verdict is worded as "model against data" with an explicit note that the null branch is not tested.
- **Update 17.12.2026 (⚠️ first pass; amendments ✅; dc=0 ⏳).**
  The first pass of `lensed_chi2_verdict_20261216.py` gave `WITHHELD_AB`
  (correct operation of §2 of the 2.15 pre-registration). The amendments
  `амендация_P1_эталон_и_dc0_контроль_20261217.md` and
  `амендация_AB_прямая_валидация_20261217.md` replace the defective
  P1 reference with the dc=0 control check and introduce direct operator
  validation + χ² A/B robustness with unchanged thresholds. The dc=0
  control (`run 50025797528`) is running; the new verdict script
  `lensed_chi2_verdict_20261217.py` awaits its product. Thresholds, domains,
  613 bins and the definitions of P1–P3 were not changed.
- **Update 18.12.2026 (⚠️ failure and fix; dc=0 ⏳).** Run `50025797528`
  ended in `failure` (9/16 shards, 21 indices, `Factor is exactly singular`
  in Radau); the cause is the adaptive `num_jac` on the structurally zero
  columns `Db`/`Dc`. The exact pattern `jac_pattern_family` (13 groups) and
  an explicit sparse Jacobian (`make_sparse_family_jac`) were introduced,
  the tolerances not changed; `idx=131` and all 21 failed indices pass, the
  dc=0.06 physics is reproduced. Full restart — run `50287540779` (tag
  `dc000_l2708_20261218`, branch `fix-radau-jac-20261218`): 16/16 shards
  `success`, but `merge` — `failure` (18000 s timeout on shards 7–9,
  25 rows; locally 2242/2267, sha256 `c61578d5…`); recovery run — run
  `50352039693` (`shard_list=[7,8,9]`, `resume_run_id=50287540779`),
  under way; report `диагностика_провала_merge_50287540779_20261218.md`,
  logs `логи_20261218/`. Thresholds, domains, 613 bins and the definitions
  of P1–P3 were not changed.
- **Update 18.12.2026 (2.18, official verdict ✅).**
  `lensed_chi2_verdict_20261217.py` (sha256 `225e99b2…`), started
  20:10:13 UTC: `final_code=PASS`, JSON
  `lensed_chi2_verdict_20261218.json` (sha256 `6435e89e…`), log sha256
  `92d4d380…`. χ² over `plik_lite_v22_TTTEEE` (613 bins, full covariance,
  `dof=613`) against the frozen `GR,NL` (`1278.097187`): `full_613`
  `621.277544` (`Δχ²=−656.819644`), linear `288.683415`
  (`Δχ²=−433.120203`), nonlinear `330.795706` (`Δχ²=−219.299301`),
  `lmax≤1500` `492.957840` (`Δχ²=−569.903281`, no threshold). Flags:
  `p1_numeric_pass=true`, `p1_dc0_numeric_pass=true`,
  `p1_family_camb_applicable=false`, `p2_numeric_pass=false`,
  `p3_pass=true`, `ab_ok=true`, `ab_operator_ok=true`,
  `ab_chi2_robustness_ok=true`, `ee_rule_trigger=false`,
  `preference_family_over_GR_full_lt_-175=true`. P2 remains a failure
  forever; P3 PASS; A/B PASS; criterion 4 is closed "compatibility, not
  proof", nonlinear lensing not included.

**The order is rigid:** 0 → 1 → 2 → 3 → 4 → 5. Steps 1–2 must not be swapped: without a k-convergence criterion 1 is meaningless. Step 4 must not start before step 2: the family spectrum is compared against an already valid control.

**Current state (2.18, 18.12.2026).** Steps 0–5 are closed: G4-r2 and the
tail 2708 r2 — ✅; the dc=0 control 2267/2267 + tail 71/71 — ✅;
P1-dc0 PASS, P1-family `NOT_APPLICABLE_NO_SAME_PHYSICS_CAMB_REF`,
P2 failed forever (`p2_numeric_pass=false`), P3 PASS, A/B PASS; the
official lensed χ² verdict PASS (`Δχ²` full `−656.819644`). Criterion 4
is closed in the wording "compatibility, not proof"; nonlinear lensing is
not included — a declared limitation of the paper. Thresholds, the
50-bands, domains, 613 bins and the definitions of P1–P3 were not changed.
The release `criterion4-l2708-20261218` (18.12.2026) is published; the
numbers were not changed — see the `2.18 addendum`.

### 4.10. C0 preparation and starting time test (22.12.2026, ⛔ FAIL / STOP)

**Status in 2.20.** The test failed. See “C0 result” at the end of §4.10 for the numbers and decision. The original 2.19 entry of 04:23 UTC, before results were opened, is preserved below.

**Question being tested.** In the first experiment we vary only the time at
which the solver starts. If that choice appreciably changes a prediction,
we cannot yet use it to assess the model. This entry records the background
table checks and the launch. The C0 verdict remains open.

Base f4087c6. Release 9d1c5d2 stays frozen. harness.py passed 6/6.
The replay from transfer matrices confirms §4.9. P2 fails TE amplitude
in D1 (ℓ=40) and signs at ℓ=400,1578. Removing rows 87–89 on the uncoupled
control removes 1.87484% of summed φφ at L=2…49 (diagnostic trapezoids
over four ln k intervals 86…90). Do not attribute this fraction to the
family. P1-family remains N/A.

The C preregistration of 20 December applies with both amendments
(Newtonian gauge, hierarchy and projection). This additional protocol
only covers preparation and C0 checks. Branch B, m=0.9, δc=0 and 0.06.
All start values and thresholds are retained.

1. Frozen ai1e8 starts at a≈10⁻⁶. At 10⁻⁷ splines give negative η.
No extrapolation. Separate input preparation using
cmb11b_bg.build_family(ai=1e-8, early=True) adds 512 nodes equally spaced
in ln a down to 5·10⁻⁸, keeping all original nodes. Only for the 10⁻⁷
probe. Require identical overlapping a and relative differences ≤10⁻⁴
in H_conf, ρc, opacity, χ* and three recombination parameters, with
|Δx|, |Δu| ≤10⁻⁴. The origin of η depends on the lower integral, compare
distances. Both backgrounds must pass prereg_C §2.3. Give new files their
own tag and SHA-256. Keep old data unchanged. No family solver imports in C.
2. χ_rec comes from peak g on the background grid. Repeat 20 indices on
both backgrounds, taking the 19 main indices from the 22:36 UTC amendment
plus 88, sorted. Compact JSON array without newline, SHA-256
e2d8412e9cda627167238fc73430294d7e6287a2701d24b8a5d73ebfb197e370.
Check recurrence for L=2,10,50,100,200,500,1000,1500,2000,2500 against
direct projection, relative error ≤10⁻⁸ for nonzero values. Report zero
pairs separately. Never calibrate normalization on the family spectrum.
3. In Независимый-эталон-C run python c_validate.py background, then
c_run.py and c_validate.py as specified below. Local preparation and short
diagnostics only. On Actions ≤16 shards, ≤4 hours including time for
saving, ≤5 GB. Separate tags and hashes. Partial status has no verdict.
Any mandatory failure blocks C1.

**Scope of the earlier conclusion.** Running `python3 tools/replay_criterion4.py`
reproduced the release checksums and verdicts. A separate calculation over
613 Plik Lite bins gave χ²(A) = 621.277544, χ²(B) = 589.671943 and χ²(GR,NL) =
1278.097187. The value Δχ² = −656.819644 compares hybrid A with the fixed
GR,NL control using tabulated w(a). The same calculation gives 584.288855
for the supplied Plik Lite best-fit spectrum. This diagnostic puts the
comparison in perspective. Superiority over optimized ΛCDM remains unproven.
The D1 TE amplitude error reaches 2.06958% against a 1% limit. The D2 maximum
of 0.41954% at ℓ = 1007 passes. P2 remains FAIL. P1-dc0, P3 and A/B passed.
For the 12 BAO points we reproduced χ² at the stored h and Ωm without a new
minimization. Logs are in `Download/Field-Exhale-Audit-20261222.zip`.

**Repairs before launch.** On the phone we restored four divergent and six
missing Python files and added the missing tail grid. The partial TT copy
(874 of 1606 rows) was saved separately. The common rows had max |ΔTH| = 0.
The working pair now contains all 1606 rows. On synthetic data the assembler
rejects missing PH, NaN, conflicting overlapping rows and incompatible
metadata. These new checks do not retroactively validate past runs.

Both backgrounds passed `c_validate.py background`. With the early extension
η was positive at a = 10⁻⁷. The original nodes and the fields checked over the
overlap were preserved. For δc = 0.06 the recombination comparison with the
original table checks internal consistency. Integration checked χ*.
Independent physical validation remains open. The compact input
`Данные-КМВ/c0_early_nodes_20261222.npz` has SHA-256
`b2d5d523b8550bfcc92c86c4bfcc21d899429df44598d2821d21683a8902a64f`.
Reconstruction checks both full table hashes.

Projection had incorrectly set j₅₀(1) ≈ 3.6153·10⁻⁸¹ to zero. Below the
window we now evaluate √(π/(2x)) J_(ℓ+1/2)(x). A short test on both
backgrounds (k = 0.002 Mpc⁻¹, ℓmax = 12) passed. Both implementations use
SciPy. Convergence on the production grid is still to be tested.

**Timeline and reproduction.** All times are UTC on 22 December 2026.

- At 03:54 local record `985c104` fixed the conditions before new results.
  The C preregistration, both 20 December amendments and the
  [22 December addendum](../Отчёты-расчётов/amendment_C0_20261222.md)
  apply. The solver is in `Расчётные-машины/Независимый-эталон-C/`.
  The historical filename `c_linear_sync.py` remains. The gauge is Newtonian.
- At 04:04:47 [run 50968750458](https://github.com/chevig666-jpg/Field-Exhale/actions/runs/50968750458)
  was created on branch `c0-20261222` at commit
  `27f2e9c146fbbefcd99d329d1df4ab5554f6f9c9fbe3a07961ad5878ee2cb555`.
  The project limits are 16 shards and 4 hours. Each shard uses two processes,
  12,000 seconds for computation and up to 225 minutes including file upload.
  This run covers only a_start = 10⁻⁵, 10⁻⁶, 10⁻⁷ on both backgrounds.
  Each case uses 19 main and 8 tail points for 162 rows in total.
- At 04:23 the author’s request to preserve the work on the phone was
  recorded here. This changes only the timing of the canon update under
  §7 of the C preregistration. Both original 2.18 files are preserved in
  `Replication/before-C-20261222.zip`. Preparation, logs and a separate
  recount script are in `Replication/Field-Exhale-C0-preparation-27f2e9c.zip`.
  The preliminary 2.19 mentioned there refers to the 03:54 record.
  All thresholds, the preregistration and §4.9 conclusions stand.
  Run results had not been opened at the time of this entry.

**Where to resume.** Collect `c0-start-0` through `c0-start-15`. Verify the
hashes and all 162 unique rows before interpretation. Never fill gaps with
zeros. From the solver directory run `python3 c_validate.py start --rows PATH/rows`,
saving the output to `PATH/start.json`. From the project root run the separate
`recount.py` from the preparation archive with the same `PATH` argument.
For each background compare every pair of starts in both directions in all
50 bands through L = 2500. The limit is 0.2%. At a_start = 10⁻⁶ verify
540 direct projection comparisons using the rule above, requiring exact zero
for a zero reference. Normalization is fixed at (16π/9)A_s. On failure stop,
record the cause and mark remaining checks NOT TESTED. Success still requires
hierarchy, tolerance and projection grid convergence and repeatability at
20 points per background (≤10⁻⁶). Only a full C0 pass allows C1, then C2 separately.

**C0 result, 22 December 2026 · 2.20 · ⛔ FAIL / STOP.** This result
supersedes the open status at 04:23. The starting time test failed on
both backgrounds. Predictions change too much with the chosen starting
epoch to support a conclusion about the model.

[Run 50968750458](https://github.com/chevig666-jpg/Field-Exhale/actions/runs/50968750458)
on commit `27f2e9c`, attempt 1, ended at 07:14:36 UTC, 3 h 09 min 49 s
after creation. At 08:05 we verified all 16 archive digests, code, tables,
grids and all 162 unique rows. We recorded the result of `c_validate.py start` (exit code 2). The separate `recount.py` prepared before the run
confirmed 300 comparisons and every threshold violation on the same
raw rows. No C1/C2 numbers were produced. This entry was added at
08:19 UTC after the investigation.

| Starting times | Maximum at δc = 0 | Maximum at δc = 0.06 | Above 0.2% on each background |
|---|---:|---:|---:|
| 10⁻⁵ and 10⁻⁶ | 5,101.545649% | 5,198.668725% | 49/50 |
| 10⁻⁵ and 10⁻⁷ | 5,095.183679% | 5,191.977709% | 49/50 |
| 10⁻⁶ and 10⁻⁷ | 0.122459% | 0.126437% | 0/50 |

For each P1 band divide the absolute difference in summed C_L^φφ by
the smaller sum. All six maxima occur at L = 2450…2500. In total 196 of
300 comparisons failed. In all four pairs involving the late start only
L = 2…49 met the limit. Both backgrounds passed the input checks.
At the nominal start 10⁻⁶ all 540 recurrence versus direct projection
comparisons passed, including 170 exact zero pairs. For the other pairs
the maximum relative error was 2.484344·10⁻¹⁴ against a limit of 10⁻⁸.
Both paths use SciPy. Maximum `slip_abs` and `constraint_peak_ratio`
were 8.88178·10⁻¹⁶ and 0.00350306. Neither diagnostic has a threshold.

**Reason to stop and analysis after opening the data.** On the 19+8
test grid in L = 2450…2500 at δc = 0.06, the 10⁻⁵ sum is 52.986687
times the 10⁻⁶ sum. Tail index 70 (k = 2.524460043 Mpc⁻¹) accounts for
98.42% of the net signed difference. Its shares of the three band sums
are 96.563%, 0.145% and 0.166%, respectively. Agreement of the two
earlier sums cannot establish accuracy mode by mode. No rows were removed.

On both backgrounds nine of 27 modes have kη ≥ 1 at 10⁻⁵, one at 10⁻⁶,
and none at 10⁻⁷. At the late start the last mode has kη ≈ 11.65.
`initial_tc` imposes the same early density relations and zero neutrino
quadrupole at each start, then takes the velocity from the constraint.
In a local trace through the tight coupling era at δc = 0.06 and k_max,
the state initialized at a = 10⁻⁵ has v_c = −253.393111. At that same
epoch the trajectories evolved from 10⁻⁶ and 10⁻⁷ give +0.795665 and
+0.850192. For the control these values are −253.930505, +0.793550 and
+0.847908. These are transfer amplitudes in code units. The discrepancy
arises before projection. The trace used `rhs_tc` and DOP853 locally on
ARM. It diagnoses inconsistent initial states. The absolute accuracy of
the earlier trajectories still needs to be established.

A separate small-k issue appeared on ARM at δc = 0, index 1, a = 10⁻⁷.
Roundoff-sensitive subtraction gave Φ = 1.00270211 against a target of 1.
The archived `diagnose_initial_C0.py` reveals both risks without computing
a spectrum. It defines no new convergence threshold. The current main
solver `cmb11b.py` (`ded97d94…`) uses a related initialization at a fixed
10⁻⁶. The late-start C error cannot be assigned to the release. The
shared assumption needs a separate check. No family PH was used for
calculating or calibrating C.

**Decision.** Remaining C0 checks (hierarchy, tolerances, projection grid,
repeatability), C1 and C2 are NOT TESTED. A was not run. P1-family remains
N/A and P2 remains FAIL. Criterion 4 (§4.9) is unchanged. Before another
run derive and test the growing mode and normalization, a stable constraint
at small k, and evolution up to each stated epoch at large k. Three samples
of one trajectory cannot count as independent starts. Retain all thresholds
and points. Record any new experiment before results under a new tag.
This FAIL remains on record.

[Report](../Отчёты-расчётов/report_C0_start_20261222.md) and
[summary](../Отчёты-расчётов/C0_start_20261222.json). Both phone copies
of `_run_c0_start_50968750458_1` were verified under `Данные-КМВ/` and
`Чекпоинт/`. The SHA-256 of `start.json` is
`a7333781c9f600fa0d84de367370895819060d3ae073ede4ed5dc15eb597aec9`.
The bundle `Replication/Field-Exhale-C0-50968750458-FAIL.zip` contains
the original archives and replay scripts. Run `python3 replay.py` from
the extracted directory. A successful replay confirms FAIL / STOP.

### 4.11. C initial conditions (31.12.2026, full T-memory recheck)

**Recorded before results at 08:33 UTC.** Can we initialize the same
adiabatic growing mode at three different epochs? Run 50968750458
remains FAIL / STOP. This diagnostic ends at the tight coupling switch.
No new spectra or subsequent stages.

[Protocol and acceptance criteria](../Отчёты-расчётов/prereg_C_initial_20261222.md),
SHA-256 `54d83296a6cac53a713a3fe0177c98d8c02d7fa94da2e484228c092641428d0c`. [Inputs](../Отчёты-расчётов/IC1_inputs_20261222.sha256).
Branch B, m = 0.9, δc = 0 and 0.06. Keep all 19+8 points. Solve for
the coefficients of a series independently for 10⁻⁵, 10⁻⁶ and 10⁻⁷.
Separately propagate a short expansion from a = 5·10⁻⁸ with the original
rhs_tc. Do not initialize the three cases from this single trajectory.
For each mode compare the initial states and all four solutions at
a = 1/20001. Keep the same backgrounds, original solver and control values.

Include the neutrino quadrupole and the field displacement and derivative.
For primordial curvature |Z| = 3/2 retain the coefficient (16π/9) A_s,
A_s = 2.1·10⁻⁹, n_s = 0.965 and k₀ = 0.05 Mpc⁻¹. Derive the radiation
era potential in the presence of neutrinos. No tuning to PH or to a
reference spectrum.

Predefined checks cover pure radiation (Φ error ≤ 10⁻⁹), leading
coefficients (≤ 10⁻¹²), the long wavelength limit (≤ 10⁻⁸), series orders
64 and 80 (≤ 10⁻⁹), state differences d ≤ 10⁻⁵, separate field error
≤ 10⁻³ on the protocol scale and constraint residual ≤ 10⁻⁸ at the direct
series starts and ≤ 10⁻⁶ at the tight coupling switch. All 162 states
are required. The C0 band tolerance stays at 0.2%. Start with the control
and proceed to the coupled field only on success. Stop and diagnose a failure.

Use `c_initial_series.py` and `c_initial_check.py` in `Независимый-эталон-C/`.
Run `taskset -c 6 python3 c_initial_check.py --out PATH/ic1.json` with
one BLAS thread. Save after each mode. Keep the full JSON, code, log
and `report_C_initial_20261222.md` on the phone and in /root.

**IC1 stop.** The [derivation](../Отчёты-расчётов/derivation_C_initial_20261222.md)
has an exceptional first order. Attempt 7c07174 stopped at a singular
matrix before numerical results, 0/162. The common clock and energy
constraint give Φ₁ + W_γ₁ = 0. The [amendment](../Отчёты-расчётов/amendment_IC1_20261222.md)
retains the original momentum equation as an extra check.

At 08:46 UTC the radiation controls passed on 01c0aa6. For δc = 0,
**IC1 FAIL / STOP**, 81/162. No δc = 0.06 calculation. Three of 108
constraint checks at the tight coupling switch exceeded 10⁻⁶, reaching
1.92645·10⁻⁵. All three are transfers from the short seed at tail indices
20, 38, 70. The peak over the direct series trajectories was 2.142·10⁻⁹.
For an exact background a³E²(2r²Φ + Δ + 3Q) is conserved. The prediction
from the short seed residuals matched the three violations within
5·10⁻¹⁰ after normalization. Partial data only. Original JSON, SHA-256
`09743e09f1cb625f78508f61d9e07623e5968c53465206e7ea7ca83b506e4562`.

**08:50 UTC, before IC1b results.** [Diagnosis and protocol](../Отчёты-расчётов/prereg_IC1b_20261222.md),
SHA-256 `1229cfd8a5449a08d2274fc3082f2fb9dd372810ba5cf046ecb54f1c3bc65699`. Include (ρ_m/ρ_r)r² and r⁴ terms
in the early transfer seed, including the leading field response. Same
direct series, criteria, coverage and stopping order. Check identity of
the earlier 81 direct starts. Local only, up to the tight coupling switch.
Retain both IC1 and C0 failures.

**IC1b at 08:50:45 UTC.** Local commit 91db33f, **PASS, 162/162**.
The analytic controls passed. All 81 direct initial vectors from the
first background were byte-identical to IC1. Same limits. Maximum d
was 1.88728·10⁻⁸ at initialization and 2.98087·10⁻⁸ at the switch
against 10⁻⁵. Field error on its own scale peaked at 2.63604·10⁻⁵
against 10⁻³. Maximum normalized constraint at the switch 4.30147·10⁻⁹
against 10⁻⁶. For δc = 0.06 and k_max, the old three D_c values at
a_tc (+4952.107, −33.363, −35.844) now all round to −35.84542.
This is a consistency check within the early equations. No spectra.
JSON SHA-256 `06bfaa150b8e797bbc15fd4347c38dc1be61200b9c94b0bf5422a543900b8dd7`.

**Rule for future changes to early physics.** [Derivation, limits and
B1 protocol](../Отчёты-расчётов/prediction_C_constraint_20261222.md).
N = ln a, ℋ = aE, ε = −d ln E/dN, r = k/ℋ. Define the signed residual
B = 2r²Φ + Δ + 3Q before normalization, with Δ = δρ/E² and Q the total
momentum flux in units of rE². Total energy and momentum conservation
and Φ̇ = Q/2 − Ψ imply Ḃ − (2ε−3)B = 2[r²(Φ−Ψ) − Π] = 0. The final
equality follows from metric slip with Π = ρ_ν P_ν/E². B = 0 was never
assumed. Exchange between the field and matter cancels. Therefore
a³E²B is conserved and

    B₁ = G B₀,   G = (a₀/a₁)³(E₀/E₁)² = (a₀/a₁)(ℋ₀/ℋ₁)².

For pure radiation B ∝ a. For dust B is constant. This is constraint
error propagation. For 5·10⁻⁸ → 1/20001 the [background alone](../Отчёты-расчётов/B1_forecast_20261222.json)
gives 859.17828616 for β = 0 and 852.93021348 for β = 0.06.
The three IC1 failures suggested a common growth factor. The derivation
came **after** those data, so it explains those cases retrospectively.
No measured residuals or fitted coefficients enter G. A separate B1
prediction is recorded in advance.

Let S = 1 + sum of absolute values of the 13 terms of B and h_B = |B|/S.
With exact transport h₁ = G(S₀/S₁)h₀. The exact condition for h₁ ≤ τ
is |B₀| ≤ τ S₁/G. With unknown S₁ ≥ 1 one can reserve part of the limit
for transport. Choosing half gives the sufficient conditions

    |B₀| ≤ τ/(2G),   or h₀ ≤ τ/(2G S₀).
    At the end check |B₁−G B₀|/S₁ ≤ τ/2 and |B₁|/S₁ ≤ τ.

For τ = 10⁻⁶ over this interval, **|B₀| ≤ 5.819·10⁻¹⁰** rounded down
suffices for both backgrounds provided the transport bound holds.
The half budget is a proposed margin for future work. It does not change
previous criteria or replace the endpoint test. Recompute G for each
interval and background. Recheck the identity and any source term after
equation changes. Even B = 0 cannot guarantee the physical mode.

**B1, 08:57 UTC, before results.** Five intervals, two backgrounds, three
k, two signs and three residual amplitudes. Of 180 synthetic cases, expect
96 inside and 84 outside. Require all signs, all classifications and
|B₁/(GB₀)−1| ≤ 10⁻⁶. The protocol contains commands and checksums, SHA-256
`e43e76878a5adab277f086405e3751936419c66c6d8864d6e62afcd37ead52e6`.
Use c_constraint_transport.py, one process on CPU 6, log and b1.json.
No new spectra.

**B1 PASS, 08:57:45 UTC.** On 95e5c8c all 180/180 predictions held.
96 inside and 84 deliberately outside the tolerance. With fixed
|B₀| = 4·10⁻⁹ independent of G, the counts were 36 and 24. All signs
matched. Maximum |B₁/(G B₀)−1| = 9.702·10⁻¹² against 10⁻⁶.
SHA-256 of b1.json
`381b3a1a219bc3d7927ddf3e0e616ca521e3c99715c4548dbfd52fc71f4ce57f`.
This test checks the propagation of prescribed constraint violations.
It cannot select the physical mode.

**Numerical errors along the way.** G_j = G(a₀,a_j), G₀ = 1,
z_j = B_j/G_j. An error leaving step j has remaining amplification
G_f/G_j. The accumulated residual referred to the input is
R_in = B_f/G_f − B₀ = Σ_j(z_j−z_{j−1}). Also check the total
variation V_in = Σ_j |z_j−z_{j−1}|. Thus |B_f|/S_f ≤ G_f(|B₀|+V_in)/S_f.
Large V_in alongside small R_in indicates cancellation. Integrator,
table and rounding contributions can mix. These diagnostics apply
only to the constraint at recorded nodes.

**B2, 09:01 UTC, before results.** [Step and margin test](../Отчёты-расчётов/prediction_C_steps_20261222.md),
SHA-256 `7bee6fa43f45dedce14630472eab34943c9240a9f2719782862f90097cb79a16`.
Replay DOP853 on the 54 IC1b seeds from 5·10⁻⁸ to 1/20001, then
divide every accepted step by 2 and 4. In input units b = 10⁻⁶/(2G_f).
Require |B₀|, |R_in|, V_in ≤ b and pairwise changes in B_f/G_f ≤ 0.1 b.
Retain all endpoint, d and field checks in the protocol.
Use c_step_refine.py on CPU 6, b2.json, tight coupling only.

**B2 FAIL / STOP, 09:01 UTC.** On d5a683c the first point had β = 0,
k = 10⁻⁵ Mpc⁻¹, 1/54. The h versus h/4 change in B_f/G_f was
0.1001899164 b against 0.1 b. For h/2 versus h/4 it was 0.0003994273 b.
V_in ≤ 0.100203 b and |B_f|/S_f ≤ 4.27639·10⁻⁹. This point met the main
budget and missed the additional margin. The remaining 53 cases were
untested in B2. SHA-256 of b2.json
`b8a2a707ccfea5672288f6b4f237ac7d158c83604f9e77b9f43e75d4d00dfe6c`.

**B2b, 09:03 UTC, before results.** [Amendment](../Отчёты-расчётов/amendment_B2_20261222.md),
SHA-256 `fc77533d7e857d4f8d77b0eadcc2342baf72daa85a065d11d9ec1cb016f8fdcd`. Halve the step. Same criteria and 54 seeds for
h/2, h/4, h/8. Reproduce the original h, h/2 and h/4 comparisons for
all modes separately for diagnosis. Retain the B2 failure. Only the
early transfer interval.

**B2b PASS at 09:04:44 UTC.** On a70c962 all 54/54 cases from
5·10⁻⁸ to 1/20001 passed. Dividing each accepted step by 2, 4 and 8
gave maximum |B₀|/b = 0.229390, |R_in|/b = 0.000447813 and V_in/b =
0.000504626. Changes in B_f/G_f were at most 0.000444190 b against 0.1 b.
Maximum |B_f|/S_f = 4.13839·10⁻⁹. Shares refer to each half of the budget.
Recomputing the h, h/2, h/4 comparison reproduced the first failure
exactly. Four of 54 cases missed the additional margin, all at β = 0,
main indices 0, 1, 2 and 4. The original B2 stopped at 1/54. Four
violations were seen in the later analysis. For this early diagnostic
subdivide each accepted DOP853 step at least in half. The tests do not
establish a step for LSODA. SHA-256 of b2b.json
`59f88f20a89e7d25921a26925681a97eea1f6aaab2c4d256f992be81dea9d2e4`.

**Observed order, retrospective analysis.** For E_j the maximum change
between h/j and h/(2j) over 54 modes, p_j = log₂(E_j/E_{2j}).
A single power law would predict E_{4j} ≈ E_{2j}²/E_j.
State scales are frozen from the first four meshes.

| Metric | p₁ on 1,2,4 | p₂ on 2,4,8 | Actual E₄ / estimate from p₁ |
|---|---:|---:|---:|
| Constraint B_f/G_f | 7.811585 | 3.342445 | 22.15 |
| Full early state | 7.811525 | 2.383282 | 43.06 |
| Field on the IC1 scale | 7.079816 | 1.952255 | 34.96 |

Median orders of the individual constraint differences were 7.95056
and 2.64250. On the finer triple 28 modes showed a change in the sign
of successive differences. Per-mode predictions from p₁ underestimated
E₄ on 53/54 cases for the constraint and 53/54 for the state.
A constant order is unsupported across this range.

**B3, 13:53 UTC, before h/16.** [Order and forecast](../Отчёты-расчётов/prediction_C_order_20261222.md),
SHA-256 `ec712ce00f8c6122cc4b185a39e98539bda6b7ec7d589aff13fdbcc1a8aeedb4`.
Using p₂ the predicted maximum changes from h/8 to h/16 in table order
are 2.51248·10⁻¹⁵, 8.07170·10⁻¹³ and 4.76890·10⁻¹³. Same interval and
54 seeds, CPU 6, order/next_mesh.py, B3/b3.json. No new spectra.

**B3, 13:54:57 UTC, outcome of §4.11.** The forecast on e3d0ab3
and Linux/Replication/Field-Exhale-B3-prediction-20261222.zip were
saved before the h/16 calculation. Completed 54/54 trajectories,
63,520 substeps. With j the divisor of the accepted adaptive step h,
E_j is the maximum change between h/j and h/(2j) over all 54 modes,
p_j = log₂(E_j/E_{2j}). These orders measure successive differences.
The exact physical solution is unknown.

| Quantity | p₁ on 1,2,4 | p₂ on 2,4,8 | p₄ on 4,8,16 | Measured E₈ | E₈ / forecast from p₂ |
|---|---:|---:|---:|---:|---:|
| Constraint B_f/G_f | 7.811585 | 3.342445 | −0.292391 | 3.12102·10⁻¹⁴ | 12.4221 |
| Early state | 7.811525 | 2.383282 | 0.523819 | 2.92900·10⁻¹² | 3.6287 |
| Field on IC1 scale | 7.079816 | 1.952255 | 0.063611 | 1.76586·10⁻¹² | 3.7029 |

The median per-mode p₄ was −0.18184 for the constraint, −0.25009
for the state and 1.55427 for the field. For the constraint and state,
the difference increased on 31/54 modes each and forecasts underestimated
43/54. For the field the counts were 15 and 31. The largest E₈ for
the constraint and state moved to k = 0.3 Mpc⁻¹ at β = 0. Negative p
indicates a larger successive increment. On h/16, |B_f|/S_f peaked
at 4.13809·10⁻⁹ against 10⁻⁶. Rounding, background interpolation
and integration effects have not been separated. There is **no
established single exponent** for planning the full calculation.

**Operational consequence.** For these backgrounds and early interval
DOP853 with each accepted step halved met the B2b requirements.
The 54 trajectories have 3,970 accepted steps on the adaptive mesh,
and 7,940 on h/2 after building it. Check h/4 and the total variation
referred to the input. Recalculate G when dates or backgrounds change.
Step selection and timing for LSODA and post-switch evolution remain
open. Test production integration separately to a_tc under a new protocol.
No new C0 run, original code and 0.2% criterion unchanged. No C1, C2,
A or χ². Retain the 16-shard, 4-hour limit.

[Full report](../Отчёты-расчётов/report_C_initial_20261222.md)
and [summary](../Отчёты-расчётов/IC1_summary_20261222.json).
SHA-256 of b3.json
`2b5be4c9ac38dc4390eec49906b38aef769babf0369aec175f5f158969500e78`.
Local Field-Exhale-IC1-20261222.zip under Linux/Replication on the phone
and /root/initial-conditions-20261222/. Extract and run `python3 replay.py`
to recount. The IC1 and B2 failures, all IC1b vectors and 180 B1 cases
were reproduced. The original dimensional metric on 756 vectors gave
a peak difference of 2.501·10⁻¹⁶ in normalized units. 14 integrity and
boundary tests passed. IC1 and IC1b had no automatic first-snapshot
readback. Completeness was checked after execution. Automatic readback
is included from B1 onwards.

**Backups.** [Five NPZ inputs](../Чекпоинт/INDEX.md) matched the data
and checkpoint copies on the phone and in /root. Restored two background
copies and 291 historical files using surviving checksums. Verified
all 549 local NPZ pairs. Field-Exhale-legacy-npz-20261222.zip separately
preserves 42 historical files and two intermediate products without the
tail. Historical directories differ. Keep these out of the releases.

**IC-L, 14:14 UTC, before results.** [Protocol](../Отчёты-расчётов/prereg_IC_L_20261222.md)
SHA-256 `c9fc321bc58277e5e6706a9969563ec4b6aa7ba51b536efdfa6aa2b3dc765f84`.
One local process. The same 54 modes, three direct IC1b starts, three
(rtol, atol) pairs from (10⁻¹⁰, 10⁻¹⁴) to (10⁻¹², 10⁻¹⁶) in factors
of ten. In all, 486 integrations up to a_tc. Require |B_f|/S_f ≤ 10⁻⁶.
Check |B₀|, |R_in| and V_in separately against b = 10⁻⁶/(2G_f).
For each pair of settings require |ΔB_f|/G_f ≤ 0.1 b. Compare states
and field on the IC1 scales with limits of 10⁻⁵ and 10⁻³. Record all
exceedances. Any exceedance fails IC-L. Stop immediately on a technical
error. Use `python3 L1/lsoda_tc.py` with the paths in the protocol.
Do not transfer the order seen for DOP853 to LSODA. Later evolution
and spectra remain on hold.

**IC-L, 14:15:08–14:19:38 UTC, FAIL / STOP.** The rules of 2.28 were
recorded in 114818e. The pre-run archive was verified on the phone.
Baseline 6/6. One process, 486/486 solutions on the same inputs,
166,242 accepted steps and 269.68 s before the final table was written.
The standard and both tighter settings failed. Counts refer to 162
solutions per row.

| Level | rtol, atol | Endpoint violations | Max. normalised residual | R_in violations | V_in > b | Max. d |
|---|---|---:|---:|---:|---:|---:|
| std | 10⁻¹⁰, 10⁻¹⁴ | 22 | 5.359845·10⁻⁵ | 46 | 55 | 6.211006·10⁻⁵ |
| tight | 10⁻¹¹, 10⁻¹⁵ | 9 | 1.634564·10⁻⁵ | 36 | 36 | 1.894441·10⁻⁵ |
| extra | 10⁻¹², 10⁻¹⁶ | 4 | 5.039238·10⁻⁶ | 10 | 10 | 5.841936·10⁻⁶ |

The maximum |B₀|/b was 0.000551409. All 35 endpoint exceedances
occurred at a₀ = 10⁻⁷. For this date G_f = 429.659603 and 426.538729,
compared with 859.178286 and 852.930213 for 5·10⁻⁸. In the worst std
case at β = 0 and index 38, B₀ = 4.539·10⁻¹⁶ with b = 1.164·10⁻⁹.
The measured R_in was 1.4615·10⁻⁶. The initial residual alone cannot
account for this result. The four common violations occurred at main
grid indices 7, 10, 16 and 25 for β = 0. The d limit held on extra,
and the field limit held throughout. The 0.1 b margin failed in 81,
82 and 55 of 162 comparisons for std/tight, std/extra and tight/extra
respectively. Even for a later start at 10⁻⁶, std had 11 V_in failures.

**Post hoc verification.** An independent recount using the stored data
confirmed the verdict. All 35 endpoint failures were reproduced with
dense output disabled. Endpoint values and solver counters matched.
Effects of variable scaling, background interpolation and step control
remain unresolved. All cases were retained. The next protocol should
examine small components on long wavelengths and retain the full sample
for a decision. The late transition and spectra were not run. Do not
transfer the DOP853 order to LSODA or change the C0 threshold.
The limits remain 16 shards and four hours.

[Report](../Отчёты-расчётов/report_IC_L_20261222.md) ·
[Numbers](../Отчёты-расчётов/IC_L_summary_20261222.json) ·
[C0, IC1 and IC-L kits](https://github.com/chevig666-jpg/Field-Exhale/releases/tag/c0-ic-20261222).
In Linux/Replication the IC1 kit is complemented by Field-Exhale-IC-L-20261222.zip.
SHA-256 of the full L1/l1.json
`f7b75c32964857d0bbcc39638f0a626dcf675ab1f32b2447d68932824ee2350e`.

**IC-L2, 15:02 UTC, before results.** [Preregistration](../Отчёты-расчётов/prereg_IC_L2_20261222.md)
SHA-256 `d25bebb50783a19961ad906726cde1f509337cbcd4783c31d5e799433089e6ee`.
Baseline release c0-ic-20261222. Review of the old trace at index 10
showed the budget exceeded on the second step at ×100. This observation
comes from the previous table. Calling harness.py with --help ran the
default 6/6 checks and wrote to /tmp/opencode/run. A separate recorded
baseline on CPU 6 passed 6/6 as well.

Same 54 modes and three IC1b starts. Original LSODA, rtol 10⁻¹³,
atol 10⁻¹⁷, up to a_tc only. **H** requires 162/162 with |B_f|/S_f ≤ 10⁻⁶.
**I** requires H, 162/162 with |B₀|, |R_in| and V_in each ≤ b =
10⁻⁶/(2G_f), and 486/486 comparisons with d ≤ 10⁻⁵ and field ≤ 10⁻³.
**J** requires 162/162 comparisons with ×100 satisfying the same d
and field limits plus |ΔB_f|/G_f ≤ 0.1 b. IC-L2 passes only if I and J
pass. Any exceedance fails that check. Incomplete results trigger a
technical stop. Keep all differences against ×1 and ×10. The original
joint IC-L decision remains FAIL / STOP under every outcome.

After the full table, separately test 18 preselected cases at ten settings.
Record predictions of h* and K h*² for the first step before seeing results.
Check step selection, sign, magnitude, cumulative variation and the roles
of absolute and relative tolerances under the registered rules. Investigate
both improvements and deterioration. No result authorises the late stage
or a new spectral run. Local only, one process, at most four hours.

**Sources and scope, §§4.10–4.11, 22:30 UTC.** Checked 22.12.2026 UTC
(already 23.12 on the phone), before ×1000. See the [derivation](../Отчёты-расчётов/derivation_C_initial_20261222.md)
and [IC-L2 protocol](../Отчёты-расчётов/prereg_IC_L2_20261222.md).

- [C.-P. Ma and E. Bertschinger, 1995, Cosmological Perturbation Theory in the Synchronous and Conformal Newtonian Gauges, §7, Eq. (98)](https://arxiv.org/pdf/astro-ph/9506072#page=31).
  Analytic check for the leading densities, velocities, neutrino shear σν
  and relation between potentials in the radiation limit,
  Φ₀ = (1 + 2fν/5)Ψ₀. Our convention has Pν = 2σν and 2C_MB = Z.
  The choice Z = 3/2, coupling β, finite start date and higher series
  coefficients are checked separately in this project.
- [S. Weinberg, 2003, Adiabatic Modes in Cosmology, §II, Eqs. (15)–(18)](https://arxiv.org/pdf/astro-ph/0302326#page=6).
  The long-wavelength adiabatic mode is selected through a common time
  shift for all species and the field. The conversion to N = ln a, signs
  of U and χ, energy exchange check and finite-k expansion are ours.
- [SciPy, LSODA documentation, rtol and atol](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.LSODA.html).
  The local scale atolᵢ + rtol |yᵢ| and component-specific atol come
  from the interface specification. This gives no bound on B at the end.
- [SciPy 1.18.1, lsoda.c, norm in lines 102–110](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L102-L110)
  and [initial step in lines 1711–1762](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L1711-L1762).
  Used the weighted component maximum, initial step proposal h* and
  bounds on tol. The factor 1/√10 for the proposal follows from this
  formula when both tolerances are divided by ten. The accepted first
  step may differ.
- [SciPy 1.18.1, lsoda.c, lines 2172–2180](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L2172-L2180),
  [lsoda.py wrapper, lines 140–183](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L140-L183)
  and [ODEPACK DLSODA documentation by J. Williams, NQU, MUSED, MCUR](https://jacobwilliams.github.io/odepack/proc/dlsoda.html).
  Used the single-step interface and the last accepted order iwork[13]
  and method iwork[18] (1 for Adams, 2 for BDF). iwork[19] refers to the
  next step. SciPy indices are zero-based.

**Project-specific claims.** [Transport of B](../Отчёты-расчётов/prediction_C_constraint_20261222.md)
was derived from the project equations after the first failure. The
values 859.178286 and 852.930213 were computed from the backgrounds.
The 50/50 split and 0.1 b margin are design choices. Our testable
hypothesis δ₁ ≈ B(N₀,y″₀) h*²/2 follows from expanding the first-order
step and using linearity of B in the state. It implies no endpoint pass.

**IC-L2, 22:33:57–22:36:32 UTC.** Following the break, the CPU 6 baseline
again passed 6/6. Before integration the pre-run archive
Field-Exhale-IC-L2-prior-20261222.zip was written to the phone and
read back with SHA-256
`5db59b0748b7eefec8f5d894be95855bcba631400edc0444344734974c9cc545`.
The 18 predictions were sealed in forecast.json with SHA-256
`7530da22a96f7f3a8480c0885d6dca5cdf11623a33d3c73df3275dc04016d840`.

Completed 162/162 trajectories and 82,099 accepted steps. The main record
L2/l2.json has SHA-256 `34f8600e76432c27883bff025f851d652811c609bbacbdba15c7fcd91b644082`.
Recounting the stored data confirmed all three failures under 2.30.

- H. For β = 0, main grid index 7, a₀ = 10⁻⁷, H was 1.1773284·10⁻⁶
  against a limit of 10⁻⁶. The other 161 passed. Indices 10, 16 and 25
  no longer exceeded the limit. No new failures. H rose in ten cases,
  with the largest of the ten at 8.976·10⁻¹² rounded up.
- I. No initial violations. There were 7 violations of |R_in| and 8 of V_in.
  Maximum V_in/b = 27.7963. All 486 state and field comparisons passed.
- J. In the ×100 to ×1000 comparison 33/162 exceeded 0.1 b. State and
  field limits held. There were 82 and 59 inconsistent cases relative
  to ×1 and ×10 respectively.

**Technical stop, 22:38:52 UTC.** The separate diagnostic output session
using tee exited with code 143. Its child continued and saved 18 batches
of 10. The last progress print raised BrokenPipeError before the final
check. L2/attempt1 preserves the log and the original table with status
error, SHA-256
`96c6680b2c0b906f4a37ff44b4f593a0351717d05c9489ecd867c36624dd6d7b`.
No scientific inference from that file. Rechecked the IC1, IC-L and IC-L2
manifests. Decision before retry at 22:39 UTC — repeat only the diagnostic
with unchanged inputs and code, directing output to a file. Compare rows
of both attempts excluding timings. Stop if inconsistent. The ×1000
decision stands and the full run remains prohibited.

**Diagnostic retry, 22:42 UTC.** The second attempt with direct file
output was externally interrupted with code 143, without a numerical
error message. L2/attempt2/mechanism.json, SHA-256
`ee48e12122382d9134292607b7dad5cbca7f5e10b03edc3b8c3f185751b937b4`,
contains 4/18 batches. After excluding only solver_seconds in each
record all 40 solutions matched the corresponding cases in attempt one.
No verdict based on a partial record. Rechecked the manifests including
the 2.30 rules. Repeat all 180 solutions with unchanged code and compare
all common rows against both attempts. Keep the session open until
completion and write directly to a file. Stop interpretation on mismatch.

**IC-L2 decision after verification, 22:50 UTC.**
[Full report](../Отчёты-расчётов/report_IC_L2_20261222.md) and
[values](../Отчёты-расчётов/IC_L2_summary_20261222.json). All 2.30
criteria retained. Across 82,099 accepted steps at ×1000, H failed
in 1/162, |R| in 7/162, V in 8/162 and the last cross-level test
in 33/162. State and field passed all 486 comparisons. H, I, J and
the aggregate four-level test each returned FAIL / STOP.

Diagnostics completed at 22:44:16 UTC. All 88,945 accepted steps were
checked separately. Replayed 36/36 historical solves. All 180 shared
rows with the first attempt and 40 with the second agree after excluding
only solver time. Both interruptions remain recorded. Final file
L2/mechanism.json, SHA-256
`de1b6932b0bef2065fa6e14ae0da7ad175d3c617c8f88df67e5e2ede55d1e4e0`.

- Predicting the accepted h₁ from the proposed h* worked in 8/18.
  Ten steps were shorter. The joint hypothesis failed. On all four
  designated modes the sign and size of δ₁ ≈ K h*² and the ratio
  to ×100 passed. Maximum relative discrepancy was 0.00791%.
- The first two steps at ×1000 contributed 0.43–12.84% of V on these
  four modes. Changing first_step or the Pν tolerance alone reproduced
  the effect in 0/4, velocity tolerances with or without Pν in 3/4.
  At index 7 the effect exceeded the predicted range. Both F and V/b
  gave a mixed response to the two scalar tolerances on all four modes.
- Retrospective observation from step logs at ×100 gives a 90.52–97.62%
  share of V at Adams order two. At ×1000 the share remained 96.20%
  and 93.89% at indices 7 and 10, falling to 3.48% and 4.03% at 16 and
  25. Step order does not determine the global convergence order. The
  cause of method switches is still open.
- On 18 cases scaled100 and scaled1000 yielded peak V/b of 0.003072
  and 0.000555. Freeze these weights and test all 162 cases with
  the remaining 144 reported separately. This tests numerical transport
  up to a_tc. Spectral C0 remains FAIL / STOP.

**Before IC-L3 results, 22:54 UTC.** Frozen
[IC-L3 protocol](../Отчёты-расчётов/prereg_IC_L3_20261222.md), SHA-256
`daafa79a29d5d65736d876b7bffd0e2166a948afa8d5950f32e2f8528d96f742`.
The IC-L2 archive read from the phone was extracted afresh with IC1 and
IC-L. Checksums verified and the original tables reconstructed.

- W requires both full I tests from 2.30 at scaled100 and scaled1000,
  and J between them. Any violation fails W. Of 162 cases per level, 18
  must replay the 2.34 records and 144 test generalisation to the other
  inputs. Report mixed pairs separately.
- P distinguishes proposed and accepted first steps using RHS calls.
  All 18 first proposals must agree with h* to 10⁻⁶ relative error,
  with shortening observed in precisely the ten previous cases.
  Test the reconstructed threshold D > 1 and the old K at the accepted
  h₁ separately, requiring 5% accuracy and the correct sign for K h₁².
- A2 tests six known histories with Adams order two accounting for
  ≥ 80% of V, reporting two minor groups separately. For the trapezoidal
  rule with exact correction the h³ y‴ coefficient in the error is
  1/4 − 1/6 = 1/12. Our estimate is pᵢ = hᵢ³ B(Nᵢ₊₁,y‴ᵢ)/(12 Gᵢ₊₁).
  Each of the six must match the sign of the sum, Σ|δ−p|/Σ|δ| ≤ 5%
  and sensitivity to doubling the difference interval ≤ 1%. This tests
  a mechanism on known paths. Explanatory results do not affect W.
  The IC-L2 and C0 decisions stand.

**Source and use, 22.12.2026 UTC.** SciPy 1.18.1, lsoda.c,
[lines 122–165](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L122-L165)
give the implicit Adams polynomial and the first-order divisor of two,
[661–762](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L661-L762)
describe corrector iterations,
[958–1016](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L958-L1016)
distinguish nonconvergence and local error test failure at dsm > 1,
[1710–1762](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L1710-L1762)
give the initial proposal h*. D is reconstructed here from RHS calls.
The internal retry flag is unobserved. The B/G derivation, weights,
control selection and test criteria are project specific.

**IC-L3 after verification, 23:12 UTC.**
[Report](../Отчёты-расчётов/report_IC_L3_20261222.md) and
[summary](../Отчёты-расчётов/IC_L3_summary_20261222.json). Protocol
2.35 unchanged. The prior archive Field-Exhale-IC-L3-prior-20261222.zip
was read back, SHA-256
`3abff338204e476fbd3bd511c6f1dd7eebf1be14f228a225eb4beb28b6bef862`.
Baseline 6/6, synthetic cases 7/7, readback tests 9/9. One process on
CPU 6. The final archive Field-Exhale-IC-L3-20261222.zip contains
the full W, P and A2 results, code and independent checks.

- **W PASS.** Both IC1b levels with the existing rhs_tc and IC-L2
  weights passed all 162 solves and 486 state and field comparisons
  each. All 18 controls per level matched except for duration. On the
  other 144 the peak V/b was 0.0030291 and 0.0007944. Across all 162
  the maxima were 0.003072 and 0.0007944. For 162 J pairs the maximum
  normalised B_f change was 0.00192912 against 0.1. Some results
  worsened relative to scalar tolerances. H rose on 15 and 17 cases,
  V on 17 and 27. No limit was exceeded. Common errors remain possible.
- Coefficients of qγ, qν and v_c in B contain 1/r, and Pν enters Ψ
  with 1/r². For r = k/ℋ₀ < 1 the r and r² factors in absolute
  tolerances cancel these powers in the initial estimate. At β = 0,
  main index 7, a₀ = 10⁻⁷, r = 6.20894·10⁻⁷. From scalar ×1000 to
  scaled1000 the Adams order-two step count dropped from 564 to 3
  and V/b from 27.7963 to 0.0005151. Physics and backgrounds stayed fixed.
- **P PASS.** Initial proposal h* confirmed on 18/18, with observed
  shortening in the same 10 cases. The reconstructed D > 1 threshold
  classified all 18 correctly. With accepted h₁, the old K h₁² gave
  the correct δ₁ sign in 18/18, maximum relative error 1.981%. The
  original accepted-step prediction h₁ = h* remains rejected.
- **A2 PASS.** 3,888 steps checked. All six primary histories matched
  the sign of the sum, with Σ∣δ−p∣/Σ∣δ∣ ≤ 0.14604% and sensitivity
  ≤ 7.029·10⁻⁷. Both small groups also passed. This explains the measured
  contribution of these steps. Method selection and global convergence
  order do not follow. W, P and A2 leave IC-L2 and spectral C0 unchanged.

**Cost observation and source, 22.12.2026 UTC.** The
[SciPy LSODA documentation, jac and lband/uband](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.LSODA.html)
specifies default finite differencing and the meaning of the bandwidths.
[SciPy 1.18.1, lsoda.c, lines 289–334](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L289-L334)
gives n RHS calls per dense finite-difference Jacobian and
[lines 354–419](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/src/lsoda.c#L354-L419)
give min(n, ml + mu + 1) for the banded form. Our counters attribute
598,407 of 877,464 calls to dense matrices on four trajectories.
Tail 70 at β = 0, a₀ = 10⁻⁶, scaled1000 required 941 × 522 = 491,202
of 506,942 calls. Test the dependency structure, accuracy and cost
before any production changes.

**Before IC-L4 results, 23:15 UTC.** The phone copy of
Field-Exhale-IC-L3-20261222.zip was verified in a fresh directory, SHA-256
`d333737c91c968f8794acd9706507570eb2d6389e73383e48c56f3717d6ece8e`.
[IC-L4 protocol](../Отчёты-расчётов/prereg_IC_L4_20261222.md), SHA-256
`2cca596c46d41bca79383fe9498099ad2ff5c4ae55929a63132792dbe3b55950`.

- From rhs_tc, move χ, χ′ and Φ ahead of G₃ with their tolerance
  weights. The first ten equations use that block and G₃. Higher
  moments have neighbour couplings, with Pν entering the G₃ equation.
  The conservative band 10 + 1 + 10 retains every variable. This is
  our derivation for tight coupling. Cost counting follows the SciPy
  1.18.1 sources in entry 2.36 above.
- S requires exact off-band zeros, grouped and full columns matching
  exactly, invertibility and two multiplication checks at 10⁻¹² on
  270 matrices. Stop before solving if S fails.
- N requires W accuracy thresholds plus 324 comparisons to dense
  solutions at the same start and level using the J thresholds.
  C requires at most 50% of prior calls overall and at most 25% for
  each of the four costly cases. PASS requires S, N and C. Also test
  exact replay of the other 320, a conditional forecast of 295,353
  calls against the prior 877,464 and four individual forecasts.
  Equations, inputs, production code and the bar on further stages stand.

**IC-L4 decision, 23:22 UTC.** [Report](../Отчёты-расчётов/report_IC_L4_20261222.md)
and [summary](../Отчёты-расчётов/IC_L4_summary_20261222.json). Protocol
2.37 retained. Prior archive Field-Exhale-IC-L4-prior-20261222.zip
verified, SHA-256 `57884a526ce364a1bcaead8eb910fec1fa12a5af53b6e11b367d42b3a2083afc`.
Baseline 6/6, synthetic tests 9/9, tests with modified copies 9/9.
The complete record is in Field-Exhale-IC-L4-20261222.zip.

- **S PASS.** 270 matrices, 65,060 columns, 5,670 grouped probes.
  No nonzero elements outside the 10 + 1 + 10 band. Maximum offsets
  of 8 below and 9 above the diagonal. Every reconstructed column
  and recomputed matrix hash matched. Peak product error 1.020·10⁻¹⁵.
- **N PASS.** W, all 324 solutions and comparisons to dense results
  passed. For these pairs peak d was 1.659·10⁻¹¹, field difference
  2.675·10⁻¹³ and fractional B_f difference 6.006·10⁻⁶ against limits
  of 10⁻⁵, 10⁻³ and 0.1. Exact replay was 320/320 without a matrix
  and 0/4 with one. Changes on these four tested inputs were within
  tolerance. Stored steps first differed after the first BDF step
  and before the first difference in step times.
- **C PASS, exact forecast FAIL.** 295,666 of the prior 877,464 calls,
  33.70% against a 50% limit. Maximum for the four expensive cases
  23.52% against 25%. The exact prediction was 295,353 and 1/4
  individual forecasts matched. 790 matrices instead of 776 accounted
  for 14 × 21 = 294 extra calls, with 19 other calls left over.
  This accounts for the discrepancy after the experiment. Do not
  extrapolate phone timings to other stages.

The band is established for rhs_tc with IC1b and IC-L3 weights.
Inputs were archived states. Production solve_k still calls initial_tc
with the former scalar tolerances. Test fresh initialisation and grid
outputs separately without reading prepared states. Physical equations,
the C0 decision and the bar on late stages remain in force.

**Before IC-L5 results, 23:25 UTC.** Extracted and verified the phone
archive Field-Exhale-IC-L4-20261222.zip with SHA-256
`8844962ba48eef2084d7ff964e7bcb77385631b3e8eea8b7a1572d3ffb565fe6`.
Rechecked 270 matrices and all tables. Frozen
[IC-L5 protocol](../Отчёты-расчётов/prereg_IC_L5_20261222.md), SHA-256
`c6dab858592d1a94219d5b1521e42dfa58dc22cfc9fc59cc780f2611036981e0`.

- F requires 324 solutions in a separate directory with only code,
  two grids, four background tables and checksums. Initialise with
  initial_tc_regular from scratch at order 80, using IC-L4 tolerances
  and bandwidths. Check input vectors, grids, parameters and tolerances
  for exact agreement.
- After F PASS repeat all 324 IC-L4 calculations capturing every output.
  Failure to replay historical paths is a technical stop. R requires
  numerical equality of all float64 values at each output node and
  identical counters. Q requires H ≤ 10⁻⁶ at all output nodes and
  Σ∣Δ(B/G)∣ ≤ b from the initial vector through all outputs per path.
  PASS requires F, R and Q. The scope remains the early interval.

**Source, 22.12.2026 UTC.** [SciPy solve_ivp documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html)
defines t_eval and dense_output. [SciPy 1.18.1, ivp.py, lines 659–699](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L659-L699)
show interpolation at requested nodes even without storing a continuous
solution over the interval. Full-grid agreement and the V_out test are
project requirements. They do not guarantee accuracy between nodes.

**Resumed at 05:14 UTC, before IC-L5.** Work paused after preparing the
code on 22.12.2026 at 23:28 UTC. The next request arrived on 23.12.2026
at 05:12 UTC. No computations were launched in the interval.
Verified all five checksum lists from IC1 through IC-L4. Read back both
2.39 editions, the [IC-L5 protocol](../Отчёты-расчётов/prereg_IC_L5_20261222.md)
and the IC-L4 archive from the phone. Hashes matched /root. Retain the
2.39 rules and their original date, recording actual times for results.
The work limit remains four hours. Less than one hour elapsed between
the IC-L2 start at 22:33:56 and the pause. Charge one full hour to the
budget, allowing up to three hours after resuming. One local process,
zero GitHub jobs.

**IC-L5 result after verification, 05:20 UTC.**
[Report](../Отчёты-расчётов/report_IC_L5_20261223.md) and
[values](../Отчёты-расчётов/IC_L5_summary_20261223.json).
The prior archive Field-Exhale-IC-L5-prior-20261223.zip with SHA-256
`dcb27f1f55aa16f9a3b1761967ac19c95a6ae821bcb608ac162e8f7988f9b7b0`
was read back from the phone before launch. Baseline repeated 6/6,
synthetic checks 8/8, checks on altered copies 9/9. Counters were
converted to Python integers for JSON storage. The 2.39 inputs and
thresholds were retained. Field-Exhale-IC-L5-20261223.zip includes
L5/c_tc_candidate.py, verification code, logs and all output arrays.

- **F PASS.** A separate directory contained four programs, four
  background tables, two grids and their checksums. Built 324 solutions
  from IC1b, IC-L3 weights and the IC-L4 band. Comparison states were
  read only after the clean result closed. All inputs and grids matched.
- **R PASS.** A separate process reproduced the IC-L4 records exactly
  except for duration. All 324 float64 arrays were byte-identical and
  all counters matched. Checked 4,554,200 values at 18,900 output nodes.
- **Q PASS.** At output nodes H ≤ 8.867·10⁻¹¹ and V_out/b ≤ 0.00212105
  against limits of 10⁻⁶ and 1. A separate raw-array audit gave the
  same decisions, with differences in V_out/b ≤ 2.824·10⁻¹⁴. The
  separate sum over accepted IC-L4 steps remains ≤ 0.003072 b.
- The initial output differed from the true input on 324/324 paths,
  affecting 28,995 out of 78,072 components. The maximum difference
  was 1.954·10⁻¹⁴ at β = 0, tail 70, a₀ = 10⁻⁵. The largest initial
  charge was 9.161·10⁻⁶ of b at β = 0, main 296, a₀ = 10⁻⁷.
  Both were at scaled1000. No values were replaced.

**Source, 23.12.2026 UTC.** Rechecked [SciPy 1.18.1, ivp.py,
lines 659–674](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/ivp.py#L659-L674)
for the rule of returning t_eval nodes by step interpolation.
[SciPy 1.18.1, lsoda.py, lines 178–213](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_ivp/lsoda.py#L178-L213)
gives the order, scale, coefficient array and polynomial evaluation.
The differences and their effect on B were measured here. No individual
operation can be singled out without further checks. No late-stage
calls or changes to production code.

**Before IC-L6 step coefficients, 05:22 UTC.** Rechecked all arrays
from the phone copy of Field-Exhale-IC-L5-20261223.zip, SHA-256
`cf44e6be2383d3d21d5177a36d0ddaf70b876c10993cdad66d57cc82a5b2c555`.
[IC-L6 protocol](../Отчёты-расчётов/prereg_IC_L6_20261223.md),
SHA-256 `a60e8685062b8e169ce57cb3af3dd0bb92e4e796fb7e126e7dae1e208e49f7e3`.
The IC-L5 discrepancies are known. Test their explanation.

Use the two SciPy 1.18.1 sources in entry 2.41. Output evaluation
follows ivp.py, lines 659–674. Order, step length h_u, scale h and
coefficients Z₀ and Z₁ follow lsoda.py, lines 178–213. At order one,
decompose the discrepancy exactly from stored binary values.
T = (N₀ − N₁ + h_u) Z₁/h captures the mismatch between stored time
differences and the step length. C is the coefficient residual when
returning by h_u. E arises from polynomial evaluation. This is our
decomposition and does not measure the constraint B itself.

P requires exact reproduction from coefficients for all 324 first
outputs. Separately T requires Σ∥δ−T∥∞/Σ∥δ∥∞ ≤ 0.2 for each of
12 groups of background, date and level, and the full set. Dominance
requires a share of at least 80% as defined in the protocol. Check
the identity on 78,072 components. One step only. No change to IC-L5
or transition to the full system.

**IC-L6 outcome, 05:29 UTC.** Protocol 2.42, commit `9c02974`.
Read back Field-Exhale-IC-L6-prior-20261223.zip from the phone before
obtaining step coefficients, SHA-256
`531aeac6ce7d5451a85810695d88748d1c1597f6aed7af23c1ffc0d23a17e619`.
From 05:23:50 to 05:23:53 UTC, took a single step on each of the
324 inputs. SHA-256 of L6/first.json
`256a8f2d00e56260e2e558372f20d74c5cd4e8fa58c47a6052aeedadad6cfdb7`.
Exit code 2 was specified for rejection of either hypothesis.

**P passed.** In all 324 cases the order-one polynomial evaluated from
stored coefficients exactly reproduced the first IC-L5 output.
28,995 out of 78,072 components differ from the input. The identity
δ = T + C + E was checked on every component using exact fractions,
then by a second program using a common integer scale. Project checks
6/6, rule tests 8/8 and readback tests 7/7. Entries 2.41–2.42 identify
the sources for the output and coefficients. The decomposition and
tests are ours.

**T rejected.** Using only the mismatch between time differences and
the step gives a relative error of 35.5804% in explaining δ. Only 2 of
12 groups met the 20% limit. Shares of summed norms over all inputs
were 53.91% for T, 26.30% for C and 19.79% for E. No group had a
contribution with a share of at least 80%. These percentages describe
the explanation of a small first output discrepancy. They do not
measure the accuracy of the physical solution.

Store the original input separately. Include the transition to the
first output in V_out and retain the output as returned. Rejecting T
leaves the IC-L5 and C0 decisions unchanged.
[Report](../Отчёты-расчётов/report_IC_L6_20261223.md)
and [summary](../Отчёты-расчётов/IC_L6_summary_20261223.json).

**Record verification, 05:36 UTC.** Read back
Field-Exhale-IC-L6-20261223.zip, SHA-256
`3f0a7549154f380b03d9600b6271223f76355750e2bf6a96d370cf149866000a`.
Restored 670 files from seven kits including IC1 and IC-L–IC-L5 in a
clean directory. All hashes and recomputed tables agreed. All 86 tests
passed. The original failures are reproducible. Reading copy in
Linux/Replication/Field-Exhale-IC-L2-L6-20261223.pdf,
SHA-256 `4cbdeb8d43721f1c071635b8f5d4b597dc48f84fc70d59e5e6eaea2a8a022e85`.
The chart uses IC-L2, wave 000/main/7, ×1000, a₀ = 10⁻⁷.
Steps 26 and 1051 crossed distinct limits. The first crossing
of H over the saved steps was identified after the experiment.

**Before symbolic check IC-S1.** The function solve_k still calls the
original initial_tc. In state_full_from_tc the additional photon
variables start at zero. Check what that implies in the equations.
The manual derivation from reading the code is [registered here](../Отчёты-расчётов/prereg_IC_S1_20261223.md),
SHA-256 `549c5df13e1593440121260745ce523821545ff94902c0abd4109da2e3f94062`.
Sources are c_linear_sync.py at 27f2e9c and the B1 definitions in
2.23–2.24. No new external formulas.

Under exact mapping we expect B and its derivative to agree, with
[dΦ_W/dN] = −g qγ/(5r) in protocol notation. Check the state mapping A,
derivative differences D, transport G and the effect on B of arbitrary
changes to four components V. Every residual must vanish exactly.
Detect five deliberate errors in copies of the expressions. Identities
only. No solver call, numerical state or time evolution. This cannot
establish the size of any spectral effect.

**IC-S1, 05:42 UTC.** Protocol 2.44, commit `e2f91b8`. Read back
Field-Exhale-IC-S1-prior-20261223.zip before checking, SHA-256
`bd5271b8a679bb4487eda42caf4de61a79937be74708b02f748608ec014b535f`.
Checked source expressions by exact algebra from 05:39:09 to 05:39:18 UTC.
A 62/62, D 20/20, G 8/8, V 3/3. The counts include assignment checks.
Detected five separate alterations out of five. No numerical states
or solver calls. [Derivation and scope](../Отчёты-расчётов/report_IC_S1_20261223.md),
[residuals](../Отчёты-расчётов/IC_S1_summary_20261223.json).

**Mapping rule.** Here b denotes baryon density in units of E².
Differentiate on both sides before substituting the same state.
At Pγ = J = Eℓ = 0, Db = 3Dγ/4 and vb = 3qγ/4, the mapping preserves
Φ_W, B and Ḃ. Brackets mean right minus left and a dot means d/dN.
[Ṗγ] = 2r qγ/5, [Ψ̇] = −2g qγ/(5r), [Φ̇_W] = −g qγ/(5r),
[π̇] = X[Ψ̇]. The field density terms X[π̇] and −X²[Ψ̇] cancel.
The momentum terms g[q̇γ] and b[v̇b] cancel as well. This change
in slope is therefore invisible to B.

Both systems with the exact B1 background conserve a³E²B even if B
is nonzero. Compute G using the endpoints of the relevant interval.
Changing only Pγ, qγ, Db, vb by s, t, d, w gives
δB = b d + 3(g t + b w)/r + X²g s/r² and δΦ_W = −g s/(2r²).
At X = 0 changing only Pγ yields δB = 0 and δΦ_W ≠ 0.
Check the source, switch time sensitivity and convergence separately.
The algebra cannot determine the magnitude of spectral error.

**IC-S2 before selection masks.** [Protocol](../Отчёты-расчётов/prereg_IC_S2_20261223.md),
SHA-256 `4b2c07409d1d5a05bbf8ce9086eb570c967307020cc1d048a8dc8bbbf7671516`.
The selection of Φ_W values by χ before spline construction follows
c_project_pp.py, lines 37–47 and 65–74. The protocol identifies the
other sources in the C0 code and tables. For two backgrounds and
three starts, check exclusion of all early samples D, endpoints K
and bitwise equality of selected coordinates per background M.
All cases and four negative controls are required. No perturbation,
profile or projection calculations. A possible effect through
subsequent evolution remains open.

**IC-S2, 05:48 UTC.** Protocol 2.45, commit `bc71445`. Read back
Field-Exhale-IC-S2-prior-20261223.zip from the phone, SHA-256
`7be1f95d29c6c5d09b0255b76a00911359dfeff29ea5c4e2fab9166cb886b88e`.
Checked six geometries from 05:45:17 to 05:45:19 UTC. Each has 2500
requested times and 1178 retained. D 6/6 and K 6/6. The switch a_tc
is an endpoint of both internal grids, absent from the default request.
No retained time is at or before a_tc. The transition may affect later
evolution. The source spline receives none of those early samples directly.

**M FAIL, 2/6.** Retained N, h and χ_rec agree for each background.
The χ arrays differ at the bit level in all four pairs involving 10⁻⁷.
The two pairs comparing 10⁻⁵ and 10⁻⁶ use a single table per background
and agree. Exit code 2. A second program reproduced this outcome. Passed
7/7 synthetic tests and 24/24 negative controls. [Report](../Отчёты-расчётов/report_IC_S2_20261223.md)
and [summary](../Отчёты-расчётов/IC_S2_summary_20261223.json).
Agreement on the overlap in §4.10 covers the listed quantities. Checking
χ* at one time cannot establish agreement for all χ(N).

**Before IC-S3 decomposition.** [Protocol](../Отчёты-расчётов/prereg_IC_S3_20261223.md),
SHA-256 `88abdaa2c397fc1ceea50d65120c4a5d7c6bd60c74dfbaf9ef11e5f3265c9512`.
The 512 earlier nodes and the summation order for η follow cmb11b_bg.py,
lines 78–80 and 128–134. OR0 follows solver.py, line 85. The hierarchy
rule follows c_run.py, lines 50–59. The protocol identifies files and
hashes. Reconstruct η and χ from a and H_phys, storing them before
comparison R. Separate a single shift Z, accumulated values and the
effect of spline knots K. Check three scale limits U and the integer
ℓ_max choice over the full tail L separately. The original eight modes
per background were checked in IC1. Retain M FAIL regardless of size.
Leave the backgrounds and physical calculation unchanged.

**IC-S3, 05:54 UTC.** Protocol 2.46, commit `1071878`.
Read back Field-Exhale-IC-S3-prior-20261223.zip before checking, SHA-256
`7cf6b25420eff24b3fea88928f0b08c8715cf4012c611bfae81e7d34227b687a`.
At 05:52:00 UTC reconstructed and stored times and distances from a,
H_phys and the maximum of g. S3/prediction/locked.json, SHA-256
`bb527949ac30bfb5676076f2ff69f8f5804cc3cee8ef19c2babe8c494d4cf3b5`.
Comparison with saved η and χ began at 05:52:17 UTC. This checks
reproduction of a known algorithm following the IC-S2 failure.
[Report](../Отчёты-расчётов/report_IC_S3_20261223.md),
[summary](../Отчёты-расчётов/IC_S3_summary_20261223.json).

**R PASS, Z FAIL, K PASS.** All 22 comparisons matched bitwise,
including 25,028 tabulated η and 7068 distances on six sets of coordinates.
The overlap has identical a, H_phys and shared integration increments.
Rounding during accumulation with different starting sums produces
a nonconstant difference in η. At β = 0 and 0.06, respectively, 148 and
432 out of 1178 χ values differ between the extended and original tables.
Adding the exact offset from the first shared node and rounding left
10 and 56 discrepancies. Substituting the actual accumulated η on shared
nodes reproduced all χ values. Including earlier spline knots at these
values had no effect on any retained distance. This result is specific
to the samples and order of comparison. Checked all 2356 decompositions
with exact fractions and passed 9/9 synthetic tests. Exit 2 due to Z.

**U and L PASS.** Both backgrounds have maximum |δχ| = 4.440892098500626·10⁻¹⁶
H₀⁻¹, one float64 spacing at χ_rec. The largest fraction of the nearest
interval was ≤ 2.167·10⁻¹¹. At fixed k the product k_max |δχ| was
≤ 4.992·10⁻¹². Within each background ℓ_max matched between tables on all
8 previous and 63 other tail modes. These bounds cannot be applied to
amplitudes, spectra or model error. Both M FAIL and Z FAIL stand.

**Next steps, no run.** Do not manually align η or χ or replace the
first output. Keep three independent starts. The next question is how
accurately the numerical state is mapped at a_tc. Before reading new
values set separate criteria for shared variables, Φ_W, B, one-sided
derivatives and the first output on each side. Do not require equal
slopes where IC-S1 predicts a difference. Switch time and grid sensitivity
need a separate future protocol. Only then consider a repeat of C0
under a new tag, with the original 19+8 points and unchanged 0.2% limit.
This entry does not authorise late evolution, projection, C1, C2 or fitting.

**Verification and recovery, 06:00 UTC.** The [§4.11 index](../Отчёты-расчётов/index_IC_20261223.md)
lists reports, hashes of eight kits and recovery instructions.
Index SHA-256
`ea2f93a3eff652a8a024d442999b342ac3b7e0e38f0e622b65339002c3f30d00`.
The reading copy in Linux/Replication is
Field-Exhale-IC-20261223.pdf, SHA-256
`a824b0c8620cb5de7a2a8fb72d3b8ab008e94181a28c5f9931718be135f85282`.
The last supplement Field-Exhale-IC-S-20261223.zip, SHA-256
`0215562430a9e0393155f02de6a0c9e16629e5d3810e7c7ded0862ab70294ff9`,
includes IC-S1–IC-S3, both reading copies and verify_all.py.

Read all eight ZIP files back from the phone and checked 765 files in
a clean directory. 05:57:55–05:59:36 UTC, CPU 6. Reproduced tables,
102 software tests, 93 algebraic checks and negative controls.
SHA-256 of the full readback log
`d379a16a82f4a075437265c62f68212ece872d59c721bd42574ca5108d731b65`.
Exit 0 for the combined verification requires reproducing the failures.
No new numerical experiment was performed during this verification.
Production C code and physical inputs remain unchanged. Entry 2.47
defines the next questions. This local record leaves release 2.29 intact.

**Early-start diagnostics, 12:58 UTC.** [Report](../Отчёты-расчётов/диагностика_раннего_старта_20261223.md),
SHA-256 `2d219bd2a554db78b2693d8d0a3105d9185ee3c87e41f13476b23c0eb8711761`.
The analysis used only frozen background tables, the IC-L2 and IC-L5
archives and saved outputs. There are no new integrations, spectra,
background changes, production-code changes or verdict changes. The
early-start difficulties separate into three distinct mechanisms; the
root cause is not singular.

**A. Shared scalar tolerance.** In the 18 rows of `IC-L2/mechanism.json`,
scalar `base` gives 4 H failures, 6 F and 6 V (`max H = 5.039·10⁻⁶`,
`max F = 1.181·10²`, `max V/b = 1.187·10²`); `relative` and `absolute`
remove H but leave 7 and 4 F/V failures; only component weights
`scaled100/scaled1000` give zeros in all three indicators
(`max H = 8.641·10⁻¹¹ / 1.038·10⁻¹¹`, `max F = 2.025·10⁻³ / 2.435·10⁻⁴`,
`max V/b = 3.072·10⁻³ / 5.549·10⁻⁴`). In `scaled100/scaled1000` all
18 rows use the Adams method (`method = 1`) without BDF; A2 fractions are
`0.2164 / 0.1185`, A1 `0.3895 / 0.2311`. This mechanism has already
passed IC-L3 (162/162) and IC-L5/IC-L6 and does not explain the remaining
cost difference between β = 0 and β = 0.06.

**B. β = 0: noise in `x`, `delta_X` and `Radau` → quintic seams.** The
frozen tabulated `x` at β = 0 on `a7/a6/a5` is
`-9.18·10⁻¹⁶ / +2.67·10⁻¹⁵ / -1.64·10⁻¹⁵`, below the background
`atol = 10⁻¹⁴`; this is numerical noise, not a physical mode. The
`delta_X` correction in `InitialSeries.mode()` injects it directly into
the initial `χ/χ′`: at `a7`, `χ = -1.01458·10⁻¹⁵`,
`χ′ = +1.01469·10⁻¹⁵` against regular
`-1.9776·10⁻²⁵ / -7.9099·10⁻²⁵`; likewise at `a6` and `a5`. Ratios of
observed `χ/χ′` differences between `scaled100/scaled1000` equal `1.000`
in all 54 rows: the differences are tolerance-independent. A full 2D
transport with the full initial `χ/χ′` and `S = Sx + Sm` along the frozen
`a7` trajectory reproduces start differences with median `3.8·10⁻⁸`,
maximum `9.3·10⁻⁷`; absolute errors have medians `1.0·10⁻⁷ / 2.3·10⁻⁶`.

The first part of tabulated `x` (`indices 0…1066`, `N = -16.811…-9.9805`)
lies on a single cubic polynomial with residual `8.2·10⁻²⁹`: this is
SciPy 1.18.1 `RadauDenseOutput`, not physical evolution. The first dense
output seam is `N = -9.952074796684787` (between nodes `-9.952835` and
`-9.945926`), derivative jumps along `N`: `j0 = 0`, `j1 = -5.868234·10⁻¹⁶`,
`j2 = -1.029340·10⁻¹³`, `j3 = -7.817581·10⁻¹³`, relative jump of `x′`
`3.26 %`; later seams have spacing about `0.24104`. The quintic spline
`CBg` produces ringing at C0 seams: `max|δx| = 3.716·10⁻¹⁹` (`1.68·10⁻⁵`
of `max|x|`), `max|δx⁽⁴⁾| = 1.013·10⁻⁸`, `max|δx⁽⁵⁾| = 2.921·10⁻⁶`.
At β = 0 `field_scale = 10⁻⁹` (floor), `atol(χ,χ′) = 10⁻²⁶`, while
`rtol·|χ| ≈ 10⁻²⁸`; the approximate LTE proxy
`h^(q+1)|Sx⁽q⁾|/atol` in the seam zone gives `~0.1…27` for `q = 4…6`,
consistent with observed `h ~ 10⁻³` and orders 4–6; outside the seam
zone `h ~ 0.02…0.04`, orders 9–11. The proxy is an order-of-magnitude
estimate, not the exact LSODA error.

Direct consequence: on 8 `main` rows at `a7`, `scaled1000`, β = 0 takes
`88…110` steps in `[-10.15, -9.80]` (`main/0`: `92` of `323`,
`nfev = 645`) against `9…25` for β = 0.06 (`main/0`: `9` of `262`,
`nfev = 527`); at `main/445`, outside the window β = 0.06 takes `436`
steps against `322`, which outweighs the difference and explains the sign
reversal at `a7`. The sum of three dates at `scaled1000` over all 162
solutions: β = 0 — `92,125`, β = 0.06 — `85,211`; at `scaled100`:
`59,195` against `59,135`. The per-mode reversal starts at `main/1004`
(`2,666` against `2,891`); on the tail β = 0 is cheaper almost
everywhere, except the `tail/70/a6` outlier. The zones
`[-16.15, -15.95)` (initial start-up) and near `[-13.55, -13.35)` occur
for both backgrounds and do not explain the cost difference.

**C. β = 0.06: finite-wavenumber `delta_X` residual and β terms.** Here
`x` is physical; `delta_X·a ≈ 2.62·10⁻¹⁴` is constant, `field_scale` on
`a7/a6/a5` is `5.243·10⁻⁵ / 5.227·10⁻⁴ / 5.069·10⁻³`. At low `k` the
start difference scales with tolerance (median ratio
`scaled100/scaled1000` in `χ` — `8.3`, in `χ′` — `9.6`) and enters
through the β terms `Sdc = -3βOcDc`, `Spsi = -6βOcΨ`. At high `k` and on
the tail the ratio equals `1.000`: this is the deterministic residual of
the `delta_X` approximation using leading `k = 0`. A 2D model with
`S_total` along the `a7` trajectory reproduces it at high `k` and on the
tail within `~0.3…8 %` (for example, `tail/70`: `Δχ′ = 1.408·10⁻⁸`
against `1.403·10⁻⁸`); at low `k` its systematic error `~1.5·10⁻¹¹`
prevents isolating the `~10⁻¹⁴` residual without the full system. At
`a_tc` for `main/0` at `a7`, `scaled1000`, the β sources are
`Sdc = +0.03107`, `Spsi = -0.04038` at `χ = -5.313·10⁻³` and
`χ′ = -4.774·10⁻³`, whereas at β = 0 the field remains at `~10⁻¹⁴`.

**What is not established.** The `000/tail/70/a6` outlier at
`scaled1000`: `nfev = 27,372`, `njev = nlu = 551`; for `006/tail/70/a6` —
`nfev = 4,152`, `njev = nlu = 0`. Only 4 of 324 solutions have nonzero
`njev/nlu`. `fresh.json` does not store the method field, so the BDF
branch is inferred from `njev/nlu`, not from a saved method; the cause
of this outlier is not established on frozen data.

**Hypotheses and order of treatment.** H1 (β = 0): a clean background or
suppression of the noisy `x` mode and consistent handling of `delta_X`
should return initial `χ/χ′` to the regular series and reduce seam-zone
steps to the order of 10–25 without violating IC-L3 thresholds. H2: a
spline without ringing at C0 seams should remove spurious higher
derivatives and return orders 9–11 and steps `~0.02…0.04`. H3
(β = 0.06): the next finite-wavenumber correction `delta_X(k)` should
reduce the high-k and tail residual while preserving the `scaled1000`
control. Before any new numerical experiment, a separate dated
preregistration is required with inputs, H/V/Q/F criteria, bands,
stop/go and rollback; without it, no new experiments are to be run.
Relaxing integrator tolerances, the `10⁻⁸` threshold and the C0 `0.2 %`
threshold is forbidden. The `c_tc_candidate.py` candidate is not
connected; first a separate protocol for exact state transfer at `a_tc`,
then a separate protocol for switching-time and grid sensitivity. C0
remains FAIL / STOP; its repeat is possible only under a new tag and
after confirmed treatment.

**Three preregistrations, 24.12.2026, 05:06 UTC.** No new numerical
experiments were run; only rules before numbers were recorded. All inputs
are frozen, SHA-256 checksums are listed in each file; integrator
tolerances, the H threshold `10⁻⁶`, the `F,V,Q ≤ 1` thresholds and the C0
`0.2 %` threshold are not relaxed; calibration to our `PH` or spectra is
forbidden; for any future CAMB comparisons
`f_b = |ΣΔC_CAMB| / Σ|ΔC_CAMB|` applies by band with the
`input-sensitive` label when `f_b < 0.2`, and a chain verdict is allowed
only with fixed inputs; A and C are not independent.

- [T1–T3](../Отчёты-расчётов/prereg_T_ранний_старт_20261224.md), SHA-256
  `1f0dbfbc6616283688b93a5b70e5e982f8fad9e902c25804244ace9824713348`.
  T1 (β = 0): a separate clean early background in a new module with the
  same equations but `Radau` `rtol = 10⁻¹¹`, `atol = [10⁻¹⁴, 10⁻²⁶, 10⁻¹⁴]`
  for `(u, x, ln rc)`, without changing `solver.py` or the frozen tables;
  consistent handling of `delta_X`, H/F/V checks, cleanliness
  `|delta_X|, |delta_Xp| ≤ 10⁻²⁰`, and seam-window steps ≤ 25. T2: exact
  replacement of `_split_spline`/`CBg` by `PchipInterpolator` for
  `Hc, rc, u, x` while keeping the other fields, with mandatory
  non-regression at β = 0.06; checks of ringing, steps, H/F/V/Q. T3
  (β = 0.06): separate finite-wavenumber response to the decaying part
  of the background by double integration on `[a_min, a_i]` on the
  regular and tabular backgrounds instead of `delta_X·U`; control of the
  `k → 0` limit, H/F/V/Q, and reduction of the start spread at high `k`
  and on the tail. The T1, T2 and T3 verdicts are not mixed; any
  violation gives FAIL / STOP and rollback to the frozen state.
- [IC-transfer](../Отчёты-расчётов/prereg_IC_transfer_20261224.md), SHA-256
  `e7a178a1e513b1bbcb103d49fb41e9f99cefc1db118a3a9d772e916b4c437f72`.
  For 324 solutions (both β, 27 waves, three dates, two levels) the test
  checks `state_full_from_tc(s1.y[:,-1])`, common variables, `Φ_W`, `B`,
  `Ḃ`, `eval_tc = {N0} ∪ … ∪ {Ntc}`, `eval_full = {Ntc} ∪ … ∪ {0}`, the
  first outputs from each side and one-sided derivatives. Equality of
  slopes is not required where IC-S1 gives a jump; for jump components
  the IC-S1 formula is checked, in particular
  `[Φ̇_W] = −g qγ/(5r)`. It is taken into account that `Epoch.read`
  accepts `a ≤ 10⁻⁵`, and that `fresh.json` has no traces, method or
  full stage; `solve_tc` uses `LSODA`, `dense_output = False`,
  `lband = uband = 10`, the permutation `idx[:7], idx[-3:], idx[7:-3]`,
  `TCOutput` and a grid with `N0` and `Ntc`. Any violation gives
  FAIL / STOP.
- [IC-sensitivity](../Отчёты-расчётов/prereg_IC_sensitivity_20261224.md),
  SHA-256
  `7b5fcdf40b7ef393bbc85ec16b053a292d06a4443f7f3a2d035cea8d7353c2a6`.
  Separately from T1–T3 and the new C0 it checks the variants
  `a_tc ∈ {1/50001, 1/20001, 1/10001, 1/5001}` and
  `nrec ∈ {1100, 2200, 4400}` with fixed inputs and `scaled1000`;
  `low/mid/high` bands in `k`, the `δ_band ≤ 10⁻³` threshold for
  `stable`, and the requirements `H ≤ 10⁻⁶` and `V_out/b ≤ 1`. Spectra
  and CAMB are not computed; the `f_b` rule is specified for future
  comparisons. A sensitive band or an H/V/Q violation gives FAIL / STOP
  and forbids a chain verdict until the inputs are fixed.

The order is unchanged: first treatment T1–T3 and the separate transfer
protocol, then the sensitivity protocol; repeating C0 and connecting
`c_tc_candidate.py` are possible only under a new tag and after confirmed
passage. C0 remains FAIL / STOP.

**26.12.2026, 03:02 UTC. Before testing.** The [review and execution rules](../Отчёты-расчётов/audit_T_20261226.md),
SHA-256 `14313aaa5fc823cb308613cd6e6351c49950ad9cd61af17080a38dac65e82584`,
supplement 2.50. The 24 December inputs and thresholds stand. The 25 December
code and existence of a local T2 report were known. Its numbers remained unread
when these rules were fixed. Treat the repeat as a reproduction check. One
process, CPU 6, one BLAS/OpenMP thread each, zero GitHub jobs. Verify hashes,
6/6 and six IC-L5 repeats before tests.

- T1 changes background accuracy at β=0. Start the search without a guess,
  freeze recombination at the same nodes. Check non-regression and both errors
  ≤10⁻²⁰ at all three starts before the 162 trajectories and H1-a,b.
- T2 uses all four tables. All 16 window ratios must be ≤0.1. Separate
  rounding from knot effects without changing the threshold. Stop before
  wave runs on any violation.
- T3 prescribes identical regular initial data. Their difference vanishes on
  the left while the old correction may already be nonzero. Use a nonsingular
  limit, early table for a7, base for a6,a5, both levels, componentwise
  relative error ≤10⁻⁶. Stop before finite k on failure. Two additional early
  table endpoints are diagnostic.
- Check only the archived left T-a condition on 324 outputs against
  `10⁻¹⁴ max(1,|start|)`. The right stage to N=0, full transfer and sensitivity
  remain closed. The 2001-point grid cannot contain all mandatory nodes.
  `nrec` controls output sampling while LSODA selects its steps separately.
  Clarify the two protocols before execution.

Based on §4.11, internal code, IC-L4/L5 and our derivation from `rhs_tc`.
No new external sources. No spectra or production changes.

**26.12.2026, 03:20 UTC. T-20261224 results.** [Report and discrepancies](../Отчёты-расчётов/report_T_20261226.md),
SHA-256 `329e4f340422e7757dfe9704e71ededa4641d6f953093f906286738b884eead8`.
Controls 6/6, six IC-L5 repeats bitwise identical. All 14 T hashes matched.
Verified the candidate against its IC-L5 archive. Resolved an import name
collision before running. Restored the exact first epoch a₀ in the independent
recount in place of exp(log a₀), as in IC-L5. Original records and stops
preserved. One process on CPU 6, one BLAS/OpenMP thread each, zero Actions.

- **T1 FAIL / STOP.** β=0, three starts, both levels. Background checks passed,
  max |δX|,|δX′| ≤2.912·10⁻²⁷, limit 10⁻²⁰. The isolated early table has SHA-256
  `66b6aec4094682837d1feab67cf5379d4e573e8667128f9265a75909ac39fac3`.
  Recounted 58,434 accepted steps and 9,450 outputs. H1-a and Q 162/162.
  H1-b 144/162. At a7 ×1000 the ≤25 rule passed on 15/27 waves, including
  the eight tabulated in 2.49. RHS calls 151,320 → 136,328. BDF spikes
  occur at different starting dates.
- **T2 FAIL / STOP.** All 32 maxima of 25 December reproduced. The local
  report gives an incorrect protocol hash and divides two different orders.
  Comparing each order with its old counterpart gives 0/16 passes.
  All 16 PCHIP peaks span a knot and failure persists at 65 digits.
  This alone does not establish a physical change. H2-b,c were not run.
- **T3 technical STOP / FAIL.** β=0.06. Both implementations rejected k→0
  with identical starts. None of the 18 relative errors met 10⁻⁶.
  At a6 the δχ target is 1.18246·10⁻⁸, with a machine zero at ×1000.
  High k remains untested. H3-b,c were not run.
- The archived IC-L5 left T-a condition passed 324/324, maximum 0.55275 of
  the allowance. Full transfer and sensitivity remain untested. No new CAMB,
  spectra or production changes. C0 FAIL / STOP.

**Before further analysis.** [Readback protocol](../Отчёты-расчётов/prereg_T_readback_20261226.md),
SHA-256 `c2eb0b65d98b19539d7b8ee8b4582156c4349ae9c2ddaa6872ea91effb6a1f1b`.
Check the old eight waves, the method and the 25-step limit on nine high-k
β=0.06 waves (test ≥7 excesses). Verify or leave open the sufficient bound
`3·512·d²/(1−512d)` on δχ at a6. Check the necessary left T-c condition twice
at 324 saved endpoints against 10⁻¹⁰ S, separating exact and interpolated
background derivatives. Check 2001-point selection on 36 schedules before
integration. All sources internal.

**26.12.2026, 03:35 UTC. Archived data only.** [Results and proof](../Отчёты-расчётов/report_T_readback_20261226.md),
SHA-256 `72d5426d904da3bb68f5d5717fbec46629448fc9afda63c9b269a933be590440`.
The CPU/thread check stopped the first attempt at counting steps. After
checking CPU 6 and a single thread, the same files were read with no
new solutions. All 986 reference hashes matched.

- On the β=0.06 base table from 1/1000001 to 10⁻⁶ identical initial data
  imply `|δχ| ≤ 3·512·d²/(1−512d) ≤ 1.568·10⁻⁹`. H3-a requires
  ≥1.1824545·10⁻⁸. This precludes success even for an exact solution of
  the stated limiting system. The proof does not cover other intervals
  or the physical model as a whole.
- All 16 records of the eight previous waves on two backgrounds agree
  when counting by midpoint. T1 used the fixed right endpoint rule.
  At a7 ×1000 all 9 high-k waves at β=0.06 also exceed 25 steps.
  Six of eight BDF episodes began before the window, including both
  largest ones. The cause of switching remains unknown.
- The B derivative condition passed at all 324 IC-L5 left endpoints.
  The maximum shares of the tolerance were ≤0.012058 with the actual
  interpolants and ≤0.00003565 with consistent exact background
  derivatives. Full transfer remains untested.
- All 36 schedules contain only 2 of the 2001 requested points.
  Changing nrec preserved early grids in all six groups. No dynamical
  sensitivity test was run.

**Before formula checks.** [Boundary protocol](../Отчёты-расчётов/prereg_T_boundary_20261226.md),
SHA-256 `64795ea211cd00a3d18f0624763a731e662becc85519b0cd2e342e3906b5632e`.
Verify the adiabatic mode symbolically. Use `Dc−3Φ−βχ` to bound ΔΦ.
Check whether binary64 can represent the Dc difference at 10⁻⁶ and
compare instantaneous differences at equal U,S. Count H1-b by midpoint
as a diagnostic. Based on [IC1, §§2–3](../Отчёты-расчётов/derivation_C_initial_20261222.md),
which attributes the adiabatic displacement to [Weinberg, 2003, §II](https://arxiv.org/pdf/astro-ph/0302326#page=6).
No new external inputs or further borrowings. Production frozen.

**26.12.2026, 03:48 UTC. Boundary results and recovery.**
[T index](../Отчёты-расчётов/index_T_20261226.md), SHA-256
`670919eaaca86c302f463bdca44bbee7f7b35421f6e875ed7231623dcb061d47`.
[Formulas, limits and proposals](../Отчёты-расчётов/report_T_boundary_20261226.md),
SHA-256 `141d98091b92af4d2826f3ce7f6101e1f72c8fb213fc8c543670a590fd89375e`.

- Verified 17 exact symbolic identities for the k→0 analysis. With identical
  initial data `ΔDc−βΔχ=3ΔΦ`. For the old code targets pc and pχ, simultaneous
  relative tolerance t=10⁻⁶ requires
  `3|ΔΦ| ≤ t(|pc|+|βpχ|)+|pc−βpχ|`. For β=0.06 at a7 and a5 it fails
  even after adding measured invariant drift at both levels. At a6 it
  holds, but the response is impossible by the 2.53 bound.
- At a5 both final Dc values are in (−2,−1). The nearest binary64 difference
  is a multiple of 2⁻⁵². The gap to pc is 0.481208 of that spacing while
  the tolerance is 0.316348. Rational arithmetic and an independent search
  of adjacent numbers agree. Direct subtraction of these stored states
  cannot meet that condition. This does not apply to a difference carried
  as a separate variable.
- At equal U and S at one epoch the exact field derivative difference has
  an extra `Xᵣ(U̇ₜ−U̇ᵣ)` term. The relative local π discrepancy at a5
  is about 1.5031·10⁻⁶ with a 10⁻⁶ threshold. Exact sums and `fsum` give
  the same classification. This local result neither explains all of
  the T3 propagation failure nor determines the initial mode.
- Recounting T1 by step midpoints left 144/162 passes and every individual
  classification unchanged. The fixed right endpoint rule stands.
  T2 exceeded all 16 limits. H2-b,c and H3-b,c were not run. Only the tested
  left parts of T-a,c passed on IC-L5. The full stage, spectra and a fresh
  C0 remain closed.

The phone and working directory hold two files in `Linux/Replication/`.
`Field-Exhale-T-20261224-verified-20261226.zip`, 181,255,092 bytes, SHA-256
`86cee2d7dd50f2d378c143b8c535573312bf036fd28506a31be187a96b5e60ee`,
and `Field-Exhale-T-20261226.pdf`, SHA-256
`be5548b8a1df517aedd94ccbbca4de7e679af931eb964a9e369d51a5f20497a4`.
Read both back. The first recount of the returned copy exited 143 after
part one. The cause of the signal is unknown. After validating 1,793 entries
a full repeat from the start exited 0, rebuilding and comparing 345 + 739
files without new integration. The archive includes editions through 2.53.
This entry records the external ZIP hash. Internal sources and formula
provenance appear in 2.53 and the report. No new external inputs, changes
to production or initial data, or threshold increases. Full runs remain closed.

**26.12.2026, 03:54 UTC. Before computing new bounds.**
[T-memory-20261226 protocol](../Отчёты-расчётов/prereg_T_memory_20261226.md),
SHA-256 `51234a54babc7ab5a39fdd6710c3a80e71c015fece968d5be95ca317217da144`.
The previous outcomes are known. With common Z and the same positive
background in the adiabatic limit, test the evolution of the squared error
norm `L²=(δU)²+45fJ(δS)²/8`. Allocate half the previous absolute scale
of each component to the error at one initial boundary. Obtain a sufficient
radius and a necessary bound for a guarantee in every direction. Use exact
arithmetic and independent high precision verification. Treat derivative
inconsistency and the source from distinct backgrounds separately.
No new trajectories or changes to T3 criteria. Based on IC1, T3 and the
derivation in 2.54. No new external sources.

**26.12.2026, 09:20 UTC. T-memory result and next test.**
[Derivation and all bounds](../Отчёты-расчётов/report_T_memory_20261226.md),
SHA-256 `b0b01a842d4185199a335a1bbee1b1ba2d9ea6cf31a7fa3aff7298b9241fbb73`.
On one consistent background with fixed Z at k→0, the IC1 equations imply
`d(L²/E²)/dN=−2(δU)²/E²`, hence
`(E₁/E₀)(a₀/a₁)L₀≤L₁≤(E₁/E₀)L₀`.
The dual norms of the χ, π and Dc rows give an input budget. Half of the
absolute scale from the old targets was assigned to this contribution.
On primary a6 the sufficient radius is 1.1824518974·10⁻¹⁶ and the
necessary upper bound is 1.1824530799·10⁻¹⁶, rounded. The illustrative
radius 2⁻⁵³ has a guarantee in 10/10 records, 2⁻⁵² in 8/10. The two
levels share their inputs. The actual error radius is unknown. Different
backgrounds contribute a separate source. Checked 42 symbolic residuals
and 230 numerical comparisons, worst discrepancy below 6.62·10⁻¹⁰³.

The expansion rates from the derivative of ℋ and from densities differ at
the endpoints. [Before checking the intervals](../Отчёты-расчётов/prereg_T_consistency_20261226.md),
SHA-256 `4af0c4683fa21d884d437d8abb29e517151b2ae56ecab628960cc58cd252b541`.
Test the classifications with enclosures for every spline span. Separately
test compatibility of the exact adiabatic state with the interpolated
equations. Initial conditions, T archive and working solvers frozen.
Sources are IC1, T3 and project code. No new external sources.

**26.12.2026, 09:32 UTC. Results between knots.**
[Proof and numerical bounds](../Отчёты-расчётов/report_T_consistency_20261226.md),
SHA-256 `4a46cdf5f1f4bc0f3b789745eac3d2c66a50f10d9cd74e1ff0ea74360734b414`.
Write H=ℋ. For exact quintic splines with the coefficients from CBg,
let εH=1−Ḣ/H and obtain εd from densities and X². In the adiabatic
substitution with common U as k→0 the momentum and dark matter velocity
equations give `d(Φ+U)/dN=(εd−εH)U`. Strict bounds on εH−εd exclude zero
at all five right endpoints. Constant Z=Φ+U would then require U≡0
on an open subinterval, hence Ψ≡0 and 3fJS≡Z, yet the derivative of
3fJS would be −2Z. This is impossible for Z=3/2. This statement concerns
the exact substitution on these specific interpolants. The size of the
full T3 error does not follow.

For the reduced U,S system the derivative discrepancy widens the 2.56
bounds by factors exp(±2D), where D bounds the integral of |εH−εd| over N.
The stored and continuous endpoints were accounted for separately.
D<7.079·10⁻¹² in every case and D<1.931·10⁻¹⁸ on primary a6.
Checked 1805 span instances and 5415 sample points across five overlapping
intervals. Zero of 20 decisions changed. On primary a6 the worst direction
at 2⁻⁵³ uses less than 94% of the half allocated to the input. At 2⁻⁵²
it uses over 187%. These are illustrative radii and cover the initial
error on one side. Background history, the actual U,S choice, time
integration error, and representation of the difference are separate.
Full stage transfer is unverified.

Both the phone and working directory hold the following in `Linux/Replication/`.
`Field-Exhale-T-memory-20261226.pdf`, 24,762 bytes, SHA-256
`cc1caacc2d0cfab089b2da408a0d3e975c1a15400bb1032e6f75c107ee09183d`
and `Field-Exhale-T-memory-20261226.zip`, 2,265,586 bytes, SHA-256
`be8c1918ddb54b1a4051224db62c95b415d550174eb969b491da9e3c166529c6`.
The 67-file manifest has SHA-256
`e6d30a3f36402c9a63267eddf3e4cddb6cbf3912f1812c4494d6ca92a1caacfd`.
Both files were read back from the phone. The returned T-20261224 and
T-memory archives reproduced both inputs and all seven result files
byte for byte. See START-HERE.md. Snapshots inside go through 2.56.
This record pins the archive externally. Sources are IC1, project code,
T3 and our derivation. No new external sources, solver changes, integrations
or GitHub jobs in 2.55–2.57.

**26.12.2026, 09:49 UTC. Before IC-Z1-20261226.**
[Protocol and derivation](../Отчёты-расчётов/prereg_IC_Z1_20261226.md),
SHA-256 `a11d6ad6abfc9087e34cf56267e661f3e7ba188ceecbf101a61132b1ea0491d1`.
With X=√6 x and A=(m²φ+βρc)/E² the field equations at the boundary
give `π=X(Ψ−3U)−A U`. The ε terms cancel. No division by X is needed.
B alone cannot determine π at X=0.

For β=0.06 on a single early table from 5·10⁻⁸ to 10⁻⁵ in the k→0
limit use A to match Φ,Ψ. Controls B and C match U,S or the velocity
and quadrupole coefficients in common units. Common Z, φ and ρc at N*.
Compare direct moving-coordinate differences, separating the initial
and background-history contributions, with full high precision states
in fixed units. Four calculations, all common endpoints, absolute
discrepancy ≤10⁻²² and nine spread comparisons using 2.55 budgets.
Separate sensitivity from numerical precision. Finite k, late evolution
and spectra remain closed.

Rechecked [S. Weinberg, 2003, §II, (15)–(18)](https://arxiv.org/pdf/astro-ph/0302326#page=6)
for a common time shift of densities and fields, [Ma and Bertschinger, 1995, (23d)](https://arxiv.org/pdf/astro-ph/9506072#page=11)
for the metric slip and [(47)](https://arxiv.org/pdf/astro-ph/9506072#page=17)
for neutrino moment normalization. The coupled expressions, matching
choices and difference test are internal. These papers do not prescribe
which matching to impose on these two backgrounds.

**26.12.2026, 10:08 UTC. IC-Z1-20261226, after first readback.**
[Results and technical stops](../Отчёты-расчётов/report_IC_Z1_20261226.md),
SHA-256 `850608159d06501846735962d8dbf44e3f29935f3e83180961faf9b93d9d990e`.
At k→0 and β=0.06, integrated the difference directly and independently
checked it against full states at high precision. All 101,640 comparisons
of refinements and methods over 847 points agreed within 10⁻²², worst
<2.521·10⁻³³. Normalized B for A,B,C <1.186·10⁻¹³. Four technical stops
were preserved. Repairs concerned a missing dependency, input construction,
symbol substitution and rounding in a reversible change of units. Thresholds
were unchanged.

Anchoring the regular side once at a*=5·10⁻⁸ gave a spread of the Dc correction
across A,B,C of 43.1765 b at a7, 4.89499 b at a6 and 0.065288 b at a5.
The scale b=10⁻⁶|p|/2 comes from T3. The physical accuracy is unknown.
The first two values exceed 4. No common target can place all three within
the full 2b tolerance on those dates. The other seven rows pass the spread
test only. No winner among A,B,C.

At a5 for A the initial contribution is +7.98884·10⁻¹¹, the accumulated
background response −2.12903·10⁻¹⁰ and the total −1.33015·10⁻¹⁰.
The old pDc≈+7.02433·10⁻¹¹ and new w follow different prescriptions.
[Sign protocol](../Отчёты-расчётов/prereg_IC_Z1_sign_20261226.md),
SHA-256 `eefa9b18cb3bc6f28aae5b6c7435a2b72d3d39dadf1037bc521531bb52a7e981`.
The sign is known. Before further computation test its persistence on
a consistent background from the same initial φ,X,ρc and assess the metric
contribution by two decompositions. Sources as in 2.58. No finite k,
late stage or spectra.

**27.12.2026, 05:20 UTC. Results of the 2.59 test run on 26.12.**
[Sign analysis](../Отчёты-расчётов/report_IC_Z1_sign_20261227.md),
SHA-256 `53bf7872ddb43641813a603c868f7393afbc40dda2ac238a46241f22b66f8d49`.
For all A,B,C in the k→0 limit at β=0.06, the Dc contrast difference
between the early table t and r changes from positive to negative between
nodes 767 and 768 at a≈(5.8244–5.8648)·10⁻⁶. A second formulation e
with the same initial φ,X,ρc and consistent equations without splines
after N* also gives a positive difference at a6 and a negative one at a5.
For A at a5 in e−r the direct term βΔχ≈+6.8111·10⁻¹¹ and the metric term
−2.00940·10⁻¹⁰ give −1.32829·10⁻¹⁰. The part associated with C=ρc a⁴/(3R₀)
dominates in all 24 checks. The field affects C through ln(Cₑ/Cᵣ)=β(φₑ−φᵣ).

The same two boundary spread tests fail on e. Separately, e and t differ
by more than b in 9 of 27 comparisons. For A the Dc shifts are about
53.41 b at a6 and 5293.26 b at a5, and the π shift at a5 is about 1.09 b.
All 137,214 numerical comparisons agree within 10⁻²². An additional
10⁻⁸⁰ check across distinct approximations of r failed with a recorded
difference of 8.291·10⁻⁷⁴. On the same stored values the discrepancy
was below 4.88·10⁻⁹⁷.

[Next test before substitutions](../Отчёты-расчётов/prereg_IC_Z1_background_20261227.md),
SHA-256 `584295a92977c48895dd5e3a5b038d27ccb089c1c0784c68b0c32702f1ada152`.
Separate initialization, the Friedmann residual along the history and the
joint choice of φ,X,ρc. Test all six orders of replacement. Hybrid cases
are diagnostic only. The physical initial condition is open. No new external
sources or clearance for finite k or late evolution.

**27.12.2026, 05:33 UTC. Results of eight I,H,M combinations.**
[Separation of effects](../Отчёты-расчётов/report_IC_Z1_background_20261227.md),
SHA-256 `fedbff634c97bc3f8b6311a693ed757c9c2b87cacc44a100ff86cef5f368ffe7`.
The common units w=jW, σ=j²S, v=π/j with j=√R₀/(aH) eliminate the
derivative of H. The independent computation with an explicit derivative
and refinement agree to <2.296·10⁻³¹ on 847 points, limit 10⁻²².
The first Taylor run exited 143 after the 360/846 progress mark, origin
of the signal unknown. A complete repeat with the same code succeeded.

At a6 and a5 the change in H* normalization including the induced initial
matching conditions dominates the Dc discrepancy t−e. This holds for
A,B,C and all six substitution orders in the specified common units.
For A at a5 the discrepancy is 5293.26 b, then 1456.03 b after changing
the initial state, then 5.867 b when H also follows the Friedmann
equation along the path. Both preset sufficiency tests fail, 21/27
and 24/27 within. Exact fractions reproduce all 189 decisions.

[Residual test before new values](../Отчёты-расчётов/prereg_IC_Z1_balance_20261227.md),
SHA-256 `7c3a40842e3ebe0649cf6683c640d9590d1dd2a06ad9646117b81c626b1ef744`.
Test the contributions of the X history, violations of φ̇=X and cold matter
balance. Check sensitivity to A,B,C and the field equation separately
even if successful. Production code remains unchanged. No new external data.

**27.12.2026, 05:57 UTC. Results of eight X,P,D combinations.**
[Matter balance](../Отчёты-расчётов/report_IC_Z1_balance_20261227.md),
SHA-256 `3e292e035a3cf042d5b06c011192258c0ed0aa362d2a6fdc805d26b35e06dd6b`.
With H constrained by Friedmann and the same e initial vector, the cause
of the Dc excess at a5 is isolated under all six substitution orders.
The violation of `ρc/ρc*=exp[−3(N−N*)+β(φ−φ*)]` in the original history
dominates. In all four variants with this discrepancy 24/27 are within.
Both designated variants without it pass 27/27. Worst deviation from e
is about 0.04227 b for tabulated φ and X, and 0.08508 b for φ obtained
by integrating X. No variant was selected based on its residual.

The X equation residual reaches about 5.22847·10⁻¹² on the knots in both
cases, threshold 10⁻²². The spread in Dc across A,B,C is about 43.21 b
at a7 and 4.90 b at a6. The numerical gate passed, peak discrepancy
<2.595·10⁻³¹. Independent XPD readback reproduced the decisions after
fixing a function name. The auxiliary 2.59 replay exited 0 after an
earlier 143. Logs preserved.

[Before evaluating the bound for H* alone](../Отчёты-расчётов/prereg_IC_Z1_precision_20261227.md),
SHA-256 `7ad333766aaf6b647d5ffccaba8b079840c15743ed62ddac3048758e4b9098d2`.
Transfer four directions of the common system on the fixed e history.
Test the B1 law separately from the response to an isolated H* error
in the initial vector. No new external sources. Physics inputs and
production solvers remain unchanged.

**27.12.2026, 06:08 UTC. Passing H⋆ on the fixed history e.**
[Report and bounds](../Отчёты-расчётов/report_IC_Z1_precision_20261227.md),
SHA-256 `3eed087bcc2ab3deac8a320882e64ec450d572c5772afb30c6f7a8481ec45bdf`.
Let u be the relative input error in H⋆. For |u|≤2⁻⁴⁰ the decomposition
of the full difference into four directions yields two bounds conditional
on numerical transfer. Up to and including 2.526817254304·10⁻¹⁹ the effect
is within half the old tolerance for all 27 rows. Above
2.526817254309·10⁻¹⁹ at least one excess occurs. The first sufficient
power is 2⁻⁶², with failure at 2⁻⁶¹. A/Dc at a5 is limiting. Nearest
binary64 gives u≈+5.691·10⁻¹⁷, worst effect 225.21 b. Each neighboring
point passes 21/27. The result is specific to passing H⋆ in isolation.

B1 gives G≈1.99965, 19.93461, 193.35805 at the three epochs. The Dc
derivatives with respect to u for A are about −1.335, −14.202 and
−138.996 from the transferred equations. No multiplier from another
interval was used. The numerical gate passed, including 178275 checks,
fractions and the full initial states. Replay from the original boundary
reproduced the saved numbers.

[Before testing correlated differences](../Отчёты-расчётов/prereg_IC_Z1_offsets_20261227.md),
SHA-256 `74b3c14f9256b5467079865d1237a726aa21dcad99180515a7935f6145ddabba`.
With shared φ and C the Friedmann equation gives η²−1=(Xₑ−Xᵣ)(Xₑ+Xᵣ)/(6−Xₑ²).
Compare four ways to pass five differences. For two of them also check
128 combinations of rounding seven inputs. No change to the assumed
past, production solvers or mode choice. No new external sources.

**27.12.2026, 06:18 UTC. Passing five differences with shared normalization.**
[Comparison](../Отчёты-расчётов/report_IC_Z1_offsets_20261227.md),
SHA-256 `e9ccc4e1f101f231615249d16785aba8550abbe9c0256dd25776e73fcb11faba`.
For initially shared φ,C one can preserve the small η−1 via δ/(√(1+δ)+1)
with δ=(Xₑ−Xᵣ)(Xₑ+Xᵣ)/(6−Xₑ²). This identity is exact. For U,w,σ,χ,v
both storing the differences D and computing them directly S passed 27/27.
Rounding full values separately F gives 23/27, assembly and subtraction N
gives 21/27. In A at a5 the Δw error contributes about −506.18 b to Dc
in N and +2.01·10⁻⁹ b in S. N has excesses for all 128 combinations
of neighboring numbers. S passes all 3456 rows. Even the upper bound
on the sum of magnitudes with the guard is <8.82·10⁻⁶ b. The r anchor
and propagation retain high precision. This does not test the entire
evolution in binary64.

The absolute ρc check required increasing one series from 86 to 120 digits.
An extra bitwise comparison of five analytical zeros against differences
of two approximate records failed. All 7020 decisions agree with both
versions of these zeros. Snapshots are retained. The complete numerical
check was reproduced with the original thresholds.

[Before eliminating two initial quantities](../Отчёты-расчётов/prereg_IC_Z1_three_dates_20261227.md),
SHA-256 `d76c0fa51792acc9a37e40cd34e3ea06640d06481bf291e3037e95aaa1cadfee`.
Test the local expression βΔX Uᵣ for the coherent pair e,r at k→0
and three epochs, allowing any Uₑ⋆,Sₑ⋆ in the common shift class.
Eliminate both quantities by combining rows without fitting. No new
external sources.

**27.12.2026, 06:27 UTC. Eliminating both free initial values.**
[Derivation and results](../Отчёты-расчётов/report_IC_Z1_three_dates_20261227.md),
SHA-256 `daa23c88f9478fb60ae014d7c4eafeab78c4379bd1821f9831728cfe736c0e36`.
For a single coherent pair and k→0, Y=ΔDc−βΔX Uᵣ=(−3+βXₑ)ΔU exactly.
At three dates the initial Uₑ⋆,Sₑ⋆ produce two columns. Weights W that
annihilate both columns with W₅=1 are approximately (1.01587018·10⁻⁵,
−8.12212507·10⁻⁴, 1). Whatever the start, W·Y≈−2.00933757·10⁻¹⁰.
Cold matter dominates in both factorizations. Without fitting, the minimum
maximum relative discrepancy from the local term is about 2.92185 against
a required 10⁻⁶. If the first two tolerances hold, the third ΔDc is about
−1.32812644·10⁻¹⁰ with a local term of +6.81211133·10⁻¹¹. This sign
conclusion requires the first two conditions.

226733 checks passed. Exact fractions and independent elimination confirmed
the result. The conclusion is specific to the common shift class, the
pair e,r and numerical inputs expanded by 10⁻²². The test addresses the
form of the approximation. The original T3 with other anchors is unchanged.

[Before evaluating the between-knot error](../Отчёты-расчётов/prereg_IC_Z1_enclosure_20261227.md),
SHA-256 `7caefc69f3a4353a9bf343651a42d1a89b5a55f7ba270ab24f80bd9a491930a4`.
Test the numerical guard via complete polynomial residuals on all 846
spans for a specified initial r interval. Convergence of the series
before N⋆ is outside this check. No new external sources.

**27.12.2026, 14:38 UTC. Uniform bound from N⋆ to a5.**
[Residual report](../Отчёты-расчётов/report_IC_Z1_enclosure_20261227.md),
SHA-256 `75f7f026e5d3b6392cb91751a384232e2effceb963920c984db8fb8dd1e2da7e`.
Given Xᵣ⋆,Uᵣ⋆,Sᵣ⋆ within ±10⁻⁴⁵ of the order 26 values at N⋆, the
residual bound establishes the guard for the three-epoch inference.
All 846 spans passed. The upper hK is <0.09615. The maximum error in
the 18-coordinate norm is <6.381·10⁻³⁵. For the twelve inputs p,Y,P,Q
at three dates it is <3.829·10⁻³⁴. A second calculation using expanded
monomials confirmed all 15228 residual rows, derivative bounds, joins,
elimination and conditional sign. Neither the physical past of e nor
individual source attributions are covered.

[Before checking the regular solution r](../Отчёты-расчётов/prereg_IC_Z1_regular_bound_20261227.md),
SHA-256 `d25db112de935d09a7cf8cd828060c98a59b793c4d23a7113d7ed583f8d8af72`.
Check the analytical equations on the regular side and enclose the true
solution at N⋆ via the residuals of both initial polynomials. No extension
of the table to the past. No new external sources.

**27.12.2026, 14:42 UTC. Regular side.**
[Domain, proof and bounds](../Отчёты-расчётов/report_IC_Z1_regular_bound_20261227.md),
SHA-256 `d6cc365d24f468d017b5e8a1365380daa315def59ce5fcd7b1b6a74edbf9995c`.
In the bounded domain of continuous φ,X/z,C/z,U,S with z=a/a⋆ from 0 to 1,
the integral operator preserves the domain and reduces distances by a
factor of at least two. The residual bounds the deviations of Xᵣ⋆,Uᵣ⋆,Sᵣ⋆
from the centers of 2.65 by <7.807·10⁻⁷⁵ against 10⁻⁴⁵. The difference
Xₑ⋆−Xᵣ⋆≈+5.24461064·10⁻⁷ excludes this regular past through e for the
same φ⋆,ρc⋆. The conclusion is specific to these conditions.

[Before retaining more digits](../Отчёты-расчётов/prereg_IC_Z1_regular_digits_20261227.md),
SHA-256 `703095d2b5ee35ce37cedf63e7fe1a50523d10ea4dafae418dd19584e92ed44c`.
After rounding coefficients to the 2⁻²⁵⁶ grid the two series gave a single
polynomial. Its bound stands. Check the proposals on a finer grid with
a separate verification of all residual coefficients. No new external sources.

**27.12.2026, 14:59 UTC. Closing IC-Z1.**
[Summary, precision check and next question](../Отчёты-расчётов/report_IC_Z1_regular_digits_20261227.md),
SHA-256 `71c17ff3b1bdfa4aed9644660ea7e0c87adfab48203a1bb4575d469b7a3fd0b5`.
Keeping 112 decimal places gives 34 differing polynomial coefficients.
An independent calculation checked all 10472 residual coefficients.
For both proposals the error in Xᵣ⋆,Uᵣ⋆,Sᵣ⋆ relative to the centers
of 2.65 is <4.81·10⁻⁸⁶ with a limit of 10⁻⁴⁵. Both bounds cover one
solution. The tighter bound at order 64 does not yield a convergence
order. Variables and working precision also differ. Earlier failed extra
checks at 10⁻⁸⁰ and of exact zeros remain on record.

This verifies the left boundary of the 2.66 estimate within the stated
regular domain. For the coherent pair the minimum maximum relative
deviation from βΔX Uᵣ is about 2.92185 against a requirement of 10⁻⁶.
If the first two tolerances hold, ΔDc₅ is negative and the local term
positive. The guarantee covers the common shift class at k→0 on the e,r
pair. The attribution to cold matter is still a numerical decomposition.
No test of observations, selection of A,B,C or acceptance of the original T3.

**Clarification of the next question from internal sources.**
In the [journal, §2б-3.2.4](../Первоисточники/hystory.md), lines 901–935,
xᵢ=0 is the frozen field choice and the background grid standard for 2c.
SHA-256 `f3acd14b37049ce3ee026fb7c27b6447f36e6c21b9cb5a82fbd741a382a7df0d`.
This supports retaining the adopted background start when testing the
original model. [solver.py](../Расчётные-машины/solver.py), lines 142–154,
sets xᵢ=0. In [cmb11b_bg.py](../Расчётные-машины/Оптимизация/cmb11b_bg.py),
lines 39–55, the early mode passes aᵢ=10⁻⁸ to that solver.
[IC1, §4](../Отчёты-расчётов/derivation_C_initial_20261222.md) already
derived the additional term decaying as 1/a in the radiation approximation.
The current check quantitatively distinguishes the histories. The journal
argument on the later background does not specify U and S at the early
boundary to the precision of the present test.

The next question is what perturbations accompany the finite start. At
Xᵢ=0 in this class χᵢ=0, but the field equation gives
πᵢ=−Jᵢ(αᵢφᵢ+3βCᵢ)Uᵢ. Xᵢ=0 alone does not justify setting πᵢ to zero.
Before new calculations justify U,S or bounds on their physical uncertainty.
Then independently check propagation of the full difference including
the metric along one history at k→0. A changed background start needs
its own formulation. The production solvers and old tables are preserved.

**Preservation checks.** A full replay from the archive read back from the phone’s Linux folder reproduced all stages and tables. Harness 6/6. File inventory and hashes matched after replay.
Local package `Linux/Replication/Field-Exhale-IC-Z1-20261226.zip`,
84 704 647 bytes, SHA-256
`2ede8d3b4bb4572f380a129a57b5586139d2d6973918a355182711f2a8deecde`.
The internal manifest of 382 files has SHA-256
`04fb8693629627687ab5a43f8c3445ff26d8e6c1b6b98bcdfc7161f61d165cbe`.
The archive includes versions 2.57–2.67, data, protocols, reports,
22 CSV tables, code, logs and stop snapshots. This entry follows packaging.
Two three-epoch links used the date of the sign report in place of its
protocol date. [Correction linking to the original](../Отчёты-расчётов/prereg_IC_Z1_sign_20261227.md),
SHA-256 `90d86f545dc0903d591de4698ab58474b8ad47e6a558ce80484de834fc1c21cd`.
Original files and thresholds are unchanged. No new external sources.
Local execution, zero GitHub jobs.

**27.12.2026, 15:11 UTC. IC-Z2 · OPEN before testing.**
[Boundary criteria](../Отчёты-расчётов/prereg_IC_Z2_boundary_20261227.md),
SHA-256 `0ac0c75734925c80c891f77c14adb43488ce4530ef8ed3a2eef6964a47e3b557`. Branch B, early IC-Z1 table, m/H₀=0.9,
β=0.06, Z=3/2, k→0. Take aᵢ=10⁻⁸, Xᵢ=0 and φ⋆,ρc⋆ at the
first stored node. Check uniqueness up to this node by a contraction
with q≤1/2. No backward table extrapolation.
Test two hypotheses before aᵢ. K keeps the equations of motion.
F uses vacuum and dust before the boundary and requires a separate
law for the onset of motion on a uniform radiation density surface.
For each history check whether boundedness fixes U,S and show the
role of initial π. Exact identities and whole interval bounds are
required. Numerical evolution needs a further protocol.

[Protocol §4](../Отчёты-расчётов/prereg_IC_Z2_boundary_20261227.md) records the sources and scope. Weinberg supplied the
common shift, Ma and Bertschinger the moment conventions, Deruelle and
Mukhanov the geometric conditions without a surface layer. The change
of radiation regime discussed by Choi, Chiang and LoVerde was considered
and is not assumed. The continuations and coupled field analysis are
project work. Local kit `Linux/Replication/IC-Z2-20261227`, 45 inputs listed in
`7c031909bfc145e07327feb7e0909b3f52a6c4bb7b7a01b63a68a9a6de376bd3`.
Run `code/boundary.py`, one process on CPU 6, zero GitHub jobs.

**27.12.2026, 15:20 UTC. Field at rest on the boundary.**
[Derivation and checks](../Отчёты-расчётов/report_IC_Z2_boundary_20261227.md),
SHA-256 `b123f6d351e67dd6cb3ab99d39ed4d493db6c86060ffc45e23305c8ec1e06aac`. Branch B, IC-Z1 inputs, m/H₀=0.9,
β=0.06, Z=3/2, k→0. For Xᵢ=0, aᵢ=10⁻⁸ and the previous φ⋆,ρc⋆,
q<0.001675 implies uniqueness in |X|≤0.01 on the finite interval.
In continuation K, P=(a/aᵢ)X/√J has a strictly positive finite
limit. X→+√6, ε→3. Exactly one X²/6=1/2 lies in
10⁻¹⁰<a/aᵢ<10⁻³. F assumes vacuum and dust before the boundary,
π⁻=0, π⁺=−JᵢGᵢUᵢ on a uniform radiation density surface. This
requires an extra onset law. Physical applicability of either past
extension is open.

Each history admits a unique bounded pair U,S in the common shift
class. The K limit is (Z/4,Z/30), the F limit is (u,4u/15) with
u=Z/(3+4f/5). The effect of another pair in [0,1]² after length L
in N is at most exp(−7L/5) on the exact early background. Harness 6/6,
57 exact zeros, 5 deliberate errors detected. Code review found
only the background mass in the compact JSON. The perturbation mass
was checked directly in the frozen NPZ.

[Before numerical results](../Отчёты-расчётов/prereg_IC_Z2_values_20261227.md),
SHA-256 `af12f3f0dd54e8b277f3b0b5f8a5fe0c9d7cce36a41c95f93faa1a4228a04cad`. Two Taylor orders in N with backward matrix
transport, two Gauss steps with forward U,S evolution. Cutoffs L=60
and 80. For X⋆, Uᵢ,Sᵢ and P at s=36 require agreement to 10⁻²⁴.
Compare X⋆ with its rounding bin. No production integration or
selection against the old target. IC-Z2-20261227, `code/values.py`.

**28.12.2026, 15:30 UTC. First IC-Z2 numbers.**
[Results of 27 December under b0fa0f7](../Отчёты-расчётов/report_IC_Z2_values_20261227.md),
SHA-256 `ec15be3ad4308badc322519b769623bd77919d8c547eb83838e5a96c94631b87`. Branch B, IC-Z1 inputs, m/H₀=0.9, β=0.06,
Z=3/2, k→0. With Xᵢ=0 and aᵢ=10⁻⁸ the initial K−F differences
are ΔU≈+5.67917·10⁻¹³, ΔS≈−5.57627·10⁻¹³, ΔDc≈−1.70375·10⁻¹².
Both right-hand πᵢ≈−2.36753·10⁻⁶ at χᵢ=0. The conditional K
continuation has kinetic fraction 1/2 at a≈1.07064323·10⁻¹⁴.
This is a property of the assumed equations. All 61,850 comparisons
passed, worst scaled difference <2.10·10⁻³². Readback after the
pause reproduced the same file. A whole-interval bound is open.

X_boundary⋆−Xₜ⋆≈−3.780078·10⁻¹⁵ falls outside the rounding bin.
[Plan drafted 27 December and locked 28 December before replay](../Отчёты-расчётов/prereg_IC_Z2_table_20261227.md),
SHA-256 `b1c72e15b4c15dcfc9d321be9adfbefa9e4d84894bc1165355b8556fae3c33cf`. Reverse the sign for the decomposition, table minus
boundary. Require bitwise reproduction of all u,x,ρc. Separate six
contributions. Dominance requires ≥90% with the sum of remaining
magnitudes ≤10%. Test order four at a fixed step fraction. The SciPy
manual and 1.18.1 sources listed in the protocol supply the polynomial
type, coefficients and evaluation rule. The criteria and prediction
are our own. Local work only.

**28.12.2026, 15:38 UTC. Value inside the step.**
[Dense output decomposition](../Отчёты-расчётов/report_IC_Z2_table_20261228.md), SHA-256
`290477046e7ca0a22b3a7366fbc449320c2dc00a3a3f1eb071403df855811993`. Branch B, early table parameters, m/H₀=0.9, β=0.06.
97 Radau calls reproduced φ,x,ρc at all 6513 rows bit for bit.
N⋆ is at fraction θ≈0.53108005 of step 50. For table minus boundary,
integrating the quadratic interpolant of exact slopes contributes
+3.795212·10⁻¹⁵ in X against the total +3.780078·10⁻¹⁵. Remaining
contributions have different signs. The 90/10 rule and independent
readback passed. Holding N⋆ and θ fixed, orders on refinements to
1/8 and 1/16 were 4.00075 and 4.00037 for collocation, 3.99839 and
3.99920 for exact slopes. This local result cannot predict total cost.

[Transport before results](../Отчёты-расчётов/prereg_IC_Z2_transport_20261228.md), SHA-256
`4c331bf2f06f551d19997dbf194d35dc8bf6f958fff6331665a71059e1300b72`. One history from aᵢ to a5 at k→0. Check K−F,
comparison to r and the effects of two X⋆ substitutions separately.
The second method evolves all ten variables and the differences
directly. Bound allowable uncertainty in Uᵢ,Sᵢ via unit responses
against the nine IC-Z1 scales. Background files and physical status preserved.

**28.12.2026, 15:52 UTC. What reaches the three epochs.**
[Transport](../Отчёты-расчётов/report_IC_Z2_transport_20261228.md), SHA-256
`d865f31e9997b8aa58fbffe50054ba07df0855604cde76eb788763a44ab322f2`. At k→0 with a shared background from aᵢ and the
common shift, four solutions at 879 nodes pass all 1,033,680 comparisons
and 594 checks against b=|p|/(2·10⁶). An import stop was archived
and controls repeated. For K−F, 8/9 fall within b and 9/9 within 2b.
The independent Uᵢ,Sᵢ error radius is about 1.45180·10⁻¹³, set by
Dc at a7. A separation of 1.83436b leaves overlap. The physical past
is undetermined. E,L,E−L all pass 9/9 within b. Other background
errors are outside this test.

For K−r and F−r the term βΔX Uᵣ passes 0/3 each. At a5
3ΔΦ≈−2.00940·10⁻¹⁰ dominates βΔχ≈+6.81109·10⁻¹¹,
giving ΔDc≈−1.32829·10⁻¹⁰. The sign reversal persists.

[Before computing start bounds](../Отчёты-расчётов/prereg_IC_Z2_enclose_20261228.md), SHA-256
`e65757904c6a41ef2c8edc22e027df706b3c06501873474cb3e87c534bc47af9`. Test all 2592 T60 spans with full polynomial
residuals, a contraction for the background and a matrix identity
for the bounded past. Method agreement alone cannot guarantee this.

**28.12.2026, 16:03 UTC. Limits of numerical uncertainty at the start.**
[Continuous bounds](../Отчёты-расчётов/report_IC_Z2_enclose_20261228.md), SHA-256
`a6ac1ae5502284c908a35703deaa63e064a7bf2fb056c64044530152f16c5bd0`. Includes right anchor mismatch, all joins,
complete residuals through degree 300 and the unknown bounded pair
at s=80. Across 2592 spans the background error is <5.805·10⁻⁸¹.
For Uᵢ,Sᵢ it is <1.574·10⁻⁸⁷. Two implementations confirm 30,912
estimates. A dimension check stop is archived and the repeat succeeded.
Verified the K crossing at X²=3, P(0 in z) and X⋆ below the stored
rounding bin. Values are conditional on exact inputs and equations.

[Long wavelength transport protocol](../Отчёты-расчётов/prereg_IC_Z2_path_20261228.md), SHA-256
`10ad8611cbd70bbb7906a7a6da9decddf499ac64b64c2579cce98923823c66be`. Registered 3448 spans plus one step for L,
including regular r, two numerical swaps of X⋆ and two response columns.
Recheck all 2.73 decisions with the same criteria.

**28.12.2026, 16:14 UTC. Stop after the second epoch.**
[Stop record](../Отчёты-расчётов/report_IC_Z2_path_stop_20261228.md), SHA-256
`527a7b54f4eb75197f57a1da5faa5b8056e8fd896d4da886ce2df5e87f8a6783`. At index 577 probe E had a bound
<9.863·10⁻³¹. The next step triggered the 10⁻³⁰ check.
The partial record is preserved. A wide upper bound alone cannot
measure the true error.

[Before repeating](../Отчёты-расчётов/prereg_IC_Z2_path_repeat_20261228.md), SHA-256
`b647cb4f60ba1816a780cdd68471c630fdc0592a2e3840c3266735c233411291`. Test the contribution of α′=4α to the previous bound.
A uses the already certified narrow 2.74 bounds in place of 10⁻⁴⁰
with the same norm. B allows the original 10⁻⁴⁰ input uncertainty.
For exact solutions at the same epochs with varied φᵢ,Cᵢ and Uᵢ,Sᵢ
the B and α differences vanish identically. Check stability with this
constraint. T40 trajectories and thresholds are unchanged.

**30.12.2026, 18:15 UTC. What limited the proof.**
[Transport and stop test](../Отчёты-расчётов/report_IC_Z2_path_20261230.md), SHA-256
`bb38917c524e494c09ac23a34d617fdb5026d3e05446b4b4b32e9bdb3c8bebd5`. At index 578 the old E,L bound gives
1.0143·10⁻³⁰ even without any new error. Changes in the initial
state leave Bmat and α unchanged. Accounting for this proves
the requested accuracy for the original 10⁻⁴⁰ input band.
For the exact anchors verified 3448 spans plus the L step,
172,280 components, 99 additional checks and all 189 decisions
on the scales of 2.73. The a5 sign reversal persists. The past
remains undetermined.

[Three epochs and roots](../Отчёты-расчётов/prereg_IC_Z2_three_20261230.md), SHA-256
`920d8425d2dc585ec1c071bbbb9c1ce60035b18bbc931fce0031fbc12c418f7b`. Registered elimination of two arbitrary offsets
on this background and interval sign checks.
[Source attribution](../Отчёты-расчётов/prereg_IC_Z2_source_20261230.md), SHA-256
`5c21ee51b1c71241440054c1d7c6639f292a358b034b19a3de1018f06513e6fb`. Independently test whether the C response
accumulated after N⋆ explains the sign in both product conventions
and any continuous mixture. Drafted on 28 Dec and registered on 30 Dec
before running these tests.

**30.12.2026, 18:20 UTC. A conclusion independent of the two initial values.**
[Elimination and roots](../Отчёты-расчётов/report_IC_Z2_three_20261230.md), SHA-256
`92604d0524564b6907c96a91acae8f6f5cdc63e06ddfa6f3c98bef46fa5fbade`. With Xᵢ=0 for B and the same φ⋆,C⋆ as for r,
the minimum worst relative error of the local term over all Uᵢ,Sᵢ
is about 2.9218512733. Derived from the two response columns and
linearity, checked in 48 combinations. If the first two epochs agree
with p=βδX Uᵣ to 10⁻⁶, at the third ΔDc<0 with p>0.
In K and F, p>0 and ΔDc decreases strictly across all 878 spans.
One root each, F at a≈5.8517549166·10⁻⁶, K at
a≈5.8517549241·10⁻⁶. These are differences of contrasts.

[Decomposition](../Отчёты-расчётов/report_IC_Z2_source_20261230.md), SHA-256
`e35efa39c9625f6453b29e8b5067795590cfdb2d631f05924dce67119d207705`. The measured 3δΦ bounds the negative contribution
of changing C after N⋆. At a5 its magnitude exceeds all other terms
together by more than 1.2278·10⁻¹⁰ for K,F, both product conventions
and continuous mixtures. At a7 this estimate cannot resolve the sign
of the C term.

[Before the direct test](../Отчёты-расчётов/prereg_IC_Z2_direct_20261230.md), SHA-256
`caaa4af34ede11fa713de1b69c2d6ac5735b5ac1d0350fc78e204a6821cf89c2`. Check the C contribution from its source and
bound ΔDc without using the final perturbation differences as inputs.
Claims are restricted to the common-shift class and the given background pair.

**30.12.2026, 18:26 UTC. How the sources fix the sign.**
[Direct bounds](../Отчёты-расчётов/report_IC_Z2_direct_20261230.md), SHA-256
`7e7e848b852eb76111f939b009bc3489145aa806581a9908b677b5d14ead57a4`. For c=δC after N⋆ and its response component u,
proved u′+Au≥0.19c. Thus u>0 and the negative metric contribution
−3u is present already at a7. With separate inputs excluding the
final perturbation differences, obtained signs +, +, − and intervals
containing both full solutions at each epoch. This is a second argument
on previously known data. An audit reader stop was saved. The recorded
prediction remained unchanged.

[Before the binary64 test](../Отчёты-расчётов/prereg_IC_Z2_binary_20261230.md), SHA-256
`1a092ee0d373be1ffd015224722b9286a920386857354573791a2546180aeaa9`. Test direct differences on six grids, input rounding,
output subtraction and a separate 96-digit arithmetic check. Registered an
order test and two error projections from a coarser step. The physical
past remains a separate question.

**30.12.2026, 18:33 UTC. Where to store the small correction.**
[Binary64](../Отчёты-расчётов/report_IC_Z2_binary_20261230.md), SHA-256
`63a729b864c54d8bbe58b987641dc05a607059952764b5d177ce1ba9aa4d4f40`. At a5 the closest possible difference of two full
Dc values misses by more than 2.257b for K and 2.259b for F.
D evolves the difference from aᵢ. All 18 comparisons meet b/100
at n=16 and n=32. The discrepancy with H stays below 3.203·10⁻⁸b
on all grids. Orders on 2→4 and 4→8 are 3.98444 and 3.99220.
Measured to forecast ratios using fourth order from n=4 are
1.00824 and 1.01282. These results apply to fixed RK4 on this
interval at k→0. Other schemes require separate tests.

[Before isolating initial rounding](../Отчёты-расчётов/prereg_IC_Z2_round_20261230.md), SHA-256
`28f85aca8094a1224908115188ccdf1aacd7d2d82c7e537fcee998db18523822`. Rounding the two inputs separately still passes b
for n≥2 but loses reserve in two rows. Test all 32 combinations
of five differences on two grids in two arithmetics. The physical
prehistory remains open.

**30.12.2026, 18:38 UTC. How smaller steps can give a larger error.**
[Initial rounding](../Отчёты-расчётов/report_IC_Z2_round_20261230.md), SHA-256
`63f8b6822112e39438787519bae304f9fb9c4a92ec728953107d5aadeea2ba86`. Across 256 transfers the change to the initial C
difference contributes about −0.01411238b to the Dc error at a5.
The baseline error is about +0.002393b at n=8 and +0.0000094b
at n=32. Refinement weakens the partial cancellation. All 128
exceedances of b/100 in 2304 comparisons involve rounding the full
C values before subtraction. This result is limited to the tested
choices. Error budgets cannot assume such cancellation.

[Before evaluating the continuous range](../Отчёты-расчётов/prereg_IC_Z2_budget_20261230.md), SHA-256
`18749364e2129b87c70b41fe205bb1d542e4d320c70ef8abcfb55324942fc7e5`. Use the exact finite difference equation with a mean
Jacobian for five simultaneous input errors. Give a sufficient
condition for nine outputs and separate sufficient and exclusion
bounds for C alone. The physical prehistory remains open.

**30.12.2026, 18:43 UTC. Required accuracy of the initial state.**
[Matrix and conditions](../Отчёты-расчётов/report_IC_Z2_budget_20261230.md), SHA-256
`287dc6f146bdc0d75e0ed04bfbb1f8f82c228cdeeea85881249ab66708b3de2d`. Branch B, m/H₀=0.9, β=0.06, Z=+3/2, k→0, common
shift K,F, aᵢ=10⁻⁸. With all other inputs exact, an absolute
error up to 1.578·10⁻¹⁹ in Cᵢ=ρcᵢ aᵢ⁴/(3Ωᵣ) guarantees b in
all nine rows. Above 1.580·10⁻¹⁹ and up to 10⁻¹⁸ the Dc row
at a5 must fail. Divide both limits by 100 for b/100. Here b is
half the previous absolute tolerance in each row. The transfer from
Cᵢ to Dc at a5 lies in [−222.553, −222.403]. Bounds for finite
errors use derivatives averaged over the line between solutions
and enclosures over the entire path.

The report gives 45 joint weights. Errors in φ,X,C,U,S up to
(10⁻¹⁶,0,10⁻²¹,10⁻¹⁶,10⁻¹⁶) in magnitude contribute <0.006338b
regardless of signs. Reference r, dates and parameters are exact.
Integrator error and physical history require separate treatment.
No new external material.

**30.12.2026, 23:45 UTC. Before reconstructing the small difference.**
Parent kit `Linux/Replication/Field-Exhale-IC-Z2-20261227.zip`,
43,707,772 bytes, SHA-256
`065bb864d6a16e2957b07843597047fdfb1a79553c3988e30f23c823d9bfed97`.
Manifest of 391 files `SHA256SUMS_IC_Z2_20261227`, SHA-256
`0280b9a93bb274853ffc2818f489497ed266860d5dd37645ee74ce123bb8539d`.
All 12 stages were replayed from the phone copy at 18:47–19:16 UTC.
Results and 6,737 table rows matched. Both canon editions through 2.81 are included.

[Input test](../Отчёты-расчётов/prereg_IC_Z2_input_20261230.md), SHA-256
`b38528248b31c2bb709d5d95ba1fcf174cc6e7c1962165ec8deb842003f334fa`.
For matched φ⋆ and C⋆ on B,r the density equation gives
δCᵢ=Cᵣᵢ(exp(t)−1), t=β(φ_Bᵢ−φᵣᵢ). Test linear and quadratic
approximations without supplying the difference or C_Bᵢ. The
quadratic rule requires ≤10⁻²¹ for δCᵢ, ≤b/100 for the combined
input contribution and for all 72 numerical outputs with correct
signs. Expect the linear rule to exceed b for Dc at a5. Check
1,089 pairs of field offsets separately. Common time shift K,F
at k→0 only. Finite k, physical prehistory and spectra remain
unresolved. No new external material.

**30.12.2026, 23:53 UTC. Inputs with φ⋆ and C⋆ fixed.**
[Results under 2.82](../Отчёты-расчётов/report_IC_Z2_input_20261230.md), SHA-256
`0f08246a1b0da4ddb2b0d6f6049e677489eb2d75440983664586aa191df32502`.
At aᵢ=10⁻⁸, with t=β(φ_Bᵢ−φᵣᵢ) and rounding to nearest,
the background difference C₂=Cᵣᵢ t(1+t/2) has error <7.765·10⁻²².
The joint effect of the five inputs on both B and r is <0.004928 b
over all 18 K,F rows under continuous transport. For n=8,32 all
72 C₂ outputs have correct signs and error <0.002208 b. C₁ also
retains every sign. Omitting the quadratic term underestimates δCᵢ
and produces a positive error of 1.46219–1.46459 b in all eight
measurements of the contrast Dc at a5. All 72 pairs give
|D−H| <4.310·10⁻⁸ b. The scale b is a historical T3 unit.

The separate 33×33 grid with spacing w=2⁻⁵¹ tests the effect of
inputs alone for C₂ without further integration. All 19,602 comparisons
fit b. For (+w,−w) the error on K, a5, Dc lies between −0.010028 b
and −0.010015 b. Moving only B or only r preserves the b/100 margin
for one step and can breach it at two. Equal shifts up to 16 steps
preserve δφ and C₂ bitwise and retain b/100 including the term
(L_B−Lᵣ)eᵣ. No inference beyond 16 steps.

The first stop in the r check is preserved. One upper endpoint
of ∂π/∂φ at a5 differed by 2⁻¹²⁸ due to product grouping in interval
arithmetic. Both containment of the original interval and exact
agreement with the same grouping were verified. Matrices, trajectories
and thresholds are unchanged. Replay from the phone matched, including
304 rows in tables 27–30. Supplement `Linux/Replication/Field-Exhale-IC-Z2-input-20261230.zip`,
5,417,276 bytes, SHA-256
`9cc6ebc614929ddd66bae0072299e1546ca171b7134f2da7a18a1f9780e8692a`.
Manifest of 69 files `SHA256SUMS_IC_Z2_INPUT_20261230`, SHA-256
`c235c8a67448300c9e49b9a4a5e4e1af063d37c03fa1a4fa14a95d2b1c441653`.
These limits refer to the stated anchors and the common shift at k→0.
Prehistory, finite k and prior dependent conclusions remain separate
questions. No external sources were used.

**30.12.2026, 23:57 UTC. Before the new T-memory calculation.**
[Recheck protocol for 2.56 and 2.57](../Отчёты-расчётов/prereg_T_memory_full_20261230.md),
SHA-256 `79d823f4f8df2e8b1f1c70d0ba5a2e0daf1360c83bd4d8a012e238fc4b908865`.
Five intervals and two levels per case. Propagate two initial columns
in the full tight-coupling system at k→0 on one side, with a second
velocity normalization and two ways of reading the left boundary.
Keep the old formula out of the solution. Check all error directions,
a concrete violation, consumption of b on primary a6, rounded numbers
and exact limits of each version separately. The prior index stays
intact. No finite-k runs and no external sources.

**31.12.2026, 00:13 UTC. Result under 2.84.**
[Full T-memory check](../Отчёты-расчётов/report_T_memory_full_20261231.md),
SHA-256 `0705c2c203e459d35f791537e2880050c895a3f68db2ca1ccbcef2fb9a1ec634`.
One-sided error in tight coupling at k→0, five intervals, two duplicate
levels, two left boundary readings. Propagated two columns of all ten
components without the old cross-background correction, allowing
velocities to separate after initialization. The 1185 steps gave 47,480
comparisons with another basis. Dc is limiting throughout. Primary a6
consumes at most about 93.89151% of b at 2⁻⁵³ and about 187.78302%
at 2⁻⁵². The latter fails already for u=2⁻⁵², s=0.

Both full critical radii on primary a6 lie within
[1.18245307988477615006052, 1.18245307988477615006141]·10⁻¹⁶.
A radius of 1.1824530798847760·10⁻¹⁶ is safe in all directions,
although above the exact upper bound from 2.56. The full critical
radii exceed that bound by about 3.947·10⁻³². Printed limits in
2.56 hold. Exact limits from 2.57 hold on all five intervals.
The conditional theorem for a consistent background in 2.56
is intact. Its exact numerical limits fail on these splines at
primary a6.

Two analyses followed the observed discrepancy. The stored a
and exp(N) account for most of the shift. At continuous endpoints
the extra change from the evolved pair to all ten equations is
+2.019·10⁻¹⁸ relative to the pair radius. The leading part of this
change comes from εH−εd, about +1.930·10⁻¹⁸. The lifted pair and three
sources recovered all 20 coordinates. A stop before the new solution
is preserved. A missing Wc=(ΔN)²/16 in the expected answer of a
synthetic test was corrected. Only that test answer was changed.

Only entry 44 changed label in the separate 2.81 index as of 2.85.
29 surviving, 26 needs-recheck. Prior documents and index retained.
`Linux/Replication/Field-Exhale-T-memory-full-20261230.zip`,
10,967,057 bytes, SHA-256
`7e79760a8d63cbf07914028483b2fff4da0ed4991328ccf8706d9e7e5880a8d6`.
Manifest of 126 files `SHA256SUMS_T_memory_full_20261230`, SHA-256
`f2beb262e754cd9f982eaa555a81f6b3622c579e5f3eb7cde740f5d117dd12a6`.
All ten stages replayed from the phone copy. The remaining early
finite-k results were outside this test. No external sources were used.

## 5. What machines already exist

### 5.1. `machine.py` — 🔧 READY (after the patch of 02.12.2026)

- **What it does:** a ΛCDM background and linear growth in Riccati form: u′ = Q − Pu − u², E′ = −PE, D = exp∫u dN; P = 2 + dlnH/dN, Q = 1,5Ωm(a).
- **Check:** 14/14 anchors; `python machine.py` prints the battery.
- **Fixed:** a broken docstring (`""` → `"""`); np.trapz → np.trapezoid; a flipped E_factor; phase_ED_to_eq now actually integrates; `__main__` added.
- **What it cannot do:** no field, δc, Q_c, CPL, ISW, fσ8 for the coupled model.
- **Good for:** a control ΛCDM base and the growth reference at δc=0.

### 5.2. `machine2.py` — 🔧 READY, fixed on 02.12.2026

- **What it does:** a χ² over DESI DR2 for flat ΛCDM; 13 components, a block covariance with the correlation r_MH; a minimization over (Ωm, H0·rd).
- **Check:** Ωm = 0,2975, H0·rd = 10 154, χ² = 10,27 (dof 11); without Lyα Δχ² = −0,09; an independent cross-check — `desi_dr2_check.py` gives the same.
- **What was fixed:** the data and σ replaced by official ones; **the sign of r_MH** (+ → −); χ² fell from 17,56 to 10,27.
- **What it cannot do:** no field, δc, CPL; no interface for an external E(z).
- **Good for:** the χ² reference and the source of the DESI data (Z_BIN, DATA, ERR, COV).
- **Do not confuse:** the numbers "17,56 / 11,42 / 69,12" in the old files — with the wrong sign of r_MH.

### 5.3. What did not exist at all

A complete code of the coupled model (background + distances + χ² + growth + ISW) was **not** in the folder. All the δc≠0 numbers were obtained by code that did not survive.

**Update 02.12.2026.** Modules 1–2 restored: `solver.py` (see 5.4).

**Update 03.12.2026 — the item closed in substance.** Restored and verified:
1–2 (`solver.py`), 3–4 (`profile_m.py`), 6 (`growth.py`), 8 (the grid),
9 (`harness.py`, 11/11), 10 and 10b (`background_planck.py`, `joint_cmb.py`).
Only 11 (the CMB spectrum) is missing; 5 (CPL) closed on 03.12.2026 (`cpl.py`, §4.5),
7 (ISW) — as the baseline (`isw.py`, §4.7); the family ISW — inside 11.
No lost code remains in the folder.

### 5.4. ✅ `solver.py` — modules 1–2 (written from scratch)

- **What it does:** the background solver of the coupled system + shooting over Ωφ(0) = 0,7, both branches, both sign conventions of the source (`--flip`), a diagnostic mode `--oneway`.
- **Formulation:** the state (u, x, ln ρc); H is not integrated but taken from the Friedman constraint — so m/H₀ is exactly what is set (the old code drifted to 1,61 at the label 1,5).
- **Check:** the 8/8 nodes of Р‑1 (δc = 0) reproduced to the last significant digit of the reference; R(0) = 3,000000; the closure < 1e-12. The nodes of Р‑2 (δc≠0) reproduce at **δc = −0,1**.
- **What it cannot do:** the solver itself gives only the background. CPL — `cpl.py`; growth — `growth.py`; a grid instead of a posterior — `grid_mdc.py`; the checks — `harness.py`; no ISW and no CMB spectrum (§6, machines 7 and 11).
- **Good for:** a replacement of the lost code for all background numbers; `--table` gives E(a) — the input for the distances module.

### 5.5. ✅ `profile_m.py` — modules 3–4 (the distances + the DESI χ²), written 02.12.2026

- **What it does:** takes E(a) from `solver.node()`, computes D_M/rd, D_H/rd, D_V/rd from the official files of `desi_dr2/`, profiles χ² over mass at δc = 0 (one constant A = c/(H₀r_d) per node, equivalent to r_d).
- **The grid output:** `profile_m.json` marks `running`, then saves the first node as `partial`; after the whole grid it atomically updates the same file with the status `complete`, the configuration and the full node set. A partial JSON is not a result.
- **Self-check:** the same pipeline on ΛCDM reproduces **10,2710 / 0,2975 / 29,5246** to the last digit of the independent `desi_dr2_check.py`. On a mismatch the grid computation stops with the status `error`; the finiteness of each node is checked before writing. A spline against `quad` — 4·10⁻¹³.
- **Bugs found and fixed (its own):** it integrated E instead of 1/E; the formula D_V³ = z·D_M²·D_H (without the (1+z)²); a 2D Nelder–Mead under-computed the ΛCDM control — replaced by a nested brent; a `brent` with a fixed bracket failed on heavy nodes — replaced by `bounded`.
- **Satellites:** `profile_pulls.py` (pulls and bin contributions), `profile_fit.py` (a parabola, bounds, significance), `profile_oldcov.py` (three covariances), `profile_om314.py` (the protocol configuration Ωm = 0,314), `log2json.py` (log → JSON).
- **Good for:** the χ² module for the grid (M, δc, branch) — step 4b.

### 5.6. ✅ `grid_mdc.py` + `grid_post.py` — step 4b (written 02.12.2026)

- **What they do:** `grid_mdc.py` iterates over the nodes (m, δc, branch), calling `solver.node()` and the χ² from `profile_m.py` at each. The result is written to JSON **after every node** — an interruption does not lose what is computed, and a rerun fills in what is missing. `grid_post.py` builds the profiles over δc and m, the Δχ² map, AIC/BIC and the branch-weight table.
- **The run:** 28 nodes (4 m × 4 δc × 2 branches; δc=0 — only B) in **17,6 min**.
- **The result:** δc ≠ 0 does not pay for itself — 0,24 χ² for an extra parameter; by AIC it is worse than both δc = 0 models. Branch A is worse than B at all 12 nodes.
- **A limitation:** ln Z is not computed (a grid surrogate is needed).

### 5.7. ✅ `growth.py` + `growth_scan.py` + `fsigma8_data.py` — module 6 (02.12.2026)

- **The data:** 22 fσ8 points of Sagredo et al. 2018 (arXiv:1808.05660), the covariance blocks of WiggleZ and SDSS-IV, the diagonal cross-checked against the tabular σ.
- **The growth:** δ'' + (2 + dlnH/dN)δ' − 1,5Ωm(a)δ = 0, Radau, rtol 1e-10; σ8,0 fitted analytically (it enters linearly).
- **The correction `fac(z) = [H d_A]/[H d_A]_ref` is mandatory:** without it ΛCDM gives 13,132 instead of 13,717 — a shift of 0,59 in χ², i.e. the scale of the entire effect under discussion.
- **The control:** ΛCDM → χ² = 13,72, σ8 = 0,750. The family m = 0,9 → 13,43, Δχ² = −0,288.
- **A limitation:** the δc channel does not enter the growth equations (strictly δc = 0); this is a test of the background, not of the coupling.

### 5.8. ✅ `joint_cmb.py` — the joint fit BAO + Planck (02.12.2026)

- **What it does:** a 2-D Newton over (Ωm, h) with a numerical Jacobian and damping; at each iteration it recomputes the node and ε(δc) from it — no frozen quantities (the protocol §4.3).
- **Two constraints:** ω_b(0) = 0,02237 without transfer; ω_c(0)·(1+ε) = 0,1200. The second equation h = h_BAO is needed because h enters Ωb = 0,02237/h².
- **The control built in:** at δc = 0 it must reproduce §2.12 (Ωm = 0,3165, h = 0,6706, χ² = 10,5957) with finite residuals; on a mismatch the script stops and records `error` without computing further.
- **The result:** δc = 0,06 → Ωm = 0,3002, χ² = 8,700, Δχ² = −1,896 versus variant B (§2.13). `run/joint_cmb.json` holds the status, the configuration, the point count and the result rows; the first batch is saved as `partial`, and after the grid the same path is atomically updated to `complete`.
- **Profiling:** the last argument sets the number of process workers (1 by default); independent nodes can be computed in parallel, e.g. `... B 2`. The ΛCDM control runs before the workers start; the processes isolate the mutable solver parameters.
- **The prior §4.6:** `joint_cmb_prior.py` saves the first node and the full result into one `run/joint_prior.json`; the source of the hard centers is only a `joint_cmb.json` with the status `complete`, a matching `a_rec`, the expected row count and convergence at every point.
- **A limitation:** ε is by the background (an upper bound); the CMB spectrum is not computed.

### 5.9. ✅ `harness.py` — module 9, the validation harness (03.12.2026)

- **Why:** five times on 02.12 the same error repeated by hand — a quantity computed in one configuration survived a change of configuration (§10.1, §4.1, §4.3). The harness checks this automatically.
- **Three levels:** `python harness.py` (fast, 6 checks, ~18 s); `--full` (+ the solver: R(0), closure, branches, the Ωb/Ωc split, 9 checks, 5,5 min); `--slow` (+ the `joint_cmb` control, 11 checks, 14,5 min).
- **State isolation:** each check sets `solver.OPHI0`/`OB0` itself and restores them afterward (`class frozen`) — otherwise the next check inherits someone else's background.
- **What is checked:** the 13 DESI components, det > 0, the Lyα order (D_H, D_M); the ΛCDM BAO 10,27104 / 0,2975 / 29,5246; the units A → h; the fσ8 growth 13,719 / 0,7501; the Planckian ΛCDM 0,2999 / 0,6890 / 10,3484; **synthetic data** (data generated by ΛCDM at Ωm = 0,30 give χ² = 0 and A = 29,9 — it catches systematics in the distances and the A fit); R(0) = 3,000000 at three nodes, the closure 3,3·10⁻¹⁶; χ² does not depend on the Ωb/Ωc split (10,58184 — at Ωm = 0,316500; the control of §2.13 — 10,5957 at Ωm = 0,31655; the difference 0,014 — the slope dχ²/dΩm ≈ 306, see §2.12 on the root tolerance); the `joint_cmb` control at δc = 0 → 0,3165 / 0,6706 / 10,5957.
- **The result 03.12.2026:** 11/11 in 14,5 min, `run/harness.json`.
- **Two traps found while writing it** (both in existing code, not in the harness): (a) `profile_m.chi2_lcdm()` **ignores the passed Ωm** and always profiles it itself — a call "to check a point" actually checks the vertex; (b) `background_planck.solve()` requires the function to receive a dict with the key `wc`, not a pair (χ², h) — otherwise the very first call fails.
- **A limitation:** the harness does not check physics, only the reproducibility of the canonical numbers. The new physics (modules 5, 7, 11) is not covered by it.

### 5.10. The composition of the folder (the revision of 04.12.2026, laid out by task)

The folder is split by purpose; the folder names are in Russian, the file names are kept Latin because they import one another.

| Folder | File | Role |
|---|---|---|
| **`Канон/`** | `KANON.md` | the single source of numbers and verdicts |
| | `PROMPT.md` | the prompt instruction for the agent: reading in addressed bundles, the canon editing rules, launching the machines; **not a source of numbers** |
| | `kanon_nav.py` | the addressable navigator over the canon (`list`, `show`, `find`); **not a source of numbers** |
| **`Конспект-теории/`** | `time_expansion_summary_v3.md` | the public-facing introduction (ed. 05.12.2026); **not a source of numbers**; numerical statuses live only in the canon |
| **`Первоисточники/`** | `hystory.md` | the original log, **read-only**, the primary source |
| | `protokol_2c-2e.md` | the original pipeline protocol, **read-only** |
| **`Сторонний наблюдатель/`** | `KANON_FIX.md` | the editorial branch v1.5 (an archive); its edits entered the canon 1.5; **not a source**; moved from `Первоисточники/` on 03.12.2026 |
| | `isw_baseline_report.md`, `isw_baseline_replica.py` | the external replication of §4.7: EdS and matter+Λ confirmed; the ΛCDM row not independent (Ωr fitted); the analysis — §5.11 |
| **`Отчёты-расчётов/`** | `report_background_planck.md`, `report_joint_cmb.md`, `report_joint_cmb_prior_20261205.md` | the reports of steps 1–2 (the current normalization); the last closes §4.6 |
| | `solver_report.md`, `profile_report.md`, `grid_report.md` | the reports of steps 3–4 (the numbers at Ωm = 0,300, marked) |
| | `progon_machine_20261202.md` | step 0: a run of `machine.py` (14/14 anchors); χ² = 17,56 here — the protocol reference, later refuted (§2.2) |
| | `report_harness.md` | module 9: the harness, 11/11 in 14,5 min (03.12.2026) |
| | `report_cpl.md` | module 5: the CPL projection, the ellipse ⛔, the valley (03.12.2026) |
| | `report_isw.md` | module 7: ISW, the baseline (03.12.2026) |
| | `report_perturb.md` | module 11a: perturbations, μ/D/f, QS-ISW (03.12.2026) |
| | `report_cmb11b_first_points_20261203.md` | **an archive**: the chronicle of the first points of `stage1_planck` (2/32); the run invalid, not a verdict |
| | `report_cmb11b_full_run_20261203.md` | **an archive**: the invalid run 32/32 (two LOS errors + a coarse k-grid); the numbers do not enter the canon |
| | `cmb11b_test_k002_20261203.md` | the current diagnostics of k = 0,02: background, metric, source, transfer; not a verdict |
| | `report_norm_audit_20261204.md` | step 0 of §4.9: the chain `S → Θ_l → C_l`, the derivation of `16π/9`, a check of `Θ_l/Δ_l`; the normalization closed, the constancy criterion not met (diagnostics) |
| | `report_step0_kscan_20261205.md` | **the closure of step 0 of §4.9:** the 30,7% is a projection artifact; the quadrupole over `z = 1200…1500`; the tight-coupling closure, the start `z = 5000`; the k-scan `0,005–0,08` |
| | `report_step1_workers_20261206.md` | step 1 of §4.9: 128 stopped at 70/128, the grid 1511, the free test, 8 workers, the watchdog; the worker decision |
| | `report_step1_lowk_20261206.md` | step 1 of §4.9: the low end `k < 5·10⁻⁴` — the stop, the restart, the finish, the merge; the Radau measurement, the cost of the block, the calibration of `t(k)` |
| | `prediction_family_cmb_20261206.md` | the frozen pre-registration of the family CMB spectrum (§2.13-bis); md5 `0063e636…` |
| | `report_pilot_kconv64_e_20261208.md` | the 64-k E pilot and the full 1606-k run: T against `ztc20k`, E at fixed `q`, the sparse `C_l`, the shards, the GitHub smoke test; the pilot is not a verdict (§1.76), the full run and the step-3 verdict are in §1.77 |
| **`Расчётные-машины/`** | `solver.py`, `profile_m.py`, `cmb_transfer.py`, `joint_cmb.py`, `joint_cmb_prior.py`, `background_planck*.py` | machines 1–4, 10, 10b; `joint_cmb_prior.py` — the prior of §4.6 |
| | `grid_mdc.py`, `grid_post.py`, `branch_prior.py` | machine 8 (a grid instead of MCMC) |
| | `growth*.py`, `fsigma8_data.py` | machine 6 (growth) |
| | `harness.py` | **module 9**, the validation harness (§5.9, the report `report_harness.md`) |
| | `cpl.py` | **module 5**, the CPL projection and the valley (§4.5, the report `report_cpl.md`) |
| | `isw.py` | **module 7**, ISW: the baseline (EdS 0, ΛCDM 1, matter+Λ 0,610), §4.7, the report `report_isw.md` |
| | `perturb.py` | **module 11a**, the perturbations of the coupled system: μ, D, f (§4.8, the report `report_perturb.md`) |
| | `camb_ref.py` | the CAMB 2.0.5 reference for 11b (run by the venv python; ΛCDM spectra) |
| | `cmb11b_bg.py`, `cmb11b.py`, `cmb11b_cl.py` | **module 11b**, stage 1: step 0 closed on 05.12.2026; the δc = 0 TT control: 1606 points, `z_tc = 20000`, verdict E (§1.71), convergence probe §1.74; the E transfer and TE/EE are implemented, the pilot and the smoke test are in §1.76, the full E run is closed and the step-3 criterion is met (§1.77); no family TT/TE/EE; `cmp_src.py` — the source diagnostics |
| | `Оптимизация/cmb11b_bg.py`, `Оптимизация/cmb11b.py`, `Оптимизация/cmb11b_cl.py` | separate optimized copies of 11b: the Planck control, checkpoint/resume, a fallback to one worker, a single-point launch and an error log; the originals preserved |
| | `profile_pulls.py`, `profile_fit.py`, `profile_oldcov.py`, `profile_om314.py`, `log2json.py`, `desi_dr2_check.py`, `err_cost.py` | satellites and controls (each documented in the report of its step) |
| | `machine.py`, `machine2.py` | the protocol machines; **not duplicates** — `machine.py` computes the ΛCDM growth with radiation, `machine2.py` — the DESI χ² (see §5.1–5.2) |
| | `desi_dr2/` | the official mean/cov of DESI DR2 |
| **`Данные-КМВ/`** | `cmb_bg_stage1_planck.npz` | the working background of 11b: z*, r*, η₀, η*, visibility |
| | `cmb11b_checkpoint_stage1_planck_khybrid.npz` | the checkpoint of the main run of step 1: 1511/1511 (06.12.2026) |
| | `cmb11b_cl_stage1_planck_khybrid.npz` | the final TT δc=0: 1511 k × 1499 l; `l = 2…1500` |
| | `cmb11b_cl_stage1_planck_khybrid.csv` | the TT with the CAMB reference, 1499 rows |
| | `cmb11b_cl_stage1_planck_khybrid_lowk.npz` | the TT δc=0 after the low-end merge: 1606 k × 1499 l, md5 `c6058ea9…` |
| | `ztc_signature_20261206.npz` | the signature of `z_tc: 5000 → 20000` at `k = 0,09994169155724478`: the `Θ_l` of both variants and the production row, md5 `400ea717…` (1.53) |
| | `cmb11b_cl_stage1_planck_khybrid_lowk.csv` | the TT with the CAMB reference after the merge, 1499 rows, md5 `1d04cf2e…` |
| | `cmb11b_checkpoint_stage1_planck_kconv64_e.npz`, `cmb11b_cl_stage1_planck_kconv64_e.npz` | the 64-k E pilot (08.12.2026): the `TH`/`EH` checkpoint and the final TT/EE/TE; md5 `b6336e0c…`, `c5d36241…`; not a verdict |
| | `cmb11b_kconv64_e_manifest.json` | the pilot E manifest: the grid, the mode, the md5, the sizes |
| | `cmb11b_checkpoint_stage1_planck_lowk.npz` | the checkpoint of the low end `k < 5·10⁻⁴`: 96/96 (06.12.2026, 19:41) |
| | `cmb11b_checkpoint_stage1_planck_losfix.npz` | the historical checkpoint of step 0 (3/32); not current |
| | `cmb11b_checkpoint_stage1_planck.npz`, `cmb11b_cl_stage1_planck.npz` | the archive of the invalid full run; do not quote |
| **`Чекпоинт/`** | `cmb_bg_stage1_planck.csv`, `cmb_bg_stage1_planck_table.csv`, `cmb_bg_stage1_planck_metadata.json` | an exact export of the background (6000 × 24), the table and the metadata |
| | `cmb_bg_stage1_planck.npz` | an exact copy of the working background; md5 `5ab5d33fe5faa046d721c97f739da75e` |
| | `cmb11b_checkpoint_stage1_planck_losfix.npz` | an exact copy of the valid checkpoint 3/32; md5 `46dde5e614b16ec51c7386410c60697a` |
| | `cmb11b_checkpoint_stage1_planck_khybrid.npz`, `cmb11b_checkpoint_stage1_planck_lowk.npz` | the current mirrors — on the phone, `Linux/Чекпоинт/` (md5 cross-checked); the local folder keeps the archive of step 0 |
| | `step0_k002_20261204.npz` | the diagnostic checkpoint of step 0 (`k = 0,02` Mpc⁻¹); md5 `398791cf206496cd13cebc723e137616`; not a verdict |
| | `cmb11b_checkpoint_stage1_planck.npz`, `cmb11b_cl_stage1_planck.npz` | archived copies of the invalid 32/32; md5 `e02aa377…`, `5e37e85c…`; do not quote |
| | `INDEX.md` | the table of md5, sources and statuses of all `.npz` |
| | `cmb11b_run_stage1_planck_20261203T202826.log` | the log of the first point of `stage1_planck` (2/32); an archive, not a verdict |
| | `cmb11b_run_stage1_planck_20261203T212159.md` (and `.log`), `cmb11b_run_stage1_planck_losfix_20261203T222629.md` | technical logs; the first is the archive of the invalid 32/32, the second is the stop of `losfix` at 3/32 |
| | `checkpoint_completed_points.csv`, `checkpoint_export.json`, `cmb11b_checkpoint_stage1_planck.npz` | snapshots of the invalid 32/32 checkpoint (`stage1_planck`); an archive, do not quote |

**Addendum 16–17.12.2026.** In `Отчёты-расчётов/` dated reports and
amendments are added: `выбор_режима_и_стоп_2508_20261216.md`,
`поправка_G4_после_режима_20261216.md`,
`g4_r2_pass_и_запуск_хвоста_20261216.md`,
`хвост_и_первый_проход_20261217.md`,
`prereg_lensed_chi2_20261215.md`, `prereg_ee_source_20261215.md`,
`prereg_g2_band_20261214.md`, `prereg_seam_20261214.md`,
`prereg_weyl_gate_20261213.md`, `prereg_weyl_tail_20261214.md`,
`predregistraciya_*_20261212.md`, `lensing_proxy_20261213.md`,
`polyus_priroda_20261212.md`,
`амендация_P1_эталон_и_dc0_контроль_20261217.md`,
`амендация_AB_прямая_валидация_20261217.md`,
`dc0_kontrol_prereg_20261217.md`,
`диагностика_dc000_и_эталонов_20261217.md`, `логи_20261216/`,
`логи_20261217/`. In `Данные-КМВ/` — products and checkpoints 2708 r2,
the separate linear `C_φφ`, the tail checkpoint, `camb_linear_ref_l2508_20261215.npz`,
`camb_gr_lin_control_20261216.npz`, `camb_gr_lin_lensed_control_20261216.{json,npz}`,
`camb_gr_nl_control_20261216.npz`, `camb_linear_ref_dc000_l2508_20261217.{npz,json}`,
dumps `_run49885767425_final/`, `_run49899304603_final/`. Scripts:
`Оптимизация/camb_linear_ref_dc000_20261217.py`,
`диагностика_20261212/lensed_chi2_verdict_20261217.py`,
`диагностика_20261212/p1_разбор_20261217/`. Old products, references and JSON
are not overwritten.

**Addition 18.12.2026.** In `Отчёты-расчётов/` added
`диагностика_и_фикс_dc0_radau_якобиан_20261218.md`; in `логи_20261217/` —
`test_dc000_failed_indices_20261218.out`, `diag_pattern_family_20261218.out`,
`diag_idx131_ref_compare_20261218.out` and `SHA256SUMS_20261218.txt`;
in `p1_разбор_20261217/` — the scripts `test_dc000_failed_indices_20261218.py`,
`diag_pattern_family_20261218.py`, `diag_idx131_ref_compare_20261218.py`
and `SHA256SUMS_20261218.txt`. In `Оптимизация/cmb11b.py`, `cmb11b_cl.py`,
`cmb11b_tail.py` — the Jacobian fix (commit `307aa0f`).

**Launching after the layout.** The scripts do not depend on the current directory: they take the path to themselves and to `desi_dr2/` from `__file__`. This works too:

    cd Расчётные-машины && python desi_dr2_check.py
    python Расчётные-машины/joint_cmb.py 0.9 0.06 B

Verified after the move: `desi_dr2_check.py` gives χ² = 10,2710, Ωm = 0,2975;
the import of the whole chain (`solver` → `profile_m` → `joint_cmb` → the grid → growth) — without errors.

**Moved to `archive_Linux_20261203/` (outside the folder) as diverging from the canon:**
`analysis_results.md`, `deepseek_calculation_report_20261202.md`,
`deepseek_calculation_task.md` (external audits of the state *before* the fixes, with the base 17,56 and broken coding), `audit.md`, `general_plan.md` (plans, executed differently and entered into §4), `otchet_20261202.md` (an early report on the edits of `machine.py`, entered into §5.1–5.2). Nothing was deleted irreversibly.

**No duplicate machines found.** Pairs that look like duplicates were checked:
`background_planck_scan.py` imports `background_planck.py` (not a copy); `joint_cmb.py` and `cmb_transfer.py` compute ε for different tasks (the joint fit versus the ε table over nodes); `machine2.py` and `desi_dr2_check.py` — two independent implementations of the same ΛCDM control, which is the method itself.


---


### 5.11. ✅ `isw.py` — module 7, ISW: the baseline (03.12.2026)

- **Why:** to close the "open ISW tail" — not a recomputation but the deferred step 4 from `audit.md`: the baseline Φ₀/Φ_rec must settle before the numbers 2,1–4,5 of ISW/ΛCDM can carry force.
- **The input:** the background (ΛCDM / EdS / matter+Λ), Φ(a) from linear growth.
- **The output:** r = Φ₀/Φ_rec, A = 2(1−r), A/A_ΛCDM. The result: EdS 0, ΛCDM 1, matter+Λ 0,610.
- **The readiness criterion:** EdS r=1, A=0; ΛCDM r=0,637484; matter+Λ r=0,77900 — all ✅. The family ISW and the k-weighting — machine 11.

**An external replication (03.12.2026, `Сторонний наблюдатель/`).** An independent code, written from §4.7 without access to `isw.py`, confirms EdS (r = 1,000000) and matter+Λ (0,778981 versus 0,778997, a difference of 1,6·10⁻⁵), as well as the artifact of 0,78 (1,6403 versus 1,640). **The ΛCDM row is not independent:** its Ωr is fitted by bisection from the condition r = 0,637484, so "< 10⁻⁶" is the meeting of a target, not a prediction. At the fixed canonical Ωr = 9,1·10⁻⁵ the same replication gives 0,638059 (+5,75·10⁻⁴, 0,09%), and the spread over a_start = 10⁻⁵…10⁻⁷ is 10⁻³. The cause is the initial condition D = 0, D′ = 1 instead of the Meszaros one D = 1 + 1,5β, D′ = 1,5β: with it the replication gives **0,637483746** at Ωr = 9,1·10⁻⁵, does not depend on a_start (10⁻⁵…10⁻⁸) and matches `machine.py` (0,637483737) to 9·10⁻⁹; at Ωr = 9,196142·10⁻⁵ — 0,636263192 versus 0,636263042. So "Ωr* = 9,196·10⁻⁵" is not a definition of the radiation density but an effective value compensating the start error; the sensitivity dr/dΩr ≈ −1,24·10³ is correct, but the requirement of Ωr to 10⁻⁷ is meaningless while the start error gives 10⁻³. **Conclusion:** the replication is useful as an external regression test after a one-line fix of the start; in its published form its ΛCDM numbers and the "standard Ωr" must not be quoted. It computes neither the family ISW nor the CMB — it does not advance 11b.

**A convention to be recorded.** §4.7 does not fix Ωr; `machine.py` uses 9,1·10⁻⁵. That is 0,8% below the standard 9,18·10⁻⁵ at h = 0,675 (and 2,2% below 9,30·10⁻⁵ at h = 0,6706). The shift of r is (1…3)·10⁻³, of A — 0,3…0,8%; for the ratio A(0,78)/A(ΛCDM) this is below 0,8%, but for a six-digit r the convention must be stated explicitly.

### 5.12. ✅ `perturb.py` — module 11a, the perturbations of the coupled system (03.12.2026)

- **What it does:** a linear system of 6 equations (δc, Θc, δb, Θb, χ, χ′), quasi-statics, both couplings; μ(k,a), D(k,a), f(k,a), QS-ISW.
- **The check:** 5/5 mandatory controls (§4.8): δc = 0 → `growth.py` (1,9·10⁻⁴); m → ∞ → μ = 1; Ωb = 0, m → 0 → μ = 1 + 2δc²; the plateau at k → 0; μ ≥ 1. The result: μ = 1,0060 / 1,0167; a growth of +0,15…0,39% by z = 1.
- **What it cannot do:** a spectrum (11b); an honest ISW on the horizon (QS; criterion 6 not met — a 0,86% drift); a full hierarchy with radiation.
- **Good for:** a growth module with the channel — a correction to §5.7 and the input for 11b.

## 6. What machines are needed

| # | Module | Input | Output | Readiness criterion |
|---|---|---|---|---|
| 1 | ✅ The background solver of the coupled system (`solver.py`) | (m, δc, branch, φ_i) | φ(a), x(a), Ω(a), w_eff(a), E(a) | R(0)=3,000000; the closure 1e-14 |
| 2 | ✅ Shooting/normalization (`solver.py`) | Ωφ(0)=0,7 | φ_i, Ωc0 | convergence 1e-11; both branches |
| 3 | ✅ Distances (`profile_m.py: distances`) | E(a) | D_M/r_d, D_H/r_d, D_V | ΛCDM reproduces 10,271 / 0,2975 / 29,5246 |
| 4 | ✅ The χ² driver of DESI (`profile_m.py`, `profile_pulls.py`) | E(a) + the official files | χ², Δχ², pulls by bins | ΛCDM = 10,271; the family −1,374 at Ωm=0,300, **−0,313 at Planck** (§2.12) |
| 5 | ✅ The CPL projection + the valley (`cpl.py`) | the w of the field from the node | w0, wa, rms, distance, the valley over Ωm | the ΛCDM control → 10,27106 at (−1,0); the track w0+wa = −1,02…−1,05; the ellipse of §2.3 ⛔ (§4.5) |
| 6 | ✅ The fσ8 growth (`growth.py`, `growth_scan.py`, `fsigma8_data.py`) | the background + 22 points | D, f, fσ8, σ8 | the ΛCDM control: χ²=13,72, σ8=0,750; the family Δχ²=−0,288 |
| 7 | ✅ ISW (the baseline) | the background, Φ(a) from linear growth | ISW/ΛCDM | EdS 0, ΛCDM 1, matter+Λ 0,610; the family ISW — machine 11 |
| 8 | ✅ A grid (M, δc, branch) instead of MCMC (`grid_mdc.py`, `grid_post.py`) | all likelihoods | profiles, the map, AIC/BIC | 28 nodes in 17,6 min; by BAO alone δc≠0 does not pay for itself (AIC +1,76; §2.6 — the conclusion is not final) |
| 9 | ✅ The validation harness (`harness.py`) | — | a test report + `run/harness.json` | 11/11: R(0)=3,000000 at three nodes, the closure 3,3·10⁻¹⁶, synthetic data, the joint_cmb control (§5.9) |
| 10 | ✅ The renormalization of the background to Planck (`background_planck.py`, `background_planck_scan.py`) | ω_b = 0,02237, ω_c = 0,1200, r_d = 147,09 | Ωm, h, χ² at the Planck normalization | the ΛCDM control: Ωm=0,2999, h=0,6890, a price of +0,077; the family: m=0,60, Δχ²=−0,313 |
| 10b | ✅ The joint fit BAO+Planck with the transfer ε (`joint_cmb.py`) | ω_b, ω_c(rec), ε(δc) | Ωm, h, χ² at δc ≠ 0 | the control δc=0 → §2.12; δc=0,06 → Ωm=0,3002, χ²=8,700 |
| **11a** | ✅ The perturbations of the coupled system (`perturb.py`) | the background (m, δc, branch) | μ(k,a), D(k,a), f, QS-ISW | 5/5: δc=0 → `growth.py` 1,9·10⁻⁴; m→∞ μ=1; m→0 μ=1+2δc²; μ≥1 (§4.8) |
| **11b** | ⏳ CMB TT/TE/EE (an intrinsic hierarchy + the CAMB reference) | the background + the perturbations of 11a | TT/TE/EE, ΔC_l/C_l, χ² if Planck files exist | first steps 0–1 of §4.9 (normalization, k-convergence); then δc=0 → CAMB ≤1% (30≤l≤800), ≤3% up to 1500; TE/EE ≤5%; δc=0 is independent of m; m→30 → ΛCDM |

**11b right now:** the δc = 0 TT/TE/EE control is closed — 1606 points, `z_tc = 20000` accepted (§1.71, §1.74, §1.75), TT max |ΔC_l/C_l| = 0.77% up to 1500, the step-3 criterion met (§1.77); the E transfer and TE/EE are implemented, the pilot and the smoke test passed (§1.76), the full 1606-k E run is closed; no family TT/TE/EE; no χ².

Machines 1–3 are the core: without them nothing from section 4 is computed.

**The replacement of MCMC (machine 8).** A direct MCMC on the phone is unrealistic: 10⁵ steps × 25 s ≈ 29 days. Instead — a dense grid (M, δc, branch) + post-processing (profiles, the Δχ² map, AIC/BIC, the branch weights). This gives everything needed for a verdict except ln Z; an honest ln Z requires a surrogate (a spline over the grid) — a module for the future.


---

## 7. Blockers (what is physically missing)

1. ~~**The exact tables of DESI DR2** (D_M, D_H, the full covariance). Only the numbers hardcoded into `machine2.py` with preliminary r_MH were in the folder.~~ **Closed 02.12.2026:** the official files are in `Расчётные-машины/desi_dr2/`, `machine2.py` switched to them. Along the way, a sign error of r_MH was found (see §2.2 and contradiction 10).
2. **The background normalization — resolved 02.12.2026, but with two outcomes.** It turned out the background (Ωb = 0,05, Ωm = 0,300) deviates from Planck by 4σ: ω_c = 0,11503 at h = 0,6785, with ω_b/ω_c overstated by 7,3%. The renormalization per protocol §4.1 executed (§2.12): ΛCDM pays 0,08 χ² for Planck, the family — **1,70** at m = 0,9 and **0,68** at m = 0,6 (the vertex after the renormalization). Over the full profile the advantage of the family shrinks from −1,374 (Ωm = 0,300, m = 0,90) to **−0,313** (Planck, m = 0,60), i.e. to 0,56σ, and by AIC/BIC ΛCDM wins by 1,69 / 2,25. **The second outcome:** if ω_c is compared at recombination, not today, the channel itself removes the tension (§2.13): at δc = 0,06 and Ωm = 0,3002 it gives χ² = 8,700 with consistency with Planck. So the 4σ is not necessarily a normalization error — it may be an indication of δc ≠ 0. **Decision:** all verdicts — at the Planck normalization (ω_b = 0,02237, ω_c = 0,1200); keep Ωm = 0,300 only as the historical configuration for cross-checking −3,4 and −1,37, with the mandatory tag "incompatible with Planck without the channel". Ωm = 0,314 — only for cross-checking with the protocol.
3. ~~**The branch prior A/B.** At δc≠0 there are two models per node; without a selection rule the posterior weights are undefined.~~ **Closed 02.12.2026, by two independent methods:** (a) the phase-space measure |J_A|/|J_B| = 0,98…0,92 → weights 0,49–0,52 (`branch_prior.py`); (b) the data themselves cut off A — on all 12 nodes with δc≠0 branch A is worse than B by 0,3…5,3 units of χ². The selection rule does not affect the result.
4. **The definition of s** for verifying the Bianchi identity.
5. ~~**The fσ8 data**~~ — **closed 02.12.2026:** 22 points of Sagredo et al. 2018 with covariance blocks in `fsigma8_data.py`; the growth computed (§2.10). **S8 (DES/KiDS) is still missing** — in the files only a paraphrase.
6. ~~**The code of the coupled model** — did not survive in any session.~~ **Closed 02.12.2026:** modules 1–4 restored (`solver.py` §5.4, `profile_m.py` §5.5), 6 — `growth.py`, 8 — the grid, 9 — the harness (§5.9), 10 and 10b — Planck and the joint fit (§5.8). **Remaining: 11b (the CMB spectrum).** Module 5 closed on 03.12.2026 (`cpl.py`); module 7 (ISW) closed as the baseline on 03.12.2026 (`isw.py`, §4.7): EdS 0, ΛCDM 1, matter+Λ 0,610; module 11a (perturbations, μ/D/f) closed on 03.12.2026 (`perturb.py`, §4.8). The family ISW and the spectrum — inside 11b.
7. **The CMB spectrum** (machine 11b): the δc = 0 TT control computed on 06–07.12.2026 on 1606 points (`…_ztc20k`, `z_tc = 20000`, §1.71); max `|ΔC_l/C_l|` = 0.77% up to `l = 1500` (0.769% at 30–800), `l = 2/3/5` — −0.726/−0.314/+0.096%. The §1.74 probe: at 20000 the `z_tc` correction is ≤0.015%; 20000 is accepted (§1.75). The shift against the 5000 run — +0.105/+0.667/+1.173/+1.239% in the bands 30–800/800–1200/1200–1400/1400–1500, **verdict E**: the `l > 1000` zone is closed, the −0.37% residual in 1200–1400 is unexplained. The E transfer and TE/EE are implemented, the pilot and the smoke test passed (§1.76), and the full 1606-k E run is closed with the step-3 criterion met (§1.77). The family spectrum δc ≠ 0 was assembled on 13.12.2026 on the full `lmax = 2508` vector (§2.2): `2264` rows, `87–89` excluded; the code control `stage1_l2508` against CAMB — `0.779/0.833/0.995%` over `30–2508`; the family against CAMB — max `1.668/1.243/1.870%` (TT/EE/TE), over `1501–2508` — `0.449/0.719/1.246%` (TE/EE to `1996`). The full 613-bin χ² is `1240.56/613 = 2.024`; it compares the model with data and does not close criterion 4. The δc = 0 control on the family background has not been run and the lensed spectrum is not computed. The peak shift is measured (`α_TT = +0.739%`, `α_EE = +0.744%` against the model's own geometry `+0.717%`, §2.13-sexta), but P2 is not met by the letter of the pre-registration and the shift is a geometry diagnostic, not a closure; P2 is a failure of the pre-registration act, not evidence against the model. The operative CMB blocker remains §4.9: step 4 (the channel); TE/EE is closed in §1.77; the low end and the merge closed on 06.12.2026. The mass profile §4.4 closed on 05.12.2026; the Gaussian-prior interval §4.6 closed by the report `report_joint_cmb_prior_20261205.md` on 05.12.2026.

**Update 17.12.2026.** G4-r2 PASS on 16.12.2026 20:37:53 UTC; the tail 2708 r2
is assembled into the product (71/71, `excluded=[87,88,89]`); linear `C_φφ` is
fixed by a separate npz. The lensed spectrum and the first pass of χ² are computed
(`final_code = WITHHELD_AB`); the P1 and A/B amendments — ✅. The active blocker is
the dc=0 control (run `50025797528`), its product, `check_dc000_product_20261217.py`,
the dc000 tail and the rerun of `lensed_chi2_verdict_20261217.py`; criterion 4 is not met.

**Update 18.12.2026.** Run `50025797528` of the dc=0 control — `failure`
(9/16 shards, 21 indices, `Factor is exactly singular` in Radau). The cause
was found and fixed: the adaptive `num_jac` of scipy inflated the step on
the structurally zero columns `Db`/`Dc`; the exact pattern
`jac_pattern_family` (13 groups) and an explicit sparse Jacobian were
introduced, the tolerances not changed. `idx=131` and all 21 failed indices
pass, the dc=0.06 physics is reproduced. Full restart — run `50287540779`
(tag `dc000_l2708_20261218`, branch `fix-radau-jac-20261218`): 16/16 shards
`success`, but `merge` — `failure` (18000 s timeout on shards 7–9,
25 rows; locally 2242/2267, sha256 `c61578d5…`); recovery run — run
`50352039693` (`shard_list=[7,8,9]`, `resume_run_id=50287540779`), under
way; report — `диагностика_провала_merge_50287540779_20261218.md`. The
active blocker is the product of the recovery run,
`check_dc000_product_20261217.py`, the dc000 tail and the rerun of
`lensed_chi2_verdict_20261217.py`; criterion 4 is not met.

---

## 8. The current verdict

**31.12.2026 · 2.85.** Entry 43 needs-recheck, entry 44 surviving. Printed digits alone are insufficient. The assumed radius 2⁻⁵³ passes 10/10 and 2⁻⁵² passes 8/10. The actual input error is unknown.

**30.12.2026 · 2.84.** Check the previous one-sided limits on the same splines without imposing common velocities along the path. Legacy T3 values supply error units only.

**30.12.2026 · 2.83.** Checked both sides together. All 1089 shifts fit b. Independent shifts by one last-place unit carry no general b/100 guarantee.

**30.12.2026 · 2.82.** Check the reference r and side B together. Legacy T3 values supply scales only. Both input methods await testing.

**30.12.2026 · 2.81.** The relative gap between guarantee and exclusion for Cᵢ is <0.067%. Other inputs and arithmetic require separate accounting.

**30.12.2026 · 2.80.** Verified for two representations of each of the five differences. T1–T3 and C0 remain FAIL / STOP.

**30.12.2026 · 2.79.** PASS for the specified inputs and direct propagation. T1–T3 and C0 remain FAIL / STOP.

**30.12.2026 · 2.78.** At a5 the direct upper bound for ΔDc is below −5.308·10⁻¹¹. Checked for K,F within the specified equations.

**30.12.2026 · 2.77.** The change in the background density of cold matter after N⋆ provides the dominant term at a5 for each history. The claim is restricted to k→0.

**30.12.2026 · 2.76.** For 10⁻⁴⁰ at input, separate bounds give <6.799·10⁻³⁶ on the path. Threshold stays 10⁻³⁰. The local term passes 0/3 for both histories.

**28.12.2026 · 2.75.** The step to index 578 failed to establish the required accuracy. The repeat keeps that threshold.

**28.12.2026 · 2.74.** Continuous bounds support both K,F starts under the specified equations. Accuracy cannot decide the physical history.

**28.12.2026 · 2.73.** The Dc difference at a7 is 1.83436b. The choice of past is open. At a5 the local prediction has the wrong sign for K−r and F−r.

**28.12.2026 · 2.72.** At fixed step fraction the observed dense output order is close to four. Test sensitivity to earlier physics separately from changes in X⋆.

**28.12.2026 · 2.71.** Two conditional histories are numerically distinct. With the same subsequent background they start with different U,S. Separate the effects of initial data, accumulated error and within-step output.

**27.12.2026 · 2.70.** One finite Xᵢ=0 condition leaves Uᵢ,Sᵢ free. Continuing the same equations into the past gives X²/6→1. A conditional radiation past with a frozen field requires an extra onset law.

**27.12.2026 · 2.69.** Take Xᵢ=0 at the specified epoch. Compatibility with an earlier radiation solution needs a derivation. IC-Z1 criteria preserved.

**27.12.2026 · 2.68.** Preserve the adopted background grid start. The perturbations need a physical basis for two initial values. Fitting them to the local correction is unwarranted. In the stated class three dates remain incompatible for any choice of both values.

**27.12.2026 · 2.67.** A contraction factor at most 1/2 holds on the regular side. A residual bound covers the actual solution in the specified domain. No continuation of the table into the past is assumed.

**27.12.2026 · 2.66.** The 10⁻²² guard for the three dates is verified throughout the finite interval using residuals through degree 130 with propagation and every join included.

**27.12.2026 · 2.65.** For fixed e,r,Z the common shift class cannot reproduce the Dc correction at three dates through the local term βΔX Uᵣ alone. The metric change must be propagated.

**27.12.2026 · 2.64.** A small difference can be passed in binary64 given the precise anchor. Check whether the class of initial conditions can reproduce a local Dc rule at three dates.

**27.12.2026 · 2.63.** In this experiment a relative H⋆ error near 2.53·10⁻¹⁹ already matters for Dc. Rounding one number and computing correlated differences require separate tests.

**27.12.2026 · 2.62.** Computing ρc from the particle mass law clears the remaining three discrepancies with e in this test. Both variants have a nonzero X equation residual. Agreement at three epochs does not authorize the next physical stage.

**27.12.2026 · 2.61.** The leading terms for t−e and the correction e−r differ. Computing H from the Friedmann equation with the tabulated φ,X,C is insufficient.

**27.12.2026 · 2.60.** The metric contribution associated with the background cold matter density change determines the sign of the correction at a5 for the backgrounds tested. Sign agreement does not ensure the required precision.

**26.12.2026 · 2.59.** At a7 and a6 even the full previous Dc tolerance about a common target cannot cover all three initial conventions. Convergence alone cannot select a physical prehistory.

**26.12.2026 · 2.58.** Common Z does not determine U and S at one finite epoch. Test matching the metric, scaled variables and moment coefficients separately. The physical prehistory remains open.

**26.12.2026 · 2.57.** Dark matter density limits the primary a6 case. At the illustrative radius 2⁻⁵³ the U,S input budget holds in every direction. At 2⁻⁵² there is an unsafe direction. The result covers one error contribution. Matching one mode on two backgrounds and independently checking the small difference are needed before proceeding. The full run stays closed.

**26.12.2026 · 2.56.** Dc is limiting in all ten records. The guarantee covers only the contribution of the initial error on one side at the registered budget fraction. The mode and the transfer remain unverified.

**26.12.2026 · 2.55.** Compare two illustrative radii against sufficient and necessary bounds in all ten records. This does not certify the full solution.

**26.12.2026 · 2.54.** T1, T2, T3 and C0 remain FAIL / STOP. The old approximation cannot serve as an independent test of a more precise response. Derive a matching condition for the two backgrounds, carry the difference directly and check its accuracy independently before a new experiment.

**26.12.2026 · 2.53.** For the β=0.06 base table at a6 the upper bound on the χ response is 7.54 times below the required minimum. Both largest BDF episodes began before the window. Necessary left checks passed. The right side remains open.

**26.12.2026 · 2.52.** A more accurate β=0 background reduced the initial field error. The universal step forecast failed. The spline failed H2-a. T3 failed to recover the zero limit. Frozen inputs preserved.

**26.12.2026 · 2.51.** Verified both 2.50 editions and protocols on the phone and updated the auxiliary copies left at 2.48. Preserved the local 25 December precheck separately. All three original protocols are unchanged.

**24.12.2026 · 2.50.** Three separate dated preregistrations were recorded: T1–T3 (clean background and `delta_X`, spline without ringing, finite-wavenumber correction), exact state transfer at `a_tc`, and sensitivity to the switching time and grid. No new numerical experiments were run; treatment has not begun. The candidate is not connected. C0 FAIL / STOP.

**23.12.2026 · 2.49.** Early-start difficulties have three distinct mechanisms: a shared scalar tolerance (removed by component weights within the tested scope), noise in `x` with `delta_X` and `Radau`/quintic seams at β = 0, and the finite-wavenumber `delta_X` residual plus β error at β = 0.06. The cause is established and testable but not treated. The candidate is not connected. C0 FAIL / STOP.

**23.12.2026 · 2.48.** Confirmed reproducibility of the early candidate on the stated grid. B can remain continuous while the source changes slope. Next check the numerical state mapping. Spectral sensitivity to the start time remains unresolved. C0 FAIL / STOP.

**23.12.2026 · 2.47.** M remains rejected. The discrepancy in χ is at most one floating point spacing at χ_rec. Integer ℓ_max matched across 142 pairs. No spectral effect was measured. Original tables preserved.

**23.12.2026 · 2.46.** Distance selection excludes early nodes. Retained times agree. Bitwise equality of all distances between original and extended tables failed. Checking χ* alone cannot establish that equality.

**23.12.2026 · 2.45.** The original mapping preserves the constraint and its derivative. The slope of Φ_W generally changes. This holds under the exact equations. IC-S2 is restricted to coordinates from existing tables.

**23.12.2026 · 2.44.** Closed IC-L2–IC-L6 with all original rejections intact. IC-S1 checks the algebra of the mapping only. We expect that the projection source may change slope while B stays continuous.

**23.12.2026 · 2.43.** IC-L6 P PASS, T FAIL. Keep the input and the first output separate and count the change in V_out. The measured difference fits the budget. The transition beyond this point remains untested.

**23.12.2026 · 2.42.** IC-L6 addresses an already observed discrepancy. Exactly one step for each of the 324 inputs. Separate tests for the polynomial and one contribution, with previous thresholds unchanged.

**23.12.2026 · 2.41.** All outputs and counters matched on 324 cases. Implementation verified through a_tc. The comparison cannot detect shared model error and does not open later stages.

**23.12.2026 · 2.40.** IC-L5 rules retained after the pause. Compare all early outputs. No later evolution or spectra.

**22.12.2026 · 2.39.** A separate early module must reproduce 324 solutions without reading prepared states. Recreate IC-L4 outputs in a separate process for comparison. Leave production code and future stages untouched.

**22.12.2026 · 2.38.** S, N and C passed through a_tc. Exact replay for 320/320 histories without a Jacobian. Checked differences on the other four. Fresh initialisation and output checks remain. No full stage or spectra.

**22.12.2026 · 2.37.** Check all columns of 270 matrices first. Integration requires S PASS. Then check 324 solutions against every corresponding dense solution. No continuation to spectra.

**22.12.2026 · 2.36.** All 324 solves and associated comparisons through a_tc passed. The mechanism behind long second-order Adams stretches was reproduced on known trajectories. No inference about spectra. Earlier failures stand and later stages remain closed.

**22.12.2026 · 2.35.** Two levels, 324 solutions, 486 comparisons of state and field per level and 162 across levels. Explanatory tests have independent criteria. Later stages are closed.

**22.12.2026 · 2.34.** IC-L2 failed H, I and J. Diagnostics reproduced every overlapping row. Changing the first step alone reproduced the effect in 0/4. Prepare an independent test of the weights on the remaining 144 cases. Later stages are closed.

**22.12.2026 · 2.33.** Session exit 143, exact cause unknown. Retain the whole selection, log directly to a file and verify all common values. The main ×1000 result is unchanged.

**22.12.2026 · 2.32.** IC-L2 failed H, I and J. Exit 2 for the main table denotes rejection. The technical failure while logging progress affected only the subsequent 180 control solutions.

**22.12.2026 · 2.31.** Record each external source in the canon with author, title, link, exact location, what was used and what was derived or measured here. Give the software version and the date of the web check.

**22.12.2026 · 2.30.** Establish why the solution changes. Even a full ×1000 PASS cannot reopen the large calculation. Check each trajectory and retain cases that get worse.

**22.12.2026 · 2.29.** Evolution with the standard solver failed the test. All 35 endpoint exceedances occurred for the 10⁻⁷ start. Keep C0 and later stages on hold pending a new protocol.

**22.12.2026 · 2.28.** Check the margin of the standard early solver with direct IC1b initial states. Baseline 6/6. Decision pending the complete table. C0 remains stopped.

**22.12.2026 · 2.27.** IC1b passed. B2b met the margin on halved steps. A transferable order remains unsupported. Check production LSODA separately. Large runs remain on hold.

**22.12.2026 · 2.26.** The h/2, h/4 and h/8 early transfers met the margin. A single order for planning is unsupported.

**22.12.2026 · 2.25.** B2 missed the tenfold margin. A smaller step is being checked against the same criteria.

**22.12.2026 · 2.24.** B1 matched 180/180 predictions. Local step refinement and error budget check now open.

**22.12.2026 · 2.23.** IC1b passed through tight coupling. Only a synthetic constraint transport test is planned. C0 remains FAIL.

**22.12.2026 · 2.22.** IC1 stopped at 81 of 162 states. The early transfer seed is under revision. Same criteria.

**22.12.2026 · 2.21.** The local initial state check IC1 is open (§4.11). The 2.20 decision stands.

**22.12.2026 · 2.20.** C0 starting time FAIL / STOP (§4.10). Failure of a computational check does not decide the physical model. P1-family remains N/A and P2 remains FAIL. Criterion 4 (§4.9) is unchanged.

The family (M, δc) is **not confirmed as a discovery but is not excluded either**. Over the day the verdict went through four states, and what distinguishes them matters:

| background | χ²_BAO | Δχ² versus ΛCDM | consistency with Planck |
|---|---:|---:|---|
| Ωm = 0,314 (the protocol) | 13,737 | +3,47 | not tested |
| Ωm = 0,300, δc = 0 | 8,897 | **−1,374** | **no, 4σ** |
| the Planck normalization, δc = 0 | 10,035 | −0,313 | yes |
| **Planck + the channel, δc = 0,06** | **8,700** | **−1,648** | **yes** |

**The main change of today.** Previously "the gain of −1,37" and "consistency with Planck" were incompatible: to get the first one needs h ≈ 0,6785; to get the second — h ≈ 0,689; both at once is impossible (§2.12). The δc channel resolves this contradiction: at δc = 0,06 it raises ρc **at recombination** by 5,5%, and then Planck sees ω_c(rec) = 0,1200 with today's ω_c(0) = 0,1137 (§2.13). At the same time Ωm returns to 0,3002 — almost exactly the BAO optimum of 0,2975 — and the BAO fit stays at 8,700 versus 10,348 for ΛCDM.

**But this is not a confirmation.** The channel buys the consistency at the price of two parameters (m and δc against a single A for ΛCDM):

| model | k | χ² | AIC | BIC |
|---|---:|---:|---:|---:|
| ΛCDM | 1 | 10,348 | **12,35** | **12,91** |
| the family δc = 0 | 2 | 10,035 | 14,03 | 15,16 |
| the family δc = 0,06 | 3 | 8,700 | 14,70 | 16,39 |

By AIC the channel loses 0,67 to the family without the channel and 2,35 to ΛCDM. So the precise verdict: **the model stops being excluded but does not become preferred.** −1,65 χ² for two parameters is p ≈ 0,44, i.e. statistically empty; the value of the result is not the magnitude but that the 4σ contradiction is gone.

**ISW: the baseline is closed, the family contribution is not.** The honest mode gives Φ₀/Φ_rec = 0,637484; EdS — 1 (ISW = 0), matter+Λ — 0,778997 (A/A_ΛCDM = 0,610). The old anchor of 0,78 understated the ISW by a factor of 1,640, so the old 2,1–4,5 on the honest base rescale into 1,28–2,74 — but this is a normalization shift, not a computation of the family. The family ISW requires δφ, δc, Φ, Ψ and is computed in machine 11 (§4.7, §5.11).

**The growth with the channel computed (11a, §4.8), and it is weak.** The fifth force gives +0,6% (δc = 0,06) and +1,7% (δc = 0,1) — exactly 2δc²Ωc/Ωm; at a fixed amplitude today the family grew stronger by 0,15…0,39% by z = 1. That is 20 times below the fσ8 errors, so the Δχ² of module 6 does not change. The QS-ISW of 11a is ⚠️ a diagnostic and does not depend on the coupling sign (it is built from D(a)): +2,3% at l ≈ 1 … −4,1% at l ≳ 500, zero near l ≈ 8; that is not the full ISW. The absolute number does not enter the verdict; the ISW on the horizon is the business of 11b.

**The other observables — unchanged.** By growth fσ8 the family is slightly better (13,431 versus 13,719, Δχ² = −0,288 at Ωm = 0,300), but the absolute 13,4 must not be read as "good": the three points at z = 0,02 give a permanent floor of ~1,7σ that no model removes. By BAO alone the channel still does not pay for itself (AIC +1,76, §2.6) — its job is precisely reconciling BAO with Planck, not improving BAO.

**The mass profile with the channel checked** (12 points, §4.4, `report_profile_m_dc_20261205.md`). The χ² minima: 9,259 at m = 0,60; 8,860 at m = 0,75; 8,700 at m = 0,90. There is a weak shift of the minimum toward a larger mass, but the condition of a robust gap of >0,5 over the whole range of δc fails: at δc = 0,045 the light point beats the heavy one, and the gap between the minima of m = 0,75 and 0,90 is 0,160. So "the channel pulls the mass upward" is not confirmed; the mass is not determined by the grid, and a global minimum beyond its upper edge is not excluded.

**Branch A is cut off by the data** at all 12 nodes with δc ≠ 0, so the branch prior does not affect the result; the old "bimodality" was a pair of branches A/B, not two physical solutions. The canonical branch is B.

**The family spectrum: the full vector (13.12.2026).** The run
`family_m09_dc006_ai1e8` is assembled on `2264` rows at `lmax = 2508`
(§2.2), with `87–89` excluded. Against CAMB: TT max `1.668%`, EE
`1.243%`, TE `1.870%`; over `1501–2508` — `0.449/0.719/1.246%`
(TE/EE to `1996`). The full 613-bin χ² is `1240.56/613 = 2.024`, TT
`680.66`, TE `330.25`, EE `229.65` (row-split; the independent
submatrices are `686.38/324.33/227.35`, not additive); the bands `30–500/501–800/
801–1500/1501–2508` give `0.926/1.660/2.534/3.100` per bin (row-split); max
`|pull| = 4.275` (TT, `l ≈ 1013`). The best-fit control is
`584.29/613 = 0.953` (full 613×613; independent submatrices —
`590.64/613 = 0.964`). This is still a comparison of the model with data:
the lensed family spectrum is not computed, the δc = 0 control on the
family background has not been run. The peak shift is extracted on 13.12
(§2.13-sexta): `α_TT = +0.739%`, `α_EE = +0.744%` against the geometry of the
model's own backgrounds `+0.717%`; the sign is positive, as predicted. But P2
by the letter of the pre-registration is **not met** (the target `0.31%` is
unattainable on these backgrounds), and uniformity at the `0.05%` level is not
measured. P2 is a failure of the pre-registration act, **not evidence against
the model**; it cannot be read as an argument against the theory. Criterion 4 is
**not met**; χ² does not close it.

**What is missing for a verdict.** Three things, all stated honestly:

1. **The family CMB spectrum.** ε = 5.5% is an estimate from the background. The full `lmax = 2508` vector is assembled (§2.2), and the 613-bin χ² is `2.024`. But criterion 4 is not closed: there is no δc = 0 control on the family background, no lensed family spectrum, and no extracted first-peak shift or sign of ε. Without these the χ² remains a comparison with data, and the result of §2.13 is an "indication", not a "measurement". The plan — §4.9, step 4.
2. **Localizing δc.** `report_joint_cmb.md` confirms individual nodes of the hard constraint of §4.3; `report_joint_cmb_prior_20261205.md` reproduces the Gaussian-prior profile and the interval bracket of §4.6 (`δc ∈ ≈[0,039; 0,090]`, `Δχ²(δc = 0) = 1,92` → ≈1,4σ). The localization remains weak: an interval, not a detection.
3. **An independent check.** The entire gain is a single bin, LRG2 at z = 0,706; in the bins z = 0,934 and Lyα the family loses. Until this is confirmed by another survey, it is a trend, not a signal.

**The former "M\* = 1,11 ± 0,21, Δχ² = −3,4" is not reproduced:** −3,4 was measured relative to a ΛCDM with a fixed Ωm = 0,314 and means a return to the ΛCDM optimum, not a gain (contradictions 10–11).

**Where criterion 4 stands (2.15).** Gates G0–G4 are registered; G0 passes at both `k` (`k = 0.02`: `1.021·10⁻⁵`; `k = 0.3`: `2.276·10⁻⁵` against the `10⁻⁴` threshold) and the Planck control has been computed. With the linear reference (2.13) G1 passes (`0.0224%`/`0.0550%`), G2-chain passes (`2.14%`/`0.29%`), G3 passes; G2-end-to-end is registered as a source measurement (`3.29%`/`6.78%`), not a gate. The family 2708 block is running (run `49517474300`, 0/16 shards at the time of 2.15); the preregistration of the lensed χ² was frozen on 15.12.2026 before the numbers were opened. Criterion 4 is **not met**: there is no lensed family spectrum and no 613-bin lensed χ²; G4 is still ahead.

**Where criterion 4 stands (2.16).** G4-r2 PASS on 16.12.2026 20:37:53 UTC
(`TH 4.07·10⁻⁹`, `EH 1.68·10⁻¹⁰`, `PH 5.46·10⁻¹¹` on the block `2267/2267`),
the tail 71/71 is assembled into the product `cmb11b_cl_family_l2708_20261216_r2.npz`,
linear `C_φφ` is fixed by a separate npz. On the linear reference `@2508` —
G1 PASS (`0.0224%`/`0.0550%`), G2-chain PASS (`2.1394%`/`0.2857%`), G3 PASS
(`0.1834%`, zeros `11/11`); G2-end-to-end `3.2875%`/`6.7847%` is a source
measurement, not a gate. The lensed spectrum is computed; the first pass of χ²
is formally `WITHHELD_AB` (old A/B metric EE `0.910626%`), P2 failed forever,
P3 PASS. The dated P1 and A/B amendments replace the defective P1 reference
with the dc=0 control and introduce direct operator validation + χ² robustness;
the dc=0 control (run `50025797528`) is running, the official verdict awaits its
product and `check_dc000_product_20261217.py`. Criterion 4 is **not met**.

**Where criterion 4 stands (2.17).** Run `50025797528` of the dc=0 control —
`failure` (9/16 shards, 21 indices, `Factor is exactly singular` in Radau);
the cause is the adaptive `num_jac` on the structurally zero columns
`Db`/`Dc`. On 18.12.2026 the exact pattern `jac_pattern_family` (13 groups)
and an explicit sparse Jacobian (`make_sparse_family_jac`, commit `307aa0f`)
were introduced, the tolerances of `cand_R9_tc1e11` not changed; all 21 failed
indices and `idx=131` pass, the dc=0.06 physics on 5 control indices matches
r2 to within `6.15·10⁻⁹` (TH). The full dc=0 block was restarted as run
`50287540779` (branch `fix-radau-jac-20261218`, tag `dc000_l2708_20261218`):
16/16 shards `success`, but `merge` — `failure` (18000 s timeout on
shards 7–9, 25 rows; locally 2242/2267, sha256 `c61578d5…`). Recovery run
— run `50352039693` (`shard_list=[7,8,9]`, `resume_run_id=50287540779`),
at 18.12.2026 17:41:25 UTC shards 7, 8, 9 `in_progress`; report —
`диагностика_провала_merge_50287540779_20261218.md`. The official verdict
awaits its product, `check_dc000_product_20261217.py`, the dc000 tail and
the rerun of `lensed_chi2_verdict_20261217.py`. Criterion 4 is **not met**.

**Where criterion 4 stands (2.18).** Criterion 4 is **closed** on
18.12.2026 in the sense of the frozen pre-registration §5: the dc=0
control — the full block `2267/2267` and the tail `71/71`; P1-dc0 **PASS**
on the full 2267 rows (`D1=0.368102%`, `D2=0.042900%`, pointwise
`0.495688%/0.047089%`, `R_2500=0.99952911`, 5 sign changes; the diagnostic
variant with 87–89 excluded failed — not the main verdict). The official
lensed χ² verdict **PASS** (`full_613`: `621.277544` versus the frozen
`GR,NL` `1278.097187`, `Δχ²=−656.819644`; linear `288.683415`,
`Δχ²=−433.120203`; nonlinear `330.795706`, `Δχ²=−219.299301`;
`lmax≤1500` `492.957840`, `Δχ²=−569.903281` with no threshold); P3 PASS
(`α_lensed` TT `+0.7342%`, EE `+0.7400%`), A/B PASS (direct operator
validation `GR_lin`/`CAMB_family_linear_input` within `0.5%` and χ² A/B
robustness). The caveats remain: **P2 failed forever**
(`p2_numeric_pass=false`); **P1-family is not applicable** — for δc=0.06
there is no admissible same-physics CAMB reference, the defective
historical reference (ΛCDM `w=−1`) is not rewritten; **nonlinear lensing
is not included** — the comparison is linear (hybrid A with the GR
nonlinear kernel; the linear prediction B at `l>1000` failed), a declared
limitation of the paper. The verdict wording — "the model survives the
strongest available CMB test; **compatibility, not proof**". Criterion 4
is no longer a blocker; thresholds, the 50-bands, domains, 613 bins and
the definitions of P1–P3 were not changed. The release
`criterion4-l2708-20261218` (18.12.2026) is published; assets and hashes —
`Отчёты-расчётов/релиз_критерий4_l2708_20261218.md`, the numbers were not
changed.

---

## 9. Glossary

- **m** — the field mass in the potential ½m²φ² (in the solver — m/H₀); **M** — the label of protocol step 1; M = 2^(3/4)m.
- **δc** — the dimensionless coefficient of the conformal coupling to dark matter.
- **x** — the field kinetics: x = φ̇/(√6 M_Pl H); **N** = ln a; **u** = dlnD/dN.
- **w_eff** — the effective equation of state of the full tensor.
- **Branch A/B** — two non-equivalent solutions of the normalization at δc≠0 (the coupling breaks φ→−φ).
  ⚠️ **The branch label is tied to the sign of δc:** {δc = +0,1, branch B} ≡ {δc = −0,1, branch A}
  by the invariance (u, x, δc) → (−u, −x, −δc). In the old tables the branches are labeled
  by the convention δc = −0,1, so their ordering by w_eff is inverted relative to the canonical one.
- **R(0)** — the energy-conservation control; the canon is 3,000000.
- **ℋ** — the conformal Hubble rate, ℋ = aH (`Hc` in the code); it enters the
  family Poisson constraint and the pole line.
- **k_max** — the maximum `k` at which the pole is reachable for a given
  start: `k_max = √3·ℋ(a_start)·|x(a_start)|`; above it the pole is not
  crossed, and `l ≥ 6` is always computed.
- **l\*** — the boundary of applicability of the family channel, `l* = 6`:
  below (`l = 2–5`) is the zone of degeneracy, above it the channel is
  falsifiable.
- **R** — the residual of the identity `dΦ/dN = Φ_p/ℋ`, a measure of the
  closure violation; the discriminator is it, not `ζ`.
- **tc / full** — the two phases of the 11b hierarchy: tight coupling (`tc`,
  DOP853) and the full system (`full`, Radau).
- **The pole** — the line `k = √3·ℋ·|x|` in `(k, N)` where the Poisson
  denominator vanishes; not the point `√3·H₀`.
- **The one-way coupling (oneway)** — an old bug: the field equation has no exchange source; it violates Bianchi, R(0) = 3,10/2,94.

---

## 10. History: refuted estimates

This section exists so that refuted numbers **do not live in the main text** but are also not lost: they must be recognizable if they resurface in old files or in conversation.

### 10.1. ⛔ The table "the required Ωc(0) at a frozen h" — and how its conclusion returned honestly

The chronology matters, because here the same conclusion was first refuted and later confirmed — but by a different computation, not by this table.

**What was recorded in §2.11** on the basis of the table "the required Ωc(0) at a fixed h = 0,6785":

| ε | the required Ωc(0) | the resulting Ωm |
|---:|---:|---:|
| 0 | 0,2607 | 0,3107 |
| 1,75% | 0,2562 | 0,3062 |
| 5,52% | 0,2471 | 0,2971 |
| 14,18% | 0,2283 | 0,2783 |

and the conclusion "the δc channel removes the BAO↔Planck tension".

**Why the table is wrong.** It held h frozen while changing Ωc — i.e. it moved in a direction that does not exist in the parameter space of the model. At the Planck normalization both h and Ωm are functions of m: h falls as m grows (0,6851 → 0,6431 at m = 0,4 → 1,5), and holding ω_c at a smaller h is possible only with a larger Ωm. A direct computation at δc = 0 gives Ωm = 0,3165, not 0,2971, and the BAO fit there is **worse**, not better (§2.12). So the table is moved here with the status ⛔.

**A refinement worth keeping in mind.** h = 0,6785 is **not** "outside the range of the model" — it is reached at m ≈ 0,65. The error is not in the value but in the status: h is not a free knob. That is why "outside the model" would have been an imprecise wording, and "not a free quantity" — the precise one.

**What happened next.** An hour later, the joint fit of §4.3 (not the table!) showed that the conclusion "the channel removes the tension" is nevertheless right: at δc = 0,06 the channel gives Ωm = 0,3002 and χ² = 8,700 while satisfying the Planckian condition at recombination (§2.13). The table was wrong **by method**, not **in direction**: it guessed the sign of the effect but had no right to assert it.

**A double lesson.**
1. An estimate of "what if" with a frozen quantity that is actually tied to the others must be marked as an illustration — otherwise it will survive its own computation. This was the fourth case of one class at the time of writing; the fifth was the transfer of ω_b/ω_c in §4.3.
2. The reverse lesson: refuting a method does not refute the conclusion. When the conclusion returns from a correct computation, it must be entered anew, not "remembered as refuted".
