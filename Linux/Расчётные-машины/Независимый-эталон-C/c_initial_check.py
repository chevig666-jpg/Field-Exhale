"""IC1b: local finite-time initial-condition checks. No PH or C_L is computed."""
from __future__ import annotations

import argparse
import hashlib
from itertools import combinations
import json
import math
import os
from pathlib import Path
import platform
import sys
import tempfile
from time import monotonic
from datetime import datetime, timezone

import numpy as np
import scipy
from scipy.integrate import solve_ivp

import c_validate as gate
from c_linear_sync import A_TC, LayoutTC, rhs_tc
from c_initial_series import Epoch, InitialSeries, Z, ORDER

HERE=Path(__file__).resolve().parent
PROJECT=HERE.parents[2]
REPORTS=HERE.parents[1]/'Отчёты-расчётов'
PROTOCOL='54d83296a6cac53a713a3fe0177c98d8c02d7fa94da2e484228c092641428d0c'
AMENDMENT='b454f5e5ca99f986fb9703202598e54815eec1062d5fcfa7f0908e4fe3406d1b'
MANIFEST='83718b8437267cb5a580fdf3303392624f5fa18b9280bbd44bfcb18e26507674'
RETRY='1229cfd8a5449a08d2274fc3082f2fb9dd372810ba5cf046ecb54f1c3bc65699'
DIRECT='04a8c428cedee9f9c47b64b2a9107d25663c534d8f34a2001f69c7c15393ebc6'
SOURCE='bf22c4510307885e50702d0d010d7fec827a55b0930cacc6037332305e4935c4'
DATES=(1.e-7,1.e-6,1.e-5)
LABEL=('a7','a6','a5')
LIMITS={'photon':1e-9, 'radiation':1e-12, 'normalization':1e-12,
        'zero_k':1e-8, 'curvature_min':1e-8,
        'H_rel':1e-9, 'u_rel':1e-9, 'rho_c_rel':1e-9, 'X_abs':1e-6,
        'truncation':1e-9, 'state_start':1e-5, 'state_switch':1e-5,
        'field_start':1e-3, 'field_switch':1e-3,
        'constraint_start':1e-8, 'constraint_switch':1e-6}


def sha(p):
    with p.open('rb') as src:
        return hashlib.file_digest(src,'sha256').hexdigest()


def verify_files():
    protocol=REPORTS/'prereg_C_initial_20261222.md'
    inputs=REPORTS/'IC1_inputs_20261222.sha256'
    if sha(REPORTS/'prereg_IC1b_20261222.md')!=RETRY or sha(HERE/'c_initial_series.py')!=DIRECT:
        raise ValueError('IC1b protocol or direct solver changed')
    if sha(REPORTS/'amendment_IC1_20261222.md')!=AMENDMENT:
        raise ValueError('first-order amendment changed')
    if sha(protocol)!=PROTOCOL or sha(inputs)!=MANIFEST or gate.fingerprint()!=SOURCE:
        raise ValueError('protocol, manifest or frozen solver changed')
    for line in inputs.read_text(encoding='utf-8').splitlines():
        digest,name=line.split('  ',1)
        p=PROJECT/name
        if not p.is_file() and name.endswith('_early_20261222.npz'):
            dc='006' if 'dc006' in name else '000'
            got=hashlib.sha256(gate.unpack_early(dc).getbuffer()).hexdigest()
        else:
            got=sha(p)
        if got!=digest:
            raise ValueError(f'input differs: {name}')
    if tuple(gate.STARTS)!=(5,6,7) or len(gate.INDEX['main'])!=19 or len(gate.INDEX['tail'])!=8:
        raise ValueError('changed scope')


