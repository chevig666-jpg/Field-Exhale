# Журнал расчёта CMB 11b

## 2026-12-06T05:13:36+03:00

Запуск: tag=selftest_heal; nk=6; lmax=200; bg_tag=stage1_planck; workers=3; solver=LSODA; n_uniform=2000; grid_file=/tmp/opencode/run/heal_grid.npy; reuse_tag=[]; sync_every=1; kmin=0.0005; kmax=0.002; only_index=None; checkpoint=/tmp/opencode/Field-Exhale/Linux/Данные-КМВ/cmb11b_checkpoint_selftest_heal.npz.

## 2026-12-06T05:13:36+03:00

Checkpoint загружен: завершённые индексы=[]; ожидают индексы=[0, 1, 2, 3, 4, 5]; k_mpc_inv=[0.0005, 0.0006597539553864474, 0.0008705505632961239, 0.0011486983549970353, 0.0015157165665103977, 0.002].

## 2026-12-06T05:13:40+03:00

Ошибка BrokenProcessPool; workers=3; незавершённые индексы=[0, 1, 2, 3, 4, 5]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 408, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T05:13:40+03:00

Self-heal: self-heal: restarting at 3 worker(s); crash 1; retry in 2 s.

