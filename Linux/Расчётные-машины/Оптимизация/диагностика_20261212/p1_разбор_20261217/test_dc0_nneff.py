import sys, time
import numpy as np, camb
from camb.initialpower import InitialPowerLaw
D='/root/Field-Exhale/Linux/Данные-КМВ/'
g=np.load(D+'cmb_bg_family_m09_dc000_ai1e8.npz',allow_pickle=True)
a=np.asarray(g['a'],float); Hc=np.asarray(g['H_conf'],float)
h=float(g['h']); ob=float(g['Ob']); oc=float(g['Oc'])
x=np.asarray(g['x'],float); u=np.asarray(g['u'],float)
m_bg=float(g['m_bg']); E2=(Hc/a)**2
y2=m_bg*m_bg*u*u/(6.0*E2)
w=(x*x-y2)/(x*x+y2)
keep=(a>=1e-4)&np.isfinite(w)
at=np.ascontiguousarray(a[keep]); wt=np.ascontiguousarray(w[keep])
for nnu in (float(g['neff']), float(g['neff_eff'])):
    p=camb.CAMBparams()
    p.set_cosmology(H0=100*h,ombh2=ob*h*h,omch2=oc*h*h,omk=0.0,tau=0.054,mnu=0.0,num_massive_neutrinos=0,nnu=nnu)
    p.DarkEnergy.set_w_a_table(at,wt); p.DarkEnergy.use_tabulated_w=True
    p.DarkEnergy.cs2=1.0
    p.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
    p.set_accuracy(AccuracyBoost=2.0); p.Accuracy.BessIntBoost=10.0
    p.set_for_lmax(2508,lens_potential_accuracy=2,nonlinear=False)
    p.DoLensing=True; p.SourceTerms.limber_phi_lmin=10**6
    t=time.time(); res=camb.get_results(p)
    zs=np.array([0.0,0.5,1.0,2.0,5.0,10.0,100.0,500.0,1000.0,1089.3])
    Hcamb=np.asarray(res.h_of_z(zs),float)
    H0_MPC=100.0*h/299792.458
    rel=[]
    for zz,hc in zip(zs,Hcamb):
        aa=1.0/(1.0+zz)
        est=float(np.interp(aa,a,Hc/a))
        rel.append(hc/H0_MPC/est-1)
    d=res.get_derived_params()
    zstar=float(d['zstar']); chi=float(res.angular_diameter_distance(zstar))*(1+zstar)
    pp=res.get_lens_potential_cls(lmax=2508,raw_cl=True)[:,0]
    unl=res.get_unlensed_scalar_cls(lmax=2508,CMB_unit='muK',raw_cl=True)
    print('nnu',nnu,'elapsed',time.time()-t)
    print(' H rel',['%+.2e'%r for r in rel])
    print(' z* %.8f (bg %.8f) r* %.8f (bg %.8f) rdrag %.8f (bg %.8f) chi* %.5f (bg %.5f)'%(
      zstar,float(g['zstar']),float(d['rstar']),float(g['rstar']),float(d['rdrag']),float(g['rdrag']),chi,float(g['zstar'])*0+14058.12209723896))
    print(' TT220',float(unl[220,0]),'PP2,100,500,1000,2500',[float(pp[L]) for L in (2,100,500,1000,2500)])
    if nnu==float(g['neff_eff']):
        dtr=res.get_cmb_transfer_data('scalar')
        Ls=np.asarray(dtr.L,dtype=int); q=np.asarray(dtr.q); T=dtr.delta_p_l_k
        np.savez('/tmp/opencode/dc0_camb_cs2_1_eff.npz',pp=pp,unl=unl,at=at,wt=wt,T=T,q=q,Ls=Ls,
                 zstar=zstar,rstar=float(d['rstar']),rdrag=float(d['rdrag']),chi=chi)