def analytic():
    # The radiation check uses closed forms, not another call to the TC integrator.
    series=InitialSeries(Epoch.radiation(0.))
    photon=[]
    for k in [.05,1.,4.,8.,12.]:
        z=k/math.sqrt(3.)
        value=series.mode(k,200).phi
        exact=3*(math.sin(z)-z*math.cos(z))/z**3
        photon.append(dict(k_eta=k,predicted=value,exact=exact,abs_err=abs(value-exact)))
    rad=[]
    for f in [0.,.4,.8]:
        e=Epoch.radiation(f)
        a=InitialSeries(e).mode(0.,200)
        # Ma and Bertschinger (1995), eq. 98; choose 2*C = Z.
        psi=10*Z/(15+4*f)
        errs=[a.phi-(1+.4*f)*psi,a.psi(e)-psi,a.dg+2*psi,a.dn+2*psi,
              a.dc+1.5*psi,a.wg-.5*psi,a.wn-.5*psi,a.wc-.5*psi,
              a.S-(2./15.)*psi,a.chi,a.chip,a.phi-.25*a.dg-Z]
        rad.append(dict(f=f,phi=a.phi,psi=a.psi(e),max_abs=max(map(abs,errs))))
    return dict(photon=photon,neutrinos=rad,
                metrics=dict(photon=max(r['abs_err'] for r in photon),
                             radiation=max(r['max_abs'] for r in rad),
                             normalization=abs(4*math.pi/Z**2 - 16*math.pi/9)))


def zero_limit(s):
    e=s.e
    m=s.mode(0.,200)
    U=m.wg
    Up=m.psi(e)-e.eps*U
    tests={'curvature':m.phi+U-Z,'neutrino_velocity':m.wn-U,'cdm_velocity':m.wc-U,
           'photon_density':m.dg+4*U,'neutrino_density':m.dn+4*U,
           'number_density':m.dc-e.beta*m.chi+3*U,'field':m.chi-e.X*U,
           'field_derivative':m.chip-e.Xp*U-e.X*Up}
    return dict(residual=tests,max_abs=max(map(abs,tests.values())))


def short_seed(k,b,lay):
    """Separate low-order expression at the first AVAILABLE table node.

    IC1b adds mixed matter*r² and pure r⁴ terms to the IC1 seed,
    independently of the direct series. See prereg_IC1b_20261222.md.
    """
    a=float(b.a[0])
    H=float(b.Hc(math.log(a))); E=H/a
    rg=3*b.Og/a**4; rn=3*b.Onu/a**4
    rb=3*b.Ob/a**3; rc=float(b.rc(math.log(a)))
    f=rn/(rn+rg)
    mu=(rb+rc)/(rn+rg)
    r=k/H
    U0=7.5/(15+4*f)
    S0=4*U0/15
    # (4 U1 + 3 f S1, 3 S1 - 8 U1/15) =
    # (U0/2 + 3 f S0, S0) in the small matter/radiation ratio.
    U1=(.5*U0+2*f*S0)/(4+8*f/15)
    S1=(S0+(8./15)*U1)/3.
    U=U0+mu*U1
    S=S0+mu*S1
    # n=2 pure radiation corrections F, P and T to Phi, Psi and S.
    F,P,T=np.linalg.solve([[4.,1.,0.],[-1.,1.,3*f],[-2./45.,-2./45.,1.]],
            [-U0/3-f*S0,0.,-(2./45.)*(U0/6+S0/2)-3*S0/140.])
    G=(F+P-U0/6)/3
    Nu=G-S0/6
    x=float(b.x(math.log(a)))*math.sqrt(6)
    epsilon=(4*(rg+rn)/3+rb+rc)/(2*E*E)+.5*x*x
    xp=-(3-epsilon)*x-(float(b.dV(math.log(a)))+b.dc*rc)/(E*E)
    y=np.zeros(lay.size)
    y[lay.Phi]=1.5-U+F*r*r
    y[lay.Dg]=y[lay.Dr]=-4*U+(4*F-2*U0/3)*r*r
    y[lay.chi]=x*U
    y[lay.chip]=xp*U+x*mu*U1
    y[lay.Dc]=.75*y[lay.Dg]+b.dc*y[lay.chi]
    y[lay.vc]=r*(U+.25*P*r*r)
    y[lay.qg]=(4./3.)*r*(U+G*r*r)
    y[lay.qr]=(4./3.)*r*(U+Nu*r*r)
    y[lay.Pr]=r*r*(S+T*r*r)
    y[lay.G:lay.G+lay.nG]=r*r*S0*np.cumprod(r/(2*np.arange(3,lay.lmax+1)+1))
    # Two independent low-order coefficient systems in q=r², mu=matter/radiation.
    # Unknowns: Phi, Psi, S, W_gamma, W_nu, at order mu*q or q² respectively.
    q=r*r
    B=rb/(rb+rc)
    C=P/4
    d=-2*U0/3
    dm=(d-4*U1/3)/3
    L0=S0/7
    Lm=(3*S1/7+1.5*L0)/4
    Lq=(3*T/7-4*L0/63)/5

    def coefficients(n,momentum,slip,quadrupole,photon,neutrino):
        return np.linalg.solve([
            [n,1.,0.,-2*(1-f),-2*f],
            [-1.,1.,3*f,0.,0.],
            [0.,0.,n+2,0.,-8./15],
            [-1.,-1.,0.,n+1.,0.],
            [-1.,-1.,0.,0.,n+1.]],
            [momentum,slip,quadrupole,photon,neutrino])

    Fm,Pm,Tm,Gm,Nm=coefficients(3,
        F-2*((1-f)*G+f*Nu)+1.5*(B*G+(1-B)*C),
        3*f*T, 2*T-.6*Lm, 1.5*G+dm/4-.75*B*(F+d/4+G)/(1-f),
        1.5*Nu+dm/4-S1/2)
    F4,P4,T4,G4,N4=coefficients(4,0.,0.,-.6*Lq,-G/12,-Nu/12-T/2)
    Xr=Xd=Hr=Hd=0.
    if b.dc:
        c=rc/(rg+rn)
        Xr=-1.5*b.dc*c
        Xd=x-Xr
        A=-U0+2*(P+3*F)
        Hr=(Xr*A-b.dc*c*(6*P+2.25*(4*F+d)))/12
        Hd=Xd*A/2
    phi_add=q*(mu*Fm+q*F4)
    chi_add=q*(Hr+Hd)
    wc_add=q*((mu*(Pm+1.5*C)+b.dc*(Hr-Xr*C))/5+b.dc*(Hd-Xd*C)/3+q*P4/6)
    y[lay.Phi]+=phi_add
    y[lay.Dg]+=4*phi_add+q*(mu*dm-q*G/3)
    y[lay.Dr]+=4*phi_add+q*(mu*dm-q*Nu/3)
    y[lay.Dc]+=3*phi_add+q*(.75*mu*dm-q*C/4)+b.dc*chi_add
    y[lay.qg]+=(4./3.)*r*q*(mu*Gm+q*G4)
    y[lay.qr]+=(4./3.)*r*q*(mu*Nm+q*N4)
    y[lay.vc]+=r*wc_add
    y[lay.Pr]+=q*q*(mu*Tm+q*T4)
    y[lay.G]+=r*q*(mu*Lm+q*Lq)
    y[lay.chi]+=chi_add
    y[lay.chip]+=q*(3*Hr+Hd)
    return y


