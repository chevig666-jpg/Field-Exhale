"""B1. Predict growth of the signed energy constraint from the background only.

The optional local tests inject pure constraint errors into rhs_tc. They are
NOT adiabatic initial conditions, spectra, physical modes, or changes to C0.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import tempfile
from time import monotonic

import numpy as np
from scipy.integrate import solve_ivp

import c_validate as gate
from c_linear_sync import A_TC, LayoutTC, rhs_tc

TARGET=1e-6
FRACTION=.5
TEST_TOL=1e-6
FROZEN='bf22c4510307885e50702d0d010d7fec827a55b0930cacc6037332305e4935c4'
DATES=((5e-8,A_TC),(2e-7,2e-5),(1e-7,A_TC),(1e-6,A_TC),(1e-5,A_TC))
POINTS=(('main',0),('main',2266),('tail',70))
FIXED_B=4e-9
N_TRIALS=2*len(DATES)*len(POINTS)*2*3


def raw_limit(gain, target=TARGET, reserve=FRACTION, lower_norm=1.):
    """Sufficient bound for |B0| given |B1-G B0|/S1 <= target*reserve, S1>=lower_norm."""
    if (not all(map(math.isfinite,(gain,target,reserve,lower_norm))) or
        gain<=0 or target<=0 or not 0<=reserve<1 or lower_norm<1):
        raise ValueError('invalid transport budget')
    return target*(1-reserve)*lower_norm/gain


def budget(bg,start,end,target=TARGET,reserve=FRACTION):
    """No k, perturbations or fitted parameters. N=ln(a), Hc=aE."""
    if not bg.a[0]<=start<end<=A_TC:
        raise ValueError('B1 interval must be covered by the TC table')
    def data(a):
        N=math.log(a)
        H=float(bg.Hc(N))
        X=math.sqrt(6)*float(bg.x(N))
        # Independently reconstruct D=a^4 E² / Omega_rad from Friedmann.
        radiation=bg.Og+bg.Onu
        Dtab=(a*H)**2/radiation
        Dmass=(1+bg.Ob*a/radiation+a**4*(float(bg.rc(N))/3+
               (bg.m_bg*float(bg.u(N)))**2/6)/radiation)/(1-X*X/6)
        if not (math.isfinite(Dtab) and math.isfinite(Dmass) and Dtab>0 and Dmass>0):
            raise ValueError('invalid background')
        return dict(a=a,H_conf=H,D=Dtab,D_densities=Dmass)
    first,last=data(start),data(end)
    gain=(start/end)*(first['H_conf']/last['H_conf'])**2
    radiation=end/start
    other=radiation*first['D_densities']/last['D_densities']
    return dict(first=first,last=last,gain=gain,radiation_limit=radiation,
                gain_densities=other,relative_difference=abs(other/gain-1),
                target=target,reserve=reserve,raw_exact=raw_limit(gain,target,0.),
                raw_sufficient=raw_limit(gain,target,reserve))


def forecast():
    if gate.fingerprint()!=FROZEN:
        raise ValueError('changed original solver')
    data={}
    for dc in ('000','006'):
        early,base=gate.load_bg(dc,True),gate.load_bg(dc)
        data[dc]=[budget(early if a<1.e-6 else base,a,b) for a,b in DATES]
    return dict(label='B1',source=FROZEN,backgrounds=data)


def signed(y,k,b,L,a):
    """Raw B and sum of magnitudes, without using the initial-condition modules."""
    N=math.log(a)
    H=float(b.Hc(N))
    E2=(H/a)**2
    r=k/H
    g,nu,bb,c=3*b.Og/a**4,3*b.Onu/a**4,3*b.Ob/a**3,float(b.rc(N))
    X=math.sqrt(6)*float(b.x(N))
    phi=y[L.Phi]
    psi=phi-nu*y[L.Pr]/(r*r*E2)
    terms=(2*r*r*phi,g*y[L.Dg]/E2,nu*y[L.Dr]/E2,.75*bb*y[L.Dg]/E2,c*y[L.Dc]/E2,
           X*y[L.chip],-X*X*psi,float(b.dV(N))*y[L.chi]/E2,3*g*y[L.qg]/(r*E2),
           3*nu*y[L.qr]/(r*E2),2.25*bb*y[L.qg]/(r*E2),3*c*y[L.vc]/(r*E2),3*X*y[L.chi])
    return math.fsum(terms),1+math.fsum(abs(t) for t in terms)


def probe(bg,plan,kind,index,component,multiple):
    a0,a1=plan['first']['a'],plan['last']['a']
    km=float(gate.grid(kind)[index])
    k=km/bg.H0_mpc()
    rec=float(bg.eta(-math.log(1092)))/bg.H0_mpc()
    L=LayoutTC(max(200,math.ceil(1.3*km*rec)) if kind=='tail' else 200)
    N=math.log(a0)
    H=float(bg.Hc(N))
    r=k/H
    # Deliberately break just the density or the CDM momentum constraint.
    # No adiabatic seed or physical transfer data is accessed here.
    g=(3*bg.Og/a0**4+2.25*bg.Ob/a0**3)/(H/a0)**2
    c=float(bg.rc(N))/(H/a0)**2
    fixed=multiple is None
    if fixed:
        amplitude=FIXED_B
        multiple=amplitude*plan['gain']/TARGET
    else:
        amplitude=multiple*TARGET/plan['gain']
    y=np.zeros(L.size)
    if component=='Dg':
        y[L.Dg]=amplitude/g
    elif component=='vc':
        y[L.vc]=-r*amplitude/(3*c)
    else:
        raise ValueError('unknown injection')
    B0,S0=signed(y,k,bg,L,a0)
    expected=math.copysign(multiple*TARGET,1 if component=='Dg' else -1)
    if abs(B0*plan['gain']/expected-1)>1.e-12:
        raise ValueError('wrong prescribed initial residual')
    scale=np.ones(L.size)
    scale[[L.qg,L.qr,L.vc]]=min(1.,r)
    scale[L.Pr:L.chi]=min(1.,r*r)
    scale[[L.chi,L.chip]]=max(1e-9,abs(bg.dc*c),abs(float(bg.x(N)))*math.sqrt(6))
    sol=solve_ivp(rhs_tc,(N,math.log(a1)),y,method='DOP853',rtol=1.e-11,
                  atol=1.e-14*amplitude*scale,args=(k,bg,L),t_eval=[math.log(a1)])
    if not sol.success or sol.y.shape!=(L.size,1) or not np.isfinite(sol.y).all():
        raise ValueError('integration failed')
    B1,S1=signed(sol.y[:,0],k,bg,L,a1)
    relative=abs(B1/expected-1)
    passed=abs(B1)/S1<=TARGET
    return dict(dc=bg.dc,interval=[a0,a1],kind=kind,index=index,k_mpc=km,lmax=L.lmax,
                component=component,multiple=multiple,fixed=fixed,initial_value=float(y[getattr(L,component)]),
                B0=B0,S0=S0,G=plan['gain'],predicted=expected,B1=B1,S1=S1,
                measured_ratio=abs(B1)/S1,relative_error=relative,inside=passed,nfev=sol.nfev,
                ok=relative<=TEST_TOL and passed==(multiple<1.))


def save(path,data):
    txt=json.dumps(data,ensure_ascii=False,allow_nan=False,indent=2)+'\n'
    with tempfile.NamedTemporaryFile('w',dir=path.parent,encoding='utf-8',delete=False) as t:
        t.write(txt)
        t.flush()
        os.fsync(t.fileno())
    Path(t.name).replace(path)
    restored=json.loads(path.read_text(encoding='utf-8'))
    if restored!=data or len(restored['rows'])!=data['completed']:
        raise ValueError('checkpoint readback failed')


def simulate(path,prior,protocol,harness):
    def sha(p):
        return hashlib.sha256(p.read_bytes()).hexdigest()
    reference=json.loads(prior.read_text(encoding='utf-8'))
    if reference!=forecast() or sha(prior) not in protocol.read_text(encoding='utf-8'):
        raise ValueError('background prediction is missing or changed')
    if sha(harness)!='a47638b1dbf430fd69a4539ed3fe0132714007a4756141c1fb21a099a922e1ae':
        raise ValueError('wrong harness')
    if max(p['relative_difference'] for dc in reference['backgrounds'].values() for p in dc)>1e-8:
        raise ValueError('Friedmann reconstruction inconsistent')
    gate.background()
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x') as out:
        out.write('{"status":"partial"}\n')
    start=monotonic()
    report=dict(label='B1',status='partial',expected=N_TRIALS,completed=0,
                started=datetime.now(timezone.utc).isoformat(),forecast=sha(prior),
                code=sha(Path(__file__)),protocol=sha(protocol),harness=sha(harness),
                target=TARGET,relative_limit=TEST_TOL,method='DOP853',rtol=1e-11,
                frozen=FROZEN,rows=[])
    try:
        for dc,sets in reference['backgrounds'].items():
            early,base=gate.load_bg(dc,True),gate.load_bg(dc)
            for interval in sets:
                bg=early if interval['first']['a']<1.e-6 else base
                for kind,i in POINTS:
                    for part in ('Dg','vc'):
                        for multiple in (None,.5,2.):
                            item=probe(bg,interval,kind,i,part,multiple)
                            report['rows'].append(item)
                            report['completed']+=1
                            save(path,report)
                            if not item['ok']:
                                raise ValueError('B1 prediction failed')
                print(dc,interval['first']['a'],interval['last']['a'],report['completed'],flush=True)
        if report['completed']!=N_TRIALS or sha(Path(__file__))!=report['code']:
            raise ValueError('missing rows or code changed')
        report.update(status='complete',decision='PASS',
                      maximum=max(r['relative_error'] for r in report['rows']),
                      seconds=monotonic()-start,ended=datetime.now(timezone.utc).isoformat())
        save(path,report)
        print('B1',report['completed'],report['maximum'],sha(path))
    except BaseException as ex:
        report.update(status='error',decision='STOP',reason=repr(ex))
        save(path,report)
        raise


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--forecast',type=Path,required=True)
    p.add_argument('--test',type=Path,help='fresh file for synthetic data, omit for background only')
    p.add_argument('--protocol',type=Path)
    p.add_argument('--harness',type=Path)
    args=p.parse_args()
    if args.test:
        if not (args.protocol and args.harness):
            p.error('supply the signed-off protocol and the original harness record')
        simulate(args.test,args.forecast,args.protocol,args.harness)
    else:
        with args.forecast.open('x',encoding='utf-8') as out:
            json.dump(forecast(),out,indent=2,allow_nan=False)
            out.write('\n')
