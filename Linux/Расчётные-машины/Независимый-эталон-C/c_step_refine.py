"""B2b. Refine the original DOP853 mesh, including rejected-step bookkeeping.

Use the 54 frozen IC1b transfer seeds. The signed defect is transported
to a common input epoch. No change to physical initial data, RHS or C0.
"""
import argparse
from datetime import datetime, timezone
from itertools import combinations
import json
import math
from pathlib import Path
from time import monotonic

import numpy as np
from scipy.integrate import DOP853

from c_linear_sync import A_TC, LayoutTC, rhs_tc
from c_initial_check import (DATES, Epoch, compare, gate, measure, save, sha, short_seed,
                             verify_files)
from c_constraint_transport import budget

ARCHIVE='06bfaa150b8e797bbc15fd4347c38dc1be61200b9c94b0bf5422a543900b8dd7'
HASHES={'c_initial_check.py':'11b57f31cd0dc473e7c1920274217490364234e5d2f7b3dacb60326f4266395a',
        'c_initial_series.py':'04a8c428cedee9f9c47b64b2a9107d25663c534d8f34a2001f69c7c15393ebc6',
        'c_constraint_transport.py':'990f8723231aa6417892e357b7bccbe1b833989d9da14317371b4076f9108c8b'}
A0=5e-8
TAU=1e-6
REFINEMENT=(1,2,4,8)
ORIGINAL=(1,2,4)
REFINED=(2,4,8)
THRESHOLDS={'replay':1e-12,'seed_share':1.,'transport_share':1.,'variation_share':1.,
            'delta_share':.1,'state':1e-5,'field':1e-3,'endpoint':TAU}


def adaptive(fun,y,k,b,L):
    """Same controller, tolerances and nodes as the original transfer, no t_eval."""
    t0,t1=math.log(A0),math.log(A_TC)
    r=min(1.,k/float(b.Hc(t0)))
    s=np.ones(L.size)
    s[[L.qg,L.qr,L.vc]]=r
    s[L.Pr:L.chi]=r**2
    s[[L.chi,L.chip]]=min(1.,Epoch.read(b,A0).field_scale)
    ode=DOP853(fun,t0,y,t1,rtol=1e-11,atol=1e-14*s)
    nodes=[t0]
    states=[y]
    while ode.status=='running':
        msg=ode.step()
        if ode.status=='failed':
            raise ValueError(msg)
        nodes.append(float(ode.t))
        states.append(ode.y.copy())
    if nodes[-1]!=t1 or (ode.nfev-2)%12:
        raise ValueError('incomplete adaptive mesh')
    return nodes,states,dict(steps=len(nodes)-1,rejected=(ode.nfev-2)//12-(len(nodes)-1),
                            nfev=ode.nfev)


def subdivide(fun,y,mesh,factor):
    """Same order-8 DOP853 update on each exact dyadic subinterval.

    No adaptive step may grow back to its previous size. The endpoint
    derivative is the initial derivative for the next step.
    """
    t=mesh[0]
    nodes,states=[t],[y]
    A,B,C=DOP853.A,DOP853.B,DOP853.C
    stages=np.empty((len(B),len(y)))
    f=fun(t,y)
    max_rounding=0.
    for left,right in zip(mesh,mesh[1:]):
        if t!=left:
            raise ValueError('mesh drift')
        step=(right-left)/factor
        for j in range(1,factor+1):
            end=right if j==factor else left+j*step
            h=end-t
            if h<=0:
                raise ValueError('unresolved subinterval')
            max_rounding=max(max_rounding,abs(h-step))
            stages[0]=f
            for i in range(1,len(B)):
                dy=np.dot(stages[:i].T,A[i,:i])*h
                stages[i]=fun(t+C[i]*h,y+dy)
            y=y+h*np.dot(stages.T,B)
            t=end
            f=fun(t,y)
            nodes.append(t)
            states.append(y)
    if nodes[::factor]!=mesh or max_rounding>1e-13:
        raise ValueError('subdivision check failed')
    return nodes,states,dict(steps=len(nodes)-1,max_step_roundoff=max_rounding,
                             nfev=1+len(B)*(len(nodes)-1))