def propagate(y,k,b,lay,start,targets):
    """Evaluate only the original tight-coupling equations, up to the TC switch."""
    if start<b.a[0] or start>=targets[0] or targets[-1]>A_TC:
        raise ValueError('outside approved TC window')
    N0=math.log(start)
    r=min(1.,k/float(b.Hc(N0)))
    scales=np.ones(lay.size)
    scales[[lay.qg,lay.qr,lay.vc]]=r
    scales[lay.Pr]=r*r
    scales[lay.G:lay.G+lay.nG]=r*r
    e=Epoch.read(b,start)
    scales[[lay.chi,lay.chip]]=min(1.,e.field_scale)
    end=list(map(math.log,targets))
    sol=solve_ivp(rhs_tc,(N0,end[-1]),y,t_eval=end,method='DOP853',rtol=1.e-11,
                  atol=1.e-14*scales,args=(k,b,lay))
    if not sol.success or sol.y.shape!=(lay.size,len(targets)) or not np.isfinite(sol.y).all():
        raise ValueError(f'failed TC diagnostic: {sol.message}')
    return sol.y.T, int(sol.nfev)


def measure(y,k,b,lay,a):
    """Constraint terms in units of E², evaluated without _metric or a Phi solve."""
    if y.shape!=(lay.size,) or not np.isfinite(y).all() or not b.a[0]<=a<=A_TC:
        raise ValueError('malformed TC state or target')
    N=math.log(a)
    H=float(b.Hc(N))
    E=H/a
    r=k/H
    g=3*b.Og/(a**4*E**2)
    nu=3*b.Onu/(a**4*E**2)
    baryon=3*b.Ob/(a**3*E**2)
    c=float(b.rc(N))/E**2
    slope=float(b.dV(N))/E**2
    x=math.sqrt(6)*float(b.x(N))
    eps=(4*(g+nu)/3+baryon+c+x*x)/2
    xp=-(3-eps)*x-slope-b.dc*c
    scale=max(1e-9,abs(x),abs(xp),abs(b.dc*c),abs(slope))
    s=lay.unpack(y)
    S=s['Pr']/r**2
    psi=s['Phi']-nu*S
    parts=[2*r*r*s['Phi'],g*s['Dg'],nu*s['Dr'],baryon*.75*s['Dg'],c*s['Dc'],
           x*s['chip'],-x*x*psi,slope*s['chi'],3*g*s['qg']/r,3*nu*s['qr']/r,
           3*baryon*.75*s['qg']/r,3*c*s['vc']/r,3*x*s['chi']]
    lhs=math.fsum(parts)
    norm=1+math.fsum(map(abs,parts))
    vec=np.r_[y,psi,.75*s['qg']/r,.75*s['qr']/r,s['vc']/r,S]
    if not np.isfinite(vec).all() or not np.isfinite([lhs,norm,scale]).all():
        raise ValueError('nonfinite observable')
    return dict(a=a,r=r,k_eta=k*float(b.eta(N)),scale=scale,
                lhs=lhs,norm=norm,ham=abs(lhs)/norm,vec=vec.tolist())


