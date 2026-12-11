#!/usr/bin/env python3
"""Адресный навигатор по KANON.md: печатает только нужный раздел.

Не читает и не пересказывает канон целиком; не содержит чисел и вердиктов.
Адрес — номер раздела в виде 4.9, §4.9, 8 или 2.13-бис.

    python Канон/kanon_nav.py list
    python Канон/kanon_nav.py show 4.9
    python Канон/kanon_nav.py show 4.9 2.11 8
    python Канон/kanon_nav.py show --no-lines 4.9
    python Канон/kanon_nav.py find нормировк
"""
from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

KANON = Path(__file__).with_name("KANON.md")
HEAD = re.compile(r"^(#{2,3})\s+(\d+(?:\.\d+)*(?:-[^\s.]+)?)\.\s+(.*)$")
MAX_FIND_LINES = 40


def load() -> tuple[list[str], list[dict]]:
    if not KANON.exists():
        raise SystemExit(f"нет файла: {KANON}")
    lines = KANON.read_text(encoding="utf-8").splitlines()
    heads: list[dict] = []
    for i, line in enumerate(lines, 1):
        m = HEAD.match(line)
        if m:
            heads.append({
                "line": i,
                "level": len(m.group(1)),
                "addr": m.group(2),
                "title": m.group(3).strip(),
            })
    return lines, heads


def norm(addr: str) -> str:
    return addr.strip().lstrip("§").rstrip(".")


def section(lines: list[str], heads: list[dict], head: dict) -> tuple[int, int]:
    start = head["line"]
    end = len(lines)
    for other in heads:
        if other["line"] > start and other["level"] <= head["level"]:
            end = other["line"] - 1
            break
    return start, end


def resolve(heads: list[dict], addr: str) -> dict | None:
    a = norm(addr)
    for head in heads:
        if head["addr"] == a:
            return head
    return None


def suggest(heads: list[dict], addr: str) -> str:
    a = norm(addr)
    addresses = [h["addr"] for h in heads]
    close = difflib.get_close_matches(a, addresses, n=3, cutoff=0.4)
    if not close:
        close = [h["addr"] for h in heads if h["addr"].startswith(a)][:3]
    if not close:
        return ""
    return "  похожие адреса: " + ", ".join("§" + x for x in close)


def cmd_list(heads: list[dict]) -> int:
    print("адрес          строки   раздел")
    width = max(len(h["addr"]) for h in heads) + 1
    for h in heads:
        pad = "  " if h["level"] == 3 else ""
        print(f"§{h['addr']:<{width}} {h['line']:>6}   {pad}{h['title']}")
    return 0


def cmd_show(lines: list[str], heads: list[dict], addrs: list[str],
             numbered: bool = True) -> int:
    bad = 0
    for addr in addrs:
        head = resolve(heads, addr)
        if head is None:
            print(f"нет раздела §{norm(addr)}.{suggest(heads, addr)}", file=sys.stderr)
            bad = 1
            continue
        start, end = section(lines, heads, head)
        print(f"=== §{head['addr']} {head['title']} "
              f"(строки {start}–{end}) ===")
        for n in range(start, end + 1):
            if numbered:
                print(f"{n:4d}: {lines[n - 1]}")
            else:
                print(lines[n - 1])
        print()
    return bad


def cmd_find(lines: list[str], heads: list[dict], term: str) -> int:
    t = term.lower()
    hit_heads = [h for h in heads if t in h["title"].lower()]
    for h in hit_heads:
        print(f"§{h['addr']:<5} стр. {h['line']:>5}   {h['title']}")
    if hit_heads:
        print()
    n = 0
    for i, line in enumerate(lines, 1):
        if t in line.lower():
            print(f"{i:4d}: {line}")
            n += 1
            if n >= MAX_FIND_LINES:
                print(f"... ещё совпадения; сузь запрос")
                break
    if not hit_heads and n == 0:
        print(f"нет совпадений: {term}", file=sys.stderr)
        return 1
    return 0


def usage() -> int:
    print(__doc__.strip())
    return 2


def main(argv: list[str]) -> int:
    lines, heads = load()
    if not argv:
        return usage()
    cmd = argv[0]
    if cmd in ("list", "ls", "index"):
        return cmd_list(heads)
    if cmd == "show":
        rest = argv[1:]
        numbered = True
        if "--no-lines" in rest:
            numbered = False
            rest = [x for x in rest if x != "--no-lines"]
        if not rest:
            return usage()
        return cmd_show(lines, heads, rest, numbered=numbered)
    if cmd == "find":
        if len(argv) < 2:
            return usage()
        return cmd_find(lines, heads, " ".join(argv[1:]))
    return usage()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
