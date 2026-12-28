#!/usr/bin/env python3
"""Does a grounded cup around the far contact hold the suit-side transient under 1 mA?
Reuses the full-wave solver in blind_rebuild.py unchanged, adding only a grounded cylindrical
wall (inner radius b, given depth) hanging from the lander plane around the closing contact.
Rod: resistance spread end to end, bare resistive tip, bonded to the suit, far end closes last."""
import inspect, sys, numpy as np
import blind_rebuild as br
from blind_rebuild import *

class CupGeo(br.Geo):
    def __init__(s,a,L,d,zfine=(),f=1.0,cup=None):
        Rdom,Rabs=br.CFG['Rdom'],br.CFG['Rabs']; s.Rdom=Rdom
        s.a=a; s.L=L; s.d=d; s.zt=d+HS; s.Z=s.zt+L
        rm=[0,a,RS,Rdom,Rdom+Rabs]; rf=[(x,a/4*f) for x in np.linspace(0,2*a,5)]+[(RS,0.012*f)]
        zm=[0,d,s.zt,s.Z]+[p for p,_ in zfine]
        zf=[(0,0.006*f),(d,0.006*f),(s.zt,0.002*f),(s.Z,0.002*f)]+[(p,h*f) for p,h in zfine]
        if cup:
            b,dep=cup; rm+=[b,b+0.004]; rf+=[(b,0.004*f),(b+0.004,0.004*f)]
            zm+=[s.Z-dep]; zf+=[(s.Z-dep,0.004*f)]
        s.r=grid1d(rm,rf,0.08*f,0.12); s.z=grid1d(zm,zf,0.02*f,0.12)
        r,z=s.r,s.z; nr,nz=len(r),len(z); s.nr,s.nz=nr,nz
        s.dr=np.diff(r); s.dz=np.diff(z); s.rh=0.5*(r[1:]+r[:-1])
        s.dzd=np.zeros(nz); s.dzd[1:-1]=0.5*(s.dz[1:]+s.dz[:-1]); s.dzd[0]=s.dz[0]/2; s.dzd[-1]=s.dz[-1]/2
        rhf=np.concatenate([[0],s.rh,[r[-1]]]); s.A=np.pi*np.diff(rhf**2)
        s.ia=int(np.argmin(abs(r-a))); s.iR=int(np.argmin(abs(r-RS))); s.cup=None
        if cup: s.cup=(int(np.argmin(abs(r-b))),int(np.argmin(abs(r-b-0.004))),s.kz(s.Z-dep))

# same Model, with the cup wall labelled as ground
src=inspect.getsource(br.Model); key="lab[(I<=g.iR)&(K>=kb)&(K<=kt)]=2"; assert src.count(key)==1
src=src.replace(key,key+"\n        if g.cup: lab[(I>=g.cup[0])&(I<=g.cup[1])&(K>=g.cup[2])]=1")
exec(src)

def make(R=4e9,L=1.0,a=0.008,cup=None,flash=0.0,cap=0.0,f=1.0,gap=0.004,arc_i=0,liner=0.0,epsr=1.0,tip=None):
    d=br.D.setdefault((L,a,f),br.find_d(L,a,f)); zt=d+HS; Z=zt+L; e=Z-gap
    Rm=R/(e-zt)
    if tip:   # (length, factor): last part of the rod at a lower resistivity, still non-metal
        tl,tf=tip; rod=[(zt,e-tl,'res',Rm*(e-zt-tl)),(e-tl,e,'res',Rm*tl*tf)]; assert not flash and not cap
    else: rod=[(zt,e-max(flash,0)-cap,'res',Rm*(e-zt-flash-cap))]
    if flash: rod.append((e-flash-cap,e-cap,'flash',(Rm*flash,50.0*flash)))
    if cap: rod.append((e-cap,e,'metal',0))
    rod.append((e,Z,'gap',0))
    zf=[]
    for z0,z1,_,_ in rod: zf+=[(z0,0.002),(z1,0.002)]
    m=Model(CupGeo(a,L,d,zfine=zf,f=f,cup=cup),rod,zt,arc_i=arc_i,epsr_rod=epsr)
    m.bondz=zt; m.gapz=(e,Z)
    if liner:   # RF-absorbing (lossy) lining, S/m, over the outer 40% of the cup radius, full depth
        g=m.g; b,dep=cup; nz=g.nz; k0=g.kz(Z-dep); sel=np.zeros(len(m.w),bool)
        for i in np.where((g.r>=0.6*b)&(g.r<b))[0]: sel[i*(nz-1)+np.arange(k0,nz-1)]=True
        for i in np.where((g.rh>=0.6*b)&(g.rh<b))[0]: sel[m.nez+i*nz+np.arange(k0,nz-1)]=True
        sel&=~m.pec&~m.issw; m.sig[sel]=liner
    return m

