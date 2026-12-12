#!/usr/bin/env python3
"""Keep the canon version in every document that quotes it.

Source of truth: the title line of ``Linux/Канон/KANON.md``::

    Версия 1.69, 07.12.2026.

Targets either carry a marked block (markdown/html markers, or plain-text
brackets) or, for the English canon, a leading ``Version X.Y, DD.MM.YYYY.``
line.  Only that line or block is rewritten; the rest of the file is left
alone::

    python3 tools/sync_status.py           # rewrite
    python3 tools/sync_status.py --check   # exit 1 if any target is stale
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANON = ROOT / "Linux/Канон/KANON.md"

TITLE_RE = re.compile(r"^Версия (\d+\.\d+(?:\.\d+)?), (\d{2})\.(\d{2})\.(\d{4})", re.M)
HEADER_RE = re.compile(r"^Version \d+\.\d+(?:\.\d+)?, \d{2}\.\d{2}\.\d{4}\.", re.M)

MARKERS = {
    "md": ("<!-- СТАТУС:НАЧАЛО -->", "<!-- СТАТУС:КОНЕЦ -->"),
    "txt": ("[СТАТУС:НАЧАЛО]", "[СТАТУС:КОНЕЦ]"),
}

# path, kind, line builder(version, ISO date, dotted date)
TARGETS = [
    ("README.md", "md",
     lambda v, d, dd: f"**Status:** work in progress · canon **{v}** · {d}"),
    ("Linux/README.md", "md",
     lambda v, d, dd: f"**Status:** work in progress · canon **{v}** · {d}"),
    ("ТИТУЛ.md", "md",
     lambda v, d, dd: f"**Canon version:** {v} · {d}"),
    ("ТИТУЛ.txt", "txt",
     lambda v, d, dd: f"Canon version: {v}, {d}"),
    ("Linux/Канон/kanon_en.md", "canon_en",
     lambda v, d, dd: f"Version {v}, {dd}."),
]


def canon_version() -> tuple[str, str, str]:
    text = CANON.read_text(encoding="utf-8")
    match = TITLE_RE.search(text)
    if not match:
        sys.exit(f"{CANON}: нет строки «Версия X.Y, DD.MM.YYYY» в начале файла")
    version = match.group(1)
    dotted = f"{match.group(2)}.{match.group(3)}.{match.group(4)}"
    iso = f"{match.group(4)}-{match.group(3)}-{match.group(2)}"
    return version, iso, dotted


def replace_line(text: str, kind: str, line: str) -> str:
    if kind == "canon_en":
        if not HEADER_RE.search(text):
            raise ValueError("нет строки «Version X.Y, DD.MM.YYYY.» в начале файла")
        return HEADER_RE.sub(lambda _: line, text, count=1)

    begin, end = MARKERS[kind]
    pattern = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise ValueError(f"нет блока {begin} … {end}")
    return pattern.sub(lambda _: f"{begin}\n{line}\n{end}", text, count=1)


def main() -> int:
    check = "--check" in sys.argv[1:]
    version, iso, dotted = canon_version()

    stale: list[str] = []
    broken: list[str] = []

    for rel, kind, build in TARGETS:
        path = ROOT / rel
        if not path.exists():
            broken.append(f"{rel}: файла нет")
            continue
        old = path.read_text(encoding="utf-8")
        try:
            new = replace_line(old, kind, build(version, iso, dotted))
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
    print(f"канон {version} · {iso}: всё сходится")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
