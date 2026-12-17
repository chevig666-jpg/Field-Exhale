import importlib.util, time, numpy as np
from pathlib import Path
P=Path('/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b.py')
spec=importlib.util.spec_from_file_location('cmb11b_mod',P)
M=importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
D=Path('/root/Field-Exhale/Linux/Данные-КМВ')
k_mpc=0.0009423358189215592
N=M.make_grid()
for bgname in ('cmb_bg_family_m09_dc006_ai1e8.npz','cmb_bg_family_m09_dc006_dcpert0.npz','cmb_bg_family_m09_dc000.npz'):
    t=time.time()
    b=M.Bg(D/bgname)
    M.set_h0(M.bg_h(b))
    M.A_TC=4.999750012499375e-05; M.A_START=1e-6
    k=k_mpc/M.h0()
    stats={}
    Y=M.solve_k(k,b,N,numerical_mode='cand_R9_tc1e11',stats=stats,jac_sparsity=M.jac_pattern(M.LMAX,3))
    source=M.source_grid(k,Y,b,N)
    phi=M.weyl_l_uniform(source,2708,k,n_uniform=80000)
    print(bgname,'k_conf=%.6f'%k,'nfev',stats,'elapsed %.1f s'%(time.time()-t))
    for L in (2,5,10,30,50,100,200,500,1000,2000):
        print('  L=%4d PH=%+.8e'%(L,phi[L-2]))
    np.save('/tmp/opencode/ph_'+bgname.replace('.npz','')+'.npy',phi)
