import sys, numpy as np
from pathlib import Path
sys.path.insert(0,'/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация')
import camb
from camb import model
from camb.initialpower import InitialPowerLaw
import cmb11b as M
import cmb11b_cl as C
from cmb_gr_nl_control_20261216 import control_table
D=Path('/root/Field-Exhale/Linux/Данные-КМВ')
BG=D/'cmb_bg_family_m09_dc006_ai1e8.npz'
# old params
bg=M.Bg(str(BG)); M.set_h0(M.bg_h(bg))
p_old=C._camb_params(bg,2508,lensing=True)
p_old.SourceTerms.limber_phi_lmin=10**6
# eff table load
e=np.load('/tmp/opencode/p1_efftable.npz',allow_pickle=False)
print('saved eff pp L=2,100,500',e['Cl_camb_PP_linear_family_efftable'][[2,100,500]])
# rebuild eff table same as script
with np.load(BG,allow_pickle=True) as g:
    a=np.asarray(g['a'],float); hconf=np.asarray(g['H_conf'],float)
    h=float(g['h']); ob=float(g['Ob']); oc=float(g['Oc']); nnu=float(g['neff'])
    Og=2.4729e-5/h**2; Onu=0.2271*nnu*Og
    rho_de_eff=3*hconf**2/a**2 - 3*ob*a**-3 - 3*(oc*a**-3) - 3*(Og+Onu)*a**-4
    w=-1.0 - np.gradient(np.log(rho_de_eff),np.log(a))/3.0
    keep=(a>=1e-4)&np.isfinite(w)
    at=np.ascontiguousarray(a[keep]); wt=np.ascontiguousarray(np.maximum(w[keep],-0.999))
p_eff=camb.CAMBparams()
p_eff.set_cosmology(H0=100*h,ombh2=ob*h*h,omch2=oc*h*h,omk=0.0,tau=0.054,mnu=0.0,num_massive_neutrinos=0,nnu=nnu)
p_eff.DarkEnergy.set_w_a_table(at,wt); p_eff.DarkEnergy.use_tabulated_w=True
p_eff.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
p_eff.set_accuracy(AccuracyBoost=2.0); p_eff.Accuracy.BessIntBoost=10.0
p_eff.set_for_lmax(2508,lens_potential_accuracy=2,nonlinear=False)
p_eff.DoLensing=True; p_eff.SourceTerms.limber_phi_lmin=10**6
print('params old:',p_old.max_l,p_old.max_eta_k,p_old.NonLinear,p_old.DoLensing,p_old.SourceTerms.limber_phi_lmin)
print('params eff:',p_eff.max_l,p_eff.max_eta_k,p_eff.NonLinear,p_eff.DoLensing,p_eff.SourceTerms.limber_phi_lmin)
for name,p in (('old',p_old),('eff',p_eff)):
    res=camb.get_results(p)
    d=res.get_derived_params()
    zs=float(d['zstar']); chi=float(res.angular_diameter_distance(zs))*(1+zs)
    pp=res.get_lens_potential_cls(lmax=2508,raw_cl=True)[:,0]
    unl=res.get_unlensed_scalar_cls(lmax=2508,CMB_unit='muK',raw_cl=True)
    print(name,'derived z*',zs,'r*',d['rstar'],'rdrag',d['rdrag'],'chi*',chi)
    print('  PP L=2,10,100,500,1000,2000',[float(pp[L]) for L in (2,10,100,500,1000,2000)])
    print('  TT L=2,220,1000,2500',[float(unl[L,0]) for L in (2,220,1000,2500)])
    # compare with saved eff if name eff
    if name=='eff':
        print('  diff saved PP max rel', np.max(np.abs(pp[:2509]/e['Cl_camb_PP_linear_family_efftable']-1)))
