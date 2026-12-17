import sys, numpy as np
sys.path.insert(0, 'Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
D='Linux/Данные-КМВ/'
k_mpc=0.009962794928651134
old_gr=np.load(D+'cmb11b_cl_stage1_planck_weyl_l2708_bf_20261214.npz',allow_pickle=True)
old_fam=np.load(D+'cmb11b_cl_family_l2708_20261216_r2.npz',allow_pickle=True)
i_old=int(np.argmin(abs(old_gr['ks']-k_mpc)))
print('old idx',i_old,'k',old_gr['ks'][i_old],'old GR TH2,EH2,PH2',old_gr['TH'][i_old,0],old_gr['EH'][i_old,0],old_gr['PH'][i_old,0])
print('old FAM TH2,EH2,PH2',old_fam['TH'][i_old,0],old_fam['EH'][i_old,0],old_fam['PH'][i_old,0])

for label,fn in [('GR','cmb_bg_stage1_planck.npz'),('FAM','cmb_bg_family_m09_dc006_ai1e8.npz')]:
    bg=M.Bg(D+fn); M.set_h0(M.bg_h(bg)); k=k_mpc/M.h0(); N=M.make_grid()
    Y=M.solve_k(k,bg,N,numerical_mode='cand_R9_tc1e11')
    s=M.source_grid(k,Y,bg,N)
    th=M.theta_l_uniform(s,2708,k,n_uniform=10000)
    eh=M.E_l_uniform(s,2708,k,n_uniform=10000)
    ph=M.weyl_l_uniform(s,2708,k,n_uniform=10000)
    print('\n',label,'h',M.bg_h(bg),'k',k,'TH2,3,10',th[0],th[1],th[8],'EH2',eh[0],'PH2,3,10',ph[0],ph[1],ph[8])
    a=np.exp(N)
    for aa in (1e-4,1e-3,0.01,0.05,0.1,0.3,0.5,0.8,1.0):
        j=int(np.argmin(abs(a-aa)))
        print('  a=%.4g Phi=% .5e Psi=% .5e Phi_W=% .5e mono=% .5e isw=% .5e dop=% .5e quad=% .5e'%(
            a[j],s['Phi'][j],s['Psi'][j],0.5*(s['Phi'][j]+s['Psi'][j]),s['mono'][j],s['isw'][j],s['dop'][j],s['quad'][j]))
