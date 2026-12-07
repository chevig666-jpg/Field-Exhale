#!/bin/sh
# Пересборка полного снимка проекта и отправка на телефон со сверкой md5.
# Имя фиксированное: на телефоне всегда один снимок, старый перезаписывается.
# Вызывается сторожем после финиша (done = 1606) или вручную.

BASE=/root/Field-Exhale
DAT="$BASE/Linux/Данные-КМВ"
RUN=$BASE/run
NAME=Field-Exhale-snapshot.tar.gz
TAR=/root/$NAME
LOG=$RUN/snapshot.log

log() { echo "$(date -Is) $*" >> "$LOG"; }

# 1. свежий чекпоинт — отдельно, он зеркалится и так
omalauncher put "$DAT/cmb11b_checkpoint_stage1_planck_khybrid_lowk_ztc20k.npz" 'Linux/Данные-КМВ' >/dev/null 2>&1 \
    || log "не удалось отправить чекпоинт"

# 2. архив: всё, кроме живого чекпоинта, старых снимков, .git и локов
tar czf "$TAR" \
    --exclude='Field-Exhale/Linux/Данные-КМВ/cmb11b_checkpoint_stage1_planck_khybrid_lowk_ztc20k.npz' \
    --exclude='Field-Exhale/Field-Exhale-*.tar.gz' \
    --exclude='Field-Exhale/Linux/Данные-КМВ/Field-Exhale-*.tar.gz' \
    --exclude='Field-Exhale/.git' \
    --exclude='Field-Exhale/run/*.lock' \
    -C /root Field-Exhale 2>>"$LOG"
rc=$?
# tar: 0 — чисто, 1 — файл изменился во время чтения (не фатально)
if [ "$rc" -gt 1 ]; then
    log "tar не собрался (код $rc)"
    exit 1
fi
md5=$(md5sum "$TAR" | cut -d' ' -f1)
size=$(du -h "$TAR" | cut -f1)

# 3. отправка (перезаписывает прошлый снимок)
omalauncher put "$TAR" 'Linux/Данные-КМВ' >/dev/null 2>&1 \
    || { log "не удалось отправить $NAME"; omalauncher notify "Снимок не отправлен" "$NAME" >/dev/null 2>&1; exit 1; }

# 4. сверка скачиванием
rm -f /tmp/snapshot_check.tar.gz
omalauncher get "Linux/Данные-КМВ/$NAME" /tmp/snapshot_check.tar.gz >/dev/null 2>&1
back=$(md5sum /tmp/snapshot_check.tar.gz 2>/dev/null | cut -d' ' -f1)
if [ "$back" = "$md5" ]; then
    log "снимок $NAME ($size) md5 $md5 сверен"
    omalauncher notify "Снимок сохранён" "$NAME ($size), md5 $md5" >/dev/null 2>&1
else
    log "снимок $NAME НЕ сверен: $md5 против $back"
    omalauncher notify "Снимок не сверен" "$NAME: md5 не совпал" >/dev/null 2>&1
fi
rm -f /tmp/snapshot_check.tar.gz
