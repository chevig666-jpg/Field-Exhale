# Linux/ — folder index

The canon and the numerical reports are in Russian; this page is the English
map of the directory. Directory names are Russian and are reproduced verbatim.

<!-- СТАТУС:НАЧАЛО -->
**Status:** work in progress · canon **2.45** · 2026-12-23
<!-- СТАТУС:КОНЕЦ -->

**22 December 2026.** [C0](Отчёты-расчётов/report_C0_start_20261222.md)
and [IC-L](Отчёты-расчётов/report_IC_L_20261222.md) remain FAIL / STOP.
Read the [initial-condition and convergence study](Отчёты-расчётов/report_C_initial_20261222.md)
separately. Full data and offline checks are in the [release](https://github.com/chevig666-jpg/Field-Exhale/releases/tag/c0-ic-20261222).
The [SHA-256 manifest](Отчёты-расчётов/SHA256SUMS_C0_IC_20261222.txt)
uses paths relative to the repository root.

| Folder | Contents |
|---|---|
| `Канон/` | `KANON.md` — the single source of truth, every number with a date and a validating run (Russian); `kanon_en.md` — the English translation, same version; `PROMPT.md` — operating procedure; `kanon_nav.py` — section navigator |
| `Расчётные-машины/` | background, BAO, growth and ISW solvers (`machine.py`, `machine2.py`, …) |
| `Расчётные-машины/Оптимизация/` | the CMB branch: `cmb11b.py` (physics), `cmb11b_cl.py` (driver), the 1606-point k grid |
| `Данные-КМВ/` | input data, checkpoints and finished `C_l` archives |
| `Чекпоинт/` | mirrored checkpoints and the dated run reports |
| `Отчёты-расчётов/` | numerical reports, including the 12-point (m, δc) profile |
| `Конспект-теории/` | public-facing essay (Russian) |
| `Первоисточники/` | history and protocols |
| `Сторонний наблюдатель/` | independent replication of the ISW baseline |

Start with:

- [`../README.md`](../README.md) — status and results;
- [`../REPRODUCING.md`](../REPRODUCING.md) — environment and commands;
- [`Канон/KANON.md`](Канон/KANON.md) — the numbers themselves.

A number without a date and a validating run is not part of the canon. The
canon version is propagated into `../README.md` and `../ТИТУЛ.md` by
`tools/sync_status.py`; CI fails if they disagree.
