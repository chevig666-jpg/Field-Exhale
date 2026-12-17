import sys, numpy as np
sys.path.insert(0, 'Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
D='Linux/Данные-КМВ/'
for label,fn in [('GR','cmb_bg_stage1_planck.npz'),('FAM','cmb_bg_family_m09_dc006_ai1e8.npz')]:
    b=M.Bg(D+fn); M.set_h0(M.bg_h(b)); k=0.01/M.h0(); N=M.make_grid()
    print('\n',label,'N0',N[0],'N1',N[1],'a range exp',np.exp(N[0]),np.exp(N[-1]))
    print(' background at N0: Hc',b.Hc(N[0]),'rc',b.rc(N[0]),'rb',3*b.Ob*np.exp(N[0])**-3,'rg',3*b.Og*np.exp(N[0])**-4)
    Y=M.solve_k(k,b,N)
    s=M.source_grid(k,Y,b,N)
    # print first 15 grid points Dg etc
    for j in range(0,15,2):
        print(' j',j,'a',np.exp(N[j]),'Dg',Y[0,j] if Y.ndim>1 else None)
    # solve_k returns Y shape? print
    print('Y shape',Y.shape)
    break