def compare(left,right,lay):
    if left['a']!=right['a']:
        raise ValueError('target epoch mismatch')
    p,q=(np.array(v['vec']) for v in (left,right))
    names=['Dg','qg','Dc','vc','Dr','qr','Pr']+[f'F{i}' for i in range(3,lay.lmax+1)]
    names+=['chi','chip','Phi','Psi','Wg','Wn','Wc','S']
    if p.shape!=q.shape or p.shape!=(len(names),):
        raise ValueError('hierarchy mismatch')
    delta=np.abs(p-q)
    err=delta/np.maximum(1.,np.maximum(abs(p),abs(q)))
    i=int(err.argmax())
    field=max(delta[lay.chi],delta[lay.chip])
    # At common nodes both tables are evaluated on their own splines.
    # Require the field tolerance on both backgrounds.
    return dict(d=float(err[i]),component=names[i],values=[float(p[i]),float(q[i])],
                field_abs=float(field),field=float(field/min(left['scale'],right['scale'])))


def sensitivity(y,k,b,lay,a):
    """One ulp per velocity, jointly up and down. No backsolve for either potential."""
    orig=measure(y,k,b,lay,a)
    tests=[]
    for direction in [-math.inf,math.inf]:
        v=y.copy()
        idx=[lay.qg,lay.qr,lay.vc]
        v[idx]=np.nextafter(v[idx],direction)
        after=measure(v,k,b,lay,a)
        tests.append(dict(sign=int(math.copysign(1,direction)),dphi=v[lay.Phi]-y[lay.Phi],
                          dpsi=after['vec'][-5]-orig['vec'][-5],ham=after['ham'],
                          d=compare(orig,after,lay)['d']))
    return tests


def prepare(dc):
    base,early=gate.load_bg(dc),gate.load_bg(dc,True)
    if (early.a[0]!=5e-8 or early.H0_mpc()!=base.H0_mpc() or
        any(b.dc!=int(dc)/100 or b.m_bg!=.9 or b.m_pert!=.9 for b in (early,base))):
        raise ValueError('IC1 requires the declared backgrounds')
    starts=[]
    bgdiag={}
    for name,a,b in zip(LABEL,DATES,(early,base,base),strict=True):
        e=Epoch.read(b,a)
        s=InitialSeries(e,ORDER)
        short=InitialSeries(e,64)
        starts.append((name,a,b,s,short))
        bgdiag[name]=dict(epoch=vars(e),match=s.bg_error,delta_X=s.delta_X,
                          delta_Xp=s.delta_Xp,zero=zero_limit(s),U=s.U,Up=s.Up)
    return early,starts,bgdiag


