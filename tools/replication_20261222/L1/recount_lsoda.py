"""Recompute the IC-L verdict independently of the evolution and reporting code.

Run from the root of the extracted IC1 + IC-L packages. No evolution is run.
The optional --csv identifies every individual check exceeding its limit.
"""
import argparse
import csv
import hashlib
from itertools import combinations
import json
import math
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline, make_interp_spline

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'Linux/Отчёты-расчётов'
SEEDS = {'a7': 1e-7, 'a6': 1e-6, 'a5': 1e-5}
TOL = {'std': [1e-10, 1e-14], 'tight': [1e-11, 1e-15], 'extra': [1e-12, 1e-16]}
LIMIT = {'constraint': 1e-6, 'seed_share': 1, 'transport_share': 1,
         'variation_share': 1, 'state': 1e-5, 'field': 1e-3}
FINAL = 1 / 20001
PROTOCOL = 'c9fc321bc58277e5e6706a9969563ec4b6aa7ba51b536efdfa6aa2b3dc765f84'
SOURCE = 'bf22c4510307885e50702d0d010d7fec827a55b0930cacc6037332305e4935c4'
BACKGROUNDS = ('000', '006')
MODES = {'main': [0,1,2,4,7,10,16,25,38,57,87,131,197,296,445,668,1004,1509,2266],
         'tail': [0,1,2,5,10,20,38,70]}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def close(x, y, label, abs_tol=0.):
    require(math.isfinite(x) and math.isfinite(y) and
            math.isclose(x, y, rel_tol=5e-13, abs_tol=abs_tol), label)


def background(dc, early):
    suffix = '_early_20261222' if early else ''
    file = ROOT / f'Linux/Данные-КМВ/cmb_bg_family_m09_dc{dc}_ai1e8{suffix}.npz'
    with np.load(file, allow_pickle=False) as data:
        n = np.log(data['a'])
        require(n[-2] > math.log(FINAL), 'outside the quintic branch')
        bh = {q: make_interp_spline(n, data[q], k=5) for q in ('H_conf', 'rho_c', 'x')}
        bh['dV'] = CubicSpline(n, data['dV'])
        bh.update({q: float(data[q]) for q in ('Ob', 'Og', 'Onu', 'dc')})
    return bh


def constraint(state, bg, k, epoch):
    """Rebuild the signed constraint and field scale from raw scalar components."""
    require(epoch == state['a'], 'epoch')
    n = math.log(epoch)
    h = float(bg['H_conf'](n))
    e2 = (h / epoch)**2
    r = k / h
    x = float(bg['x'](n)) * math.sqrt(6)
    c = float(bg['rho_c'](n)) / e2
    dv = float(bg['dV'](n)) / e2
    g, nu = [3 * bg[q] / (epoch**4 * e2) for q in ('Og', 'Onu')]
    b = 3 * bg['Ob'] / (epoch**3 * e2)
    xp = ((4*(g + nu)/3 + b + c + x*x)/2 - 3)*x - dv - c*bg['dc']
    close(state['scale'], max(abs(x), abs(xp), abs(dv), abs(c*bg['dc']), 1e-9), 'scale')
    dg, qg, dc, vc, dn, qn, pr = state['vec'][:7]
    field, velocity, phi, psi, wg, wn, wc, shear = state['vec'][-8:]
    for value, expected in zip((shear, psi, wg, wn, wc),
                               (pr/(r*r), phi-nu*pr/(r*r), .75*qg/r, .75*qn/r, vc/r)):
        close(value, expected, 'derived component', 1e-14)
    parts = (2*r*r*phi, g*dg, nu*dn, b*.75*dg, c*dc, x*velocity, -x*x*psi,
             dv*field, 3*g*qg/r, 3*nu*qn/r, 3*b*.75*qg/r, 3*c*vc/r, 3*x*field)
    norm = 1 + math.fsum(map(abs, parts))
    close(state['norm'], norm, 'norm')
    # Allow cancellation at the last few ulps when BLAS or architecture changes.
    close(state['lhs'], math.fsum(parts), 'signed constraint', norm * 2e-14)
    close(state['ham'], abs(state['lhs'])/norm, 'normalised constraint', 1e-18)


def distances(a, b, saved, ell):
    names = ['Dg','qg','Dc','vc','Dr','qr','Pr'] + [f'F{i}' for i in range(3,ell+1)]
    names += ['chi','chip','Phi','Psi','Wg','Wn','Wc','S']
    u, v = a['vec'], b['vec']
    require(a['a'] == b['a'] == FINAL and len(u) == len(v) == len(names), 'coordinates')
    require(all(map(math.isfinite, u+v)) and min(a['scale'], b['scale']) > 0, 'state')
    err = [abs(x-y)/max(abs(x),abs(y),1.) for x,y in zip(u,v)]
    i = err.index(max(err))
    absolute = max(abs(u[j]-v[j]) for j in (-8,-7))
    field = absolute/min(a['scale'], b['scale'])
    require(names[i] == saved['component'] and saved['values'] == [u[i], v[i]], 'component')
    for key, x in [('d',err[i]), ('field_abs',absolute), ('field',field)]:
        close(x, saved[key], key)
    return err[i], field


