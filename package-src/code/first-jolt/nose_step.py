"""Voltage along the wand and the post just after the tip lands (2026-12-27). Full field solution, quasi-static, 110 kV, 1 ps to 50 ms.
Usage: nose_step.py grid rod_m Rrod Rclip post_mm Rpost [er_nose nose_mm er_post [Rnose]]
er_nose raises the lengthwise capacitance of the first nose_mm of the wand (foil bands or small parallel capacitors); er_post the same for the whole post.
Stress = worst ratio, over every pair of points, of voltage between them to 125 kV x sqrt(distance / 30 mm), the PEEK vacuum flashover figure used in the electrical analysis. Margin = 1 / stress.
The earlier 900 mm wand (160 mm tip): CR=.0412 TL=.16 PT=.024 nose_step.py 1 .7 1.556e9 .6e9 188 .6e9 ER 500 ER, with ER 4, 10 and 42. Rrod is spread over the whole 700 mm, tip included, so 1.556e9 leaves 1.2 gigaohm behind the tip.
The entry (850 mm wand, 200 mm tip, pad and sleeve 74 mm long, 370 mm deep): DEP=.37 CR=.0412 TL=.2 PT=.074 nose_step.py 1 .65 1.733e9 .6e9 238 .6e9 ER 440 ER. Keep the nose shorter than the rod behind the tip."""
import sys, numpy as np, blind_rebuild as b, shielded_cup as s
from blind_rebuild import EPS
f,wand,Rw,Rc,pl,pr=map(float,sys.argv[1:7]); x=list(map(float,sys.argv[7:])); en,nl,ep=(x+[4,0,4])[:3] if len(x)>=3 else (4,0,4); pl*=1e-3; nl*=1e-3
import os
cr,dep,a,lead,clipL,gap=float(os.getenv('CR','.060325')),float(os.getenv('DEP','.42')),.008,1.1,.37,.004
L=lead+wand+pl; d=b.D.setdefault((L,a,f),b.find_d(L,a,f)); zt=d+b.HS; Z=zt+L; c=Z-pl; e=c-gap; z1=zt+clipL; z2=zt+lead; Rm=Rw/(e-z2)
tl=float(os.getenv('TL','.010')); pt=float(os.getenv('PT','.006')); q0=e-tl-nl
rod=[(zt,z1,'res',Rc),(z1,z2,'metal',0),(z2,q0,'res',Rm*(q0-z2))]+([(q0,e-tl,'res',(x[3] if len(x)>3 else Rm*nl))] if nl else [])+[(e-tl,e,'metal',0),(e,c,'gap',0),(c,c+pt,'metal',0),(c+pt,Z,'res',pr)]   # tip (TL) and pad (PT) taken as metal: the hard case
m=s.Model(s.CupGeo(a,L,d,zfine=[(p,.002) for q in rod for p in q[:2]],f=f,cup=(cr,dep+pl)),rod,zt,arc_i=0,epsr_rod=4.0); g=m.g; nz=g.nz
def setk(z0,z_,er):
    k0,k1=g.kz(z0),g.kz(z_); ids=(np.arange(g.ia+1)[:,None]*(nz-1)+np.arange(k0,k1)[None,:]).ravel(); m.epsr[ids]=er
if nl: setk(q0,e-tl,en)
setk(c+pt,Z,ep)
kz=np.arange(g.kz(z2),g.kz(e)+1); kp=np.arange(g.kz(c),g.kz(Z)+1); node=g.ia*nz
def prof(ks):
    ids=m.map[node+ks]; lab=m.lab[node+ks]; return lambda phi: np.where(ids>=0,phi[np.maximum(ids,0)],0.)
pr_,pp_=prof(kz),prof(kp); T,O=m.quasi(tend=float(__import__('os').getenv('TEND','.03')),nsub=8,probes=[lambda p:pr_(p),lambda p:pp_(p)] and [lambda p:np.concatenate([pr_(p),pp_(p)])])
O=O[:,0,:]; R,P=O[:,:len(kz)],O[:,len(kz):]
def stress(V,z):
    D=np.abs(z[:,None]-z[None,:])+1e-12; w=0;at=None
    far=D>.002
    for i,v in enumerate(V):
        q=np.where(far,np.abs(v[:,None]-v[None,:])/(125e3*np.sqrt(D/.03)),0); k=q.argmax()
        if q.flat[k]>w: w=q.flat[k]; at=(i,)+np.unravel_index(k,q.shape)
    i,j,k=at; return w,T[i],abs(z[j]-z[k])*1e3,abs(V[i][j]-V[i][k])/1e3
def step(V,z,L0):
    w=0
    for i in range(1,len(V)): 
        v=np.interp(np.arange(z[0],z[-1],.001),z,V[i]); n=int(round(L0*1e3)); w=max(w,np.abs(v[n:]-v[:-n]).max())
    return w/1e3
zr,zp=g.z[kz],g.z[kp]; a1,a2=stress(R[1:],zr),stress(P[1:],zp)
print(f"bore {2e3*cr:g} grid {f:g} rod {wand:g} m {Rw/1e9:g}G clip {Rc/1e9:g}G post {1e3*pl:g} mm {pr/1e9:.3g}G nose er {en:g} x {1e3*nl:g} mm post er {ep:g} | wand: worst 27 mm {step(R,zr,.027):.0f} kV, 53 mm {step(R,zr,.053):.0f} kV, 100 mm {step(R,zr,.1):.0f} kV, margin {1/a1[0]:.1f} (over {a1[2]:.0f} mm, {a1[3]:.0f} kV, {a1[1]:.1e} s) | post: peak {np.abs(P).max()/1e3:.0f} kV, worst 27 mm {step(P,zp,.027):.0f} kV, 53 mm {step(P,zp,.053):.0f} kV, margin {1/a2[0]:.1f} (over {a2[2]:.0f} mm, {a2[3]:.0f} kV, {a2[1]:.1e} s) n={m.nun}",flush=True)