def compute(kind,i,km,early,starts):
    k=km/early.H0_mpc()
    def hierarchy(b):
        eta_rec=float(b.eta(-math.log(1092)))/b.H0_mpc()
        return max(200,math.ceil(1.3*km*eta_rec)) if kind=='tail' else 200
    L=hierarchy(early)
    if any(hierarchy(b)!=L for _,_,b,_,_ in starts):
        raise ValueError('incompatible hierarchies')
    lay=LayoutTC(L)
    initial=float(early.a[0])
    seed=short_seed(k,early,lay)
    traj,count=propagate(seed,k,early,lay,initial,DATES+(A_TC,))
    result=dict(kind=kind,index=i,k_mpc=km,k=k,lmax=L,
                seed=measure(seed,k,early,lay,initial),nfev={'transfer':count},starts={})
    switches={'transfer':measure(traj[-1],k,early,lay,A_TC)}
    for j,(name,a,b,series,short) in enumerate(starts):
        y=series.state(k,L)
        direct=measure(y,k,b,lay,a)
        check=measure(short.state(k,L),k,b,lay,a)
        transferred=measure(traj[j],k,early,lay,a)
        row=dict(direct=direct,order64=check,transfer=transferred,
                 truncation=compare(direct,check,lay),agreement=compare(direct,transferred,lay))
        if (kind,i)==('main',0):
            row['curvature_min']=abs(y[lay.Phi]-.25*y[lay.Dg]-Z)
        if (kind,i) in [('main',0),('tail',70)]:
            row['rounding']=sensitivity(y,k,b,lay,a)
        result['starts'][name]=row
        end,steps=propagate(y,k,b,lay,a,(A_TC,))
        switches[name]=measure(end[0],k,b,lay,A_TC)
        result['nfev'][name]=steps
    result['switches']=switches
    result['pairs']={i+'-'+j: compare(switches[i],switches[j],lay)
                     for i,j in combinations(switches,2)}
    return result


def decide(metrics):
    if not metrics or not set(metrics)<=LIMITS.keys():
        raise ValueError('missing or unknown controls')
    failures=[]
    for key,value in metrics.items():
        if not math.isfinite(value) or value<0:
            raise ValueError('invalid metric')
        if value>LIMITS[key]:
            failures.append(key)
    return dict(decision='STOP' if failures else 'PASS',failed=failures,metrics=metrics)


def summarize(bgdiag,rows):
    if [(r['kind'],r['index']) for r in rows]!=[(g,i) for g,idx in gate.INDEX.items() for i in idx]:
        raise ValueError('incomplete or duplicated grid')
    vals={}
    def add(key,value,where):
        if not (math.isfinite(value) and value>=0):
            raise ValueError('invalid result')
        vals.setdefault(key,[]).append((float(value),where))
    for label in LABEL:
        v=bgdiag[label]
        for key,x in v['match'].items():
            add(key,x,label)
        add('zero_k',v['zero']['max_abs'],label)
    for r in rows:
        tag=f"{r['kind']}-{r['index']}"
        for label in LABEL:
            row=r['starts'][label]
            which=tag+'-'+label
            add('truncation',row['truncation']['d'],which)
            add('state_start',row['agreement']['d'],which)
            add('field_start',row['agreement']['field'],which)
            add('constraint_start',row['direct']['ham'],which)
            if 'curvature_min' in row:
                add('curvature_min',row['curvature_min'],which)
        for label,row in r['switches'].items():
            add('constraint_switch',row['ham'],tag+'-'+label)
        for label,row in r['pairs'].items():
            add('state_switch',row['d'],tag+'-'+label)
            add('field_switch',row['field'],tag+'-'+label)
    counts={key:len(v) for key,v in vals.items()}
    expected=dict(H_rel=3,u_rel=3,rho_c_rel=3,X_abs=3,zero_k=3,curvature_min=3,
                  truncation=81,state_start=81,field_start=81,constraint_start=81,
                  constraint_switch=108,state_switch=162,field_switch=162)
    if counts!=expected:
        raise ValueError('wrong number of controls')
    peaks={key:max(v,key=lambda a:a[0]) for key,v in vals.items()}
    decision=decide({key:p[0] for key,p in peaks.items()})
    decision.update(worst={key:p[1] for key,p in peaks.items()},counts=counts,
                    over={key:sum(x>LIMITS[key] for x,_ in v) for key,v in vals.items()},
                    seed_constraint_max=max(r['seed']['ham'] for r in rows))
    return decision


