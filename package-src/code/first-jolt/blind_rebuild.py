#!/usr/bin/env python3
"""Blind rebuild of the suit/rod contact transient.
Axisymmetric full-wave FDTD (own C kernel, compiled on first run with clang) plus an
L-stable quasi-static solver on the same grid. Needs numpy, scipy, clang.
  python3 blind_rebuild.py            # main tables (sections 3), about 6 minutes
  python3 blind_rebuild.py --extras   # sweeps, window averages, reruns of the earlier scripts, about 15 minutes
"""
import subprocess, tempfile, sys, pickle, os
CSRC = r'''
#include <math.h>
#include <string.h>
#include <stdlib.h>
/* axisymmetric TM FDTD. Ez[i*(nz-1)+k], Er[i*nz+k], H[i*(nz-1)+k] */
void run(int nr,int nz,long nsteps,int every,double dt,
 const double*idr,const double*idz,const double*idzd,const double*cz_in,const double*cz_out,
 const double*caz,const double*cbz,const double*car,const double*cbr,
 const double*da,const double*db,
 double*Ez,double*Er,double*H,
 int nsw,const int*swk,const int*swidx,const double*swAL,const double*swRf,const double*swE0,double R0,double tr,
 int np,const int*pstart,const int*pfield,const int*pidx,const double*pw,double*out,double law,int flat,double*Rt)
{
  const double eps=8.8541878128e-12; int m=nz-1; long s=0;
  double*sv=(double*)malloc(sizeof(double)*(nsw+1));
  for(long n=0;n<nsteps;n++){
    for(int i=0;i<nr-1;i++){
      double*h=H+(size_t)i*m,*e0=Ez+(size_t)i*m,*e1=e0+m,*r=Er+(size_t)i*nz;
      for(int k=0;k<m;k++) h[k]=da[i]*h[k]+db[i]*((e1[k]-e0[k])*idr[i]-(r[k+1]-r[k])*idz[k]);
    }
    for(int j=0;j<nsw;j++) sv[j]=(swk[j]==0?Ez:Er)[swidx[j]];
    for(int i=0;i<nr-1;i++){
      double*e=Ez+(size_t)i*m,*h=H+(size_t)i*m;
      for(int k=0;k<m;k++){
        double c=cz_out[i]*h[k]; if(i>0) c-=cz_in[i]*H[(size_t)(i-1)*m+k];
        e[k]=caz[(size_t)i*m+k]*e[k]+cbz[(size_t)i*m+k]*c;
      }
      double*r=Er+(size_t)i*nz;
      for(int k=1;k<nz-1;k++) r[k]=car[(size_t)i*nz+k]*r[k]-cbr[(size_t)i*nz+k]*(h[k]-h[k-1])*idzd[k];
    }
    /* switched edges: implicit update; swAL = sigma*R product, sigma=swAL/R(t) */
    double t=(n+1)*dt, Rl=0;
    if(law>0){ /* published spark law: x = share of the gap filled by plasma, U = voltage left across the gap */
      double U=0,x=law*t; for(int j=0;j<nsw;j++) if(swk[j]==0 && swidx[j]<m) U+=(sv[j]+swE0[j])/idz[swidx[j]];
      U=fabs(U); if(U<1) U=1;
      if(flat){ if(x>1) x=1; Rl=1/(44e-6*sqrt(U)*x*x); } else { if(x>.99) x=.99; Rl=(1-x)/(37e-6*sqrt(U)*x); }
      if(Rl<1) Rl=1; }
    Rt[n]=0;
    for(int j=0;j<nsw;j++){
      double R=swRf[j];
      if(tr>0 && t<tr){ R=R0*exp(-t/tr*log(R0/swRf[j])); }
      if(law>0) R=Rl;
      Rt[n]=R;
      double sig=swAL[j]/R;
      int idx=swidx[j]; double c;
      if(swk[j]==0){int i=idx/m,k=idx%m; c=cz_out[i]*H[idx]; if(i>0) c-=cz_in[i]*H[idx-m]; Ez[idx]=(eps*sv[j]+dt*(c-sig*swE0[j]))/(eps+sig*dt);}
      else{int i=idx/nz,k=idx%nz; c=-(H[(size_t)i*m+k]-H[(size_t)i*m+k-1])*idzd[k]; Er[idx]=(eps*sv[j]+dt*(c-sig*swE0[j]))/(eps+sig*dt);}
    }
    if((n+1)%every==0){
      for(int p=0;p<np;p++){
        double v=0; for(int q=pstart[p];q<pstart[p+1];q++){
          const double*F= pfield[q]==0?Ez:(pfield[q]==1?Er:H); v+=pw[q]*F[pidx[q]];}
        out[s*np+p]=v;
      }
      s++;
    }
  }
  free(sv);
}
'''
import numpy as np, ctypes as ct, scipy.sparse as sp, scipy.sparse.linalg as sla, os
EPS=8.8541878128e-12; MU=4e-7*np.pi; C0=1/np.sqrt(EPS*MU); V0=-110e3
BUILD=tempfile.mkdtemp(prefix='blindfdtd_')
open(BUILD+'/fdtd.c','w').write(CSRC)
subprocess.run(['clang','-O3','-ffast-math','-march=native','-shared','-fPIC','-o',BUILD+'/libf.so',BUILD+'/fdtd.c'],check=True)
RS=0.35; HS=1.9
CFG=dict(Rdom=2.5,Rabs=1.5,smax=0.06)

