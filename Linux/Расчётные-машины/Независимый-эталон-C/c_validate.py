"""Reproducible gates for C. No family solver imports. See amendment_C0_20261222.md."""
import hashlib
import io
import json
from pathlib import Path
import numpy as np
from c_linear_sync import CBg
from c_project_pp import integrate_cl_pp

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "Данные-КМВ"
OPT = HERE.parent / "Оптимизация"
FROZEN = {
    "000": "5fb6e479efebb3a3dfca5e016678da1651148f14c49b4a2cb1541a67460ceb12",
    "006": "cc0646e575cfff485dbe1cd51ecd9fa1d914ed64721662aafdda3f05e3b02cf1",
}
EARLY = {
    "000": "54a57a3d67182e25c3ac73ce5006e7cf0a24737cfbbe20776ed84827a0cf8487",
    "006": "226130243cdae1c277c9b73b270829cffaa9a46808c4b28eab7850e2600d8b92",
}
CAMB_JSON = "c8d69e1967a5d826fb8f15f1eb4f98fd7329ce0de5126a3523da6964dcba5fb4"
GRIDS = {
    "main": ("grid_step1_khybrid_lowk_k03_2267.npy",
             "581b22d5d6c563b253218fb1e99cb9675311447aa059e7f052d0f60ff67e7fc3"),
    "tail": ("grid_step1_planck_tail_k03_k26_dln003.npy",
             "9d381fbc22c4a5084337a4f96ee8a23b0b9d86ac438eacd2186dac034e4ecbea"),
}


def checked(path, expected):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != expected:
            raise ValueError(f"{path}: SHA-256 mismatch")
    return path


def grid(kind):
    name, sha = GRIDS[kind]
    return np.load(checked(OPT / name, sha))


def unpack_early(dc):
    """Rebuild the exact ARM table in memory, including eta and the seam."""
    patch = checked(DATA / "c0_early_nodes_20261222.npz",
                    "b2d5d523b8550bfcc92c86c4bfcc21d899429df44598d2821d21683a8902a64f")
    original = load_bg(dc).d
    with np.load(patch) as z:
        for name, old in original.items():
            if old.ndim:
                prefix = z[dc + "_" + name]
                original[name] = np.r_[prefix, old[len(prefix)-512:]]
    stream = io.BytesIO()
    np.savez(stream, **original)
    if hashlib.sha256(stream.getbuffer()).hexdigest() != EARLY[dc]:
        raise ValueError("early table reconstruction failed")
    stream.seek(0)
    return stream


def load_bg(dc, early=False):
    suffix = "_early_20261222" if early else ""
    file = DATA / f"cmb_bg_family_m09_dc{dc}_ai1e8{suffix}.npz"
    if early and not file.exists():
        return CBg(unpack_early(dc))
    return CBg(checked(file, (EARLY if early else FROZEN)[dc]))


def limits(values, keys):
    for key in keys:
        bound = 1e-8 if key == "rho_c_ratio_err" else 1e-4
        if not (0 <= values[key] <= bound):
            raise ValueError(f"{key}={values[key]} outside [0,{bound}]")


def background():
    ref = checked(DATA / "camb_linear_ref_dc000_l2508_20261217.json", CAMB_JSON)
    result = {}
    for dc in FROZEN:
        base, extended = load_bg(dc), load_bg(dc, True)
        reference = (json.loads(ref.read_text())["derived"] if dc == "000" else
                     {k: float(base.d[k]) for k in ("zstar", "rstar", "rdrag")})
        if not np.array_equal(base.a, extended.a[512:]):
            raise ValueError("background nodes changed")
        for a in (1e-5, 1e-6):
            base.check_start(a)
        extended.check_start(1e-7)
        metrics = {}
        for label, b in (("base", base), ("early", extended)):
            m = b.background_checks(reference)
            if not m["finite"]:
                raise ValueError("nonfinite background")
            limits(m, ["H_conf_balance_rel", "V_identity_rel", "dV_identity_rel",
                       "eta_integral_rel_err", "zstar_rel_err", "rstar_rel_err",
                       "rdrag_rel_err", "chi_star_rel_err"])
            if dc == "000":
                limits(m, ["rho_c_ratio_err"])
            metrics[label] = m
        overlap = {}
        for key in ("H_conf", "rho_c", "opacity", "x", "u"):
            old, new = base.d[key], extended.d[key][512:]
            diff = (new - old) if key in ("x", "u") else (new / old - 1)
            overlap[key] = float(np.max(np.abs(diff)))
        for key in ("zstar", "rstar", "rdrag"):
            overlap[key] = abs(getattr(extended, key) / getattr(base, key) - 1)
        overlap["chi_star"] = abs(extended.chi_star() / base.chi_star() - 1)
        limits(overlap, overlap)
        metrics["overlap"] = overlap
        metrics["start"] = {"a": 1e-7, "eta": float(extended.eta(np.log(1e-7)))}
        result[dc] = metrics
    return result


