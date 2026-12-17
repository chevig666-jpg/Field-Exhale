import numpy as np, camb
from camb.initialpower import InitialPowerLaw
D='/root/Field-Exhale/Linux/Данные-КМВ/'
g=np.load(D+'cmb_bg_family_m09_dc006_ai1e8.npz',allow_pickle=True)
a=np.asarray(g['a'],float); hconf=np.asarray(g['H_conf'],float); h=float(g['h'])
ob=float(g['Ob']); oc=float(g['Oc']); nnu=float(g['neff'])
Og=2.4729e-5/h**2; Onu=float(g['Onu'])  # exact stored
# use stored exact rho's for effective DE
rhostored=np.asarray(g['rho_c'],float)+np.asarray(g['rho_b'],float)+np.asarray(g['rho_g'],float)+np.asarray(g['rho_nu'],float)
rho_de=3*hconf**2/a**2 - rhostored
w=-1.0-np.gradient(np.log(rho_de),np.log(a))/3.0
keep=(a>=1e-4)&np.isfinite(w)
at=np.ascontiguousarray(a[keep]); wt=np.ascontiguousarray(np.maximum(w[keep],-0.999))
print('rho_de at 1',rho_de[-1]/3,'expected',1-(ob+oc)-(Og+Onu),'w range',wt.min(),wt.max())
for cs2 in (1.0,0.0,1e-4):
    p=camb.CAMBparams()
    p.set_cosmology(H0=100*h,ombh2=ob*h*h,omch2=oc*h*h,omk=0,tau=0.054,mnu=0,num_massive_neutrinos=0,nnu=nnu)
    p.DarkEnergy.set_w_a_table(at,wt); p.DarkEnergy.use_tabulated_w=True
    p.DarkEnergy.cs2=cs2
    p.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
    p.set_accuracy(AccuracyBoost=2.0); p.Accuracy.BessIntBoost=10.0
    p.set_for_lmax(2508,lens_potential_accuracy=2,nonlinear=False)
    p.DoLensing=True; p.SourceTerms.limber_phi_lmin=10**6
    res=camb.get_results(p)
    pp=res.get_lens_potential_cls(lmax=2508,raw_cl=True)[:,0]
    unl=res.get_unlensed_scalar_cls(lmax=2508,CMB_unit='muK',raw_cl=True)
    d=res.get_derived_params()
    print('cs2',cs2,'PP L=2,100,500,1000',[float(pp[L]) for L in (2,100,500,1000)],'TT L=220',float(unl[220,0]),'z*',float(d['zstar']),'r*',float(d['rstar']))
