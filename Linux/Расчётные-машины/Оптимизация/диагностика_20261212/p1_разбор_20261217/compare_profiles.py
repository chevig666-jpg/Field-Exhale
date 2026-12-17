import sys, numpy as np
sys.path.insert(0, 'Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
D='Linux/Данные-КМВ/'
kmpc=0.01
for label,fn in [('GR','cmb_bg_stage1_planck.npz'),('FAM','cmb_bg_family_m09_dc006_ai1e8.npz'),('DC000','cmb_bg_family_m09_dc000_ai1e8.npz')]:
    b=M.Bg(D+fn); M.set_h0(M.bg_h(b)); k=kmpc/M.h0(); N=M.make_grid()
    Y=M.solve_k(k,b,N)
    s=M.source_grid(k,Y,b,N)
    ph=M.weyl_l_uniform(s,2708,k,n_uniform=10000)
    th=M.theta_l_uniform(s,2708,k,n_uniform=10000)
    print(label,'h',M.bg_h(b),'k',k,'eta0',b.eta0,'PH2,10,100',ph[0],ph[8],ph[98],'TH2',th[0])
    for aa in (1e-4,3e-4,1e-3,3e-3,0.01,0.03,0.1,0.3,0.6,1.0):
        j=int(np.argmin(abs(np.exp(N)-aa)))
        print('  a=%.4g Phi=% .5e Psi=% .5e PhiW=% .5e Dg=% .5e'%(np.exp(N)[j],s['Phi'][j],s['Psi'][j],0.5*(s['Phi'][j]+s['Psi'][j]),s['Dg'][j]))
