#!/bin/sh
# Сторож прогона z_tc = 20000: следит за чекпоинтом и поднимает счёт
# через revive.sh, если драйвер умер. Уведомления — на телефон.
# Останавливается флагом run/STOP или когда посчитаны все 1606 точек.
#
# 07.12: добавлена проверка пула. Если воркер падает, cmb11b_cl.py
# навсегда переходит на ОДИН воркер (workers=1, строки 394-401) и темп
# падает вчетверо; сторож это видит и перезапускает драйвер с 8.

BASE=/root/Field-Exhale
RUN=$BASE/run
CK="$BASE/Linux/Данные-КМВ/cmb11b_checkpoint_stage1_planck_khybrid_lowk_ztc20k.npz"
PIDF=$RUN/driver.pid
LOG=$RUN/watch.log

STALE=900      # нет новых точек дольше 15 мин — тревога
REPEAT=1800    # повторять тревогу не чаще раза в 30 мин
WORKERS_MIN=4  # воркеров меньше — пул деградировал
POOL_FIX=600   # не перезапускать пул чаще раза в 10 мин

last_notify=0
dead_notified=0
last_pool_fix=0

done_count() {
    /usr/bin/python3 - "$CK" <<'PY' 2>/dev/null
import sys
try:
    import numpy as np
    d = np.load(sys.argv[1])
    print(int(d['done'].sum()))
except Exception:
    print('?')
PY
}

# число воркеров: дети forkserver-процесса, чей родитель — драйвер $1
worker_count() {
    fs=$(ps -eo pid,ppid,args --no-headers 2>/dev/null \
         | awk -v d="$1" '$2==d && /forkserver/ {print $1; exit}')
    [ -n "$fs" ] || { echo 0; return; }
    ps -eo ppid --no-headers 2>/dev/null \
        | awk -v f="$fs" '$1==f{n++} END{print n+0}'
}

while :; do
    now=$(date +%s)

    if [ -e "$RUN/STOP" ]; then
        echo "$(date -Is) найден STOP, выхожу" >> "$LOG"
        exit 0
    fi

    pid=$(cat "$PIDF" 2>/dev/null)
    alive=0
    [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null && alive=1

    if [ "$alive" = 0 ]; then
        sh "$RUN/revive.sh" >/dev/null 2>&1
        pid=$(cat "$PIDF" 2>/dev/null)
        if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then
            if [ "$dead_notified" = 0 ]; then
                echo "$(date -Is) драйвер поднят реаниматором, PID $pid" >> "$LOG"
                dead_notified=1
            fi
        else
            n=$(done_count)
            if [ "$n" = "1606" ]; then
                if [ "$dead_notified" = 0 ]; then
                    omalauncher notify "Расчёт z_tc=20000 готов" "Все 1606 точек посчитаны." >/dev/null 2>&1
                    sh "$RUN/snapshot.sh" >/dev/null 2>&1 &
                fi
                echo "$(date -Is) готово: 1606, выхожу" >> "$LOG"
                exit 0
            fi
            if [ "$dead_notified" = 0 ] && [ $((now - last_notify)) -gt "$REPEAT" ]; then
                omalauncher notify "Расчёт остановился" "Драйвер не идёт, поднять не удалось (готово $n из 1606)." >/dev/null 2>&1
                echo "$(date -Is) драйвер не идёт, поднять не удалось, done=$n" >> "$LOG"
                last_notify=$now
                dead_notified=1
            fi
        fi
    else
        dead_notified=0

        # --- пул деградировал? --------------------------------------------
        age_drv=$(ps -o etimes= -p "$pid" 2>/dev/null | tr -d ' ')
        [ -n "$age_drv" ] || age_drv=999999
        if [ "$age_drv" -gt 300 ] && [ $((now - last_pool_fix)) -gt "$POOL_FIX" ]; then
            w=$(worker_count "$pid")
            if [ "$w" -lt "$WORKERS_MIN" ]; then
                n=$(done_count)
                if [ "$n" != "1606" ]; then
                    echo "$(date -Is) пул деградировал: воркеров $w, перезапускаю драйвер $pid" >> "$LOG"
                    omalauncher notify "Расчёт: перезапуск пула" "Воркеров осталось $w — поднимаю 8 заново." >/dev/null 2>&1
                    kill -TERM -"$pid" 2>/dev/null
                    i=0
                    while [ $i -lt 15 ] && kill -0 "$pid" 2>/dev/null; do
                        sleep 1
                        i=$((i + 1))
                    done
                    kill -KILL -"$pid" 2>/dev/null
                    sleep 2
                    sh "$RUN/revive.sh" >/dev/null 2>&1
                    last_pool_fix=$now
                fi
            fi
        fi

        # --- чекпоинт давно не обновлялся? --------------------------------
        m=$(stat -c %Y "$CK" 2>/dev/null || echo 0)
        age=$((now - m))
        if [ "$age" -gt "$STALE" ] && [ $((now - last_notify)) -gt "$REPEAT" ]; then
            omalauncher notify "Расчёт z_tc=20000: нет новых точек" "Чекпоинт не обновлялся ${age} с." >/dev/null 2>&1
            echo "$(date -Is) тревога: чекпоинт не обновлялся ${age} с" >> "$LOG"
            last_notify=$now
        fi
    fi

    sleep 60
done
