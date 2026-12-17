import sys, numpy as np
sys.path.insert(0, 'Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
bg=M.Bg('Linux/Данные-КМВ/cmb_bg_stage1_planck.npz')
M.set_h0(M.bg_h(bg))
k_mpc=0.009962794928651134
k=k_mpc/M.h0()
print('h0',M.h0(),'k',k)
N=M.make_grid()
for mode in ('LSODA','cand_R9_tc1e11'):
    try:
        Y=M.solve_k(k,bg,N,numerical_mode=mode)
        s=M.source_grid(k,Y,bg,N)
        ph=M.weyl_l_uniform(s,2708,k,n_uniform=10000)
        print(mode,'PH L2',ph[0],'L3',ph[1],'L10',ph[8],'L100',ph[98])
    except Exception as e:
        print(mode,'ERR',type(e).__name__,e)
