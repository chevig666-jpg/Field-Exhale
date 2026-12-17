import sys, time, json, hashlib
from pathlib import Path
import numpy as np
HERE=Path('/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация')
sys.path.insert(0,str(HERE))
import cmb_gr_nl_control_20261216 as CTL
from camb.initialpower import InitialPowerLaw
import camb
from camb import model
DATA=Path('/root/Field-Exhale/Linux/Данные-КМВ')
BG=DATA/'cmb_bg_family_m09_dc006_ai1e8.npz'
at,wt,meta=CTL.control_table(BG)
print('meta table',meta)
t0=time.time()
p=camb.CAMBparams()
p.set_cosmology(H0=100*meta['h'],ombh2=meta['ombh2'],omch2=meta['omch2'],
                omk=0.0,tau=meta['tau'],mnu=0.0,num_massive_neutrinos=0,nnu=meta['nnu'])
p.DarkEnergy.set_w_a_table(at,wt); p.DarkEnergy.use_tabulated_w=True
p.InitPower=InitialPowerLaw(As=CTL.A_S,ns=CTL.NS,pivot_scalar=CTL.K0)
p.set_accuracy(AccuracyBoost=CTL.ACCURACY_BOOST); p.Accuracy.BessIntBoost=CTL.BESS_INT_BOOST
LMAX=2508
p.set_for_lmax(LMAX,lens_potential_accuracy=2,nonlinear=False)
p.DoLensing=True
p.SourceTerms.limber_phi_lmin=10**6
print('max_l',p.max_l,'eta_k',p.max_eta_k,'DoLens',p.DoLensing,'NL',p.NonLinear)
res=camb.get_results(p)
unl=res.get_unlensed_scalar_cls(lmax=LMAX,CMB_unit='muK',raw_cl=True)
lens=res.get_lensed_scalar_cls(lmax=LMAX,CMB_unit='muK',raw_cl=True)
pp=res.get_lens_potential_cls(lmax=LMAX,raw_cl=True)[:,0]
d=res.get_derived_params()
zs=float(d['zstar']); chi=float(res.angular_diameter_distance(zs))*(1+zs)
derived={'zstar':zs,'rstar':float(d['rstar']),'rdrag':float(d['rdrag']),'chi_star_Mpc':chi}
print('derived',derived)
bgd=meta['bg_derived']
print('rel to bg stored', {k:derived[k]/bgd[k]-1 for k in ('zstar','rstar','rdrag')})
# Compare background H(z) using CAMB's background? quick check via derived
np.savez_compressed('/tmp/opencode/p1_table.npz',
    Cl_camb_PP_linear_family_table=pp[:LMAX+1],
    Cl_camb_TT_uK2_linear_family_table=unl[:LMAX+1,0],
    Cl_camb_EE_uK2_linear_family_table=unl[:LMAX+1,1],
    Cl_camb_TE_uK2_linear_family_table=unl[:LMAX+1,3],
    Cl_camb_TT_lens_uK2_linear_family_table=lens[:LMAX+1,0],
    Cl_camb_EE_lens_uK2_linear_family_table=lens[:LMAX+1,1],
    Cl_camb_TE_lens_uK2_linear_family_table=lens[:LMAX+1,3])
# compare PP
our=np.load(DATA/'cmb11b_cl_family_l2708_20261216_r2.npz',allow_pickle=True)['Cl_PP_dimless']
old=np.load(DATA/'camb_linear_ref_family_l2508_20261216.npz',allow_pickle=True)['Cl_camb_PP_linear_family']
print('our/old L=2,10,100,500,1000,2000,2500:',[float(100*(our[L-2]/old[L]-1)) for L in (2,10,100,500,1000,2000,2500)])
print('our/table L=2,10,100,500,1000,2000,2500:',[float(100*(our[L-2]/pp[L]-1)) for L in (2,10,100,500,1000,2000,2500)])
print('table/old L=2,10,100,500,1000,2000,2500:',[float(100*(pp[L]/old[L]-1)) for L in (2,10,100,500,1000,2000,2500)])
for lo,hi,thr in ((2,50,0.5),(50,100,0.5),(500,550,0.5),(1000,1050,0.5),(2000,2050,1.0),(2450,2508,1.0)):
    r=100*(np.sum(our[lo-2:hi-2])/np.sum(pp[lo:hi])-1)
    print(f'band [{lo},{hi}) our/table {r:+.4f}% thr {thr}')
print('elapsed',time.time()-t0)
