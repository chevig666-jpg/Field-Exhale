#!/bin/sh
# Реаниматор счёта z_tc = 20000.
# Поднимает драйвер, если он не идёт; безопасно вызывать сколько угодно раз.
# Вызывается сторожем watch.sh и хуком из ~/.bashrc (при открытии терминала).
#
# Выключатели:
#   touch run/STOP        — не перезапускать вообще (пока файл на месте);
#   touch run/REVIVE_OFF  — то же, ставится автоматически после 20 падений.
# Счётчик: run/restart_count, интервал: run/last_restart.

BASE=/root/Field-Exhale
RUN=$BASE/run
OPT="$BASE/Linux/Расчётные-машины/Оптимизация"
DAT="$BASE/Linux/Данные-КМВ"
CK="$DAT/cmb11b_checkpoint_stage1_planck_khybrid_lowk_ztc20k.npz"
GRID="$OPT/grid_step1_khybrid_lowk_1606.npy"
PIDF=$RUN/driver.pid
LOG=$RUN/revive.log
TAG=stage1_planck_khybrid_lowk_ztc20k

log() { echo "$(date -Is) $*" >> "$LOG"; }

# --- 1. выключатели -------------------------------------------------------
[ -e "$RUN/STOP" ] && exit 0
[ -e "$RUN/REVIVE_OFF" ] && exit 0

# --- 2. уже идёт? ---------------------------------------------------------
if [ -f "$PIDF" ]; then
    pid=$(cat "$PIDF" 2>/dev/null)
    if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then
        if tr '\0' ' ' < "/proc/$pid/cmdline" 2>/dev/null | grep -q 'cmb11b_cl\.py'; then
            exit 0
        fi
    fi
fi
if ps -eo args 2>/dev/null | grep '[c]mb11b_cl\.py' | grep -q "$TAG"; then
    exit 0
fi

# --- 3. окружение ---------------------------------------------------------
if ! /usr/bin/python3 -c 'import numpy, scipy' >/dev/null 2>&1; then
    log "нет numpy/scipy — поднять нельзя"
    omalauncher notify "Расчёт не поднят" "В контейнере нет numpy/scipy."
    exit 1
fi

# --- 4. всё посчитано? ----------------------------------------------------
n=$(/usr/bin/python3 - "$CK" <<'PY' 2>/dev/null
import sys
try:
    import numpy as np
    d = np.load(sys.argv[1])
    print(int(d['done'].sum()))
except Exception:
    print('?')
PY
)
if [ "$n" = "1606" ]; then
    log "всё посчитано (1606), не перезапускаю"
    exit 0
fi

# --- 5. не частить --------------------------------------------------------
now=$(date +%s)
last=$(cat "$RUN/last_restart" 2>/dev/null || echo 0)
[ -n "$last" ] || last=0
if [ $((now - last)) -lt 120 ]; then
    log "перезапуск отклонён: прошло $((now - last)) с"
    exit 0
fi

cnt=$(cat "$RUN/restart_count" 2>/dev/null || echo 0)
[ -n "$cnt" ] || cnt=0
if [ "$cnt" -ge 20 ]; then
    log "перезапусков уже $cnt — выключаюсь"
    : > "$RUN/REVIVE_OFF"
    omalauncher notify "Расчёт: слишком много падений" "Перезапусков $cnt, нужен человек."
    exit 1
fi

# --- 6. восстановление файлов с телефона ----------------------------------
ck_ok() {
    /usr/bin/python3 - "$CK" <<'PY' >/dev/null 2>&1
import sys, numpy as np
d = np.load(sys.argv[1])
assert np.asarray(d['ks']).shape == (1606,)
assert int(d['done'].sum()) >= 1
assert abs(float(d['a_tc']) - 1.0 / 20001.0) < 1e-12
PY
}
if [ -f "$CK" ] && ! ck_ok; then
    log "чекпоинт не читается или чужой — беру с телефона"
    mv "$CK" "$CK.bad"
fi
if [ ! -f "$OPT/cmb11b.py" ] || [ ! -f "$OPT/cmb11b_cl.py" ]; then
    log "нет кода, тяну с телефона"
    omalauncher get "Linux/Расчётные-машины/Оптимизация/cmb11b.py" "$OPT/cmb11b.py" >/dev/null 2>&1
    omalauncher get "Linux/Расчётные-машины/Оптимизация/cmb11b_cl.py" "$OPT/cmb11b_cl.py" >/dev/null 2>&1
fi
if [ ! -f "$DAT/cmb_bg_stage1_planck.npz" ]; then
    log "нет фона, тяну с телефона"
    omalauncher get "Linux/Данные-КМВ/cmb_bg_stage1_planck.npz" "$DAT/cmb_bg_stage1_planck.npz" >/dev/null 2>&1
fi
if [ ! -f "$CK" ]; then
    log "нет чекпоинта, тяну с телефона"
    omalauncher get "Linux/Данные-КМВ/cmb11b_checkpoint_stage1_planck_khybrid_lowk_ztc20k.npz" "$CK" >/dev/null 2>&1
fi
if [ ! -f "$GRID" ] && [ -f "$CK" ]; then
    log "нет сетки, строю из ks чекпоинта"
    /usr/bin/python3 - "$CK" "$GRID" <<'PY' >/dev/null 2>&1
import sys, numpy as np
d = np.load(sys.argv[1])
np.save(sys.argv[2], np.asarray(d['ks'], dtype=float))
PY
fi
if [ ! -f "$OPT/cmb11b.py" ] || [ ! -f "$OPT/cmb11b_cl.py" ] || [ ! -f "$GRID" ] || ! ck_ok; then
    log "файлы не восстановлены — не запускаю"
    omalauncher notify "Расчёт не поднят: нет файлов" "Не хватает кода, чекпоинта или сетки."
    exit 1
fi

# --- 7. запуск ------------------------------------------------------------
exec 9>"$RUN/revive.lock"
flock -n 9 || exit 0

cnt=$((cnt + 1))
echo "$cnt" > "$RUN/restart_count"
echo "$now" > "$RUN/last_restart"
log "перезапуск #$cnt"
setsid --fork sh "$RUN/launch_ztc20k.sh" 9>&-
sleep 5
pid=$(cat "$PIDF" 2>/dev/null)
if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then
    log "поднят, PID $pid"
    omalauncher notify "Расчёт перезапущен" "Продолжаю с чекпоинта (перезапуск #$cnt)."
    exit 0
fi
log "запуск не удался"
omalauncher notify "Расчёт не поднялся" "Драйвер завершился сразу после старта."
exit 1
