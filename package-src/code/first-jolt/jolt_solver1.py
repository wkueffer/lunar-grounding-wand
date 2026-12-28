"""First jolt, solver 1 (2026-12-27), corrected: the tip and the pad cap are plain resistors with their own permittivity (TIPER, POSTN mm, POSTNER),
and rod and post permittivity (GRADE) now acts radially as well as lengthwise. Spark width: ARCI = outermost spark cell. LEADRES = ohm per metre of lead core.
Usage: jolt_solver1.py grid liner_mm wand_ohm clip_ohm depth post_mm spark [spark ...]   spark = tau in ns (rise about 3 x tau), 'snap', or law:point:3e6:2 / law:flat:3e6:2 (published spark law: cathode shape, plasma speed in cm/s, gap in mm). GAP = modeled gap in mm (4). HAND=1 adds a gloved hand on the grip and records what lands on it
Liner: er 3.2 tube 2 mm off the cup wall, from the mouth to 60 mm short of the pad. 110 kV, wand 1.0 m, lead 0.8 m. Prints lead/outside mA averaged over 0.3, 1, 3, 10 ns."""
import sys, os, math, numpy as np, blind_rebuild as b, shielded_cup as s
f,li,Rw,Rc,dep,pl=map(float,sys.argv[1:7]); li*=1e-3; pl*=1e-3; cr=float(os.getenv('CR','.060325')); a=.008; pr=float(os.getenv('POST','1.08e5')); tf=float(os.getenv('TIP','.05')); wand,lead=float(os.getenv('WAND','1.0')),float(os.getenv('LEAD','.8')); ne,nl,pe=(float(q) for q in os.getenv('GRADE','4,0,4').split(',')); nl*=1e-3; clipL=.37; save=os.getenv('SAVE')
PN=float(os.getenv('POSTN','0'))*1e-3; TE=float(os.getenv('TIPER','4')); PE_=float(os.getenv('POSTNER','1.7'))
HAND=int(os.getenv('HAND','0'))
def make(gap=float(os.getenv('GAP','4'))*1e-3):
    L=lead+wand+pl; d=b.D.setdefault((L,a,f),b.find_d(L,a,f)); zt=d+b.HS; Z=zt+L; c=Z-pl; e=c-gap; z1=zt+clipL; z2=zt+lead; Rm=Rw/(e-z2)
    rod=[(zt,z1,'res',Rc),((z1,z2,'res',float(os.environ['LEADRES'])*(z2-z1)) if os.getenv('LEADRES') else (z1,z2,'metal',0)),(z2,e-tf,'res',Rm*(e-tf-z2)),(e-tf,e,'res',float(os.getenv('TIPR','1e6'))),(e,c,'gap',0)]+([(c,c+PN,'res',1e6),(c+PN,Z,'res',pr)] if PN else [(c,Z,'res',pr)])
    m=s.Model(s.CupGeo(a,L,d,zfine=[(p,.002) for q in rod for p in q[:2]]+([(zt+.97,.002),(zt+1.08,.002)] if HAND else []),f=f,cup=(cr,dep+pl)),rod,zt,arc_i=int(os.getenv('ARCI','0')),epsr_rod=4.0)
    if li:
        g=m.g; nz=g.nz; r1,r0=cr-.002,cr-.002-li; za,zb=c-dep,c-.06; zm=.5*(g.z[1:]+g.z[:-1])
        def frac(lo,hi,e0,e1): return np.clip((np.minimum(hi,e1)-np.maximum(lo,e0))/np.maximum(hi-lo,1e-12),0,1)   # share of each edge or dual cell inside the liner
        rl=np.concatenate([[0],g.rh]); rh=np.concatenate([g.rh,[g.r[-1]]]); az=(np.clip(np.minimum(rh,r1),0,None)**2-np.maximum(rl,r0)**2)/(rh**2-rl**2); az=np.clip(az,0,1)
        fz=frac(g.z[:-1],g.z[1:],za,zb); E=1+2.2*az[:,None]*fz[None,:]; m.epsr[:m.nez]*=E.ravel()
        fr=frac(g.r[:-1],g.r[1:],r0,r1); zl=np.concatenate([[g.z[0]],zm]); zh=np.concatenate([zm,[g.z[-1]]]); fk=frac(zl,zh,za,zb)
        Er=1/(1-fr+fr/3.2); m.epsr[m.nez:]*=(1+(Er[:,None]-1)*fk[None,:]).ravel()
    g=m.g
    for z0,z_,er in ((e-tf-nl,e-tf,ne),(c,Z,pe),(e-tf,e,TE),(c,c+PN,PE_)):
        if z_-z0>1e-6:
            k0,k1=int(np.argmin(abs(g.z-z0))),int(np.argmin(abs(g.z-z_))); ids=(np.arange(g.ia+1)[:,None]*(g.nz-1)+np.arange(k0,k1)[None,:]).ravel(); m.epsr[ids]=er; k=np.arange(k0+1,k1); ids=m.nez+(np.arange(g.ia)[:,None]*g.nz+k[None,:]).ravel(); m.epsr[ids]=er
    if os.getenv('LOSSY'):   # carbon-loaded lining on the cup wall: S/m, thickness mm, start behind mouth mm, stop short of pad mm (negative = past it), er
        sg,th,off,end,el=([float(q) for q in os.getenv('LOSSY').split(',')]+[-400,1])[:5] if os.getenv('LOSSY').count(',')<4 else [float(q) for q in os.getenv('LOSSY').split(',')]; th*=1e-3; zend=min(Z,c-end*1e-3); nz=g.nz; I,K=np.meshgrid(np.arange(g.nr),np.arange(nz-1),indexing='ij')
        zm=.5*(g.z[1:]+g.z[:-1]); inr=(g.r>=cr-th-1e-6)&(g.r<cr+1e-6); inz=(zm>c-dep+off*1e-3)&(zm<zend)
        q=(inr[I]&inz[K]).ravel(); m.sig[:m.nez][q]=sg; m.epsr[:m.nez][q]=el; rm=.5*(g.r[1:]+g.r[:-1]); I,K=np.meshgrid(np.arange(g.nr-1),np.arange(nz),indexing='ij')
        q=((rm[I]>cr-th)&(rm[I]<cr)&(g.z[K]>c-dep+off*1e-3)&(g.z[K]<zend)).ravel(); m.sig[m.nez:][q]=sg; m.epsr[m.nez:][q]=el; m.sig[m.pec]=0
    if os.getenv('SHEETS'):   # rolled resistive films, lengthwise conduction only: ohm per square, start behind mouth mm, stop short of pad mm (negative = past it), radii mm
        v=[float(q) for q in os.getenv('SHEETS').split(',')]; nz=g.nz; zm=.5*(g.z[1:]+g.z[:-1]); inz=np.nonzero((zm>c-dep+v[1]*1e-3)&(zm<min(Z,c-v[2]*1e-3)))[0]
        for R in v[3:]:
            i=int(np.argmin(abs(g.r-R*1e-3))); m.sig[i*(nz-1)+inz]=2*math.pi*g.r[i]/(v[0]*g.A[i])   # same lengthwise conductance as the film
            for j in range(i,int(g.cup[0])): m.sig[m.nez+j*nz+inz[-1]]=1e3   # tied to the cup wall at the back end
        m.sig[m.pec]=0
    m.bondz=zt; m.gapz=(e,c); ids=np.where(m.issw)[0]; ids=ids[ids<m.nez]; i,k=ids//(g.nz-1),ids%(g.nz-1); on=np.unique(i)   # voltage left across the gap, averaged over the spark's cross-section
    m.gapw=[(0,int(q),float(g.dz[kk]*g.A[ii]/g.A[on].sum())) for q,ii,kk in zip(ids,i,k)]; return m
