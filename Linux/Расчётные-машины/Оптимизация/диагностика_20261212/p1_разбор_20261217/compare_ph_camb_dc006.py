import numpy as np, camb, time
from camb.initialpower import InitialPowerLaw
D='Данные-КМВ/'
g=np.load(D+'cmb_bg_family_m09_dc006_ai1e8.npz',allow_pickle=True)
h=float(g['h']); ob=float(g['Ob']); oc=float(g['Oc']); nnu=float(g['neff'])
t=np.load('/tmp/opencode/wtable_dc006_3oc.npz'); at=t['at']; wt=t['wt']
p=np.load(D+'cmb11b_cl_family_l2708_20261216_r2.npz',allow_pickle=True)
PH=p['PH']; ks=p['ks']; print('loaded',PH.shape,ks[0],ks[-1])
for cs2 in (0.0,1.0):
    pc=camb.CAMBparams()
    pc.set_cosmology(H0=100*h,ombh2=ob*h*h,omch2=oc*h*h,omk=0,tau=0.054,mnu=0,num_massive_neutrinos=0,nnu=nnu)
    pc.DarkEnergy.set_w_a_table(at,wt); pc.DarkEnergy.use_tabulated_w=True; pc.DarkEnergy.cs2=cs2
    pc.InitPower=InitialPowerLaw(As=2.1e-9,ns=0.965,pivot_scalar=0.05)
    pc.set_accuracy(AccuracyBoost=2.0); pc.Accuracy.BessIntBoost=10.0
    pc.set_for_lmax(2508,lens_potential_accuracy=2,nonlinear=False)
    pc.DoLensing=True; pc.SourceTerms.limber_phi_lmin=10**6
    tt=time.time(); res=camb.get_results(pc); print('cs2',cs2,'elapsed',time.time()-tt)
    dtr=res.get_cmb_transfer_data('scalar')
    Ls=np.asarray(dtr.L,dtype=int); q=np.asarray(dtr.q); T=dtr.delta_p_l_k
    np.savez_compressed(f'/tmp/opencode/camb_T_dc006_cs2_{cs2:g}.npz',Ls=Ls,q=q,T=T)
    # interpolate -1.5*T[2] in ln q to ks
    lq=np.log(q); lk=np.log(ks)
    Lsel=[2,3,5,10,30,50,100,500,1000,1500,2000,2500]
    print(' L   idx/k       ratio our/(-1.5*T2) for cs2',cs2)
    for L in Lsel:
        j=np.where(Ls==L)[0]
        if len(j)==0: continue
        j=j[0]
        ref=-1.5*np.interp(lk,lq,T[2,j,:])
        for i in [0,40,80,100,200,400,700,1000,1500,2000,2266]:
            if i>=len(ks): continue
            r=PH[i,L-2]/ref[i] if ref[i]!=0 else np.nan
            if i in (0,40,80,100,200,400,700,1000,1500,2000,2266):
                print(f'  L={L:4d} i={i:4d} k={ks[i]:.4e} our={PH[i,L-2]:+.5e} ref={ref[i]:+.5e} ratio={r:+.5f}')
