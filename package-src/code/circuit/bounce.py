"""Contact bounce (2026-12-27): wand as a resistor-capacitor ladder, tip opens for a while after first contact, then closes again.
Suit 200 pF, clip Rc, lead 15 pF, wand Rw over N cells with 12 pF/m outside and 27 pF/m inside the cup, tip 1.5 pF. Post 0.6 gigaohm to the pad node, held near 0 (its real peak is about 0.5 kV against 110 kV).
Prints tip voltage at the moment of re-contact, the charge the re-strike can dump and the largest suit current at any time."""
import numpy as np, sys
def run(t0,op,Rw=1.2e9,Rc=.6e9,V=110e3,N=60,L=.7,depth=.42,Rp=.6e9):
    x=(np.arange(N)+.5)/N*L; C=np.where(x>L-depth,27e-12,12e-12)*L/N; C=np.concatenate([[200e-12,15e-12],C]); C[-1]+=1.5e-12
    G=np.concatenate([[1/Rc],np.full(N,N/Rw)]); n=len(C); A=np.zeros((n,n))
    for i,g in enumerate(G): A[i,i]-=g;A[i+1,i+1]-=g;A[i,i+1]+=g;A[i+1,i]+=g
    A0=A/C[:,None]; tip=A.copy(); tip[-1,-1]-=1/Rp; A1=tip/C[:,None]
    from numpy.linalg import eig
    def prop(M,v,t,k=0):
        w,U=eig(M); c=np.linalg.solve(U,v); return (U@(c[:,None]*np.exp(np.outer(w,np.atleast_1d(t))))).real
    v=prop(A1,np.full(n,V),t0)[:,0]; suitI0=(v[0]-v[1])/Rc
    T=np.linspace(0,op,60); tr=prop(A0,v,T); u=tr[:,-1]; Q=(C[2:]*(u[2:]-v[2:])).sum()
    after=prop(A1,u,np.geomspace(1e-6,.05,60)); I=np.concatenate([(tr[0]-tr[1])/Rc,(after[0]-after[1])/Rc])
    return u[-1],v[0],Q,I.max()*1e6,(u[-1]*C[-1])
print('open at s, open for ms: tip V at re-contact | suit V | charge regained by wand nC | largest suit current uA')
for Rw,Rc in ((1.2e9,.6e9),):
    print(f'wand {Rw/1e9} G clip {Rc/1e9} G')
    for t0 in (.02,.2,1.,2.):
        for op in (.001,.003,.01,.03,.1,.3): a=run(t0,op,Rw,Rc); print(f'  {t0} s {1e3*op:g} ms: {a[0]:.0f} V | {a[1]:.0f} | {1e9*a[2]:.0f} | {a[3]:.1f}')
