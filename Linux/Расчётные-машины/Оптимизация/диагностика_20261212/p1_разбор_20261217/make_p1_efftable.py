import sys, time
from pathlib import Path
import numpy as np
HERE=Path('/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация')
sys.path.insert(0,str(HERE))
import cmb11b as M
import camb
from camb import model
from camb.initialpower import InitialPowerLaw
DATA=Path('/root/Field-Exhale/Linux/Данные-КМВ')
BG=DATA/'cmb_bg_family_m09_dc006_ai1e8.npz'
with np.load(BG,allow_pickle=True) as g:
    a=np.asarray(g['a'],float); hconf=np.asarray(g['H_conf'],float)
    h=float(g['h']); ob=float(g['Ob']); oc=float(g['Oc']); nnu=float(g['neff']); om=float(g['Om'])
    Og=2.4729e-5/h**2; Onu=0.2271*nnu*Og
    # check densities
    rhot=3*hconf**2/a**2
    rho_de_eff=rhot - 3*ob*a**-3 - 3*(oc*a**-3) - 3*(Og+Onu)*a**-4
    # smooth gradient wrt ln a
    w=-1.0 - np.gradient(np.log(rho_de_eff),np.log(a))/3.0
    keep=(a>=1e-4)&np.isfinite(w)
    at=np.ascontiguousarray(a[keep]); wt=np.ascontiguousarray(np.maximum(w[keep],-0.999))
    print('a range',at[0],at[-1],len(at))
    print('w range raw',w[keep].min(),w[keep].max(),'clamped',np.sum(w[keep]<-0.999))
    for aa in (1e-4,1e-3,1e-2,0.1,0.5,0.7,1.0):
        i=np.argmin(abs(at-aa)); print(' a=%.4g w_eff=%.5f rho_de=%.5g'%(at[i],wt[i],rho_de_eff[keep][i]))
    # compare visibility peak z
    gvis=g['g']; z=1/a-1
    ip=np.argmax(gvis); print('family g peak at a',a[ip],'z',z[ip], 'stored z*',float(g['zstar']))
    chi=(g['eta'][-1]-g['eta']); H0=100*h/299792.458
    print('family chi at g peak Mpc',chi[ip]/H0,'stored rstar is sound horizon',float(g['rstar']))
# Build CAMB params with table + omch2 today
meta=dict(h=h,ombh2=ob*h*h,omch2=oc*h*h,nnu=nnu,tau=0.054)
LMAX=2508
p=camb.CAMBparams()
p.set_cosmology(H0=100*h,ombh2=meta['ombh2'],omch2=meta['omch2'],omk=0.0,tau=0.054,mnu=0.0,num_massive_neutrinos=0,nnu=nnu)
p.DarkEnergy.set_w_a_table(at,wt); p.DarkEnergy.use_tabulated_w=True
p.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
p.set_accuracy(AccuracyBoost=2.0); p.Accuracy.BessIntBoost=10.0
p.set_for_lmax(LMAX,lens_potential_accuracy=2,nonlinear=False)
p.DoLensing=True; p.SourceTerms.limber_phi_lmin=10**6
res=camb.get_results(p)
d=res.get_derived_params(); zs=float(d['zstar']); chi_c=float(res.angular_diameter_distance(zs))*(1+zs)
print('CAMB derived', {k:d[k] for k in ('zstar','rstar','rdrag')}, 'chi_star',chi_c)
# background check: get H at z values from CAMB? use res.get_background_redshift_evolution maybe H
try:
  bg=res.get_background_redshift_evolution(np.array([0.0,1.0,9.0,99.0,999.0,1090.0]),vars=['H'])
  print('camb H(z)',bg['H'][:])
except Exception as e: print('bg eval err',e)
# compare using density integration directly from table to family E:
lnat=np.log(at); cum=np.concatenate([[0],np.cumsum(0.5*(2+wt[:-1]+wt[1:])*np.diff(lnat))])
rde0=rho_de_eff[keep][-1]
rde=rde0*np.exp(3*(cum[-1]-cum))
# total E2 table = (rde + 3*(ob+oc)*at^-3 + 3*(Og+Onu)*at^-4)/3
E2=(rde/3)+ (ob+oc)*at**-3 + (Og+Onu)*at**-4
Efam=np.interp(at,a,hconf/a)
for aa in (1e-4,1e-3,0.01,0.1,0.5,1.0):
 i=np.argmin(abs(at-aa)); print(' check E a=%.2e fam=%.6f table=%.6f rel=%+.4f%%'%(aa,Efam[i],np.sqrt(E2[i]),100*(np.sqrt(E2[i])/Efam[i]-1)))
# spectra
unl=res.get_unlensed_scalar_cls(lmax=LMAX,CMB_unit='muK',raw_cl=True)
lens=res.get_lensed_scalar_cls(lmax=LMAX,CMB_unit='muK',raw_cl=True)
pp=res.get_lens_potential_cls(lmax=LMAX,raw_cl=True)[:,0]
our=np.load(DATA/'cmb11b_cl_family_l2708_20261216_r2.npz',allow_pickle=True)['Cl_PP_dimless']
old=np.load(DATA/'camb_linear_ref_family_l2508_20261216.npz',allow_pickle=True)['Cl_camb_PP_linear_family']
print('our/efftable L=', {L: round(100*(our[L-2]/pp[L]-1),4) for L in (2,10,50,100,300,500,800,1000,1500,2000,2500)})
print('efftable/old L=', {L: round(100*(pp[L]/old[L]-1),4) for L in (2,10,50,100,300,500,800,1000,1500,2000,2500)})
for lo,hi,thr in ((2,50,.5),(50,100,.5),(100,150,.5),(500,550,.5),(950,1000,.5),(1000,1050,.5),(1500,1550,.5),(2000,2050,1.0),(2450,2507,1.0)):
 print('band [%d,%d) rel %+.4f%% thr %.1f'%(lo,hi,100*(np.sum(our[lo-2:hi-2])/np.sum(pp[lo:hi])-1),thr))
np.savez_compressed('/tmp/opencode/p1_efftable.npz',
  Cl_camb_PP_linear_family_efftable=pp[:LMAX+1],
  Cl_camb_TT_uK2_linear_family_efftable=unl[:LMAX+1,0],
  Cl_camb_EE_uK2_linear_family_efftable=unl[:LMAX+1,1],
  Cl_camb_TE_uK2_linear_family_efftable=unl[:LMAX+1,3],
  Cl_camb_TT_lens_uK2_linear_family_efftable=lens[:LMAX+1,0],
  Cl_camb_EE_lens_uK2_linear_family_efftable=lens[:LMAX+1,1],
  Cl_camb_TE_lens_uK2_linear_family_efftable=lens[:LMAX+1,3])
