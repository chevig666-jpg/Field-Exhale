"""Заморозить 20-точечный эталон сходимости ref_R10 в один npz.

Источник — артефакты третьего раунда cmb-numtest, режим ref_R10
(Radau полная стадия 1e-10/1e-17, tc DOP853 1e-12/1e-18, плотный
якобиан), посчитанные на GitHub Actions до выбора режима 16.12.2026.
Скрипт не пересчитывает числа: он только проверяет метаданные всех 20
файлов, детерминированно собирает их в один эталон и пишет манифест
хешей.  Выход — отдельный новый файл; существующий не перезаписывается.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

FIXED_INDICES = (0, 5, 21, 37, 53, 69, 85, 86, 90, 101,
                 117, 133, 149, 165, 181, 197, 213, 500, 1000, 2266)
MODE = "ref_R10"
LMAX = 2508
N_UNIFORM = 10000
BG_SHA256 = "cc0646e575cfff485dbe1cd51ecd9fa1d914ed64721662aafdda3f05e3b02cf1"
GRID_SHA256 = "581b22d5d6c563b253218fb1e99cb9675311447aa059e7f052d0f60ff67e7fc3"
EXPECTED = dict(
    tc_method="DOP853", rtol1=1e-12, atol1=1e-18,
    full_method="Radau", full_rtol=1e-10, full_atol=1e-17,
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-dir", required=True,
                    help="каталог с 16 подкаталогами ref_R10 shard-*")
    ap.add_argument("--out", required=True, help="новый npz-эталон")
    ap.add_argument("--json", required=True, help="манифест хешей")
    args = ap.parse_args()

    out = Path(args.out)
    manifest = Path(args.json)
    if out.exists() or manifest.exists():
        raise SystemExit("выход уже существует: не перезаписываю")

    src = Path(args.src_dir)
    files = sorted(src.glob("**/numtest_*_i*.npz"))
    by_index = {}
    for path in files:
        with np.load(path, allow_pickle=True) as z:
            data = {k: z[k] for k in z.files}
        idx = int(data["index"])
        if idx in by_index:
            raise SystemExit(f"дубликат индекса {idx}")
        by_index[idx] = (path, data)

    if sorted(by_index) != list(FIXED_INDICES):
        raise SystemExit(f"набор индексов не тот: {sorted(by_index)}")

    n = len(FIXED_INDICES)
    th = np.zeros((n, LMAX - 1), dtype=np.float64)
    eh = np.zeros_like(th)
    ph = np.zeros_like(th)
    k_mpc = np.zeros(n, dtype=np.float64)
    nfev_tc = np.zeros(n, dtype=np.int64)
    nfev_full = np.zeros(n, dtype=np.int64)
    seconds = np.zeros(n, dtype=np.float64)
    source_paths = []
    source_sha = []
    source_md5 = []

    for j, idx in enumerate(FIXED_INDICES):
        path, z = by_index[idx]
        if str(np.asarray(z["status"]).item()) != "ok":
            raise SystemExit(f"i={idx}: status != ok")
        if str(z["mode"].item()) != MODE:
            raise SystemExit(f"i={idx}: mode={z['mode']}")
        if int(z["lmax"]) != LMAX or int(z["n_uniform"]) != N_UNIFORM:
            raise SystemExit(f"i={idx}: lmax/n_uniform не те")
        # Поле sparse появилось в numtest после прогона ref_R10; в его
        # артефактах sparse отсутствует, что и означает плотный якобиан.
        if bool(np.asarray(z.get("sparse", False)).item()):
            raise SystemExit(f"i={idx}: sparse=True, а ref_R10 плотный")
        if str(z["bg_sha256"].item()) != BG_SHA256:
            raise SystemExit(f"i={idx}: bg_sha256 не тот")
        if str(z["grid_sha256"].item()) != GRID_SHA256:
            raise SystemExit(f"i={idx}: grid_sha256 не тот")
        for key, val in EXPECTED.items():
            got = z[key].item()
            if isinstance(val, float):
                if not np.isclose(float(got), val, rtol=0.0, atol=0.0):
                    raise SystemExit(f"i={idx}: {key}={got!r} != {val!r}")
            elif str(got) != val:
                raise SystemExit(f"i={idx}: {key}={got!r} != {val!r}")
        th[j] = z["th"]
        eh[j] = z["eh"]
        ph[j] = z["ph"]
        k_mpc[j] = float(z["k_mpc"])
        nfev_tc[j] = int(z["nfev_tc"])
        nfev_full[j] = int(z["nfev_full"])
        seconds[j] = float(z["seconds"])
        if not (np.all(np.isfinite(th[j])) and np.all(np.isfinite(eh[j]))
                and np.all(np.isfinite(ph[j]))):
            raise SystemExit(f"i={idx}: non-finite в эталоне")
        source_paths.append(str(path))
        source_sha.append(sha256_file(path))
        source_md5.append(md5_file(path))

    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    with tmp.open("wb") as stream:
        np.savez(
            stream,
            indices=np.array(FIXED_INDICES, dtype=np.int64),
            k_mpc=k_mpc,
            lmax=np.array(LMAX),
            n_uniform=np.array(N_UNIFORM),
            th=th, eh=eh, ph=ph,
            nfev_tc=nfev_tc, nfev_full=nfev_full, seconds=seconds,
            mode=np.array(MODE),
            bg_sha256=np.array(BG_SHA256),
            grid_sha256=np.array(GRID_SHA256),
            tc_method=np.array(EXPECTED["tc_method"]),
            rtol1=np.array(EXPECTED["rtol1"]),
            atol1=np.array(EXPECTED["atol1"]),
            full_method=np.array(EXPECTED["full_method"]),
            full_rtol=np.array(EXPECTED["full_rtol"]),
            full_atol=np.array(EXPECTED["full_atol"]),
            source_sha256=np.array(source_sha),
            source_md5=np.array(source_md5),
        )
        stream.flush()
        import os
        os.fsync(stream.fileno())
    tmp.replace(out)

    doc = dict(
        description="Замороженный 20-точечный эталон сходимости ref_R10 "
                    "(третий раунд cmb-numtest, 16.12.2026 до выбора режима)",
        mode=MODE,
        indices=list(FIXED_INDICES),
        lmax=LMAX,
        n_uniform=N_UNIFORM,
        bg_sha256=BG_SHA256,
        grid_sha256=GRID_SHA256,
        **EXPECTED,
        file=out.name,
        size_bytes=out.stat().st_size,
        sha256=sha256_file(out),
        md5=md5_file(out),
        source_files=[
            dict(path=p, sha256=s, md5=m)
            for p, s, m in zip(source_paths, source_sha, source_md5)
        ],
    )
    manifest.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    print(f"собрано {out}: {out.stat().st_size} Б")
    print(f"sha256 {doc['sha256']}")
    print(f"md5    {doc['md5']}")
    print(f"json   {manifest}: sha256 {sha256_file(manifest)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
