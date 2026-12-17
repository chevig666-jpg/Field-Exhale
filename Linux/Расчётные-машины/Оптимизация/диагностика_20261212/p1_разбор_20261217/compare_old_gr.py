import sys, numpy as np
sys.path.insert(0, 'Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
import camb
from camb.initialpower import InitialPowerLaw
D='Linux/Данные-КМВ/'
old=np.load(D+'cmb11b_cl_stage1_planck_weyl_l2708_bf_20261214.npz',allow_pickle=True)
bg=M.Bg(D+'cmb_bg_stage1_planck.npz'); M.set_h0(M.bg_h(bg))
print('h0',M.h0(),'bg keys h',M.bg_h(bg),'family',bg.family,'eta0',bg.eta0)
for kk in (0.0010299165,0.003,0.01,0.03,0.1):
    j=int(np.argmin(abs(old['ks']-kk)))
    kmpc=old['ks'][j]
    N=M.make_grid(); k=kmpc/M.h0()
    Y=M.solve_k(k,bg,N,numerical_mode='cand_R9_tc1e11')
    s=M.source_grid(k,Y,bg,N)
    ph=M.weyl_l_uniform(s,2708,k,n_uniform=10000)
    th=M.theta_l_uniform(s,2708,k,n_uniform=10000)
    eh=M.E_l_uniform(s,2708,k,n_uniform=10000)
    print('k',kmpc,'idx',j)
    for L in (2,3,10,100):
        print('  L',L,'old TH/PH',old['TH'][j,L-2],old['PH'][j,L-2],'new TH/PH',th[L-2],ph[L-2],'ratio',old['PH'][j,L-2]/ph[L-2])
