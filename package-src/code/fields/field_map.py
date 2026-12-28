"""Static electric field, axis along the wand (2026-12-27). Suit, lead end and wand at -110 kV before contact, cup and lander wall at 0.
Finite volumes on a graded r-z grid, dielectrics per cell. Wand core conducting to r=6.35 mm inside a G10 tube to 7.94 mm; tip bare.
Usage: field_map.py gap_mm [h_mm] [key=value ...]   gap = tip face to pad; negative numbers not used. Prints peak |E| by region, MV/m."""
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
E0=8.854e-12
P=dict(V=110e3,cr=.060325,wall=.003175,dep=.42,post=.16,rt=.0079375,rc=.00635,tipn=.0035,tipl=.010,wand=1.0,grip=.9,suit=.45,mouth=1,hood=0.,pad=.008,rs=.0079375,liner=0.,lin0=.05,lgap=.002,glove=1,contact=0,Rw=3.4,Rc=1.2,coat=1)
def axis(marks,h,far,grow=1.12,near=()):
    """fine step h in the listed spans, growing outside"""
    xs=[]; marks=sorted(marks); x=marks[0][0]
    pts=[x]
    for (a,b,s) in marks:
        while pts[-1]<a-1e-9:
            d=min(max(s,min((pts[-1]-pts[-2]) if len(pts)>1 else s,1e9)*grow),(a-pts[-1])); d=min(d,.04); d=min(d,s+ (a-pts[-1])*.12); 
            pts.append(a if a-pts[-1]-d<s*.5 else pts[-1]+d)
        n=max(1,int(round((b-a)/s))); pts+=list(a+(b-a)*np.arange(1,n+1)/n)
    x=pts[-1]; d=marks[-1][2]
    while x<far: d=min(d*grow,.25); x+=d; pts.append(x)
    return np.unique(np.round(pts,9))
