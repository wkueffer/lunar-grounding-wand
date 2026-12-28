"""Bench numbers after the review (2026-12-27). Plain time stepping, all cases at once, separate from neon_lamp_exact.py.
Nodes: source CS, pad CP, lamp node CL. Path RW, 10 megohm RP, bleed RB with a constant-current leak, optional bleed RS across the source."""
import numpy as np, json
def sim(cases,T,dt=2e-5):
    k=lambda n,d:np.array([c.get(n,d) for c in cases],float)
    V,CS,CP,CL,RW,RP,RB,RS,Vs,Ve,IL=(k(n,d) for n,d in (('V',110e3),('CS',200e-12),('CP',.94e-9),('CL',4.7e-9),('RW',4.6001e9),('RP',10e6),('RB',1e9),('RS',1e18),('Vs',90),('Ve',60),('IL',0)))
    a=V.copy();b=0*V;c=0*V;n=0*V;last=0*V;left=0*V;t100=np.full(V.shape,np.nan);ti=t100.copy();tv=t100.copy();I0=V/RW;ipk=0*V
    for s in range(int(T/dt)):
        i=(a-b)/RW; j=(b-c)/RP; ipk=np.maximum(ipk,i)
        a+=dt*(-i-a/RS)/CS; b+=dt*(i-j)/CP; c+=dt*(j-c/RB-IL*np.minimum(c/90,1))/CL; t=(s+1)*dt
        f=c>=Vs; c=np.where(f,Ve,c); n+=f; last=np.where(f,t,last); left=np.where(f,a,left)
        for q,cond in ((t100,a<100),(tv,a<V/10),(ti,i<I0/10)): m=cond&np.isnan(q); q[m]=t
    return [dict(n=int(x),last=round(y,2),left=round(z),t100=round(u,2),t_i10=round(w,2),t_v10=round(v,2),I0_uA=round(g*1e6,3)) for x,y,z,u,w,v,g in zip(n,last,left,t100,ti,tv,ipk)]
if __name__=='__main__':
    C=[(f'real, leak {l} nA',dict(IL=l*1e-9)) for l in (0,9,30,90,150,300,900)]+[(f'real, dead lamp, tube goes out at {v}, {V/1e3:.0f} kV',dict(Vs=300,Ve=v,V=V)) for v in (70,150) for V in (100e3,110e3,150e3)]
    b2=dict(CS=4.7e-9,V=4680,RW=2e8)
    C+=[(f'2b lamp {v}, source bleed {r}',dict(b2,Vs=v,Ve=e,RS=x)) for v,e in ((65,52),(90,60),(150,70),(300,70)) for r,x in (('none',1e18),('2 G',2e9))]+[(f'2b lamp 90, bleed 2 G, leak {l} nA',dict(b2,RS=2e9,IL=l*1e-9)) for l in (90,300,900)]
    C+=[(f'2a {V} V, stand-in {c} pF, lamp {v}',dict(V=V,CS=c*1e-12,Vs=v,Ve=e)) for V in (1000,2000,5000) for c in (160,200,240) for v,e in ((90,60),)]
    r=sim([c for _,c in C],14); 
    for (n,_),x in zip(C,r): print(f'{n:48s}',x)