INDEX = {"main": [0,1,2,4,7,10,16,25,38,57,87,131,197,296,445,668,1004,1509,2266],
         "tail": [0,1,2,5,10,20,38,70]}
STARTS = (5, 6, 7)
CHECK_L = np.array([2,10,50,100,200,500,1000,1500,2000,2500])


def cases():
    # Distribute the longest tail solves first. The stride is fixed at 16.
    return [(dc, kind, i, start)
            for kind in ("tail", "main") for i in reversed(INDEX[kind])
            for start in STARTS for dc in FROZEN]


def row_id(case):
    dc, kind, i, start = case
    return f"dc{dc}-{kind}-{i:04d}-a{start}"


def fingerprint():
    return hashlib.sha256(b"".join((HERE / name).read_bytes() for name in
        ("c_linear_sync.py", "c_project_pp.py", "c_run.py", "c_validate.py"))).hexdigest()


def read_row(path, case, identity):
    dc, kind, i, start = case
    with np.load(path) as z:
        if str(z["code"]) != identity:
            raise ValueError(f"{path}: code changed")
        meta = json.loads(str(z["meta"]))
        if (tuple(meta["case"]) != case or meta["grid"] != GRIDS[kind][1]
                or meta["bg"] != (EARLY if start == 7 else FROZEN)[dc]
                or meta["k_mpc"] != grid(kind)[i]):
            raise ValueError(f"{path}: metadata changed")
        ph, direct, limber = z["PH"], z["direct"], z["limber"]
        if (ph.shape != (2507,) or not ph.any() or limber.shape != (5,)
                or direct.shape != ((len(CHECK_L) if start == 6 else 0),)
                or not all(np.isfinite(v).all() for v in [ph, direct, limber])):
            raise ValueError(f"{path}: malformed transfers")
    meta["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    return ph, direct, meta


def bands(pp):
    # Last bins include 2000 and 2500. First bin in D2 starts at 2001.
    starts = np.array([2, *range(50, 2000, 50), 2001, *range(2050, 2500, 50)])
    sums = np.add.reduceat(pp[:2499], starts-2)
    if np.any(sums <= 0) or not np.isfinite(sums).all():
        raise ValueError("invalid band power")
    return starts, sums


def validate_start(folder):
    from itertools import combinations
    results = {"code": fingerprint(), "background": background(), "tests": {},
               "other_C0_tests": "NOT_TESTED", "C1": "NOT_TESTED", "C2": "NOT_TESTED"}
    expected = cases()
    rows = {}
    direct = []
    for shard in range(16):
        status = json.loads((folder / f"shard-{shard:02d}.json").read_text())
        plan = expected[shard::16]
        if (status["status"] != "complete" or status["shard"] != shard
                or status["configuration"] != results["code"]
                or status["expected_points"] != len(plan)
                or status["completed_points"] != len(plan) or len(status["rows"]) != len(plan)):
            raise ValueError(f"incomplete or mismatched shard {shard}")
        for case in plan:
            name = row_id(case) + ".npz"
            ph, truth, meta = read_row(folder/name, case, results["code"])
            if meta != status["rows"][name]:
                raise ValueError(f"unverified {name}")
            rows[case] = ph
            if truth.size:
                for L, value in zip(CHECK_L, truth):
                    got = ph[L-2]
                    error = abs(float((got-value)/value)) if value else None
                    direct.append(dict(row=name, L=int(L), error=error,
                                       ok=bool(error <= 1e-8 if value else got == 0)))
    results["direct"] = direct
    ok = all(r["ok"] for r in direct)
    ks = {g: grid(g)[idx] for g, idx in INDEX.items()}
    for dc in FROZEN:
        by_start = {}
        for start in STARTS:
            transfer = {g: np.stack([rows[dc, g, i, start] for i in idx])
                        for g, idx in INDEX.items()}
            pp = integrate_cl_pp(ks["main"], transfer["main"], 2508,
                                 tail_ks=ks["tail"], tail_PH=transfer["tail"])
            low, by_start[start] = bands(pp)
        for i, j in combinations(STARTS, 2):
            a, b = by_start[i], by_start[j]
            err = abs(a-b) / np.minimum(a,b)
            results["tests"][f"{dc}-a{i}-a{j}"] = dict(
                max_relative=float(err.max()), worst_band_start=int(low[err.argmax()]),
                failed=low[err > 0.002].tolist(), relative=err.tolist())
            ok = ok and bool(err.max() <= 0.002)
    results["start_gate"] = "PASS" if ok else "FAIL"
    results["C0"] = "OPEN" if ok else "STOP"
    return results


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["background", "start"])
    parser.add_argument("--rows", type=Path)
    args = parser.parse_args()
    if args.stage == "start" and args.rows is None:
        parser.error("--rows required")
    result = background() if args.stage == "background" else validate_start(args.rows)
    print(json.dumps(result, allow_nan=False, indent=2))
    if result.get("C0") == "STOP":
        raise SystemExit(2)
