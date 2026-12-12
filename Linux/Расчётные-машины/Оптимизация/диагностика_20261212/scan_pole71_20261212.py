"""Scan the pole diagnostic over all 71 crossing rows."""
import json
import sys
import numpy as np

sys.path.insert(0, "/tmp/opencode")
from pole_nature_20261212 import diag_row

out = []
for idx in range(19, 90):
    try:
        d = diag_row(idx)
        # recompute the clean numbers from the saved arrays
        z = np.load(f"/tmp/opencode/pole_idx{idx:03d}.npz")
        N, D, A, Phi = z["N"], z["D"], z["A"], z["Phi"]
        a = np.exp(N)
        C = D * Phi + a * a * A
        scale = np.abs(D * Phi) + np.abs(a * a * A)
        rel = np.abs(C) / np.maximum(scale, 1e-300)
        R = np.abs(A + D * Phi / a ** 2) / (np.abs(A) + np.abs(D * Phi) / a ** 2)
        s = np.sign(D)
        cross = np.where(s[:-1] * s[1:] < 0)[0]
        rec = dict(idx=idx, k_mpc=d["k_mpc"], minD=d["D_min_abs"],
                   Dmax=d["D_max"], relC_max=float(rel.max()),
                   R_max=float(R.max()), n_roots=len(cross))
        if len(cross):
            j = cross[0]
            w = D[j] / (D[j] - D[j + 1])
            Nr = N[j] + w * (N[j + 1] - N[j])
            i = int(np.argmin(np.abs(N - Nr)))
            rec.update(root_N=float(Nr), root_a=float(np.exp(Nr)),
                       gap_dN=float(N[i] - Nr),
                       D_frac_at_grid=float(abs(D[i]) / np.max(np.abs(D))),
                       alg_err=float(a[i] ** 2 * abs(C[i]) / abs(D[i])),
                       Phi=float(Phi[i]))
        out.append(rec)
        print(json.dumps(rec, ensure_ascii=False), flush=True)
    except Exception as exc:
        print(json.dumps(dict(idx=idx, error=repr(exc))), flush=True)

with open("/tmp/opencode/pole_scan71.jsonl", "w") as f:
    for rec in out:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
print("DONE", len(out), flush=True)
