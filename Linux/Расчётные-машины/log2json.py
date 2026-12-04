"""Лог profile_m.py -> JSON (без повторного решения солвера).

Парсит строки вида
    0.88     1.480   -0.6216  30.0210    8.901   -1.370  9s
и пишет /tmp/opencode/run/profile_m.json в том же формате, что и profile_m.py.
"""
import json
import re
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "/tmp/opencode/run/profile_m3.log"
DST = sys.argv[2] if len(sys.argv) > 2 else "/tmp/opencode/run/profile_m.json"
LCDM = 10.271041002504656

row_re = re.compile(
    r"^\s*(\d+\.\d+)\s+(\d+\.\d+)\s+([+-]?\d+\.\d+)\s+(\d+\.\d+)\s+"
    r"(\d+\.\d+)\s+([+-]?\d+\.\d+)")

rows = []
for line in open(SRC):
    m = row_re.match(line)
    if not m:
        continue
    mm, M, weff, A, c2, d2 = (float(x) for x in m.groups())
    rows.append(dict(m=mm, M=M, weff=weff, phi_i=None, A=A, chi2=c2,
                     dchi2=c2 - LCDM, R0=None))

rows.sort(key=lambda r: r["m"])
json.dump(dict(lcdm=LCDM, rows=rows), open(DST, "w"), indent=1)
print(f"{len(rows)} узлов -> {DST}")
print(f"сетка: {rows[0]['m']} ... {rows[-1]['m']}")
