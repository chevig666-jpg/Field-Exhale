#!/usr/bin/env python3
"""Keep the canon version in every document that quotes it.

Source of truth: the title line of ``Linux/Канон/KANON.md``::

    Версия 1.68, 07.12.2026.

Each target carries a marked block; everything between the markers is
rewritten, the rest of the file is left alone::

    python3 tools/sync_status.py           # rewrite the blocks
    python3 tools/sync_status.py --check   # exit 1 if any block is stale
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANON = ROOT / "Linux/Канон/KANON.md"

TITLE_RE = re.compile(r"^Версия (\d+\.\d+), (\d{2})\.(\d{2})\.(\d{4})", re.M)

MARKERS = {
    "md": ("<!-- СТАТУС:НАЧАЛО -->", "<!-- СТАТУС:КОНЕЦ -->"),
    "txt": ("[СТАТУС:НАЧАЛО]", "[СТАТУС:КОНЕЦ]"),
}

# path, marker style, line builder(version, ISO date)
TARGETS = [
    ("README.md", "md",
     lambda v, d: f"**Status:** work in progress · canon **{v}** · {d}"),
    ("Linux/README.md", "md",
     lambda v, d: f"**Status:** work in progress · canon **{v}** · {d}"),
    ("ТИТУЛ.md", "md",
     lambda v, d: f"**Canon version:** {v} · {d}"),
    ("ТИТУЛ.txt", "txt",
     lambda v, d: f"Canon version: {v}, {d}"),
]


def canon_version() -> tuple[str, str]:
    text = CANON.read_text(encoding="utf-8")
    match = TITLE_RE.search(text)
    if not match:
        sys.exit(f"{CANON}: нет строки «Версия X.Y, DD.MM.YYYY» в начале файла")
    version = match.group(1)
    date = f"{match.group(4)}-{match.group(3)}-{match.group(2)}"
    return version, date


def replace_block(text: str, style: str, line: str) -> str:
    begin, end = MARKERS[style]
    pattern = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise ValueError(f"нет блока {begin} … {end}")
    return pattern.sub(lambda _: f"{begin}\n{line}\n{end}", text, count=1)


def main() -> int:
    check = "--check" in sys.argv[1:]
    version, date = canon_version()

    stale: list[str] = []
    broken: list[str] = []

    for rel, style, build in TARGETS:
        path = ROOT / rel
        if not path.exists():
            broken.append(f"{rel}: файла нет")
            continue
        old = path.read_text(encoding="utf-8")
        try:
            new = replace_block(old, style, build(version, date))
        except ValueError as exc:
            broken.append(f"{rel}: {exc}")
            continue
        if new == old:
            continue
        if check:
            stale.append(rel)
        else:
            path.write_text(new, encoding="utf-8")

    if broken:
        print("\n".join(broken), file=sys.stderr)
        return 2
    if stale:
        print("устарели (запусти tools/sync_status.py): " + ", ".join(stale),
              file=sys.stderr)
        return 1
    print(f"канон {version} · {date}: всё сходится")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