def now():
    return datetime.now(timezone.utc).isoformat()


def encode(x):
    return json.dumps(x,ensure_ascii=False,allow_nan=False,separators=(',',':'),
                      default=lambda v:v.item() if isinstance(v,np.generic) else vars(v))


def save(path,report):
    with tempfile.NamedTemporaryFile('w',dir=path.parent,encoding='utf-8',delete=False) as t:
        temp=Path(t.name)
        try:
            t.write(encode(report)+'\n')
            t.flush()
            os.fsync(t.fileno())
        except BaseException:
            temp.unlink(missing_ok=True)
            raise
    temp.replace(path)


def run(path,harness):
    path.parent.mkdir(parents=True,exist_ok=True)
    # Reserve a fresh output. Never overwrite evidence from an earlier run.
    with path.open('x') as out:
        out.write('{"status":"partial"}\n')
    started=monotonic()
    report=dict(status='partial',experiment='IC1b',retry=RETRY,started=now(),limits=LIMITS,protocol=PROTOCOL,
                amendment=AMENDMENT,manifest=MANIFEST,
                frozen=SOURCE,order=ORDER,dates=DATES,switch=A_TC,groups={},
                environment=dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__,
                                 machine=platform.machine(),affinity=sorted(os.sched_getaffinity(0))
                                 if hasattr(os,'sched_getaffinity') else None))
    try:
        verify_files()
        if sha(harness)!='a47638b1dbf430fd69a4539ed3fe0132714007a4756141c1fb21a099a922e1ae':
            raise ValueError('missing or altered 6/6 harness record')
        checks=json.loads(harness.read_text(encoding='utf-8'))
        if (checks['ok'] is not True or checks['summary']!='6/6' or len(checks['checks'])!=6
                or any(c['status']!='PASS' for c in checks['checks'])):
            raise ValueError('harness not accepted')
        report['harness_sha256']=sha(harness)
        report['program']={n:sha(HERE/n) for n in ('c_initial_check.py','c_initial_series.py')}
        report['inputs']=gate.background()
        print('Inputs, program identity and harness 6/6 checked',flush=True)
        a=analytic()
        report['analytic']={**a,**decide(a['metrics'])}
        print('Analytic',encode(report['analytic']),flush=True)
        save(path,report)
        stopped=bool(report['analytic']['failed'])
        for dc in ('000','006'):
            if stopped:
                break
            early,starts,bgdiag=prepare(dc)
            rows=[]
            group=report['groups'][dc]=dict(background=bgdiag,rows=rows)
            for g,idx in gate.INDEX.items():
                grid=gate.grid(g)
                for i in idx:
                    row=compute(g,i,float(grid[i]),early,starts)
                    encode(row)  # Reject any invalid number before appending.
                    rows.append(row)
                    save(path,report)
                    print(dc,len(rows),g,i,'L',row['lmax'],'elapsed_s',round(monotonic()-started,3),
                          flush=True)
            s=group['summary']=summarize(bgdiag,rows)
            if set(s['metrics'])|set(a['metrics'])!=set(LIMITS):
                raise ValueError('missing control')
            print('Group',dc,encode(s),flush=True)
            stopped=bool(s['failed'])
            save(path,report)
        verify_files()
        if any(sha(HERE/name)!=v for name,v in report['program'].items()):
            raise ValueError('code changed during run')
        n=3*sum(len(g['rows']) for g in report['groups'].values())
        if not stopped and n!=162:
            raise ValueError('incomplete IC1')
        report.update(status='complete' if n==162 else 'partial',decision='STOP' if stopped else 'PASS',
                      states=n,ended=now(),seconds=monotonic()-started)
        save(path,report)
        print(report['status'],report['decision'],n,'states',round(report['seconds'],3),'s',
              sha(path),flush=True)
        return 2 if stopped else 0
    except BaseException as ex:
        report.update(status='error',decision='STOP',ended=now(),error=repr(ex))
        save(path,report)
        raise


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--harness',type=Path,help='IC1 preflight record (default alongside output)')
    args=p.parse_args()
    sys.exit(run(args.out,args.harness or args.out.with_name('harness.json')))
