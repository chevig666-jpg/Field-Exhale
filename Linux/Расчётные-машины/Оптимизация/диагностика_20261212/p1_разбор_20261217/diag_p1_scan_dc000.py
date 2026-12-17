import sys, time, json
from pathlib import Path
import numpy as np
sys.path.insert(0, '/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
import camb
from camb.initialpower import InitialPowerLaw
D=Path('/root/Field-Exhale/Linux/Данные-КМВ/')

def table_from_bg(bg_path, mode='rc'):
    g=np.load(bg_path, allow_pickle=True)
    a=np.asarray(g['a'],float); hc=np.asarray(g['H_conf'],float)
    h=float(g['h']); ob=float(g['Ob']); oc=float(g['Oc']); nnu=float(g['neff'])
    rb=np.asarray(g['rho_b'],float); rg=np.asarray(g['rho_g'],float); rn=np.asarray(g['rho_nu'],float)
    if mode=='rc':
        rc=np.asarray(g['rho_c'],float)
    else:
        rc=3*oc*a**-3
    rde=3*hc**2/a**2 - rc - rb - rg - rn
    w=-1.0 - np.gradient(np.log(rde), np.log(a))/3.0
    keep=(a>=1e-4)&np.isfinite(w)
    at=np.ascontiguousarray(a[keep]); wt=np.ascontiguousarray(np.maximum(w[keep],-0.999))
    meta=dict(h=h,ob=ob,oc=oc,nnu=nnu,rde_at_1=float(rde[-1]),rde_min=float(rde[keep].min()),rde_max=float(rde[keep].max()),
              w_raw_min=float(w[keep].min()),w_raw_max=float(w[keep].max()),n_clamped=int(np.sum(w[keep]<-0.999)),
              w_first=float(wt[0]),w_last=float(wt[-1]),n=len(at))
    return at,wt,meta

def run_camb(at,wt,meta,cs2,LMAX=2508):
    p=camb.CAMBparams()
    p.set_cosmology(H0=100*meta['h'],ombh2=meta['ob']*meta['h']**2,omch2=meta['oc']*meta['h']**2,
                    omk=0.0,tau=0.054,mnu=0.0,num_massive_neutrinos=0,nnu=meta['nnu'])
    p.DarkEnergy.set_w_a_table(at,wt); p.DarkEnergy.use_tabulated_w=True
    p.DarkEnergy.cs2=cs2
    p.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
    p.set_accuracy(AccuracyBoost=2.0); p.Accuracy.BessIntBoost=10.0
    p.set_for_lmax(LMAX,lens_potential_accuracy=2,nonlinear=False)
    p.DoLensing=True; p.SourceTerms.limber_phi_lmin=10**6
    res=camb.get_results(p)
    pp=np.asarray(res.get_lens_potential_cls(lmax=LMAX,raw_cl=True)[:,0],float)
    d=res.get_derived_params()
    return pp, dict(zstar=float(d['zstar']),rstar=float(d['rstar']),rdrag=float(d['rdrag']),
                    chi_star=float(res.angular_diameter_distance(float(d['zstar']))*(1+float(d['zstar']))))

def p1_metrics(our, ref):
    L=np.arange(2,2501); o=our[L-2] if len(our)==2707 else our[L]; r=ref[L]
    ratio=o/r; dev=ratio-1.0
    bands=[(2,50,False,0.005,'D1')]
    for lo in range(50,1950,50): bands.append((lo,lo+50,False,0.005,'D1'))
    bands += [(1950,2000,True,0.005,'D1'),(2001,2050,False,0.010,'D2')]
    for lo in range(2050,2450,50): bands.append((lo,lo+50,False,0.010,'D2'))
    bands.append((2450,2500,True,0.010,'D2'))
    rows=[]
    for lo,hi,inc,thr,dom in bands:
        m=(L>=lo)&(L<=hi if inc else L<hi)
        br=float(np.sum(o[m])/np.sum(r[m])); bd=100*(br-1)
        rows.append((lo,hi,dom,bd,100*thr,abs(br-1)<=thr))
    d1=[abs(x[3]) for x in rows if x[2]=='D1']; d2=[abs(x[3]) for x in rows if x[2]=='D2']
    low=100*np.max(np.abs(dev[L<=2000])); high=100*np.max(np.abs(dev[L>=2001]))
    nfail=sum(not x[5] for x in rows)
    fail_bands=[(x[0],x[1],round(x[3],4),x[2]) for x in rows if not x[5]]
    return dict(band_max_d1=float(max(d1)),band_max_d2=float(max(d2)),
                point_max_low=float(low),point_max_high=float(high),
                r2=float(100*(ratio[L==2][0]-1)),r100=float(100*(ratio[L==100][0]-1)),
                r1000=float(100*(ratio[L==1000][0]-1)),r2500=float(100*(ratio[L==2500][0]-1)),
                band2500=float(100*(rows[-1][3])),nfail=int(nfail),fail_bands=fail_bands,
                pass_numeric=bool(nfail==0 and low<=1.0 and high<=1.5 and 0.99<=rows[-1][3]/100+1<=1.005))

our=np.load(D/'cmb11b_cl_family_l2708_20261216_r2.npz',allow_pickle=True)['Cl_PP_dimless']
old=np.load(D/'camb_linear_ref_family_l2508_20261216.npz',allow_pickle=True)['Cl_camb_PP_linear_family']
print('=== dc006 candidate scan (our vs CAMB table on H_family exact, omch2=Oc h2) ===')
at6,wt6,meta6=table_from_bg(D/'cmb_bg_family_m09_dc006_ai1e8.npz','rc_excess' if False else 'stored')
# note: mode stored on dc006 uses stored rho_c but omch2=Oc h2 -> double subtract (p1_table). We want
# control_table=stored? Actually make_p1_table used CTL.control_table which likely uses stored rho_c? Verify below.
print('dc006 table(rc stored) meta:',meta6)
# correct H(a) table on dc006: absorb early excess + field into DE => subtract 3Oc a^-3 not stored rc
at6e,wt6e,meta6e=table_from_bg(D/'cmb_bg_family_m09_dc006_ai1e8.npz','3oc')
print('dc006 table(3Oc, exact H) meta:',meta6e)
for cs2 in (0.0,1e-6,1e-4,1e-3,0.01,0.03,0.1,0.3,0.6,1.0,2.0):
    t=time.time(); pp,der=run_camb(at6e,wt6e,meta6e,cs2)
    m1=p1_metrics(our,pp); m0=p1_metrics(old,pp)
    print(f'cs2={cs2:<7g} our/pt_max_D1={m1["band_max_d1"]:.4f}% D2={m1["band_max_d2"]:.4f}% ptlo={m1["point_max_low"]:.3f}% pthi={m1["point_max_high"]:.3f}% fail={m1["nfail"]} R2={m1["r2"]:+.2f} R1000={m1["r1000"]:+.2f} R2500={m1["r2500"]:+.2f} | old/R2={m0["r2"]:+.2f} old/R2500={m0["r2500"]:+.2f} | der z*={der["zstar"]:.6f} r*={der["rstar"]:.6f} rdrag={der["rdrag"]:.6f} ({time.time()-t:.1f}s)')
    if cs2 in (0.0,1e-4,1.0):
        np.savez_compressed(f'/tmp/opencode/p1_efftable_cs2_{cs2:g}.npz',pp=pp,meta=json.dumps(meta6e),der=json.dumps(der))
# tables on dc000
print('\n=== dc000_ai1e8 tables ===')
at0,wt0,meta0=table_from_bg(D/'cmb_bg_family_m09_dc000_ai1e8.npz','stored')
at0b,wt0b,meta0b=table_from_bg(D/'cmb_bg_family_m09_dc000_ai1e8.npz','3oc')
print('dc000 stored rc vs 3Oc max rel:',float(np.max(np.abs(np.asarray(np.load(D/'cmb_bg_family_m09_dc000_ai1e8.npz')['rho_c'])/(3*meta0['oc']*np.asarray(np.load(D/'cmb_bg_family_m09_dc000_ai1e8.npz')['a'])**-3)-1))))
print('dc000 w table stored:',meta0)
print('dc000 w table 3oc   :',meta0b)
for cs2 in (0.0,1e-4,1.0):
    pp,der=run_camb(at0b,wt0b,meta0b,cs2)
    print(f'dc000 cs2={cs2}: PP L=2,100,500,1000,2500={[float(pp[L]) for L in (2,100,500,1000,2500)]} der={der}')
    np.savez_compressed(f'/tmp/opencode/camb_dc000_cs2_{cs2:g}.npz',pp=pp,meta=json.dumps(meta0b),der=json.dumps(der))
