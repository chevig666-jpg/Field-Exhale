#!/bin/sh
# Пауза на зарядку: ждёт 85 % и возобновляет счёт z_tc = 20000 с чекпоинта.
# Ставится после того, как счёт уже остановлен и создан run/STOP.
# Пока STOP на месте, revive.sh и watch.sh не работают (это и нужно).

BASE=/root/Field-Exhale
RUN=$BASE/run
LOG=$RUN/charge.log
TARGET=85

log() { echo "$(date -Is) $*" >> "$LOG"; }

log "пауза: жду заряд $TARGET % (STOP на месте, драйвер погашен)"
i=0
while [ "$i" -lt 576 ]; do          # 48 ч по 5 мин
    st=$(omalauncher battery 2>/dev/null | /usr/bin/python3 -c 'import sys, json
try:
    d = json.load(sys.stdin)
    print(int(d.get("level", -1)), 1 if d.get("charging") else 0, d.get("temp", -1))
except Exception:
    print(-1, 0, -1)' 2>/dev/null)
    set -- $st
    lvl=${1:--1}; chg=${2:-0}; tmp=${3:--1}

    if [ "$lvl" -ge "$TARGET" ] && [ "$chg" = 1 ]; then
        log "заряд $lvl %, $tmp °C — возобновляю"
        rm -f "$RUN/STOP"
        sh "$RUN/revive.sh" >/dev/null 2>&1
        sleep 10
        pid=$(cat "$RUN/driver.pid" 2>/dev/null)
        if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then
            setsid --fork sh "$RUN/watch.sh"
            omalauncher notify "Расчёт возобновлён" "Заряд $lvl %, продолжаю с 967/1606." >/dev/null 2>&1
            log "поднят, PID $pid; сторож запущен"
            exit 0
        fi
        log "поднять не удалось: драйвер не стартовал"
        omalauncher notify "Расчёт не поднялся" "Заряд $lvl %, но драйвер не стартовал." >/dev/null 2>&1
        exit 1
    fi

    [ $((i % 6)) -eq 0 ] && log "заряд $lvl %, charging=$chg, $tmp °C"
    i=$((i + 1))
    sleep 300
done

log "таймаут ожидания 48 ч"
omalauncher notify "Расчёт на паузе" "Заряд не дошёл до $TARGET % за 48 ч." >/dev/null 2>&1
exit 1
