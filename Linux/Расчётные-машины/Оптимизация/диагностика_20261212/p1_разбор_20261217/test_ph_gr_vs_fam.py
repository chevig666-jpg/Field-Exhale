import importlib.util, time, numpy as np
from pathlib import Path
P=Path('/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация/cmb11b.py')
spec=importlib.util.spec_from_file_location('cmb11b_mod',P)
M=importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
D=Path('/root/Field-Exhale/Linux/Данные-КМВ')
k_mpc=0.0009423358189215592
N=M.make_grid()
# our GR solver on the dc006 family background
b=M.Bg(D/'cmb_bg_family_m09_dc006_ai1e8.npz')
b.family=False
M.set_h0(M.bg_h(b))
M.A_TC=4.999750012499375e-05; M.A_START=1e-6
k=k_mpc/M.h0()
stats={}
t=time.time()
# GR solver defaults: DOP853 tc, Radau full 1e-8/1e-12
Y=M.solve_k(k,b,N,stats=stats)
source=M.source_grid(k,Y,b,N)
phi=M.weyl_l_uniform(source,2708,k,n_uniform=80000)
print('our GR on dc006 bg: stats',stats,'elapsed %.1f s'%(time.time()-t))
for L in (2,5,10,30):
    print('  L=%4d PH=%+.10e'%(L,phi[L-2]))
np.save('/tmp/opencode/ph_ourGR_dc006.npy',phi)
