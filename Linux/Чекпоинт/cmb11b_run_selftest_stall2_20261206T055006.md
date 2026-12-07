# Журнал расчёта CMB 11b

## 2026-12-06T05:50:06+03:00

Запуск: tag=selftest_stall2; nk=3; lmax=1500; bg_tag=stage1_planck; workers=2; solver=LSODA; n_uniform=1000; grid_file=/tmp/opencode/run/stop_grid.npy; reuse_tag=[]; sync_every=1; kmin=0.05; kmax=0.06; only_index=None; checkpoint=/tmp/opencode/Field-Exhale/Linux/Данные-КМВ/cmb11b_checkpoint_selftest_stall2.npz.

## 2026-12-06T05:50:06+03:00

Checkpoint загружен: завершённые индексы=[]; ожидают индексы=[0, 1, 2]; k_mpc_inv=[0.05, 0.05477225575051662, 0.06].

## 2026-12-06T05:50:47+03:00

Точка завершена: индекс=0; k_mpc_inv=0.05; время расчёта=39.5 с; завершённые индексы=[0].

## 2026-12-06T05:51:47+03:00

Зависание пула: нет завершённых точек 60 с; убиваю 2 воркеров=[25426, 25429]; checkpoint содержит индексы=[0].

## 2026-12-06T05:51:47+03:00

Ошибка BrokenProcessPool (машина); workers=2; всего разрывов пула=1 (из них зависаний=1); незавершённые индексы=[1, 2]; checkpoint содержит индексы=[0].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 443, in main
    raise BrokenProcessPool("stalled")
concurrent.futures.process.BrokenProcessPool: stalled
```

## 2026-12-06T05:51:47+03:00

Self-heal: self-heal: restarting at 2 worker(s); crash 1; retry in 1 s.

