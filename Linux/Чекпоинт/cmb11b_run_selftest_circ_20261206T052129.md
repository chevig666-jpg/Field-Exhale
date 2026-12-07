# Журнал расчёта CMB 11b

## 2026-12-06T05:21:29+03:00

Запуск: tag=selftest_circ; nk=40; lmax=300; bg_tag=stage1_planck; workers=6; solver=LSODA; n_uniform=2000; grid_file=/tmp/opencode/run/circ_grid.npy; reuse_tag=[]; sync_every=1; kmin=0.0005; kmax=0.01; only_index=None; checkpoint=/tmp/opencode/Field-Exhale/Linux/Данные-КМВ/cmb11b_checkpoint_selftest_circ.npz.

## 2026-12-06T05:21:29+03:00

Checkpoint загружен: завершённые индексы=[]; ожидают индексы=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]; k_mpc_inv=[0.0005, 0.0005399204135933948, 0.0005830281060297251, 0.0006295775522882865, 0.0006798435448412177, 0.0007341228158189399, 0.0007927357886906194, 0.0008560284698002515, 0.0009243744909245455, 0.000998177314910329, 0.0010778726174118585, 0.0011639308587880126, 0.0012568600613418782, 0.0013572088082974532, 0.001465569482217119, 0.0015825817619770492, 0.0017089363989440257, 0.0018453792946453306, 0.0019927159040031887, 0.0021518159901270767, 0.002323618758732584, 0.002509138402496535, 0.0027094700880779987, 0.0029257964211480106, 0.00315939442759262, 0.0034116430921009495, 0.0036840314986403863, 0.0039781676208740235, 0.00429578781441231, 0.004638767066933925, 0.0050091300666847685, 0.0054090631546951, 0.00584092723127155, 0.00630727169295411, 0.006810849482211397, 0.007354633338715873, 0.00794183334813449, 0.00857591589202919, 0.009260624110733136, 0.01].

## 2026-12-06T05:21:31+03:00

Ошибка BrokenProcessPool; workers=6; незавершённые индексы=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]; checkpoint содержит индексы=[].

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

## 2026-12-06T05:21:31+03:00

Self-heal: backing off to 5 worker(s); crash 1; retry in 1 s.

## 2026-12-06T05:21:34+03:00

Ошибка BrokenProcessPool; workers=5; незавершённые индексы=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]; checkpoint содержит индексы=[].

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

## 2026-12-06T05:21:34+03:00

Self-heal: backing off to 4 worker(s); crash 2; retry in 1 s.

## 2026-12-06T05:21:37+03:00

Ошибка BrokenProcessPool; workers=4; незавершённые индексы=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]; checkpoint содержит индексы=[].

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

## 2026-12-06T05:21:38+03:00

Self-heal: backing off to 3 worker(s); crash 3; retry in 1 s.

## 2026-12-06T05:21:41+03:00

Ошибка BrokenProcessPool; workers=3; незавершённые индексы=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]; checkpoint содержит индексы=[].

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

## 2026-12-06T05:21:41+03:00

Self-heal: circulation: floor 2 reached, back to 6 worker(s); crash 0; retry in 1 s.

## 2026-12-06T05:21:44+03:00

Ошибка BrokenProcessPool; workers=6; незавершённые индексы=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]; checkpoint содержит индексы=[].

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

## 2026-12-06T05:21:44+03:00

Self-heal: backing off to 5 worker(s); crash 1; retry in 1 s.

