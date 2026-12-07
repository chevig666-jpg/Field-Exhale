#!/usr/bin/env python3
"""Describe a Field-Exhale checkpoint or C_l archive.

Prints the size, md5, every key with its shape and dtype, the number of
completed k points and whether the spectrum contains NaN or Inf.

    python3 tools/inspect_checkpoint.py FILE [FILE ...]
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import numpy as np


def md5(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def human(size: int) -> str:
    if size >= 1 << 20:
        return f"{size / (1 << 20):.1f} MiB"
    return f"{size / 1024:.0f} KiB"


def describe(path: Path) -> None:
    print(f"== {path}")
    print(f"   {human(path.stat().st_size)} · md5 {md5(path)}")
    with np.load(path, allow_pickle=False) as data:
        for key in data.files:
            array = data[key]
            note = ""
            if key == "done":
                note = f" · готово {int(array.sum())}/{array.size}"
            elif key == "ks":
                note = f" · k {array.min():.3e}…{array.max():.3e} Mpc^-1"
            elif key == "TH":
                note = (" · все значения конечны"
                        if np.isfinite(array).all() else " · ЕСТЬ NaN/INF")
            elif array.size == 1:
                note = f" · {array.item()}"
            print(f"   {key:<12} {str(array.dtype):<10} "
                  f"{str(array.shape):<16}{note}")
        if "done" in data.files:
            print(f"   осталось точек: {int((~data['done']).sum())}")


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.strip())
        return 2
    for name in argv:
        path = Path(name)
        if not path.is_file():
            print(f"{name}: нет файла", file=sys.stderr)
            return 2
        describe(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
