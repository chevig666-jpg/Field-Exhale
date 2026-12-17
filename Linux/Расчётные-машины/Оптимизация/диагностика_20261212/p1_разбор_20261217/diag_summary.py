import numpy as np, json, hashlib
from pathlib import Path
from camb.correlations import lensed_cls
D=Path('/root/Field-Exhale/Linux/Данные-КМВ')
prod=dict(np.load(D/'cmb11b_cl_family_l2708_20261216_r2.npz',allow_pickle=True))
p1=dict(np.load(D/'camb_linear_ref_family_l2508_20261216.npz',allow_pickle=True))
glin=dict(np.load(D/'camb_gr_lin_control_20261216.npz',allow_pickle=True))
glens=dict(np.load(D/'camb_gr_lin_lensed_control_20261216.npz',allow_pickle=True))
gnl=dict(np.load(D/'camb_gr_nl_control_20261216.npz',allow_pickle=True))
LMAX=2708; LOUT=2508
lsm=np.arange(LMAX+1,dtype=float); fac=lsm*(lsm+1.0)/(2.0*np.pi)
lmax_conv=int(min(8000,LOUT+50+np.ceil((0.45*LOUT+400.0)*2.0)))
def lens(TT,EE,TE,pp):
    cls_in=np.zeros((LMAX+1,4))
    cls_in[2:2+len(TT),0]=TT*fac[2:2+len(TT)]
    cls_in[2:2+len(EE),1]=EE*fac[2:2+len(EE)]
    cls_in[2:2+len(TE),3]=TE*fac[2:2+len(TE)]
    c=np.zeros(LMAX+1); c[2:2+len(pp)]=(lsm[2:2+len(pp)]*(lsm[2:2+len(pp)]+1.0))**2*pp/(2.0*np.pi)
    out=lensed_cls(cls_in,c,lmax=lmax_conv,lmax_lensed=LOUT,sampling_factor=2.8,theta_max=np.pi/16.0,use_lensing_template=True,low_l_ee_taper=True)
    return {tag:out[2:,j]/fac[2:LOUT+1] for j,tag in ((0,'TT'),(1,'EE'),(3,'TE'))}
# inputs: arrays l=2..LOUT (len 2507)
def lensed_vs_ref(name, unl, pp, ref_lens):
    B=lens(unl['TT'],unl['EE'],unl['TE'],pp)
    out={}
    lv=np.arange(30,1001)
    for tag in ('TT','EE'):
        bands=[]
        for lo,hi,inc in [(30,50,False)]+[(lo,lo+50,lo+50==1000) for lo in range(50,1000,50)]:
            m=(lv>=lo)&(lv<=hi if inc else lv<hi)
            sB=float(np.sum(B[tag][lv[m]-2])); sR=float(np.sum(ref_lens[tag][lv[m]-2]))
            bands.append(100*abs(sB-sR)/sR)
        out[tag]={'band_max_pct':max(bands),'bands_pct':bands}
    # TE metric max|diff|/max|ref|
    te=np.max(np.abs(B['TE'][lv-2]-ref_lens['TE'][lv-2]))/np.max(np.abs(ref_lens['TE'][lv-2]))
    te2=np.max(np.abs(B['TE'][2:1001-2]-ref_lens['TE'][2:1001-2]))/np.max(np.abs(ref_lens['TE'][2:1001-2]))
    out['TE']={'metric_pct':100*te,'diag_l2_1000_pct':100*te2}
    return out
# GR operator validation
gr_unl={tag:glens[f'Cl_GR_lin_unl_{tag}_uK2'][2:LOUT+1] for tag in ('TT','EE','TE')}
gr_pp=glens['Cl_GR_lin_PP_linear'][2:LOUT+1]
gr_ref={tag:glens[f'Cl_GR_lin_lens_{tag}_uK2'][2:LOUT+1] for tag in ('TT','EE','TE')}
res_gr=lensed_vs_ref('GR',gr_unl,gr_pp,gr_ref)
# family operator validation: CAMB family unlensed + CAMB family PP vs CAMB family lensed
fam_unl={tag:p1[f'Cl_camb_{tag}_uK2_linear_family'][2:LOUT+1] for tag in ('TT','EE','TE')}
fam_pp=p1['Cl_camb_PP_linear_family'][2:LOUT+1]
fam_ref={tag:p1[f'Cl_camb_{tag}_lens_uK2_linear_family'][2:LOUT+1] for tag in ('TT','EE','TE')}
res_fam=lensed_vs_ref('FAM',fam_unl,fam_pp,fam_ref)
# exact P1 ratios and band failures
ours_pp=prod['Cl_PP_dimless']; ref_pp=p1['Cl_camb_PP_linear_family'][2:2509]
r=ours_pp[:2507]/ref_pp
p1_bands=[]
lv_L=np.arange(2,2509)
for lo in range(2,2508,50):
    hi=min(lo+50,2509)
    rel=100*(np.sum(ours_pp[lo-2:hi-2])/np.sum(ref_pp[lo-2:hi-2])-1)
    thr=0.5 if hi<=2000 else 1.0
    p1_bands.append({'lo':lo,'hi':hi,'rel_pct':float(rel),'threshold_pct':thr,'pass':bool(abs(rel)<=thr)})
pt_thr=np.where(lv_L<=2000,1.0,1.5)
pt_fail=lv_L[np.abs(100*(r-1))>pt_thr]
summary={
 'pipeline_GR':res_gr,'pipeline_FAM':res_fam,
 'P1':{'L2_pct':100*(r[0]-1),'L10_pct':100*(r[8]-1),'L50_pct':100*(r[48]-1),'L100_pct':100*(r[98]-1),'L500_pct':100*(r[498]-1),'L1000_pct':100*(r[998]-1),'L2000_pct':100*(r[1998]-1),'L2500_pct':100*(r[2498]-1),
       'band_max_le2000_pct':max([abs(b['rel_pct']) for b in p1_bands if b['hi']<=2000]),
       'band_max_gt2000_pct':max([abs(b['rel_pct']) for b in p1_bands if b['lo']>=2000]),
       'point_max_le2000_pct':100*np.max(np.abs(r[:1999]-1)),
       'point_max_gt2000_pct':100*np.max(np.abs(r[1999:]-1)),
       'bands_fail_0.5':[b for b in p1_bands if not b['pass'] and b['threshold_pct']==0.5],
       'bands_fail_1.0':[b for b in p1_bands if not b['pass'] and b['threshold_pct']==1.0],
       'point_fail_count':int(len(pt_fail)),'point_fail_first':int(pt_fail[0]),'point_fail_last':int(pt_fail[-1])},
}
print(json.dumps(summary,indent=1,ensure_ascii=False))
json.dump(summary,open('/tmp/opencode/diag_summary.json','w'),indent=1,ensure_ascii=False)