def grid1d(marks, fine, hmax, grow):
    """marks: mandatory nodes. fine: list of (point,h0)."""
    marks=sorted(set(np.round(marks,9))); out=[marks[0]]
    def h(x): 
        v=hmax
        for p,h0 in fine: v=min(v,h0+grow*np.maximum(np.abs(x-p),0))
        return v
    for a,b in zip(marks[:-1],marks[1:]):
        xs=np.linspace(a,b,2001); dens=np.array([1/h(x) for x in xs])
        cum=np.concatenate([[0],np.cumsum(0.5*(dens[1:]+dens[:-1])*np.diff(xs))])
        n=max(1,int(np.ceil(cum[-1]-1e-6)))
        out+=list(np.interp(np.arange(1,n+1)*cum[-1]/n,cum,xs)); out[-1]=b
    return np.array(out)

class Geo:
    def __init__(s,a,L,d,zfine=(),f=1.0,Rdom=None,Rabs=None):
        Rdom=Rdom or CFG['Rdom']; Rabs=Rabs or CFG['Rabs']; s.Rdom=Rdom
        s.a=a; s.L=L; s.d=d; s.zt=d+HS; s.Z=s.zt+L
        rm=[0,a,RS,Rdom,Rdom+Rabs]
        rf=[(x,a/4*f) for x in np.linspace(0,2*a,5)]+[(RS,0.012*f)]
        s.r=grid1d(rm,rf,0.08*f,0.12)
        zm=[0,d,s.zt,s.Z]+[p for p,_ in zfine]
        zf=[(0,0.006*f),(d,0.006*f),(s.zt,0.002*f),(s.Z,0.002*f)]+[(p,h*f) for p,h in zfine]
        s.z=grid1d(zm,zf,0.02*f,0.12)
        r,z=s.r,s.z; nr,nz=len(r),len(z); s.nr,s.nz=nr,nz
        s.dr=np.diff(r); s.dz=np.diff(z)
        s.rh=0.5*(r[1:]+r[:-1])
        s.dzd=np.zeros(nz); s.dzd[1:-1]=0.5*(s.dz[1:]+s.dz[:-1]); s.dzd[0]=s.dz[0]/2; s.dzd[-1]=s.dz[-1]/2
        rhf=np.concatenate([[0],s.rh,[r[-1]]]); s.A=np.pi*np.diff(rhf**2)  # node dual disk areas
        s.ia=int(np.argmin(abs(r-a))); s.iR=int(np.argmin(abs(r-RS)))
    def kz(s,z): 
        k=int(np.argmin(abs(s.z-z))); assert abs(s.z[k]-z)<1e-6,(z,s.z[k]); return k
    def nid(s,i,k): return i*s.nz+k
    # edges: list of (n1,n2,weight=area/length)
    def edges(s):
        nr,nz=s.nr,s.nz; I,K=np.meshgrid(np.arange(nr),np.arange(nz-1),indexing='ij')
        z1=(I*nz+K).ravel(); z2=z1+1; wz=(s.A[I]/s.dz[K]).ravel()
        I2,K2=np.meshgrid(np.arange(nr-1),np.arange(nz),indexing='ij')
        r1=(I2*nz+K2).ravel(); r2=r1+nz; wr=(2*np.pi*s.rh[I2]*s.dzd[K2]/s.dr[I2]).ravel()
        return (z1,z2,wz),(r1,r2,wr)

