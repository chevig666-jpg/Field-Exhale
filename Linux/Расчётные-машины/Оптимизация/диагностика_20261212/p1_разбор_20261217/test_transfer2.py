import sys,time,numpy as np
sys.path.insert(0,'/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
import camb
from camb.initialpower import InitialPowerLaw
D='/root/Field-Exhale/Linux/Данные-КМВ/'
bg=M.Bg(D+'cmb_bg_stage1_planck.npz'); M.set_h0(M.bg_h(bg))
p=camb.CAMBparams()
p.set_cosmology(H0=100*M.bg_h(bg),ombh2=float(bg.Ob)*M.bg_h(bg)**2,omch2=float(bg.Oc)*M.bg_h(bg)**2,tau=0.054,mnu=0.0,num_massive_neutrinos=0)
p.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
p.set_for_lmax(2508,lens_potential_accuracy=2,nonlinear=False); p.DoLensing=True
res=camb.get_results(p); d=res.get_cmb_transfer_data('scalar')
Ls=np.asarray(d.L); q=np.asarray(d.q)
N=M.make_grid()
for kmpc in (0.01,0.0499505275466,0.05):
    k=kmpc/M.h0(); t=time.time()
    Y=M.solve_k(k,bg,N,numerical_mode='cand_R9_tc1e11')
    s=M.source_grid(k,Y,bg,N)
    ph=M.weyl_l_uniform(s,2708,k,n_uniform=80000)
    iq=int(np.argmin(abs(q-kmpc)))
    print('\nk_mpc',kmpc,'q',q[iq],'elapsed',time.time()-t)
    for L in (2,3,10,50,100,500,1000,2000,2500):
        if L not in Ls: continue
        j=np.where(Ls==L)[0][0]
        ref=d.delta_p_l_k[2,j,iq]
        print(f' L={L:4d} our={ph[L-2]:+.8e} camb={ref:+.8e} ratio={ph[L-2]/ref:+.6f}')