def run(tr=1e-9,T=4e-8,**k):
    m=make(**k); r=m.fdtd(T,tr=tr,every=2,probes_z=[('i_gap',m.gapz[0]+.001),('i_bond',m.bondz+1e-4)])
    dt=r['t'][1]-r['t'][0]; o={}
    for w in (1e-9,1e-8): o['bond_mA_%dns'%(w*1e9)]=1e3*windows(r['i_bond'],dt,w)
    face=np.concatenate([[0],r['q_top']+r['q_side']])
    for w in (1e-9,1e-8):
        n=int(round(w/dt)); o['face_mA_%dns'%(w*1e9)]=1e3*abs(face[n:]-face[:-n]).max()/w
    o['face_nC']=1e9*abs(face).max(); o['spark_A_1ns']=windows(r['i_gap'],dt,1e-9)
    return {k:float('%.3g'%v) for k,v in o.items()}

if __name__=='__main__':
    show=lambda **k: print(k,run(**k),flush=True)
    print('# grid check, no metal at the tip');
    for f in (1.6,1.0,0.6):
        for tr in (1e-9,1e-8): show(f=f,tr=tr); show(f=f,tr=tr,cup=(.08,.24))
    print('# tip flashover length x cup x liner')
    for fl in (0.0,.02,.05,.10):
        for tr in (1e-9,1e-8):
            show(flash=fl,tr=tr)
            for cup in ((.08,.16),(.08,.32)):
                for ln in (0.0,0.05): show(flash=fl,tr=tr,cup=cup,liner=ln)
    deep,lined=dict(cup=(.08,.32)),dict(cup=(.08,.32),liner=.05)
    print('# rod relative permittivity 4')
    for fl in (0.0,.05):
        for tr in (1e-9,1e-8):
            for c in ({},deep,lined): show(flash=fl,tr=tr,epsr=4.0,**c)
    print('# contact spot held at 3 mm radius while the grid refines')
    for f,i in ((1.0,1),(0.6,2),(1/3,4)):
        for tr in (1e-9,1e-8):
            show(f=f,arc_i=i,tr=tr); show(f=f,arc_i=i,tr=tr,flash=.05); show(f=f,arc_i=i,tr=tr,flash=.05,**lined)
    print('# last 1 cm of the rod at lower resistivity (fraction of bulk 8e5 ohm m)')
    for tf in (1.0,.1,.03,.01,.001,1e-4):
        for tr in (1e-9,1e-8): show(tip=(.01,tf),tr=tr,epsr=4.0); show(tip=(.01,tf),tr=tr,epsr=4.0,**lined)
    print('# drain time (no-inductance solver) against contact spot and grid, with and without the tip zone')
    for f,i in ((1.0,0),(1.0,1),(0.6,2),(1/3,1),(1/3,4)):
        for tip in (None,(.01,.01)):
            m=make(f=f,arc_i=i,tip=tip); T,a=br.qsrun(m); q=br.summary(m,T,a)
            print(dict(f=f,spot_mm=round(1e3*(m.g.r[i]+m.g.dr[i]/2),2),tip=tip),{k:float('%.4g'%q[k]) for k in ('t1k','t100')},flush=True)
