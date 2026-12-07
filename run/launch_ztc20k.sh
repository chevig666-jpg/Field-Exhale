#!/bin/sh
# Возобновление прогона z_tc = 20000 с чекпоинта (489/1606 на 07.12 01:13).
# Рабочая копия в /root/Field-Exhale: /tmp/opencode очищается при старте сервера.
echo $$ > /root/Field-Exhale/run/driver.pid
cd "/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация" || exit 1
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
exec nice -n 10 taskset -c 0-7 /usr/bin/python3 cmb11b_cl.py \
  --grid-file grid_step1_khybrid_lowk_1606.npy \
  --tag stage1_planck_khybrid_lowk_ztc20k \
  --bg-tag stage1_planck \
  --lmax 1500 \
  --workers 6 \
  --solver LSODA \
  --n-uniform 10000 \
  --ztc 20000 \
  --stall-timeout 3600 \
  --sync-every 1 \
  >> /root/Field-Exhale/run/step1_ztc20k.log 2>&1
