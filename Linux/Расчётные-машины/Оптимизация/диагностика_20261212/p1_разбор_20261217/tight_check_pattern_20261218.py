import sys, numpy as np
sys.path.insert(0,'/root/Field-Exhale/Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
from scipy.sparse import csc_matrix

def tight(lmax):
    nJ=lmax-2; d0=3+nJ; g0=d0+7; e0=g0+nJ; nE=lmax-1; t0=e0+nE; n=t0+3
    rows=[]; cols=[]
    def add(r,cs):
        for c in cs: rows.append(r); cols.append(c)
    J0=3; G0=g0; E0=e0; chi=t0; chip=t0+1; Phi=t0+2
    qg,Pg=1,2; Dg=0; Dc=d0; vc=d0+1; Db=d0+2; vb=d0+3; Dr=d0+4; qr=d0+5; Pr=d0+6
    dep_phip=[qg,qr,vb,vc,chi,Phi,Pg,Pr]
    dep_psip=dep_phip+[J0,E0,G0]
    dep_dchip=dep_psip+[chip,chi,Dc]
    add(0,dep_phip+[qg]); add(1,[Dg,qg,Pg,Pr,Phi]); add(2,[J0,qg,Pg,E0])
    for k in range(nJ):
        r=J0+k; add(r,[r]); add(r,[Pg] if k==0 else [J0+k-1])
        if k<nJ-1: add(r,[J0+k+1])
    add(Dc,dep_phip+[vc,chip]); add(vc,[Phi,Pg,Pr,vc,chi]); add(Db,dep_phip+[vb])
    add(vb,[Phi,Pg,Pr,qg,vb]); add(Dr,dep_phip+[qr]); add(qr,[Pr,Dr,Phi,Pg]); add(Pr,[G0,qr])
    for k in range(nJ):
        r=G0+k; add(r,[r]); add(r,[Pr] if k==0 else [G0+k-1])
        if k<nJ-1: add(r,[G0+k+1])
    add(E0,[Pg,E0,E0+1])
    for k in range(1,nE):
        r=E0+k; add(r,[E0+k-1,r])
        if k<nE-1: add(r,[E0+k+1])
    add(chi,[chip]); add(chip,dep_dchip); add(Phi,dep_phip)
    pairs=sorted(set(zip(rows,cols)))
    rr=np.array([p[0] for p in pairs]); cc=np.array([p[1] for p in pairs])
    return csc_matrix((np.ones(len(rr)),(rr,cc)),shape=(n,n))

pat=tight(M.LMAX)
b=M.Bg('/root/Field-Exhale/Linux/Данные-КМВ/cmb_bg_family_m09_dc000_ai1e8.npz')
M.set_h0(M.bg_h(b)); M.A_TC=1/20001.; M.A_START=1e-6
k=0.0020897495480133904/M.h0(); n=368
for t in [np.log(1/20001),-8.,-4.,0.]:
    f0=M.rhs_full_fam(t,np.zeros(n),k,b); J=np.zeros((n,n))
    for j in range(n):
        e=np.zeros(n); e[j]=1.0; J[:,j]=M.rhs_full_fam(t,e,k,b)-f0
    mask=pat.toarray()!=0
    out=np.argwhere((np.abs(J)>1e-12)&(~mask))
    print('t',t,'outside entries',out.tolist(),'vals',[float(J[r,c]) for r,c in out])
    # show row names
    nJ=M.LMAX-2; d0=3+nJ; g0=d0+7; e0=g0+nJ; t0=e0+(M.LMAX-1)
    def name(i):
        if i==0:return 'Dg'
        if i==1:return 'qg'
        if i==2:return 'Pg'
        if 3<=i<3+nJ:return f'J{i-3}'
        if i==d0:return 'Dc'
        if i==d0+1:return 'vc'
        if i==d0+2:return 'Db'
        if i==d0+3:return 'vb'
        if i==d0+4:return 'Dr'
        if i==d0+5:return 'qr'
        if i==d0+6:return 'Pr'
        if g0<=i<g0+nJ:return f'G{i-g0}'
        if e0<=i<e0+(M.LMAX-1):return f'E{i-e0}'
        return ['chi','chip','Phi'][i-t0]
    for r,c in out: print('  ',name(int(r)),name(int(c)),J[r,c])