def diagnostics(nodes,states,meta,k,b,L,G):
    """B/G at consecutive accepted endpoints. S is the admission norm at each node."""
    H0=float(b.Hc(nodes[0]))
    trace=[]
    for j,(N,y) in enumerate(zip(nodes,states,strict=True)):
        a=A0 if j==0 else A_TC if j+1==len(nodes) else math.exp(N)
        z=measure(y,k,b,L,a)
        gain=(A0/a)*(H0/float(b.Hc(math.log(a))))**2
        trace.append([N,z['lhs'],z['norm'],gain,z['lhs']/gain])
    if trace[0][3]!=1. or trace[-1][3]!=G:
        raise ValueError('inconsistent endpoints')
    diffs=[v[4]-u[4] for u,v in zip(trace,trace[1:])]
    R_in=trace[-1][4]-trace[0][4]
    variation=math.fsum(map(abs,diffs))
    allowance=TAU/(2*G)
    if not abs(R_in-math.fsum(diffs))<=1e-21+1e-12*variation:
        raise ValueError('telescoping invariant failed')
    return dict(**meta,trace=trace,endpoint=z,R_in=R_in,variation=variation,
                transport_share=abs(R_in)/allowance,variation_share=variation/allowance,
                transfer_normalized=G*abs(R_in)/z['norm'],max_step=max(np.diff(nodes)),
                peak_h=max(abs(v[1])/v[2] for v in trace))


def one(dc,r,b,plan):
    L=LayoutTC(r['lmax'])
    k=r['k']
    y=np.array(r['seed']['vec'][:-5],dtype=float)
    if y.tobytes()!=short_seed(k,b,L).tobytes() or not np.isfinite(y).all():
        raise ValueError('seed differs from IC1b')
    G=plan['gain']
    allowance=plan['raw_sufficient']
    def fun(t,y):
        return rhs_tc(t,y,k,b,L)
    mesh,start,meta=adaptive(fun,y,k,b,L)
    tracks={}
    for factor in REFINEMENT:
        args=(mesh,start,meta) if factor==1 else subdivide(fun,y,mesh,factor)
        track=diagnostics(*args,k,b,L,G)
        if track['steps']!=factor*(len(mesh)-1):
            raise ValueError('missed interval')
        tracks[str(factor)]=track
    # The original solve_ivp also evaluated dense output at the four targets.
    dense_steps=len(set(np.searchsorted(mesh,list(map(math.log,DATES+(A_TC,))))))
    if meta['nfev']+3*dense_steps!=r['nfev']['transfer']:
        raise ValueError('controller does not match IC1b')
    replay=compare(tracks['1']['endpoint'],r['switches']['transfer'],L)
    pairs={}
    for i,j in combinations(tracks,2):
        a,b1=tracks[i]['endpoint'],tracks[j]['endpoint']
        delta=abs(a['lhs']-b1['lhs'])/G
        pairs[i+'-'+j]=dict(**compare(a,b1,L),delta_in=delta,delta_share=delta/allowance,
               normalized_change=abs(a['lhs']/a['norm']-b1['lhs']/b1['norm']))
    def selected(factors):
        active=[tracks[str(i)] for i in factors]
        comparisons=[pairs[f'{i}-{j}'] for i,j in combinations(factors,2)]
        tests=dict(replay=replay['d'],seed_share=abs(r['seed']['lhs'])/allowance,
               transport_share=max(t['transport_share'] for t in active),
               variation_share=max(t['variation_share'] for t in active),
               delta_share=max(t['delta_share'] for t in comparisons),
               state=max(t['d'] for t in comparisons),field=max(t['field'] for t in comparisons),
               endpoint=max(t['endpoint']['ham'] for t in active))
        failed=[name for name,lim in THRESHOLDS.items() if not 0<=tests[name]<=lim]
        return tests,failed
    old_tests,old_failed=selected(ORIGINAL)
    tests,failed=selected(REFINED)
    return dict(original_mesh=dict(tests=old_tests,failed=old_failed),dc=dc,kind=r['kind'],index=r['index'],k_mpc=r['k_mpc'],lmax=L.lmax,
                gain=G,allowance=allowance,B0=r['seed']['lhs'],tracks=tracks,
                replay=replay,pairs=pairs,tests=tests,failed=failed)


