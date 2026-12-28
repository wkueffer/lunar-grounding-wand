"""Lead-to-lead (three-wire) capacitance of one modeled resistor of the wand, static field, 2026-12-27.
Body 27.4 mm x 8 mm, relative permittivity er, metal leads 30 mm long of radius rl on both sides, grounded can 150 mm away."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
e0=8.854e-12; a=.004; b=.0274; lead=.030
def cap(er,rl,n=8):
    h=a/n; hz=b/2/round(b/2/h); nl=round(lead/hz); capz=nl and hz                # mesh lands on the body's edge and ends
    r=np.concatenate([np.arange(3*n)*h,np.geomspace(3*a,.15,45)]); z1=np.arange(round(b/2/hz)+nl+8)*hz; z=np.concatenate([-np.geomspace(.2,z1[-1]+h,40),-z1[::-1][:-1],z1,np.geomspace(z1[-1]+h,.2,40)]); z=np.unique(np.round(z,10))
    nr,nz=len(r),len(z); N=nr*nz; ix=lambda i,k:i*nz+k; rh=(r[1:]+r[:-1])/2; rc=(r[1:]+r[:-1])/2; zc=(z[1:]+z[:-1])/2
    E=np.where((rc[:,None]<a)&(abs(zc)[None,:]<b/2),er,1.0)      # permittivity per cell
    I=[];J=[];G=[]
    dr=np.diff(r);dz=np.diff(z)
    for i in range(nr-1):                                        # radial links
        w=np.zeros(nz); w[:-1]+=E[i]*dz/2; w[1:]+=E[i]*dz/2; g=e0*2*np.pi*rh[i]*w/dr[i]; k=np.arange(nz); I+=list(ix(i,k));J+=list(ix(i+1,k));G+=list(g)
    edges=np.concatenate([[0],rh,[r[-1]]])
    for i in range(nr):                                          # axial links
        g=np.zeros(nz-1)
        if i>0: g+=E[i-1]*np.pi*(r[i]**2-edges[i]**2)
        if i<nr-1: g+=E[i]*np.pi*(edges[i+1]**2-r[i]**2)
        g=e0*g/dz; k=np.arange(nz-1); I+=list(ix(i,k));J+=list(ix(i,k+1));G+=list(g)
    I=np.array(I);J=np.array(J);G=np.array(G); A=sp.coo_matrix((np.r_[G,G,-G,-G],(np.r_[I,J,I,J],np.r_[I,J,J,I])),shape=(N,N)).tocsr()
    R,Z=np.meshgrid(r,z,indexing='ij'); m=((R<=rl+1e-9)&(abs(Z)>=b/2-1e-8)&(abs(Z)<=b/2+nl*hz+1e-8))|((R<=a+1e-9)&(abs(Z)>=b/2-1e-8)&(abs(Z)<=b/2+hz+1e-8)); L=(m&(Z<0)).ravel(); H=(m&(Z>0)).ravel(); can=((R>=r[-1]-1e-9)|(abs(Z)>=abs(z).max()-1e-9)).ravel()
    V=np.zeros(N); V[H]=1; fx=L|H|can; fr=~fx; V[fr]=sl.spsolve(A[fr][:,fr].tocsc(),-A[fr][:,H]@np.ones(H.sum())); return -(A@V)[L].sum()*1e12
if __name__=='__main__':
    for er in (1,4,10,31,42): print(f"er {er}: inside {er*e0*np.pi*a*a/b*1e12:.3f} pF | total, 8 mm metal between parts (as modeled) {cap(er,.004):.3f} | total, end caps and 1 mm wire leads (as on a bench) {cap(er,.0005):.3f} | finer grid, both: {cap(er,.004,14):.3f}, {cap(er,.0005,14):.3f}",flush=True)
