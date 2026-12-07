# Журнал расчёта CMB 11b

## 2026-12-06T21:06:46+03:00

Запуск: tag=selftest_ztc_default; nk=1606; lmax=1500; bg_tag=selftest_ztc_default; workers=1; solver=LSODA; n_uniform=10000; grid_file=grid_step1_khybrid_lowk_1606.npy; a_tc=0.0002; ztc=None; reuse_tag=[]; sync_every=1; kmin=1e-05; kmax=0.2; only_index=939; checkpoint=/tmp/opencode/Field-Exhale/Linux/Данные-КМВ/cmb11b_checkpoint_selftest_ztc_default.npz.

## 2026-12-06T21:06:46+03:00

Checkpoint загружен: завершённые индексы=[]; ожидают индексы=[939]; k_mpc_inv=[0.09994169155724478].

## 2026-12-06T21:06:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=1 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:06:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:06:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=2 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:06:52+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:06:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=3 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:06:57+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:07:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=4 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:02+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:07:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=5 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:07:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=6 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:13+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:07:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=7 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:07:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=8 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:23+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:07:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=9 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:28+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:07:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=10 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:33+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:07:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=11 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:07:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=12 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:44+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:07:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=13 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:49+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:07:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=14 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:54+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:07:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=15 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:07:59+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:08:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=16 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:04+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:08:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=17 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:08:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=18 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:15+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:08:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=19 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:20+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:08:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=20 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:25+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:08:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=21 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:30+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:08:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=22 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:35+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:08:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=23 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:41+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:08:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=24 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:46+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:08:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=25 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:51+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:08:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=26 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:08:56+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:09:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=27 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:01+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:09:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=28 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:09:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=29 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:09:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=30 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:17+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:09:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=31 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:22+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:09:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=32 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:27+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:09:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=33 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:32+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:09:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=34 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:09:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=35 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:43+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:09:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=36 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:48+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:09:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=37 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:53+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:09:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=38 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:09:58+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:10:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=39 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:03+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:10:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=40 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:10:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=41 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:14+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:10:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=42 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:19+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:10:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=43 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:10:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=44 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:29+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:10:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=45 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:35+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:10:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=46 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:40+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:10:45+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=47 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:45+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:10:50+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=48 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:50+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:10:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=49 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:10:55+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:11:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=50 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:00+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:11:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=51 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:06+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:11:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=52 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:11+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:11:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=53 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:16+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:11:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=54 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:21+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:11:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=55 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:26+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:11:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=56 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:32+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:11:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=57 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:37+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:11:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=58 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:42+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:11:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=59 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:11:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=60 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:52+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:11:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=61 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:11:57+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:12:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=62 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:03+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:12:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=63 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:08+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:12:13+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=64 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:13+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:12:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=65 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:12:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=66 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:23+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:12:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=67 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:29+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:12:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=68 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:34+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:12:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=69 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:39+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:12:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=70 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:44+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:12:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=71 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:49+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:12:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=72 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:12:54+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:13:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=73 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:00+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:13:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=74 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:05+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:13:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=75 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:10+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:13:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=76 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:13:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=77 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:20+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:13:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=78 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:26+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:13:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=79 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:31+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:13:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=80 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:36+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:13:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=81 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:41+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:13:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=82 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:46+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:13:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=83 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:51+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:13:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=84 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:13:57+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:14:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=85 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:02+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:14:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=86 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:14:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=87 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:12+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:14:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=88 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:17+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:14:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=89 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:22+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:14:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=90 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:28+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:14:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=91 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:33+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:14:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=92 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:14:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=93 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:43+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:14:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=94 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:48+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:14:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=95 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:54+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:14:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=96 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:14:59+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:15:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=97 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:04+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:15:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=98 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:15:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=99 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:14+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:15:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=100 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:19+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:15:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=101 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:25+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:15:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=102 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:30+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:15:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=103 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:35+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:15:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=104 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:40+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:15:45+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=105 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:45+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:15:50+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=106 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:50+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:15:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=107 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:15:56+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:16:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=108 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:01+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:16:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=109 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:16:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=110 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:11+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:16:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=111 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:16+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:16:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=112 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:21+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:16:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=113 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:27+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:16:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=114 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:32+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:16:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=115 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:16:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=116 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:42+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:16:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=117 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:47+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:16:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=118 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:52+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:16:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=119 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:16:58+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:17:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=120 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:03+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:17:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=121 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:08+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:17:13+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=122 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:13+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:17:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=123 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:18+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:17:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=124 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:17:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=125 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:29+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:17:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=126 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:34+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:17:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=127 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:39+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:17:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=128 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:44+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:17:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=129 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:49+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:17:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=130 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:17:55+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:18:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=131 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:00+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:18:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=132 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:05+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:18:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=133 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:10+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:18:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=134 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:18:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=135 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:20+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:18:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=136 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:26+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:18:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=137 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:31+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:18:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=138 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:36+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:18:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=139 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:41+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:18:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=140 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:46+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:18:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=141 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:52+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:18:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=142 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:18:57+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:19:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=143 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:02+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:19:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=144 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:07+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:19:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=145 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:19:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=146 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:17+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:19:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=147 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:23+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:19:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=148 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:28+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:19:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=149 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:33+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:19:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=150 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:38+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:19:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=151 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:43+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:19:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=152 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:49+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:19:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=153 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:54+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:19:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=154 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:19:59+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:20:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=155 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:04+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:20:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=156 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:09+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:20:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=157 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:20:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=158 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:20+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:20:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=159 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:25+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:20:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=160 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:30+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:20:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=161 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:35+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:20:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=162 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:40+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:20:45+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=163 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:46+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:20:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=164 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:51+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:20:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=165 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:20:56+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:21:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=166 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:01+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:21:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=167 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:21:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=168 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:11+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:21:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=169 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:17+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:21:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=170 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:22+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:21:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=171 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:27+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:21:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=172 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:32+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:21:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=173 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:21:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=174 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:42+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:21:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=175 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:21:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=176 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:53+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:21:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=177 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:21:58+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:22:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=178 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:03+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:22:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=179 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:08+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:22:13+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=180 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:13+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:22:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=181 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:22:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=182 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:22:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=183 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:29+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:22:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=184 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:34+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:22:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=185 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:39+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:22:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=186 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:44+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:22:50+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=187 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:50+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:22:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=188 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:22:55+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:23:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=189 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:00+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:23:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=190 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:05+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:23:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=191 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:10+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:23:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=192 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:15+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:23:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=193 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:21+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:23:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=194 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:26+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:23:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=195 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:31+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:23:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=196 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:36+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:23:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=197 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:41+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:23:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=198 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:47+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:23:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=199 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:52+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:23:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=200 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:23:57+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:24:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=201 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:02+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:24:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=202 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:24:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=203 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:24:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=204 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:18+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:24:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=205 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:23+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:24:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=206 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:28+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:24:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=207 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:33+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:24:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=208 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:24:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=209 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:44+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:24:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=210 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:49+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:24:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=211 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:54+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:24:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=212 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:24:59+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:25:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=213 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:04+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:25:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=214 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:10+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:25:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=215 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:25:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=216 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:20+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:25:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=217 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:25+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:25:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=218 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:30+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:25:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=219 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:35+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:25:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=220 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:41+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:25:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=221 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:46+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:25:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=222 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:51+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:25:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=223 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:25:56+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:26:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=224 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:01+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:26:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=225 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:07+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:26:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=226 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:26:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=227 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:17+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:26:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=228 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:22+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:26:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=229 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:27+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:26:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=230 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:32+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:26:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=231 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:38+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:26:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=232 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:43+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:26:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=233 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:48+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:26:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=234 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:53+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:26:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=235 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:26:58+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:27:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=236 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:04+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:27:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=237 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:09+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:27:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=238 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:14+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:27:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=239 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:19+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:27:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=240 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:24+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:27:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=241 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:30+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:27:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=242 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:35+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:27:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=243 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:40+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:27:45+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=244 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:45+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:27:50+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=245 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:50+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:27:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=246 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:27:56+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:28:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=247 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:01+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:28:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=248 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:28:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=249 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:11+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:28:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=250 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:16+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:28:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=251 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:21+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:28:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=252 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:27+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:28:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=253 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:32+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:28:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=254 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:28:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=255 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:42+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:28:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=256 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:28:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=257 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:52+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:28:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=258 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:28:58+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:29:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=259 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:03+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:29:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=260 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:08+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:29:13+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=261 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:13+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:29:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=262 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:29:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=263 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:29:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=264 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:29+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:29:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=265 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:34+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:29:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=266 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:39+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:29:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=267 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:44+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:29:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=268 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:49+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:29:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=269 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:29:55+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:30:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=270 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:00+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:30:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=271 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:05+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:30:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=272 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:10+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:30:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=273 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:15+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:30:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=274 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:20+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:30:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=275 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:26+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:30:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=276 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:31+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:30:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=277 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:36+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:30:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=278 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:41+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:30:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=279 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:46+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:30:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=280 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:52+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:30:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=281 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:30:57+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:31:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=282 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:02+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:31:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=283 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:31:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=284 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:31:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=285 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:18+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:31:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=286 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:23+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:31:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=287 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:28+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:31:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=288 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:33+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:31:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=289 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:31:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=290 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:44+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:31:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=291 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:49+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:31:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=292 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:54+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:31:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=293 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:31:59+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:32:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=294 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:04+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:32:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=295 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:32:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=296 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:32:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=297 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:20+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:32:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=298 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:25+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:32:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=299 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:30+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:32:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=300 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:35+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:32:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=301 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:40+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:32:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=302 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:46+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:32:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=303 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:51+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:32:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=304 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:32:56+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:33:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=305 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:01+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:33:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=306 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:06+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:33:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=307 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:33:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=308 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:17+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:33:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=309 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:22+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:33:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=310 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:27+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:33:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=311 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:32+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:33:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=312 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:38+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:33:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=313 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:43+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:33:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=314 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:48+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:33:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=315 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:53+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:33:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=316 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:33:58+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:34:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=317 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:03+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:34:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=318 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:09+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:34:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=319 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:14+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:34:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=320 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:19+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:34:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=321 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:24+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:34:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=322 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:29+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:34:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=323 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:34+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:34:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=324 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:40+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:34:45+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=325 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:45+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:34:50+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=326 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:50+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:34:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=327 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:34:55+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:35:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=328 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:00+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:35:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=329 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:05+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:35:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=330 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:11+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:35:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=331 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:16+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:35:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=332 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:21+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:35:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=333 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:26+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:35:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=334 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:31+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:35:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=335 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:35:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=336 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:42+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:35:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=337 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:35:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=338 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:52+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:35:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=339 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:35:57+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:36:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=340 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:02+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:36:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=341 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:08+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:36:13+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=342 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:13+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:36:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=343 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:36:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=344 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:23+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:36:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=345 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:28+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:36:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=346 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:34+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:36:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=347 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:39+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:36:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=348 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:44+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:36:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=349 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:49+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:36:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=350 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:36:54+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:36:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=351 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:00+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:37:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=352 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:05+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:37:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=353 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:10+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:37:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=354 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:15+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:37:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=355 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:20+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:37:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=356 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:25+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:37:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=357 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:31+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:37:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=358 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:36+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:37:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=359 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:41+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:37:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=360 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:46+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:37:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=361 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:51+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:37:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=362 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:37:56+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:38:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=363 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:02+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:38:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=364 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:38:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=365 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:38:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=366 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:17+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:38:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=367 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:22+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:38:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=368 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:28+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:38:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=369 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:33+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:38:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=370 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:38:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=371 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:43+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:38:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=372 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:48+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:38:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=373 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:53+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:38:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=374 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:38:59+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:39:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=375 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:04+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:39:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=376 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:39:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=377 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:14+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:39:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=378 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:19+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:39:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=379 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:39:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=380 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:30+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:39:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=381 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:35+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:39:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=382 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:40+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:39:45+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=383 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:45+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:39:50+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=384 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:50+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:39:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=385 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:39:55+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:40:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=386 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:01+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:40:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=387 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:06+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:40:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=388 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:11+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:40:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=389 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:16+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:40:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=390 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:21+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:40:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=391 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:27+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:40:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=392 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:32+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:40:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=393 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:37+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:40:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=394 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:42+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:40:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=395 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:40:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=396 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:53+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:40:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=397 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:40:58+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:41:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=398 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:03+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:41:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=399 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:08+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:41:13+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=400 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:13+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:41:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=401 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:41:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=402 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:24+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:41:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=403 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:29+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:41:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=404 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:34+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:41:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=405 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:39+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:41:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=406 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:44+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:41:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=407 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:50+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:41:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=408 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:41:55+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:42:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=409 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:00+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:42:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=410 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:05+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:42:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=411 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:10+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:42:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=412 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:42:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=413 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:21+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:42:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=414 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:26+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:42:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=415 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:31+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:42:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=416 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:36+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:42:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=417 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:41+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:42:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=418 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:42:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=419 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:52+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:42:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=420 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:42:57+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:43:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=421 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:02+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:43:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=422 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:43:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=423 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:12+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:43:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=424 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:43:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=425 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:23+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:43:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=426 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:28+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:43:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=427 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:33+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:43:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=428 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:43:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=429 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:44+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:43:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=430 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:49+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:43:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=431 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:54+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:43:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=432 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:43:59+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:44:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=433 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:04+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:44:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=434 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:44:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=435 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:15+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:44:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=436 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:20+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:44:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=437 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:25+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:44:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=438 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:30+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:44:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=439 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:35+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:44:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=440 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:40+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:44:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=441 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:46+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:44:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=442 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:51+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:44:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=443 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:44:56+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:45:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=444 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:01+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:45:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=445 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:45:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=446 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:45:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=447 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:17+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:45:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=448 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:22+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:45:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=449 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:27+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:45:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=450 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:32+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:45:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=451 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:45:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=452 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:43+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:45:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=453 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:48+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:45:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=454 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:53+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:45:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=455 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:45:58+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:46:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=456 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:03+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:46:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=457 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:46:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=458 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:14+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:46:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=459 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:19+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:46:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=460 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:46:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=461 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:29+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:46:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=462 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:34+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:46:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=463 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:40+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:46:45+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=464 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:45+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:46:50+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=465 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:50+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:46:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=466 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:46:55+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:47:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=467 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:00+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:47:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=468 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:05+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:47:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=469 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:11+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:47:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=470 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:16+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:47:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=471 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:21+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:47:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=472 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:26+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:47:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=473 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:31+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:47:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=474 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:37+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:47:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=475 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:42+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:47:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=476 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:47:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=477 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:52+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:47:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=478 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:47:57+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:48:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=479 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:02+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:48:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=480 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:08+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:48:13+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=481 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:13+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:48:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=482 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:48:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=483 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:23+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:48:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=484 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:28+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:48:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=485 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:34+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:48:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=486 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:39+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:48:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=487 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:44+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:48:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=488 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:49+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:48:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=489 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:54+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:48:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=490 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:48:59+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:49:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=491 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:05+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:49:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=492 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:10+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:49:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=493 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:49:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=494 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:20+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:49:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=495 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:25+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:49:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=496 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:31+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:49:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=497 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:36+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:49:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=498 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:41+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:49:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=499 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:46+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:49:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=500 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:51+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:49:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=501 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:49:56+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:50:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=502 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:02+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:50:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=503 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:50:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=504 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:12+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:50:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=505 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:17+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:50:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=506 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:22+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:50:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=507 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:27+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:50:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=508 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:33+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:50:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=509 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:50:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=510 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:43+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:50:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=511 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:48+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:50:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=512 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:53+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:50:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=513 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:50:59+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:51:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=514 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:04+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:51:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=515 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:51:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=516 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:14+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:51:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=517 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:19+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:51:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=518 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:51:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=519 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:30+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:51:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=520 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:35+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:51:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=521 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:40+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:51:45+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=522 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:45+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:51:50+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=523 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:50+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:51:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=524 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:51:56+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:52:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=525 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:01+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:52:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=526 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:52:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=527 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:11+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:52:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=528 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:16+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:52:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=529 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:21+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:52:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=530 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:27+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:52:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=531 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:32+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:52:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=532 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:52:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=533 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:42+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:52:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=534 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:47+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:52:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=535 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:53+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:52:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=536 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:52:58+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:53:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=537 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:03+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:53:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=538 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:08+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:53:13+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=539 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:13+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:53:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=540 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:18+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:53:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=541 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:53:29+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=542 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:29+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:53:34+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=543 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:34+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:53:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=544 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:39+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:53:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=545 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:44+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:53:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=546 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:49+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:53:55+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=547 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:53:55+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:54:00+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=548 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:00+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:54:05+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=549 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:05+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:54:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=550 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:10+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:54:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=551 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:54:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=552 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:20+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:54:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=553 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:26+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:54:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=554 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:31+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:54:36+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=555 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:36+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:54:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=556 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:41+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:54:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=557 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:46+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:54:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=558 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:52+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:54:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=559 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:54:57+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:55:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=560 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:02+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:55:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=561 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:07+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:55:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=562 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:55:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=563 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:18+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:55:23+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=564 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:23+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:55:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=565 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:28+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:55:33+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=566 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:33+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:55:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=567 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:38+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:55:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=568 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:43+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:55:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=569 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:49+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:55:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=570 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:54+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:55:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=571 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:55:59+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:56:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=572 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:04+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:56:09+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=573 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:09+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:56:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=574 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:14+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:56:20+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=575 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:20+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:56:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=576 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:25+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:56:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=577 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:30+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:56:35+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=578 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:35+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:56:40+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=579 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:40+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:56:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=580 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:46+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:56:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=581 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:51+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:56:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=582 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:56:56+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:57:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=583 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:01+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:57:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=584 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:57:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=585 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:12+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:57:17+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=586 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:17+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:57:22+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=587 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:22+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:57:27+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=588 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:27+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:57:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=589 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:32+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:57:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=590 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:57:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=591 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:43+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:57:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=592 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:48+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:57:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=593 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:53+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:57:58+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=594 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:57:58+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:58:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=595 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:58:03+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:58:08+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=596 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:58:09+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:58:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=597 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:58:14+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:58:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=598 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:58:19+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:58:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=599 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:58:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T21:58:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=600 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:58:44+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T21:59:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=601 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:59:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T21:59:39+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=602 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T21:59:39+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:00:02+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=603 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:00:02+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:00:10+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=604 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:00:10+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:00:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=605 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:00:21+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:00:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=606 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:00:26+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:00:31+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=607 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:00:31+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:00:48+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=608 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:00:48+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:00:53+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=609 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:00:54+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:00:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=610 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:00:59+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:01:04+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=611 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:01:08+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:01:14+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=612 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:01:14+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:01:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=613 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:01:19+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:01:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=614 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:01:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:01:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=615 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:01:30+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:01:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=616 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:01:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:01:44+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=617 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:01:45+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:01:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=618 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:01:52+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:02:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=619 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:02:15+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:02:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=620 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:02:38+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:02:46+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=621 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:02:46+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:02:59+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=622 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:02:59+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:03:12+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=623 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:03:12+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:03:25+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=624 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:03:25+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:03:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=625 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:03:42+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:03:54+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=626 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:03:54+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:04:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=627 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:04:01+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:04:15+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=628 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:04:16+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:04:28+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=629 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:04:28+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:04:41+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=630 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:04:41+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:04:56+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=631 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:04:56+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:05:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=632 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:05:11+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:05:18+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=633 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:05:19+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:05:24+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=634 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:05:24+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:05:38+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=635 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:05:39+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:05:49+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=636 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:05:49+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:06:01+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=637 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:06:01+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:06:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=638 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:06:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:06:19+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=639 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:06:19+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:06:43+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=640 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:06:44+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:07:07+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=641 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:07:07+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:07:30+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=642 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:07:30+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:07:51+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=643 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:07:51+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:08:06+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=644 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:06+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:08:11+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=645 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:11+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:08:16+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=646 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:16+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:08:21+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=647 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:21+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:08:26+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=648 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:26+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:08:32+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=649 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:32+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:08:37+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=650 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:37+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:08:42+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=651 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:42+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:08:47+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=652 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:47+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

## 2026-12-06T22:08:52+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=653 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:52+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 2; retry in 5 s.

## 2026-12-06T22:08:57+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=654 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:08:57+03:00

Self-heal: circulation: floor 1 reached, back to 1 worker(s); crash 3; retry in 5 s.

## 2026-12-06T22:09:03+03:00

Ошибка BrokenProcessPool (машина); workers=1; всего разрывов пула=655 (из них зависаний=0); незавершённые индексы=[939]; checkpoint содержит индексы=[].

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 483, in main
    i, theta, elapsed = future.result()
                        ~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 447, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/usr/lib/python3.14/concurrent/futures/_base.py", line 396, in __get_result
    raise self._exception
concurrent.futures.process.BrokenProcessPool: A process in the process pool was terminated abruptly while the future was running or pending.
```

## 2026-12-06T22:09:03+03:00

Self-heal: self-heal: restarting at 1 worker(s); crash 1; retry in 5 s.

