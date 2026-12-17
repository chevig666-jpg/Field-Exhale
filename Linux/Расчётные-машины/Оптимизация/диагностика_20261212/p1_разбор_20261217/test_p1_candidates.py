import numpy as np, camb, time
from camb.initialpower import InitialPowerLaw
D='/root/Field-Exhale/Linux/Данные-КМВ/'
g=np.load(D+'cmb_bg_family_m09_dc006_ai1e8.npz',allow_pickle=True)
a=np.asarray(g['a'],float); hc=np.asarray(g['H_conf'],float)
h=float(g['h']); ob=float(g['Ob']); oc=float(g['Oc']); eps=float(g['eps']); nnu=float(g['neff'])
rho_g=np.asarray(g['rho_g'],float); rho_nu=np.asarray(g['rho_nu'],float)
base_rad=rho_g+rho_nu
for tag,mult in [('cur',1.0),('early',1.0+eps)]:
    rho_de=3*hc**2/a**2 - 3*ob*a**-3 - 3*oc*mult*a**-3 - base_rad
    keep=(a>=1e-4)&np.isfinite(rho_de)&(rho_de>0)
    at=np.ascontiguousarray(a[keep]); rd=rho_de[keep]
    lnat=np.log(at)
    w=-1.0-np.gradient(np.log(rd),lnat)/3.0
    wt=np.ascontiguousarray(np.maximum(w,-0.999))
    print('\n',tag,'n',len(at),'a',at[0],at[-1],'rho_de/3 at a=1,1e-4,1e-6',rd[-1]/3,rd[0]/3,float(np.interp(1e-6,a,rho_de)/3) if a[0]<=1e-6 else 'na')
    print(' rho_de min/max',rd.min(),rd.max(),'w raw min/max',w.min(),w.max(),'clamped',int(np.sum(w<-0.999)),'w at 1e-4,1',wt[0],wt[-1])
    for i in [0,len(at)//2,len(at)-1]: print('   a=%.4g w=%.5f rho_de=%.4g'%(at[i],wt[i],rd[i]))
    for cs2 in (1.0,0.0,1e-4):
        p=camb.CAMBparams()
        p.set_cosmology(H0=100*h,ombh2=ob*h*h,omch2=oc*mult*h*h,omk=0,tau=0.054,mnu=0,num_massive_neutrinos=0,nnu=nnu)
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
        print('  cs2',cs2,'PP L=2,100,500,1000,2500',[float(pp[L]) for L in (2,100,500,1000,2500)],'TT L=220',float(unl[220,0]),'z*,r*,rdrag',float(d['zstar']),float(d['rstar']),float(d['rdrag']))
