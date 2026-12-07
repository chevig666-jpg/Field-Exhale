# Журнал расчёта CMB 11b

## 2026-12-06T03:46:14+03:00

Запуск: tag=src; nk=6; lmax=5; bg_tag=src; workers=2; solver=Radau; n_uniform=20000; grid_file=/tmp/tmp80o1qoay/grid.npy; reuse_tag=[]; sync_every=10; kmin=0.0005; kmax=0.005; only_index=1; checkpoint=/tmp/tmp80o1qoay/cmb11b_checkpoint_src.npz.

## 2026-12-06T03:46:14+03:00

Ошибка при восстановлении или чтении checkpoint.

**Traceback:**

```text
Traceback (most recent call last):
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 318, in main
    TH, done = load_checkpoint(checkpoint, ks, args.lmax, args.tag,
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                               solver=solver_name,
                               ^^^^^^^^^^^^^^^^^^^
                               n_uniform=args.n_uniform)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/opencode/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py", line 145, in load_checkpoint
    raise ValueError(
        f"Checkpoint {path} was made with solver={saved_solver}, "
        f"this run uses {solver}; choose a new --tag.")
ValueError: Checkpoint /tmp/tmp80o1qoay/cmb11b_checkpoint_src.npz was made with solver=LSODA, this run uses Radau; choose a new --tag.
```

