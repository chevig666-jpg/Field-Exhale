"""Post hoc reproduction of the IC-L endpoint failures without dense output.

Only the previously failing endpoints are reproduced. The verdict stays frozen.
Requires the extracted IC1 and IC-L files. No projections or late evolution.
"""
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / 'Linux/Расчётные-машины/Независимый-эталон-C'))
import c_linear_sync as orig
import c_validate
from c_initial_check import verify_files, measure


def reproduce():
    verify_files()
    path = ROOT/'L1/l1.json'
    with path.open('rb') as stream:
        if hashlib.file_digest(stream, 'sha256').hexdigest() != 'f7b75c32964857d0bbcc39638f0a626dcf675ab1f32b2447d68932824ee2350e':
            raise ValueError('unexpected IC-L result')
    data = json.loads(path.read_text())
    first = json.loads((ROOT/'third/ic1b.json').read_text())
    direct = {f"{dc}/{r['kind']}/{r['index']}": r
              for dc,g in first['groups'].items() for r in g['rows']}
    tables = {dc:c_validate.load_bg(dc, True) for dc in ('000','006')}
    rows = []
    for wave in data['rows']:
        ident = wave['id']
        ic = direct[ident]
        b = tables[ident.split('/')[0]]
        layout = orig.LayoutTC(ic['lmax'])
        for level,(rtol,atol) in data['levels'].items():
            for seed,run in wave['runs'][level].items():
                target = run['endpoint']
                if target['ham'] <= 1e-6:
                    continue
                a = data['dates'][seed]
                if a != 1e-7:
                    raise ValueError('unexpected start date')
                N0,Ntc = math.log(a),math.log(orig.A_TC)
                N = np.unique(np.r_[orig.make_grid(a_start=a),b.N[b.rec_index],0.])
                grid = np.unique(np.concatenate(([N0], N[(N>N0)&(N<Ntc)], [Ntc])))
                y = np.array(ic['starts'][seed]['direct']['vec'][:-5],float)
                trial = solve_ivp(orig.rhs_tc,(N0,Ntc),y,method='LSODA',
                                  rtol=rtol,atol=atol,t_eval=grid,args=(ic['k'],b,layout))
                if not trial.success or trial.sol is not None or not np.array_equal(grid,trial.t):
                    raise RuntimeError(ident)
                endpoint = measure(trial.y[:,-1],ic['k'],b,layout,orig.A_TC)
                delta = float(np.max(np.abs(np.array(endpoint['vec'])-target['vec'])))
                rows.append(dict(mode=ident,level=level,seed=seed,
                                 vector_max_abs_delta=delta,endpoint_equal=endpoint==target,
                                 ham=endpoint['ham'],over=endpoint['ham']>1e-6,
                                 counters_equal=all(getattr(trial,k)==run[k]
                                                    for k in ('nfev','njev','nlu'))))
    if len(rows)!=35:
        raise ValueError('expected 22 + 9 + 4 archived failures')
    result = dict(post_hoc=True,dense_output=False,repeated=len(rows),rows=rows,
                  endpoint_equal=sum(r['endpoint_equal'] for r in rows),
                  counters_equal=sum(r['counters_equal'] for r in rows),
                  still_over=sum(r['over'] for r in rows))
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if all(r['over'] for r in rows) else 2


if __name__ == '__main__':
    sys.exit(reproduce())