def run(path,archive,protocol,harness,failure):
    if sha(failure)!='b8a2a707ccfea5672288f6b4f237ac7d158c83604f9e77b9f43e75d4d00dfe6c':
        raise ValueError('B2 refusal record changed')
    prior=json.loads(failure.read_text(encoding='utf-8'))['rows'][0]
    verify_files()
    code=sha(Path(__file__))
    if code not in protocol.read_text(encoding='utf-8') or sha(archive)!=ARCHIVE:
        raise ValueError('B2b code or IC1b mismatch')
    for name,digest in HASHES.items():
        if sha(Path(__file__).with_name(name))!=digest:
            raise ValueError('upstream program changed')
    ic=json.loads(archive.read_text(encoding='utf-8'))
    if (ic['status']!='complete' or ic['decision']!='PASS' or ic['states']!=162
          or ic['harness_sha256']!=sha(harness)):
        raise ValueError('incomplete IC1b or harness')
    gate.background()
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x') as out:
        out.write('{"status":"partial"}\n')
    start=monotonic()
    report=dict(label='B2b',status='partial',expected=54,completed=0,
                diagnostic_only=ORIGINAL,accepted_meshes=REFINED,previous_stop=sha(failure),
                started=datetime.now(timezone.utc).isoformat(),archive=ARCHIVE,
                code=code,protocol=sha(protocol),harness=sha(harness),source=HASHES,
                trace_fields=['N','B','S','G','B_over_G'],a0=A0,a1=A_TC,target=TAU,
                reserve=.5,thresholds=THRESHOLDS,factors=REFINEMENT,rows=[])
    try:
        for dc in ('000','006'):
            b=gate.load_bg(dc,True)
            plan=budget(b,A0,A_TC)
            rows=ic['groups'][dc]['rows']
            if [(r['kind'],r['index']) for r in rows]!=[(g,i) for g,q in gate.INDEX.items() for i in q]:
                raise ValueError('unexpected points')
            for r in rows:
                result=one(dc,r,b,plan)
                if not report['rows']:
                    if (result['original_mesh']['tests']!=prior['tests'] or
                        result['original_mesh']['failed']!=prior['failed'] or
                        any(result['tracks'][k]!=v for k,v in prior['tracks'].items()) or
                        any(result['pairs'][k]!=v for k,v in prior['pairs'].items())):
                        raise ValueError('B2 failure could not be replicated')
                report['rows'].append(result)
                report['completed']+=1
                save(path,report)
                if report['completed']==1:
                    restored=json.loads(path.read_text(encoding='utf-8'))
                    if (restored['status']!='partial' or len(restored['rows'])!=1 or
                        restored['completed']!=1 or restored['rows'][0]['tests']!=result['tests']):
                        raise ValueError('first checkpoint failed')
                    print('First checkpoint read back',flush=True)
                if result['failed']:
                    raise ValueError('B2b failed '+str(result['failed']))
                print(dc,r['kind'],r['index'],report['completed'],round(monotonic()-start,2),flush=True)
        if report['completed']!=report['expected'] or code!=sha(Path(__file__)):
            raise ValueError('incomplete rows or code changed')
        maxima={name:max(r['tests'][name] for r in report['rows']) for name in THRESHOLDS}
        original={key:max(r['original_mesh']['tests'][key] for r in report['rows'])
                  for key in THRESHOLDS}
        counts={key:sum(key in r['original_mesh']['failed'] for r in report['rows'])
                for key in THRESHOLDS}
        report.update(status='complete',decision='PASS',maxima=maxima,
                      original_maxima=original,original_failed_counts=counts,
                      seconds=monotonic()-start,ended=datetime.now(timezone.utc).isoformat())
        save(path,report)
        final=json.loads(path.read_text(encoding='utf-8'))
        if final['maxima']!=maxima or len(final['rows'])!=54:
            raise ValueError('last checkpoint failed')
        print('B2b',report['completed'],maxima,sha(path),original,counts,flush=True)
    except BaseException as ex:
        report.update(status='error',decision='STOP',reason=repr(ex))
        save(path,report)
        raise


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for opt in ('out','ic1b','protocol','harness','failure'):
        p.add_argument('--'+opt,type=Path,required=True)
    args=p.parse_args()
    run(args.out,args.ic1b,args.protocol,args.harness,args.failure)