def crossing(run, seed, bg, k, start, gain):
    t = np.asarray(run['trace'], float)
    require(t.shape == (run['steps']+1, 5) and np.isfinite(t).all(), 'trace')
    n, B, S, G, reduced = t.T
    require(np.all(np.diff(n)>0) and np.all(S>=1) and np.all(G>0), 'trace ordering')
    close(n[0], math.log(start), 'first node')
    close(n[-1], math.log(FINAL), 'last node')
    final = run['endpoint']
    for pos, ref, date in [(0, seed, start), (-1, final, FINAL)]:
        constraint(ref, bg, k, date)
        require(B[pos] == ref['lhs'] and S[pos] == ref['norm'], 'trace endpoint')
    h = bg['H_conf'](n)
    expected = np.exp(n[0]-n) * np.square(h[0]/h)
    require(np.allclose(G, expected, rtol=2e-13, atol=0) and
            np.array_equal(reduced, B/G), 'gain or B/G')
    close(G[-1], gain, 'B1 gain')
    close(run['gain'], gain, 'recorded gain')
    b = 5e-7/gain
    residual = float(reduced[-1]-B[0])
    variation = math.fsum(abs(np.diff(reduced)))
    require(variation + 1e-25 >= abs(residual), 'variation')
    values = dict(seed_share=abs(float(B[0]))/b, transport_share=abs(residual)/b,
                  variation_share=variation/b)
    for name,value in dict(values, B0=B[0], R_in=residual, variation=variation,
                           allowance=b, peak=max(abs(B)/S)).items():
        close(value, run[name], name)
    values['constraint'] = abs(float(B[-1]))/float(S[-1])
    return values