ARM=float(os.getenv('ARM','0'))
if ARM:   # arm and glove: suit-bonded tube around the lead, radius 30 to 50 mm, from the suit face ARM metres toward the cup
    import inspect
    src=inspect.getsource(b.Model); key="lab[(I<=g.iR)&(K>=kb)&(K<=kt)]=2"; assert src.count(key)==1
    src=src.replace(key,key+"\n        if g.cup: lab[(I>=g.cup[0])&(I<=g.cup[1])&(K>=g.cup[2])]=1\n        ka=int(np.argmin(abs(g.z-(g.zt+ARM)))); i0=int(np.argmin(abs(g.r-.03))); i1=int(np.argmin(abs(g.r-.05))); lab[(I>=i0)&(I<=i1)&(K>=kt)&(K<=ka)]=2; g.arm=(i0,i1,ka)"+("; ih=int(np.argmin(abs(g.r-.019))); h0=int(np.argmin(abs(g.z-(g.zt+.97)))); h1=int(np.argmin(abs(g.z-(g.zt+1.08)))); lab[(I>=ih)&(I<=i1)&(K>=h0)&(K<=h1)]=2; g.hand=(ih,h0,h1)" if HAND else ""))
    ns=dict(vars(b)); ns['ARM']=ARM; exec(src,ns); s.Model=ns['Model']; mk=make
    def make():
        m=mk(); base=m.surf_weights; g=m.g
        if HAND: i0,i1,_=g.arm; ih,h0,h1=g.hand; m.loops=[('body',g.iR,g.kz(g.d)),('palm0',ih-1,h0-1),('palm1',ih-1,h1),('arm1',i1,h0-1),('arm0',i0-1,h0-1)]   # loops of H: around the body, inside the palm at both ends, outside and inside the arm just behind the hand
        def sw():
            g=m.g; d=base(); i0,i1,ka=g.arm; kt=g.kz(g.zt); nz=g.nz
            d['top']=[e for e in d['top'] if not (i0<=(e[1]//(nz-1))<=i1)]
            for i in range(i0,i1+1): d['side'].append((0,i*(nz-1)+ka,b.EPS*g.A[i]))
            for k in range(kt+1,ka+1):
                d['side'].append((1,i1*nz+k,b.EPS*2*np.pi*g.rh[i1]*g.dzd[k])); d['side'].append((1,(i0-1)*nz+k,-b.EPS*2*np.pi*g.rh[i0-1]*g.dzd[k]))
            return d
        m.surf_weights=sw; return m
for sp in sys.argv[7:]:
    snap=sp=='snap'; law=sp.startswith('law'); R0=1e5 if snap else 1e11; tau=1. if snap or law else float(sp); tr=tau*1e-9*math.log(R0); m=make()
    if law: _,shape,v,gp=sp.split(':'); b.CFG.update(law=float(v)*1e-2/(float(gp)*1e-3),flat=int(shape=='flat')); tr=0.; os.environ.setdefault('AFTER','7e-8')
    r=m.fdtd(tr+float(os.getenv("AFTER","4e-8" if snap else "2.5e-8")),tr=tr,R0=R0,every=1,probes_z=[('i_bond',m.bondz+1e-4),('i_gap',m.gapz[0]+.25*(m.gapz[1]-m.gapz[0]))]); dt=r['t'][1]-r['t'][0]; q=np.concatenate([[0],r['q_top']+r['q_side']]); o=[]
    for w in (3e-10,1e-9,3e-9,1e-8):
        n=max(1,int(round(w/dt))); o.append(f"{1e3*b.windows(r['i_bond'],dt,w):.3g}/{1e3*abs(q[n:]-q[:-n]).max()/(n*dt):.3g}")
    if HAND:   # net over the suit is taken from the two loops, because the surface sum above does not know the hand's shape
        x=dict(net=r['body']+r['i_bond'],palm=r['palm0']-r['palm1'],hand=r['arm1']-r['arm0']); print('hand run, mA over 0.3 ns / 1 ns: '+' '.join(f"{k} {1e3*b.windows(v,dt,3e-10):.3g}/{1e3*b.windows(v,dt,1e-9):.3g}" for k,v in x.items()),flush=True)
        if save: np.savez(f"{os.getenv('OUTD','out')}/hand1_{os.getenv('TAG','x')}_{sp.replace(':','-')}_{f:g}.npz",t=r['t'],i_bond=r['i_bond'],**x)
    ig=abs(r['i_gap']); k=ig.argmax(); rise=1e9*dt*(np.nonzero(ig[:k+1]>.9*ig[k])[0][0]-np.nonzero(ig[:k+1]>.1*ig[k])[0][0])
    print(f"arm {ARM:g} grade {ne:g}x{1e3*nl:g}/{pe:g} tip {1e3*tf:g}/{os.getenv('TIPR','metal')} postR {pr:.2g} bore {2e3*cr:g} lossy {os.getenv('LOSSY','none')} sheets {os.getenv('SHEETS','none')} grid {f:g} liner {1e3*li:g} wand {Rw/1e9:g}G clip {Rc/1e9:g}G depth {1e3*dep:g} post {1e3*pl:g} spark {sp}: rise {rise:.2g} ns peak {ig[k]:.2g} A | "+' | '.join(o),flush=True)
    if save: np.savez(f"{os.getenv('OUTD','out')}/jolt1_{os.getenv('TAG','x')}_{sp.replace(':','-')}_{f:g}_arm{ARM:g}.npz",t=r['t'],i_bond=r['i_bond'],q=q[1:],i_gap=r['i_gap'],isp=(r['v_gap']+r['q0']['v_gap'])/r['R'])
