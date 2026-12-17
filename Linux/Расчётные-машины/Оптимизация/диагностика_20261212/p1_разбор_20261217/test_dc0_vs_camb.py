import sys, numpy as np
sys.path.insert(0, 'Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
import camb
from camb.initialpower import InitialPowerLaw

D='Linux/Данные-КМВ/'

def camb_transfer(bg, family, cs2=None):
    bg=bg.d if hasattr(bg,'d') else bg
    h=float(bg['h']) if 'h' in bg.files else 0.6890
    ob=float(bg['Ob']); oc=float(bg['Oc'])
    p=camb.CAMBparams()
    nnu=float(bg['neff']) if family else None
    kw=dict(H0=100*h,ombh2=ob*h*h,omch2=oc*h*h,omk=0,tau=0.054,mnu=0,
            num_massive_neutrinos=0)
    if nnu is not None: kw['nnu']=nnu
    p.set_cosmology(**kw)
    if family:
        a=np.asarray(bg['a'],float); hc=np.asarray(bg['H_conf'],float)
        rb=np.asarray(bg['rho_b'],float); rg=np.asarray(bg['rho_g'],float)
        rn=np.asarray(bg['rho_nu'],float)
        rde=3*hc**2/a**2 - 3*oc*a**-3 - rb-rg-rn
        w=-1.0-np.gradient(np.log(rde),np.log(a))/3.0
        keep=(a>=1e-4)&np.isfinite(w)
        at=np.ascontiguousarray(a[keep]); wt=np.ascontiguousarray(np.maximum(w[keep],-0.999))
        p.DarkEnergy.set_w_a_table(at,wt); p.DarkEnergy.use_tabulated_w=True
        p.DarkEnergy.cs2=cs2
    p.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
    p.set_accuracy(AccuracyBoost=2.0); p.Accuracy.BessIntBoost=10.0
    p.set_for_lmax(2508,lens_potential_accuracy=2,nonlinear=False)
    p.DoLensing=True
    r=camb.get_results(p)
    d=r.get_cmb_transfer_data('scalar')
    return np.asarray(d.L,dtype=int), np.asarray(d.q), np.asarray(d.delta_p_l_k[2])

def our_ph(bg_path, family, k_mpc):
    bg=M.Bg(bg_path)
    M.set_h0(M.bg_h(bg))
    k=k_mpc/M.h0()
    N=M.make_grid()
    Y=M.solve_k(k,bg,N,numerical_mode='cand_R9_tc1e11')
    s=M.source_grid(k,Y,bg,N)
    return M.weyl_l_uniform(s,2508,k,n_uniform=10000), bg

k_mpc=0.01
print('=== GR Planck')
bg_gr=M.Bg(D+'cmb_bg_stage1_planck.npz')
M.set_h0(M.bg_h(bg_gr))
k=k_mpc/M.h0()
Y=M.solve_k(k,bg_gr,M.make_grid(),numerical_mode='cand_R9_tc1e11')
s=M.source_grid(k,Y,bg_gr,M.make_grid())
ph_gr=M.weyl_l_uniform(s,2508,k,n_uniform=10000)
Lg,qg,tg=camb_transfer(bg_gr,False)
print('=== family dc000')
bg_f=M.Bg(D+'cmb_bg_family_m09_dc000_ai1e8.npz')
M.set_h0(M.bg_h(bg_f))
kf=k_mpc/M.h0()
Yf=M.solve_k(kf,bg_f,M.make_grid(),numerical_mode='cand_R9_tc1e11')
sf=M.source_grid(kf,Yf,bg_f,M.make_grid())
ph_f=M.weyl_l_uniform(sf,2508,kf,n_uniform=10000)
Lf,qf,tf=camb_transfer(bg_f,True,cs2=1.0)
print('h gr/fam',M.bg_h(bg_gr),M.bg_h(bg_f),'k H0 gr/fam',k,kf,'k_mpc',k_mpc)
for L in (2,3,10,30,100,300,500,800,1000,1500,2000,2500):
    jg=np.where(Lg==L)[0]; jf=np.where(Lf==L)[0]
    if not len(jg) or not len(jf): continue
    ig=int(np.argmin(abs(qg-k_mpc))); iff=int(np.argmin(abs(qf-k_mpc)))
    r_our=ph_f[L-2]/ph_gr[L-2]
    r_cam=tf[jf[0],iff]/tg[jg[0],ig]
    print(f'L={L:4d} our_fam={ph_f[L-2]: .6e} our_gr={ph_gr[L-2]: .6e} '
          f'R_our={r_our:.6f} R_camb={r_cam:.6f} rel={(r_our/r_cam-1)*100:+.3f}%')
