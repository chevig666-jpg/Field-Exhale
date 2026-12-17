import sys, time, json
import numpy as np
sys.path.insert(0,'/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
import camb
from camb.initialpower import InitialPowerLaw
D='/root/Field-Exhale/Linux/Данные-КМВ/'
BG=D+'cmb_bg_family_m09_dc000_ai1e8.npz'
g=np.load(BG,allow_pickle=True)
a=np.asarray(g['a'],float); Hc=np.asarray(g['H_conf'],float)
h=float(g['h']); ob=float(g['Ob']); oc=float(g['Oc']); nnu=float(g['neff'])
x=np.asarray(g['x'],float); u=np.asarray(g['u'],float)
m_bg=float(g['m_bg']); m_pert=float(g['m_pert'])
E2=(Hc/a)**2
y2=m_bg*m_bg*u*u/(6.0*E2)
w=(x*x-y2)/(x*x+y2)
keep=(a>=1e-4)&np.isfinite(w)
at=np.ascontiguousarray(a[keep]); wt=np.ascontiguousarray(w[keep])
print('w table exact: min/max',wt.min(),wt.max(),'w(a=1)',wt[-1],'at start',wt[0],'n',len(at))
# also compare with table derived from rho_phi stored differences
rho_phi=3*(E2*(x*x+y2))
print('rho_phi endpoints',rho_phi[0],rho_phi[-1])
# check Friedmann match: rho_c etc
rc=np.asarray(g['rho_c'],float); rb=np.asarray(g['rho_b'],float); rg=np.asarray(g['rho_g'],float); rn=np.asarray(g['rho_nu'],float)
print('residual of 3E2 - (rc+rb+rg+rn+rho_phi) early:', (3*E2-(rc+rb+rg+rn+rho_phi))[0])
# CAMB params
p=camb.CAMBparams()
p.set_cosmology(H0=100*h,ombh2=ob*h*h,omch2=oc*h*h,omk=0.0,tau=0.054,mnu=0.0,num_massive_neutrinos=0,nnu=nnu)
p.DarkEnergy.set_w_a_table(at,wt); p.DarkEnergy.use_tabulated_w=True
p.DarkEnergy.cs2=1.0
p.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
p.set_accuracy(AccuracyBoost=2.0); p.Accuracy.BessIntBoost=10.0
p.set_for_lmax(2508,lens_potential_accuracy=2,nonlinear=False)
p.DoLensing=True; p.SourceTerms.limber_phi_lmin=10**6
t=time.time(); res=camb.get_results(p); print('camb elapsed',time.time()-t)
d=res.get_derived_params(); zs=float(d['zstar']); chi=float(res.angular_diameter_distance(zs))*(1+zs)
print('derived z* %.8f (bg %.8f) r* %.8f (bg %.8f) rdrag %.8f (bg %.8f) chi* %.5f'%(
 zs,float(g['zstar']),float(d['rstar']),float(g['rstar']),float(d['rdrag']),float(g['rdrag']),chi))
# H(z) comparison
zsamp=np.array([0.0,0.5,1.0,2.0,5.0,10.0,100.0,500.0,1000.0,1089.3])
Hcamb=np.asarray(res.h_of_z(zsamp),float)
H0_MPC=100.0*h/299792.458
for zz,Hc_ in zip(zsamp,Hcamb):
    aa=1.0/(1.0+zz)
    E_st=float(np.interp(aa,a,Hc/a))
    print(' z=%8.4f H/H0 camb=%.8f stored=%.8f rel=%+.3e'%(zz,Hc_/H0_MPC,E_st,Hc_/H0_MPC/E_st-1))
# lens potential spectrum
pp=res.get_lens_potential_cls(lmax=2508,raw_cl=True)[:,0]
unl=res.get_unlensed_scalar_cls(lmax=2508,CMB_unit='muK',raw_cl=True)
lens=res.get_lensed_scalar_cls(lmax=2508,CMB_unit='muK',raw_cl=True)
print('CAMB PP L=2,10,100,500,1000,2000,2500:',[float(pp[L]) for L in (2,10,100,500,1000,2000,2500)])
# transfer data
dtr=res.get_cmb_transfer_data('scalar')
Ls=np.asarray(dtr.L,dtype=int); q=np.asarray(dtr.q); T=dtr.delta_p_l_k
print('transfer shapes',dtr.NumSources,T.shape,'q',q[0],q[-1],len(q),'L',Ls[0],Ls[-1])
# reconstruct Cl from T[2] and primordial power on q grid, compare to pp
# Try conventions: CAMB's delta_p_l_k[2,L,q] and C_L = 4pi int dlnk P_R T^2? maybe with k^? 
# Use trapezoid on log q. Here q is in Mpc^-1? q from transfer data likely in Mpc^-1.
# Try integral: (16pi/9)? no use general factor fit.
def reconstruct(T2):
    base=(q/0.05)**(0.965-1.0)
    # integrate over ln q using trapezoid
    out=np.empty(len(Ls))
    for j,L in enumerate(Ls):
        arr=T2[j,:]**2*base
        out[j]=np.trapezoid(arr,x=np.log(q))
    return out
prefT=reconstruct(T[2])
for L in (2,10,100,500,1000):
    j=np.where(Ls==L)[0]
    if len(j):
        j=j[0]
        print(' L=%4d pp_camb=% .6e rec_raw=% .6e ratio=%.6g'%(L,pp[L],prefT[j],pp[L]/prefT[j] if prefT[j]!=0 else np.nan))
# save
np.savez('/tmp/opencode/dc0_camb_cs2_1.npz',pp=pp,unl=unl,lens=lens,at=at,wt=wt,T=T,q=q,Ls=Ls)