def solve(gap,h=5e-4,**k):
    p=dict(P); p.update(k); L=p['dep']; zp=0.              # pad face at z=0, mouth at z=dep, suit beyond
    zt=gap; zr=gap+p['wand']+p['grip']                      # tip face, rear of grip
    zs=zr+.15; zb=-p['post']-.0016
    r=axis([(0,.018,h),(p['cr']-.004,p['cr']+p['wall']+.006,h),(.09-.002,.09+.006,2*h)],h,4.0)
    c=[(zb-.03,zb+.01,4*h),(-.012,max(.03,min(zt+.02,.03)),h)]
    if zt>.03: c.append((zt-.006,zt+.016,h))
    c+= [(L-.02,L+.02,2*h)] if abs(zt-L)>.045 else []
    c.append((zs-.01,zs+.02,.004)); c.sort(); d=[c[0]]
    for q in c[1:]:
        if q[0]<=d[-1][1]: d[-1]=(d[-1][0],max(q[1],d[-1][1]),min(q[2],d[-1][2]))
        else: d.append(q)
    z=axis(d,h,zs+2*p['suit']+4.0); lo=[zb-.03-.004*1.12**i*(i+1)*.5 for i in range(1,30)]; z=np.unique(np.concatenate([[q for q in lo if q>-4],z]))
    nr,nz=len(r),len(z); R,Z=np.meshgrid(r,z,indexing='ij'); rc=(r[1:]+r[:-1])/2; zc=(z[1:]+z[:-1])/2; RC,ZC=np.meshgrid(rc,zc,indexing='ij'); t=1e-7
    # conductors at nodes: 1 = high (suit, wand core), 2 = ground
    n=p['tipn']; rt=p['rt']; lab=np.zeros((nr,nz),int)
    core=(R<=p['rc']+t)&(Z>=zt+p['tipl'])&(Z<=zs); tip=(R<=rt+t)&(Z>=zt+n)&(Z<=zt+p['tipl']+t)|(R<=rt-n+t)&(Z>=zt-t)&(Z<=zt+n)|((R-(rt-n))**2+(Z-zt-n)**2<=(n+t)**2)&(Z<=zt+n)&(R>=rt-n)
    a=p['suit']; suit=(R**2+(Z-zs-a)**2<=a*a); lab[core|tip|suit]=1
    if p['glove']: lab[(R<=.045)&(R>=.0115)&(Z>=zr-.2)&(Z<=zs+.1)|(R>=.0115)&(R<=.045)&((R-.028)**2+(Z-zr+.2)**2<=.0165**2)]=1
    cup=((R>=p['cr']-t)&(R<=p['cr']+p['wall']+t)&(Z>=zb)&(Z<=L+t))|((R<=p['cr'])&(Z<=zb+t)&(Z>=zb-.0032)); wallz=(Z<=zb-.02); lab[cup|wallz]=2
    padm=(R<=p['pad']+t)&(Z<=t)&(Z>=-.006)|(R<=.0035)&(Z<0)&(Z>=zb); lab[padm]=2
    eps=np.ones((nr-1,nz-1)); g10=4.5
    eps[(RC<rt)&(RC>p['rc'])&(ZC>zt+p['tipl'])&(ZC<zs)]=g10
    eps[(RC<.0115)&(RC>rt)&(ZC>zt+p['wand'])&(ZC<zr)]=g10
    eps[(RC<p['pad'])&(ZC<-.006)&(ZC>zb)]=g10; eps[(RC<p['cr'])&(ZC<zb+.0016)&(ZC>zb)]=g10
    if p['mouth']:   # collar over the rim, flare, guide sleeve with 24 mm throat reaching 180 mm in, all as plain PEEK er 3.2
        col=(RC>p['cr']+p['wall'])&(RC<p['cr']+p['wall']+.0035)&(ZC>L-.06)&(ZC<L+.004)|(RC>p['cr']-.0)&(RC<.0935)&(ZC>L)&(ZC<L+.0035)|(RC>.090)&(RC<.0935)&(ZC>L)&(ZC<L+.06)
        f=np.clip((L-ZC)/.18,0,1); gr=p['cr']-.004-(p['cr']-.004-.012)*f; gd=(RC>gr)&(RC<gr+.003)&(ZC<L)&(ZC>L-.18); eps[col|gd]=3.2
    if p['liner']>0: eps[(RC<p['cr']-p['lgap'])&(RC>p['cr']-p['lgap']-p['liner'])&(ZC>p['lin0'])&(ZC<L)]=3.2
    if p['hood']>0: eps[(RC>rt)&(RC<rt+.004)&(ZC>zt-p['hood'])&(ZC<zt+.03)]=2.1
    ix=np.arange(nr*nz).reshape(nr,nz); dr=np.diff(r); dz=np.diff(z); redge=np.concatenate([[0],rc,[r[-1]]]); I=[];J=[];G=[]
    w=np.zeros((nr-1,nz)); w[:,:-1]+=eps*dz/2; w[:,1:]+=eps*dz/2; g=2*np.pi*rc[:,None]*w/dr[:,None]; I.append(ix[:-1].ravel());J.append(ix[1:].ravel());G.append(g.ravel())
    ai=np.pi*(redge[1:]**2-r**2); ao=np.pi*(r**2-redge[:-1]**2); g=np.zeros((nr,nz-1)); g[:-1]+=eps*ai[:-1,None]; g[1:]+=eps*ao[1:,None]; g/=dz; I.append(ix[:,:-1].ravel());J.append(ix[:,1:].ravel());G.append(g.ravel())
    I,J,G=map(np.concatenate,(I,J,G)); N=nr*nz; A=sp.coo_matrix((np.r_[G,G,-G,-G],(np.r_[I,J,I,J],np.r_[I,J,J,I])),shape=(N,N)).tocsr()
    V=np.zeros((nr,nz)); hi=lab==1
    if p['contact']:   # steady drain just after contact: wand core falls evenly, clip at the suit end takes its share
        k1=p['Rw']/(p['Rw']+p['Rc']); V[hi]=-p['V']; m=core&(Z<zt+p['wand']); V[m]=-p['V']*k1*(Z[m]-zt)/p['wand']; V[core&(Z>=zt+p['wand'])]=-p['V']*k1; V[tip]=0; V[suit]=-p['V']
    else: V[hi]=-p['V']
    fx=(lab>0).ravel()|(R>=r[-1]-1e-9).ravel()|(Z<=z[0]+1e-9).ravel()|(Z>=z[-1]-1e-9).ravel(); fr=~fx; v=V.ravel()
    M=A[fr][:,fr].tocsc(); v[fr]=sl.spsolve(M,-A[fr][:,fx]@v[fx],permc_spec='COLAMD') if M.shape[0]<3e5 else sl.splu(M).solve(-A[fr][:,fx]@v[fx]); V=v.reshape(nr,nz)
    Er=-(V[1:,1:]+V[1:,:-1]-V[:-1,1:]-V[:-1,:-1])/2/dr[:,None]; Ez=-(V[1:,1:]+V[:-1,1:]-V[1:,:-1]-V[:-1,:-1])/2/dz; Em=np.hypot(Er,Ez)
    met=(lab[1:,1:]>0)&(lab[:-1,1:]>0)&(lab[1:,:-1]>0)&(lab[:-1,:-1]>0); Em=np.where(met,0,Em); vac=eps==1.
    reg=dict(tip=vac&(RC<.016)&(ZC>zt-min(.004,gap/2))&(ZC<zt+p['tipl']),wand_in_cup=vac&(RC>rt)&(RC<rt+.004)&(ZC>zt+p['tipl']+.03)&(ZC<L-.02),wand_at_mouth=vac&(RC>rt)&(RC<rt+.004)&(abs(ZC-L)<.03),g10_wall=(eps==g10)&(RC>p['rc'])&(ZC>zt+p['tipl']+.03)&(ZC<L+.1),cup_wall=(RC<p['cr'])&(RC>p['cr']-.004)&(ZC<L-.02)&(ZC>.02),metal_rim=vac&(RC>p['cr']-.004)&(RC<p['cr']+p['wall']+.004)&(abs(ZC-L)<.006),outside_flare=vac&(RC>.0935)&(RC<.1)&(ZC>L-.1),grip=vac&(RC>rt)&(RC<rt+.004)&(ZC>zt+p['wand'])&(ZC<zr-.25),glove=vac&(RC>.0116)&(RC<.06)&(ZC>zr-.235)&(ZC<zr-.1),liner_bulk=(eps==3.2)&(RC<p['cr']-p['lgap'])&(RC>p['cr']-p['lgap']-max(p['liner'],1e-9))&(ZC<L-.2),suit=vac&(RC**2+(ZC-zs-a)**2<(a+.03)**2)&(RC**2+(ZC-zs-a)**2>a*a)&(RC>.05),pad=vac&(RC<.012)&(ZC<.002)&(ZC>-.004))
    out={}
    for q,m in reg.items():
        e=np.where(m,Em,0); out[q]=float(e.max())/1e6
    return out,(r,z,V,Em,eps,lab,zt,zs,p)
if __name__=='__main__':
    gaps=[float(x)*1e-3 for x in sys.argv[1].split(',')]; h=float(sys.argv[2])*1e-3 if len(sys.argv)>2 else 5e-4; k={a.split('=')[0]:float(a.split('=')[1]) for a in sys.argv[3:]}
    for g in gaps:
        o,s=solve(g,h,**k); print(f"gap {1e3*g:g} mm h {1e3*h:g} {k or ''} n={s[2].size} | "+' '.join(f"{a} {b:.2g}" for a,b in o.items()),flush=True)
