"""IC1: regular adiabatic mode in the Newtonian gauge, evaluated at one epoch.

Candidate for a LOCAL test only. Does not replace initial_tc or change C0.
No transfer functions, spectra or fitting. See prereg_C_initial_20261222.md.
N=ln(a), t=a/a_s, r=k/H_conf, X=du/dN. All momenta k are in H0 units here.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import exp, fsum, isfinite, log, sqrt

import numpy as np
from scipy.linalg import solve_banded

from c_linear_sync import LayoutTC

Z = 1.5  # Phi - D_gamma/4 outside the horizon. 4*pi/Z**2 = 16*pi/9.
ORDER = 80


def _prod(a, b, n):
    """Coefficient of t**n in a*b. Entries not yet assigned are zero."""
    return float(a[:n+1] @ b[n::-1])


def _finite(*args):
    if not all(np.isfinite(x).all() for x in args):
        raise ValueError("nonfinite IC series")


@dataclass(frozen=True)
class Epoch:
    """One local background sample. b,c use radiation rather than critical density."""
    a: float
    H: float
    beta: float
    f: float
    b: float
    c: float
    u: float
    X: float
    alpha: float
    rad0: float

    @classmethod
    def read(cls, bg, a):
        if not (bg.a[0] <= a <= 1.e-5) or bg.m_pert != bg.m_bg:
            raise ValueError("epoch outside early table/domain or mass mismatch")
        t = log(a)
        rad = bg.Og + bg.Onu
        record = cls(a, float(bg.Hc(t)), bg.dc, bg.Onu/rad, a*bg.Ob/rad,
                     float(bg.rc(t))*a**4/(3*rad), float(bg.u(t)),
                     sqrt(6)*float(bg.x(t)), (bg.m_bg*a*a)**2/rad, rad)
        _finite(*vars(record).values())
        if min(record.H,record.c,record.b,record.rad0)<=0 or not 0<=record.f<1:
            raise ValueError("invalid table normalization")
        return record

    @classmethod
    def radiation(cls, f):
        # t=1 is a unit reference time for the analytic radiation-only test.
        return cls(1.,1.,0.,f,0.,0.,0.,0.,0.,1.)

    @property
    def J(self):
        return self.rad0/(self.a*self.H)**2

    @property
    def eps(self):
        return .5*((4+3*(self.b+self.c))*self.J+self.X**2)

    @property
    def Xp(self):
        return -(3-self.eps)*self.X-self.J*(self.alpha*self.u+3*self.beta*self.c)

    @property
    def field_scale(self):
        return max(1.e-9,abs(self.X),abs(self.Xp),3*abs(self.beta*self.c*self.J),
                   abs(self.alpha*self.u*self.J))

    def wave(self,k):
        if not isfinite(k) or k < 0:
            raise ValueError("nonnegative finite wave number required")
        return k*self.a/sqrt(self.rad0)


@dataclass
class Mode:
    """Endpoint with W_i = v_i/r, S = P_nu/r², G contains physical l>=3."""
    phi: float
    dg: float
    dn: float
    dc: float
    wg: float
    wn: float
    wc: float
    S: float
    G: np.ndarray
    chi: float
    chip: float

    def raw(self, k, epoch):
        if not isfinite(k) or k<=0:
            raise ValueError("physical TC data require positive k")
        lay=LayoutTC(len(self.G)+2)
        r=k/epoch.H
        y=np.empty(lay.size)
        y[lay.Phi]=self.phi
        y[lay.Dg],y[lay.Dr],y[lay.Dc]=self.dg,self.dn,self.dc
        y[lay.qg]=(4./3.)*r*self.wg
        y[lay.qr]=(4./3.)*r*self.wn
        y[lay.vc]=r*self.wc
        y[lay.Pr]=r*r*self.S
        y[lay.G:lay.G+lay.nG]=self.G
        y[lay.chi],y[lay.chip]=self.chi,self.chip
        _finite(y)
        return y

    def psi(self, e):
        return self.phi-3*e.f*e.J*self.S


def _expansion(e, nmax, u0, c1):
    """Regular FRW expansion about radiation domination; no spline extrapolation.

    b,c = rho_b,c/rho_rad, D = a^4 E² / Omega_rad, J=1/D,
    h+1 = d ln H_conf/dN + 1 = 2-epsilon, epsilon = -d ln E/dN.
    The scalar background decaying mode at finite a_i is handled at matching.
    """
    u,X,XX,b,c,D,J,hp,M,Mu,C = np.zeros((11,nmax+1))
    u[0]=u0
    b[1],c[1]=e.b,c1
    D[0]=J[0]=1.
    for n in range(1,nmax+1):
        if n>1:
            c[n]=e.beta*_prod(X,c,n)/(n-1)
        XX[n]=_prod(X,X,n)
        D[n]=b[n]+c[n]+_prod(XX,D,n)/6.
        if n>=4:
            D[n]+=e.alpha*_prod(u,u,n-4)/6.
        J[n]=-_prod(D,J,n)
        C[n]=3*_prod(c,J,n)
        hp[n]=-2*J[n]-.5*(3*e.b*J[n-1]+C[n]+XX[n])
        if n>=4:
            M[n]=e.alpha*J[n-4]
            Mu[n]=e.alpha*_prod(J,u,n-4)
        X[n]=(-_prod(hp,X,n)-Mu[n]-e.beta*C[n])/(n+1)
        u[n]=X[n]/n
    _finite(u,X,c,D,J,hp,M,Mu,C)
    return u,X,c,D,J,hp,M,Mu,C


class InitialSeries:
    """Direct Frobenius solution. Each requested epoch owns its boundary data.

    The stored background has X(a_i)=0 at finite a_i. Anchor u and c to
    this endpoint, retaining the difference in X as an explicit diagnostic.
    This is a local early-time approximation, not an exact regular past for
    that finite-a_i solution.
    """
    def __init__(self, epoch, order=ORDER):
        if type(order) is not int or order<8 or order>100:
            raise ValueError("unsupported polynomial order")
        e=self.e=epoch
        self.order=order
        if not 0<=e.f<1 or e.rad0<=0 or e.H<=0 or e.a<=0:
            raise ValueError("invalid epoch")
        c1,u0=e.c,e.u
        # Boundary identities c(1)=c1*exp(beta*(u(1)-u0)) and u(1)=u_table.
        # Nothing here depends on perturbations or on a predicted spectrum.
        for _ in range(6):
            u,X,c,D,J,hp,M,Mu,C=_expansion(e,order,u0,c1)
            change=fsum(u[1:])
            u0=e.u-change
            c1=e.c*exp(-e.beta*change)
        u,X,c,D,J,hp,M,Mu,C=_expansion(e,order,u0,c1)
        self.J,self.hp,self.C,self.M,self.X=J,hp,C,M,X
        self.force=Mu+e.beta*C
        self.bg_error={
            'H_rel':abs(sqrt(fsum(D)*e.J)-1.),
            'u_rel':abs(fsum(u)-e.u)/abs(e.u) if e.u else abs(fsum(u)),
            'rho_c_rel':abs(fsum(c)-e.c)/e.c if e.c else abs(fsum(c)),
            'X_abs':abs(fsum(X)-e.X),
        }
        self.delta_X=e.X-fsum(X)
        self.delta_Xp=e.Xp-fsum(n*x for n,x in enumerate(X))
        self.pressure=np.zeros(order+1)   # R_b/(1+R_b)
        baryon=.75*e.b/(1.-e.f)
        self.pressure[1:]=baryon*(-baryon)**np.arange(order)
        self.Gamma=2*(1-e.f)*J
        self.Gamma[1:]+=1.5*e.b*J[:-1]
        self.Nu=2*e.f*J
        self.shifted=J.copy()
        self.shifted[0]=0
        self.matrices=np.array([
            [[n+1,  -2*(1-e.f), -2*e.f,  -3*e.f],
             [-2.,  n+1,        0.,      3*e.f],
             [-2.,  0.,         n+1,     3*e.f],
             [0.,   0.,        -8./15.,  n+2]]
            for n in range(1,order+1)])
        # n=1: row 1 + (1-f)*row 2 + f*row 3 vanishes. Since r²=O(t²),
        # use the adiabatic clock Phi_1 + Wg_1 = 0 and verify momentum below.
        self.first_momentum=self.matrices[0,0].copy()
        self.matrices[0,0]=[1.,1.,0.,0.]
        zero=self._mode(0.,3,order)
        self.U=Z-zero.phi
        self.Up=zero.psi(e)-e.eps*self.U
        _finite(self.U,self.Up,self.delta_X,self.delta_Xp,*self.bg_error.values())

    def mode(self,k,lmax,order=None):
        """Scaled initial state, including the leading finite-a_i field correction."""
        end=self.order if order is None else order
        if not isinstance(lmax,(int,np.integer)) or lmax<3 or not 8<=end<=self.order:
            raise ValueError("invalid hierarchy or series truncation")
        K=self.e.wave(k)
        if K>12.0000001:
            raise ValueError("outside the tested domain K <= 12")
        s=self._mode(K,int(lmax),end)
        # Match the adiabatic displacement due to X_table-X_regular.
        # No division by k², by X, or by k²-3H²x² occurs in this map.
        s.chi+=self.delta_X*self.U
        s.chip+=self.delta_Xp*self.U+self.delta_X*self.Up
        s.dc+=self.e.beta*self.delta_X*self.U
        _finite(*vars(s).values())
        return s

    def state(self,k,lmax,order=None):
        return self.mode(k,lmax,order).raw(k,self.e)

    def _mode(self,K,lmax,end):
        """Regular coefficient recurrence, including all neutrino multipoles.

        Y_l=K**(l-2)*F_l/r**l for l>=2. Thus S=Y_2 and the
        upward neighbour always has a t**2 factor. No large r**l
        is needed when reconstructing the physical multipoles.
        """
        e=self.e
        hp,J,C=self.hp,self.J,self.C
        P=self.pressure
        dims=self.order+1
        phi,psi,dg,dn,dc,wg,wn,wc,chi,pi,source=np.zeros((11,dims))
        Y=np.zeros((dims,lmax-1))
        S=Y[:,0]
        ell=np.arange(3,lmax+1,dtype=float)
        sub=K*ell/(2*ell+1)
        sup=(ell+1)/(2*ell+1)
        band=np.zeros((2,len(ell)))
        band[1,:-1]=-sub[1:]
        kr=np.zeros(dims)
        kr[2:]=K*J[:-2]                 # r²/K, analytic even at K=0
        rr=K*kr
        V=Z/(3.+.8*e.f)
        wg[0]=wn[0]=wc[0]=V
        phi[0],psi[0]=Z-V,2.*V
        dg[0]=dn[0]=-4.*V
        dc[0]=-3.*V
        S[0]=(4./15.)*V
        Y[0,1:]=S[0]*np.cumprod(K/(2.*ell+1))
        for n in range(1,end+1):
            # Lower orders alone source the Klein-Gordon coefficient.
            chi[n]=(-_prod(hp,pi,n)-_prod(rr+self.M,chi,n)
                    +_prod(self.X,source,n)-2*_prod(self.force,psi,n)
                    -e.beta*_prod(C,dc,n))/(n*(n+1))
            pi[n]=n*chi[n]
            d_g=-(4./(3*n))*_prod(rr,wg,n)
            d_n=-(4./(3*n))*_prod(rr,wn,n)
            d_c=e.beta*chi[n]-_prod(rr,wc,n)/n
            slip=-3*e.f*_prod(self.shifted,S,n)
            mom=(_prod(self.Gamma,wg,n)+_prod(self.Nu,wn,n)
                 +.5*(_prod(C,wc,n)+_prod(self.X,chi,n)))
            gamma=.25*(d_g-_prod(P,dg,n))+_prod(hp-P,wg,n)+slip
            nu=.25*d_n-.5*_prod(rr,S,n)+_prod(hp,wn,n)+slip
            quad=2*_prod(hp,S,n)-.6*_prod(kr,Y[:,1],n)
            sol=np.linalg.solve(self.matrices[n-1],
                                [0. if n==1 else mom-slip,gamma,nu,quad])
            if n==1 and not abs(self.first_momentum@sol-(mom-slip))<=1.e-12:
                raise ValueError("first-order momentum consistency failed")
            phi[n],wg[n],wn[n],S[n]=sol
            psi[n]=phi[n]-3*e.f*S[n]+slip
            dg[n]=4*phi[n]+d_g
            dn[n]=4*phi[n]+d_n
            dc[n]=3*phi[n]+d_c
            wc[n]=(psi[n]+e.beta*chi[n]+_prod(hp-e.beta*self.X,wc,n))/(n+2)
            source[n]=n*(psi[n]+3*phi[n])
            # All lower multipoles at order n form a bidiagonal system.
            band[0]=ell+n
            rhs=ell*(hp[1:n+1]@Y[n-1::-1,1:])
            rhs[:-1]-=sup[:-1]*(kr[1:n+1]@Y[n-1::-1,2:])
            rhs[0]+=sub[0]*S[n]
            if lmax==3:
                Y[n,1]=rhs[0]/(n+3)
            else:
                Y[n,1:]=solve_banded((1,0),band,rhs,check_finite=False)
        # r/K = sqrt(J) at t=1. Use the actual background at the endpoint.
        ratio=sqrt(e.J)
        G=(K*ratio)**2*ratio**(ell-2)*Y[:end+1,1:].sum(axis=0)
        return Mode(fsum(phi),fsum(dg),fsum(dn),fsum(dc),fsum(wg),fsum(wn),
                    fsum(wc),fsum(S),G,fsum(chi),fsum(pi))


def initial_tc_regular(k, bg, a_start, lay_tc):
    """Candidate scalar API. No monkey-patching of the historical solver."""
    return InitialSeries(Epoch.read(bg,a_start)).state(k,lay_tc.lmax)