def audit(path):
    data = read(path)
    require(data['status']=='complete' and data['experiment']=='IC-L' and
            data['completed']==data['expected']==486 and data['expected_waves']==54 and
            data['dates']==SEEDS and data['levels']==TOL and data['limits']==LIMIT and
            data['method']=='LSODA' and data['tc']==FINAL and data['margin']==.1,
            'protocol settings')
    text = REPORT / 'prereg_IC_L_20261222.md'
    require(digest(text) == data['protocol'] == PROTOCOL and data['source']==SOURCE,
            'experiment identity')
    manifest = (REPORT / 'IC1_inputs_20261222.sha256').read_text(encoding='utf-8').splitlines()
    require(len(manifest)==12 and set(data['files'])=={'L1/harness.json','third/ic1b.json',
                                                        'B2b/b2b.json'}, 'inputs')
    for line in manifest:
        value, name = line.split('  ',1)
        require(digest(ROOT/name)==value, name)
    for name,value in {**data['files'],'L1/lsoda_tc.py':data['code']}.items():
        require(value in text.read_text(encoding='utf-8') and digest(ROOT/name)==value, name)
    require(read(ROOT/'L1/harness.json')['summary']=='6/6', 'preflight')
    first = read(ROOT/'third/ic1b.json')
    ref = read(ROOT/'B2b/b2b.json')
    require(first['decision']==ref['decision']=='PASS', 'IC1b & B2b')
    forecasts = read(REPORT/'B1_forecast_20261222.json')['backgrounds']
    tables = {(dc,early):background(dc,early) for dc in BACKGROUNDS for early in (0,1)}
    gains = {(dc,r['first']['a']):r['gain'] for dc in BACKGROUNDS
             for r in forecasts[dc] if r['last']['a']==FINAL}
    expected = [f'{dc}/{g}/{i}' for dc in BACKGROUNDS for g,idx in MODES.items() for i in idx]
    require([w['id'] for w in data['rows']]==expected, '54 distinct modes')
    direct = [r for dc in BACKGROUNDS for r in first['groups'][dc]['rows']]
    rejected = []
    detail = {}
    deltas = {}
    paths = []
    for row, ic, other in zip(data['rows'], direct, ref['rows'], strict=True):
        wave = row['id']
        dc = wave.split('/')[0]
        ell = row['lmax']
        require(wave==f"{dc}/{ic['kind']}/{ic['index']}"==
                f"{other['dc']}/{other['kind']}/{other['index']}" and
                row['k_mpc']==ic['k_mpc']==other['k_mpc'] and
                ell==ic['lmax']==other['lmax'], 'same mode and hierarchy')
        require(set(row['runs']) == set(row['pairs']) == set(row['tests']) == set(TOL)
                and len(row['changes']) == 9, 'settings and pairs')
        for level in TOL:
            require(len(row['pairs'][level]) == 6, 'six pairs of states')
            runs = row['runs'][level]
            require(set(runs)==set(SEEDS), 'three starts')
            values = {key:[] for key in LIMIT}
            points = {}
            for name,a in SEEDS.items():
                run = runs[name]
                require(run['level']==level, level)
                paths.append((wave, level, name, run))
                test = crossing(run, ic['starts'][name]['direct'], tables[dc,name=='a7'],
                                ic['k'], a, gains[dc,a])
                for key,score in test.items():
                    values[key].append((score,name))
                points[name] = run['endpoint']
                d,field = distances(points[name], ic['switches'][name],run['same_start'],ell)
                values['state'].append((d,name+'_DOP853'))
                values['field'].append((field,name+'_DOP853'))
            points['from_5e8'] = other['tracks']['2']['endpoint']
            for i,j in combinations(points,2):
                pair = i+'_'+j
                d,field = distances(points[i],points[j],row['pairs'][level][pair],ell)
                values['state'].append((d,pair))
                values['field'].append((field,pair))
            for key, checks in values.items():
                close(max(checks)[0],row['tests'][level][key],key)
                for score, label in checks:
                    detail.setdefault((level,key),[]).append((score,wave,label))
                    if score > LIMIT[key]:
                        rejected.append((wave,row['k_mpc'],level,key,label,score,LIMIT[key]))
        for i,j in combinations(TOL,2):
            pair = i+'_'+j
            for name,a in SEEDS.items():
                saved = row['changes'][pair+'_'+name]
                u,v = [row['runs'][m][name]['endpoint'] for m in (i,j)]
                d,field = distances(u,v,saved,ell)
                gain = gains[dc,a]
                share = abs(u['lhs']-v['lhs'])/gain/(5e-7/gain)
                close(share,saved['share'],'pair margin')
                for key,score,lim in [('share',share,.1),('d',d,1e-5),('field',field,1e-3)]:
                    deltas.setdefault((pair,key),[]).append((score,wave,name))
                    if score>lim:
                        rejected.append((wave,row['k_mpc'],pair,key,name,score,lim))
    result = {}
    for (level,key), checks in detail.items():
        stats = data['summary'][level]['metrics'][key]
        high, wave, label = max(checks)
        close(high,stats['maximum'],key)
        failures = [(w,l) for x,w,l in checks if x>LIMIT[key]]
        require(stats['limit']==LIMIT[key] and stats['worst']==wave and
                stats['over_waves']==len({w for w,l in failures}), level+' '+key)
        result.setdefault(level,{})[key]=dict(worst=wave+'/'+label, maximum=high,
                                               checked=len(checks), over=len(failures))
    for (pair,key), checks in deltas.items():
        stats = data['differences'][pair][key]
        high, wave, label = max(checks,key=lambda r:r[0])
        close(high,stats['maximum'],key)
        limit = {'d':1e-5,'field':1e-3,'share':.1}[key]
        require(stats['limit']==limit and stats['worst']==wave+'/'+label and
                stats['over']==sum(x>limit for x,_,_ in checks),pair+' '+key)
    for level in TOL:
        runs = [r for _,lev,_,r in paths if lev==level]
        totals = data['summary'][level]['totals']
        for key in ['steps','nfev','nlu','njev','solver_seconds']:
            close(sum(t[key] for t in runs),totals[key],level+' '+key)
        require(len(runs)==162 and sum(t['nlu']>0 for t in runs)==totals['traces_nlu_positive']
                and (not any(row[2]==level for row in rejected))==data['summary'][level]['passed'],
                'count or verdict '+level)
        for k,m in [('over_V','variation_share'),('over_R','transport_share'),('over_h','constraint')]:
            require(totals[k]==result[level][m]['over'],k)
    verdict = 'FAIL / STOP' if rejected else 'PASS'
    require(verdict==data['decision'], 'joint decision')
    summary = dict(verdict=verdict, sha256=digest(path), paths=len(paths),
                   steps=sum(t['steps'] for _,_,_,t in paths), metrics=result,
                   comparisons=sum(map(len,deltas.values()))//3, violations=len(rejected))
    return summary, rejected


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=ROOT/'L1/l1.json')
    parser.add_argument('--csv',type=Path,help='write individual exceedances to a new file')
    options = parser.parse_args()
    summary, failures = audit(options.input)
    if options.csv:
        with options.csv.open('x',encoding='utf-8',newline='') as f:
            writer = csv.writer(f,lineterminator='\n')
            writer.writerow(('mode','k_mpc','level_or_pair','metric','case','value','limit'))
            writer.writerows(failures)
    print(json.dumps(summary,indent=2,allow_nan=False))