class Model:
    """rod: list of (z0,z1,kind,val): kind 'metal','res'(ohms),'gap'(closing arc),'flash'(resistive until t=0, then conducting; val=ohms)"""
    def __init__(s,g,rod,bond,Rf=1.0,arc_i=None,epsr_rod=1.0):
        s.g=g; s.rod=rod; s.bond=bond
        nr,nz=g.nr,g.nz; N=nr*nz; s.N=N
        (z1,z2,wz),(r1,r2,wr)=g.edges()
        s.n1=np.concatenate([z1,r1]); s.n2=np.concatenate([z2,r2]); s.w=np.concatenate([wz,wr]); s.nez=len(z1)
        ne=len(s.n1)
        # conductor labels per node: 0 none, 1 ground, 2 suit, 3+ metal pieces
        lab=np.zeros(N,int); I=np.arange(N)//nz; K=np.arange(N)%nz
        kb,kt=g.kz(g.d),g.kz(g.zt)
        lab[(K==0)|(K==nz-1)]=1
        lab[(I<=g.iR)&(K>=kb)&(K<=kt)]=2
        nxt=3; metal=[]
        for (z0,z1_,kind,val) in rod:
            if kind=='metal':
                k0,k1=g.kz(z0),g.kz(z1_)
                sel=(I<=g.ia)&(K>=k0)&(K<=k1)
                touch=set(lab[sel])-{0}
                if 2 in touch and 1 in touch: raise ValueError('short')
                if 2 in touch: lab[sel]=2
                elif 1 in touch: lab[sel&(lab==0)]=1
                else: lab[sel&(lab==0)]=nxt; metal.append(nxt); nxt+=1
        s.lab=lab; s.pec=(lab[s.n1]==lab[s.n2])&(lab[s.n1]>0)
        sig=np.zeros(ne); sw_sig=np.zeros(ne); s.issw=np.zeros(ne,bool); s.swRf=np.zeros(ne); epsr=np.ones(ne)
        zc=g.z
        for (z0,z1_,kind,val) in rod:
            if kind=='metal': continue
            k0,k1=g.kz(z0),g.kz(z1_); Ln=z1_-z0
            imax=g.ia if (arc_i is None or kind!='gap') else arc_i
            col=np.arange(k0,k1)
            ezid=(np.arange(imax+1)[:,None]*(nz-1)+col[None,:]).ravel()
            erid=s.nez+(np.arange(imax)[:,None]*nz+np.arange(k0+1,k1)[None,:]).ravel()
            ids=np.concatenate([ezid,erid]) if kind!='gap' else ezid
            area=g.A[:imax+1].sum()
            if kind=='res':
                sig[ids]=Ln/(val*area); epsr[ids]=epsr_rod
            elif kind=='flash':
                R_before,R_after=val
                sig[ids]=Ln/(R_before*area); s.issw[ids]=True; sw_sig[ids]=Ln/area; s.swRf[ids]=R_after
            elif kind=='gap':
                s.issw[ids]=True; sw_sig[ids]=Ln/area; s.swRf[ids]=Rf
        s.issw&=~s.pec
        s.sig=sig; s.sw_sig=sw_sig; s.epsr=epsr; s.metal=metal
        # supernode map
        ids=-np.ones(N,int); free=np.where(lab==0)[0]; ids[free]=np.arange(len(free)); n=len(free)
        for L in [2]+metal: ids[lab==L]=n; s.__dict__.setdefault('sn',{})[L]=n; n+=1
        s.nun=n; s.map=ids
        sel=ids>=0
        s.P=sp.csr_matrix((np.ones(sel.sum()),(np.where(sel)[0],ids[sel])),shape=(N,n))
        rows=np.repeat(np.arange(ne),2); cols=np.stack([s.n1,s.n2],1).ravel(); v=np.tile([1.0,-1.0],ne)
        s.Gm=sp.csr_matrix((v,(rows,cols)),shape=(ne,N))@s.P   # edge voltage = Gm phi

    def lap(s,cond):
        return (s.Gm.T@sp.diags(cond)@s.Gm).tocsc()

    def static(s):
        """pre-contact DC state: ground 0, suit V0, pieces bonded via resistors take bonded potential"""
        g=s.g
        # fix all non-dielectric potentials by DC conduction (gap and switched edges open)
        phi_fix={}
        for L in [2]+s.metal: phi_fix[s.sn[L]]=None
        G=s.lap(np.where(s.issw&(np.array([True])),0,0)+0*s.w) if False else None
        cond=s.sig*s.w
        for (z0,z1_,kind,val) in s.rod:
            if kind=='gap':
                k0,k1=g.kz(z0),g.kz(z1_)
                ids=(np.arange(g.ia+1)[:,None]*(g.nz-1)+np.arange(k0,k1)[None,:]).ravel()
                cond[ids]=0
        LG=s.lap(cond); deg=LG.diagonal()
        # nodes in conducting network
        from scipy.sparse.csgraph import connected_components
        adj=(abs(LG)>0).astype(int)
        # add ground as extra node
        gnd=np.array(abs((s.Gm.T@sp.diags(cond))@ (s.lab[s.n1]==1).astype(float) )).ravel()+np.array(abs((s.Gm.T@sp.diags(cond))@ (s.lab[s.n2]==1).astype(float))).ravel()
        n=s.nun
        col=sp.csr_matrix((gnd>0).astype(int)).T
        big=sp.bmat([[adj,col],[col.T,None]]).tocsr()
        _,cc=connected_components(big,directed=False)
        v=np.full(n,np.nan); v[cc[:n]==cc[n]]=0.0
        v[cc[:n]==cc[s.sn[2]]]=V0
        for L in s.metal: assert not np.isnan(v[s.sn[L]]),'floating metal piece'
        fixed=~np.isnan(v)
        LC=s.lap(EPS*s.epsr*s.w)
        free=np.where(~fixed)[0]; fx=np.where(fixed)[0]
        rhs=-LC[free][:,fx]@v[fx]
        v[free]=sla.spsolve(LC[free][:,free].tocsc(),rhs)
        return v

    # ---- quasi-static (RC) time march on the same grid
    def quasi(s,tend=20.0,nsub=24,probes=None,t0=1e-12):
        phi=s.static()
        cond=s.sig.copy(); cond[s.issw]=s.sw_sig[s.issw]/s.swRf[s.issw]; cond*=s.w
        C=s.lap(EPS*s.epsr*s.w); G=s.lap(cond)
        ga=1-1/np.sqrt(2)
        T=[0.0]; out=[[f(phi) for f in probes]]
        t=0.0; block=t0
        while t<tend:
            dt=block/nsub
            lu=sla.splu((C+ga*dt*G).tocsc(),permc_spec='MMD_AT_PLUS_A')
            for j in range(nsub):
                # SDIRK2, L-stable
                y1=lu.solve(C@phi)
                k1=(y1-phi)/(ga*dt)
                phi=lu.solve(C@(phi+(1-ga)*dt*k1))
                t+=dt; T.append(t); out.append([f(phi) for f in probes])
            block=t
        return np.array(T),np.array(out)

    def surf_weights(s):
        """outward flux edge lists from suit: groups top, side, bottom, bondcolumn (displacement only)"""
        g=s.g; kb,kt=g.kz(g.d),g.kz(g.zt); nz=g.nz; grp={'top':[], 'side':[], 'bot':[], 'bond':[]}
        for i in range(g.iR+1):
            e=i*(nz-1)+kt        # edge above top face, field +z is outward
            grp['bond' if i<=g.ia else 'top'].append((0,e,+1*EPS*g.A[i]))
            e=i*(nz-1)+kb-1
            grp['bot'].append((0,e,-1*EPS*g.A[i]))
        i=g.iR
        for k in range(kb,kt+1):
            grp['side'].append((1,i*nz+k,EPS*2*np.pi*g.rh[i]*g.dzd[k]))
        return grp

    def vec_from_phi(s,entries):
        """linear functional of phi for flux entries"""
        e=np.array([en[1]+(s.nez if en[0]==1 else 0) for en in entries]); w=np.array([en[2] for en in entries])
        L=np.where(e<s.nez, s.g.dz[e%(s.g.nz-1)], s.g.dr[np.clip((e-s.nez)//s.g.nz,0,s.g.nr-2)])
        row=sp.csr_matrix((w/L,(np.zeros(len(e)),e)),shape=(1,len(s.w)))
        return np.asarray((row@s.Gm).todense()).ravel()   # E=(phi1-phi2)/L

    # ---- full-wave
    def fdtd(s,T,tr=0.0,probes_z=(),cfl=0.8,every=None,R0=1e5):
        g=s.g; nr,nz=g.nr,g.nz
        dt=cfl/(C0*np.sqrt(1/g.dr.min()**2+1/g.dz.min()**2))
        nsteps=int(T/dt)+1; every=every or max(1,int(2.5e-11/dt))
        nsteps=(nsteps//every)*every
        phi=s.static(); full=s.P@phi
        full[s.lab==1]=0
        Ev=(full[s.n1]-full[s.n2])
        Lz=g.dz[None,:].repeat(nr,0).ravel(); Lr=g.dr[:,None].repeat(nz,1).ravel()
        E0z=Ev[:s.nez]/Lz; E0r=Ev[s.nez:]/Lr
        Ez=np.zeros_like(E0z); Er=np.zeros_like(E0r)    # fields are changes from the static state
        Rmax=g.r[-1]; R1=g.Rdom; smax=CFG['smax']
        sr=lambda r: smax*np.clip((r-R1)/(Rmax-R1),0,1)**3
        absE_z=sr(g.r); absE_r=sr(g.rh)
        sigz=s.sig[:s.nez]+np.repeat(absE_z,nz-1); sigr=s.sig[s.nez:]+np.repeat(absE_r,nz)
        def coef(sig,epsr,pec):
            e=EPS*epsr; ca=(e-sig*dt/2)/(e+sig*dt/2); cb=dt/(e+sig*dt/2); ca[pec]=0; cb[pec]=0; return ca,cb
        caz,cbz=coef(sigz,s.epsr[:s.nez],s.pec[:s.nez]); car,cbr=coef(sigr,s.epsr[s.nez:],s.pec[s.nez:])
        sm=absE_r*MU/EPS
        da=(MU-sm*dt/2)/(MU+sm*dt/2); db=dt/(MU+sm*dt/2)
        rhf=np.concatenate([[0],g.rh])
        cz_out=2*np.pi*g.rh/g.A[:-1]; cz_in=2*np.pi*rhf[:nr-1]/g.A[:-1]
        H=np.zeros((nr-1)*(nz-1))
        swids=np.where(s.issw)[0]
        swk=(swids>=s.nez).astype(np.int32); swidx=np.where(swids<s.nez,swids,swids-s.nez).astype(np.int32)
        # probes
        grp=s.surf_weights(); plist=[]; names=[]
        for nm in ['top','side','bot','bond']: names.append('q_'+nm); plist.append(grp[nm])
        for nm,z in probes_z:
            k=min(int(np.searchsorted(g.z,z,side='right'))-1,nz-2)
            names.append(nm); plist.append([(2,g.ia*(nz-1)+k,-2*np.pi*g.rh[g.ia])])  # + = current flowing toward -z (into suit)
        for nm,z in getattr(s,'cond_probes',()):
            k=min(int(np.searchsorted(g.z,z,side='right'))-1,nz-2)
            names.append(nm); plist.append([(0,i*(nz-1)+k,-s.sig[i*(nz-1)+k]*g.A[i]) for i in range(g.ia+1)])
        if hasattr(s,'gapw'): names.append('v_gap'); plist.append(s.gapw)
        for nm,i,k in getattr(s,'loops',()): names.append(nm); plist.append([(2,i*(nz-1)+k,2*np.pi*g.rh[i])])
        kb=g.kz(g.d)
        names.append('v_suit'); plist.append([(0,k,-g.dz[k]) for k in range(kb)])
        pstart=np.cumsum([0]+[len(p) for p in plist]).astype(np.int32)
        flat=[q for p in plist for q in p]
        pf=np.array([q[0] for q in flat],np.int32); pi_=np.array([q[1] for q in flat],np.int32); pw=np.array([q[2] for q in flat],float)
        out=np.zeros((nsteps//every,len(plist))); Rt=np.zeros(nsteps)
        q0=[sum(w*(E0z if f==0 else E0r if f==1 else H)[i] for f,i,w in p) for p in plist]
        lib=ct.CDLL(BUILD+'/libf.so')
        D=lambda a:np.ascontiguousarray(a,float).ctypes.data_as(ct.c_void_p)
        J=lambda a:np.ascontiguousarray(a,np.int32).ctypes.data_as(ct.c_void_p)
        keep=[1/g.dr,1/g.dz,np.where(g.dzd>0,1/g.dzd,0),cz_in,cz_out,caz,cbz,car,cbr,da,db,Ez,Er,H,swk,swidx,s.sw_sig[swids],s.swRf[swids],np.concatenate([E0z,E0r])[swids],pstart,pf,pi_,pw,out]
        keep=[np.ascontiguousarray(a) for a in keep]
        args=[a.ctypes.data_as(ct.c_void_p) for a in keep]
        lib.run(ct.c_int(nr),ct.c_int(nz),ct.c_long(nsteps),ct.c_int(every),ct.c_double(dt),
            *args[:14],ct.c_int(len(swids)),*args[14:19],ct.c_double(R0),ct.c_double(tr),
            ct.c_int(len(plist)),*args[19:24],ct.c_double(CFG.get('law',0.)),ct.c_int(CFG.get('flat',0)),D(Rt))
        res={n:keep[23][:,j] for j,n in enumerate(names)}
        res['v_suit']=res['v_suit']+V0
        res['R']=Rt; res['t']=dt*every*np.arange(1,len(out)+1); res['q0']=dict(zip(names,q0)); res['dt']=dt
        return res

def capacitance_suit(L,a,d,f=1.0):
    g=Geo(a,L,d,f=f); m=Model(g,[],bond=None)
    C=m.lap(EPS*m.w); n=m.sn[2]; free=np.arange(n)
    v=np.zeros(m.nun); v[n]=1
    v[free]=sla.spsolve(C[free][:,free],-C[free][:,[n]].toarray().ravel())
    return (C@v)[n]

def find_d(L,a,f=1.0,target=200e-12):
    from scipy.optimize import brentq
    # discrete boots-to-floor spacing that gives the target total suit capacitance
    return brentq(lambda d: capacitance_suit(L,a,d,f)-target,0.008,0.2,xtol=1e-4)

g_gap=0.004; h_cap=0.01; Lr=0.05
def build(case,f=1.0,gap=g_gap,cap=h_cap,flashL=0.0,arc_axis=False,Rf=1.0,epsr=1.0,d=None):
    whip = case in ('7','8')
    L,a=(0.6,0.002) if whip else (1.0,0.008)
    d=d or D.setdefault((L,a,f),find_d(L,a,f))
    zt=d+HS; Z=zt+L; zm=zt+L/2
    if case in ('1','2','3'):
        gapz=(zt,zt+gap); bond=zt+gap
    elif case in ('4','5'):
        gapz=(Z-gap,Z); bond=zt
    elif case=='6': gapz=(zm-gap/2,zm+gap/2); bond=zt
    else: gapz=(Z-gap,Z); bond=zt
    e=Z-gap; s=zt+gap
    if case=='1': rod=[(s,Z-Lr,'metal',0),(Z-Lr,Z,'res',1e9)]
    if case=='2': rod=[(s,s+0.05,'metal',0),(s+0.05,s+0.05+Lr,'res',1e9),(s+0.05+Lr,Z,'metal',0)]
    if case=='3': rod=[(s,s+cap,'metal',0),(s+cap,Z,'res',1e9)]
    if case=='4': rod=[(zt,zt+Lr,'res',1e9),(zt+Lr,e,'metal',0)]
    if case=='5': rod=[(zt,e-cap,'res',1e9),(e-cap,e,'metal',0)]
    if case=='6': rod=[(zt,gapz[0]-cap,'res',.5e9),(gapz[0]-cap,gapz[0],'metal',0),(gapz[1],gapz[1]+cap,'metal',0),(gapz[1]+cap,Z,'res',.5e9)]
    if case=='7': rod=[(zt,zt+Lr,'res',1e9),(zt+Lr,e-cap,'res',3e9),(e-cap,e,'metal',0)]
    if case=='8':
        x=Z-flashL; rspread=3e9/(e-cap-(zt+Lr))  # ohm/m
        rod=[(zt,zt+Lr,'res',1e9),(zt+Lr,x,'res',rspread*(x-zt-Lr)),(x,e-cap,'flash',(rspread*(e-cap-x),50.0*(e-cap-x))),(e-cap,e,'metal',0)]
    rod.append((gapz[0],gapz[1],'gap',0))
    zfine=[]
    for z0,z1,_,_ in rod: zfine+= [(z0,0.002),(z1,0.002)]
    g=Geo(a,L,d,zfine=zfine,f=f)
    m=Model(g,rod,bond,Rf=Rf,arc_i=0 if arc_axis else None,epsr_rod=epsr)
    m.bondz=bond; m.gapz=gapz; m.rodspec=rod; m.case=case
    return m
D={}

def qsrun(m,nsub=24,tend=20.0):
    g=m.g; grp=m.surf_weights()
    vec={k:m.vec_from_phi(v) for k,v in grp.items()}
    n=m.sn[2]
    probes=[lambda p,n=n:p[n]]+[lambda p,v=vec[k]:float(v@p) for k in ['top','side','bot','bond']]
    T,out=m.quasi(tend=tend,nsub=nsub,probes=probes)
    return T,out
def tcross(T,V,lim):
    a=np.abs(V); idx=np.where(a>lim)[0]
    i=idx[-1]
    return np.exp(np.interp(np.log(lim),[np.log(a[i+1]),np.log(a[i])],[np.log(T[i+1]),np.log(T[i])])) if False else T[i]+(T[i+1]-T[i])*(np.log(a[i]/lim)/np.log(a[i]/a[i+1]))
def summary(m,T,out):
    V=out[:,0]; q=out[:,1:]
    at=lambda t,j: np.interp(t,T,out[:,j])
    r=dict(V0=V[0],V100ns=at(1e-7,0),V1us=at(1e-6,0),t1k=tcross(T,V,1000),t100=tcross(T,V,100))
    for j,k in enumerate(['top','side','bot','bond'],1):
        r['dq_'+k]=at(1e-6,j)-out[0,j]
    r['q0_top']=out[0,1]; r['q0_side']=out[0,2]; r['q0_bot']=out[0,3]
    return r

# ---- sensitivity, convergence, window averages and reruns of the earlier scripts (sections 4, 7, 8)
def windows(x,dt,w):
    n=max(1,int(round(w/dt))); return abs(np.convolve(x,np.ones(n)/n,'valid')).max()

def probe(case,tr=1e-9,T=4e-8,f=1.0,cond=False,**kw):
    m=build(case,f=f,**kw)
    if cond: m.cond_probes=[('i_cond',m.bondz+0.003)]
    r=m.fdtd(T,tr=tr,every=2,probes_z=[('i_gap',m.gapz[0]+.001),('i_bond',m.gapz[0]+.001 if case in '123' else m.bondz+1e-4)])
    dt=r['t'][1]-r['t'][0]
    o={}
    for w in [.3e-9,1e-9,1e-8]:
        for n in ['i_gap','i_bond']: o['%s_%gns_A'%(n,w*1e9)]=windows(r[n],dt,w)
    face=np.concatenate([[0],r['q_top']+r['q_side']])
    for w in [1e-9,1e-8]:
        n=int(round(w/dt)); o['face_%gns_A'%(w*1e9)]=abs(face[n:]-face[:-n]).max()/w
    if cond: o['conduction_max_A']=abs(r['i_cond']).max()
    return {k:float('%.3g'%v) for k,v in o.items()}

def extras():
    global Lr
    show=lambda *a,**k: print(a,k,probe(*a,**k),flush=True)
    for c in '1234567':
        for f in [1.6,1.0,0.6]:
            for tr in [1e-9,0]: show(c,tr=tr,f=f)
    for c in '1234':
        for tr in [3e-10,3e-9,1e-8]: show(c,tr=tr)
    for c in '357':
        for cap in [0,.002,.005,.02,.05]: show(c,cap=cap)
        for f in [1.6,1.0,0.6]:
            for tr in [1e-9,1e-8]:
                show(c,tr=tr,f=f,cap=0.0,arc_axis=True)
                if c!='3': show(c,tr=tr,f=f,cap=0.0)
    for tr in [1e-9,1e-8]:
        for f in [1.6,1.0,0.6]: show('7',tr=tr,f=f)
    for c in '134':
        show(c,gap=.002); show(c,gap=.01); show(c,arc_axis=True); show(c,Rf=50.0)
    for c in '357': show(c,epsr=4.0)
    for c in '4567': show(c,cond=True)
    show('8',flashL=0.548)
    for v in [.01,.02,.05,.1,.2]:
        Lr=v; print('resistor body length',v,probe('4'))
    Lr=0.05
    for cap in [0.0,0.01]:
        m=build('7',cap=cap); T,a=qsrun(m); print('RC case 7 cap',cap,summary(m,T,a))
    # earlier scripts (read only)
    sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    import contact_transient as ct
    R=1e9
    cs={'1':lambda m:(lambda k:R if k==0 else 1.0,'suit'),'2':lambda m:(lambda k:R if k==m-2 else 1.0,'suit'),
        '3':lambda m:(lambda k:R/(m+1),'suit'),'4':lambda m:(lambda k:R if k==m else 1.0,'far'),
        '5':lambda m:(lambda k:R/(m+1),'far'),'6':lambda m:(lambda k:R/(m+1),'mid')}
    for c,fm in cs.items():
        for m,ra in [(20,1e3),(40,1e3),(80,1e3),(40,10),(40,130)]:
            f,kind=fm(m); o,t,V,Ib,Id=ct.run('',f,kind,m=m,Rarc=ra); i=np.argmax(t>1e-6)
            print('earlier',c,m,ra,'bond_A',o['I_bond_pk_mA']/1e3,'disp_A',o['I_disp_pk_mA']/1e3,'bondQ_uC',o['Q_first_us_nC']/1e3,'dispQ_uC',np.trapezoid(abs(Id[:i]),t[:i])*1e6)
    old=np.logspace; np.logspace=lambda a,b,n: old(a,b,20000)
    for c,fm in cs.items():
        f,kind=fm(40); o,t,V,*_=ct.run('',f,kind); v=-V[:,0]
        print('earlier, fine time axis',c,'t1k',t[np.argmax(v<1000)],'t100',t[np.argmax(v<100)])
    import whip_model as wm
    for fl in [0,.05,.1,.2]:
        o=wm.solve(flash=fl); print('earlier whip, fine time axis',fl,o['t1k'],o['t100'])
    np.logspace=old


def fullwave(m,tr):
    pr=[('i_gap',m.gapz[0]+.001),('i_bond',m.gapz[0]+.001 if m.case in '123' else m.bondz+1e-4)]
    r=m.fdtd(1e-6,tr=tr,probes_z=pr,every=5); t=r['t']; dt=t[1]-t[0]
    av=lambda x,w: np.convolve(x,np.ones(max(1,int(w/dt)))/max(1,int(w/dt)),'valid')
    pk=lambda x: x[np.argmax(abs(x))]
    o=dict(spark_0p3ns=pk(av(r['i_gap'],.3e-9)),spark_1ns=pk(av(r['i_gap'],1e-9)),bond_0p3ns=pk(av(r['i_bond'],.3e-9)),
           spark_raw=pk(r['i_gap']),Qbond_1us=np.sum(r['i_bond'])*dt,V_1us=r['v_suit'][-2000:].mean())
    for k in ['top','side','bot','bond']: o['dq_'+k]=r['q_'+k][-200:].mean()
    for k in ['top','side']: o['idisp_'+k]=pk(np.diff(av(r['q_'+k],1e-9))/dt)
    o['idisp_topside']=pk(np.diff(av(r['q_top']+r['q_side'],1e-9))/dt)
    return o

if __name__=='__main__':
    if '--extras' in sys.argv: extras(); sys.exit()
    fmt=lambda d:{k:float('%.4g'%v) for k,v in d.items()}
    for c,fl in [('1',0),('2',0),('3',0),('4',0),('5',0),('6',0),('7',0),('8',.05),('8',.10),('8',.20)]:
        for tr in [1e-9,0]:
            print('FDTD case',c,fl,'closure',tr,fmt(fullwave(build(c,flashL=fl),tr)),flush=True)
        for f in [1.0,0.6]:
            m=build(c,flashL=fl,f=f); T,a=qsrun(m); print('RC   case',c,fl,'grid',f,fmt(summary(m,T,a)),flush=True)
