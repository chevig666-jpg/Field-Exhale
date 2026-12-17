import sys, os, numpy as np
sys.path.insert(0, 'Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
import camb
from camb.initialpower import InitialPowerLaw

bg = M.Bg('Linux/Данные-КМВ/cmb_bg_stage1_planck.npz')
M.set_h0(M.bg_h(bg))
print('bg h', M.bg_h(bg), 'family', getattr(bg,'family',None))

p = camb.CAMBparams()
p.set_cosmology(H0=100*M.bg_h(bg), ombh2=float(bg.Ob)*M.bg_h(bg)**2,
                omch2=float(bg.Oc)*M.bg_h(bg)**2, tau=0.054, mnu=0.0,
                num_massive_neutrinos=0)
p.set_for_lmax(2508, lens_potential_accuracy=2, nonlinear=False)
p.DoLensing = True
p.InitPower = InitialPowerLaw(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
r = camb.get_results(p)
d = r.get_cmb_transfer_data('scalar')
Ls = np.asarray(d.L, dtype=int)
q = np.asarray(d.q)

for k_mpc in (0.001, 0.01, 0.05):
    k = k_mpc / M.h0()
    N = M.make_grid()
    Y = M.solve_k(k, bg, N, numerical_mode='cand_R9_tc1e11')
    s = M.source_grid(k, Y, bg, N)
    ph = M.weyl_l_uniform(s, 2508, k, n_uniform=10000)
    iq = int(np.argmin(abs(q - k_mpc)))
    ref = d.delta_p_l_k[2, :, iq]
    sel = (Ls >= 2) & (Ls <= 2508)
    L2 = Ls[sel]; ref2 = ref[sel]
    rat = ph[L2-2] / ref2
    m = np.abs(ref2) > 0.05*np.max(np.abs(ref2))
    print(f'k={k_mpc} (iq={iq}, q={q[iq]:.6g}) ratio median={np.median(rat[m]):.8f} '
          f'std={np.std(rat[m]):.3e} min={rat[m].min():.6f} max={rat[m].max():.6f}')
    for L in (2,3,10,100,500,1000,2000,2500):
        j = np.where(L2==L)[0]
        if len(j):
            j=j[0]
            print(f'  L={L:4d} our={ph[L-2]: .6e} camb={ref2[j]: .6e} ratio={rat[j]:.8f}')
