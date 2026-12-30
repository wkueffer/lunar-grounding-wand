"""Predicts the bench radio test: how much of a 2 to 6 GHz signal gets from the bottom of the cup to the glove end of the wand.
Two capped metal ducts face each other on one axis. Each cap has an SMA jack with a short wire. A plastic pipe (the wand) covers both wires.
Solves Maxwell's equations in time for fields with no angle around the axis (Ez, Er, H). Needs numpy, scipy and clang.
usage: radio_model.py name=value ...      all lengths in mm
  bore 127 (cup inside)  depth 370  foam 19.1 (0 = bare)  sig 0.2 (S/m)  er 1.55  bare 90 (unlined length behind the rim)
  sleeve 0 (wall of a plastic pipe inside the foam, permittivity 3)  spacer 0 (plain foam between the metal and the absorber, permittivity 1.05)
  gap 280 (rim to arm)  arm 102 (arm duct outside)  armlen 600  pin 25  pipe 1 (0 = no wand)  per 3.2 (pipe permittivity)  seal 1
  cell 2  ns 40  out file.npz
Prints the ratio of voltage out of the arm jack to voltage into the cup jack, in dB, by band."""
import sys, math, os, subprocess, tempfile, ctypes, time, json
import numpy as np
P = dict(bore=127., depth=370., foam=19.1, sig=.2, er=1.55, bare=90., sleeve=0., spacer=0., gap=280., arm=102., armlen=600., pin=25., pipe=1., per=3.2, cell=2., ns=40., out='')
for a in sys.argv[1:]:
    k, v = a.split('='); P[k] = v if k == 'out' else float(v)
E0, M0, C = 8.8541878e-12, 4e-7*math.pi, 299792458.
A, B, EC = .635e-3, 2.1e-3, 2.05          # SMA jack: pin and insulator radius, PTFE
m = lambda x: P[x]*1e-3
SRC = r"""
#include <math.h>
#include <stdlib.h>
void run(int nr,int nz,long nt,double dt,const double*az,const double*bz,const double*ar,const double*br,const double*ha,const double*hb,
 const double*idr,const double*idz,const double*rc,const double*rn,const double*iar,const double*iddz,
 int ib0,int ib1,int k1,int k2,double v,double dz1,double dz2,double t0,double tw,double f0,const double*dr,double*V1,double*V2,double*Vi){
 /* port 1: coax below plane k1, wave enters upward at its bottom plane; port 2: coax above plane k2 */
 double*Ez=calloc((size_t)(nr+1)*nz,8),*Er=calloc((size_t)nr*(nz+1),8),*H=calloc((size_t)nr*nz,8);
 double c1=(v*dt-dz1)/(v*dt+dz1),c2=(v*dt-dz2)/(v*dt+dz2);
#define F(t) (exp(-((t)-t0)*((t)-t0)/(tw*tw))*sin(2*M_PI*f0*((t)-t0)))
 double*o1=calloc(nr,8),*o2=calloc(nr,8),*n1=calloc(nr,8),*n2=calloc(nr,8);
 for(long n=0;n<nt;n++){
  for(int i=0;i<nr;i++){double*h=H+(long)i*nz,*e0=Ez+(long)i*nz,*e1=e0+nz,*r=Er+(long)i*(nz+1);const double*a=ha+(long)i*nz,*b=hb+(long)i*nz;
   for(int k=0;k<nz;k++)h[k]=a[k]*h[k]+b[k]*((e1[k]-e0[k])*idr[i]-(r[k+1]-r[k])*idz[k]);}
  for(int i=ib0;i<ib1;i++){double*r=Er+(long)i*(nz+1);o1[i]=r[k1];n1[i]=r[k1+1];o2[i]=r[k2];n2[i]=r[k2-1];}
  for(int i=0;i<=nr;i++){double*e=Ez+(long)i*nz;const double*a=az+(long)i*nz,*b=bz+(long)i*nz;const double*hp=i<nr?H+(long)i*nz:0,*hm=i>0?H+(long)(i-1)*nz:0;
   double wp=i<nr?rc[i]*iar[i]:0,wm=i>0?rc[i-1]*iar[i]:0;
   for(int k=0;k<nz;k++)e[k]=a[k]*e[k]+b[k]*((hp?wp*hp[k]:0)-(hm?wm*hm[k]:0));}
  for(int i=0;i<nr;i++){double*r=Er+(long)i*(nz+1),*h=H+(long)i*nz;const double*a=ar+(long)i*(nz+1),*b=br+(long)i*(nz+1);
   for(int k=1;k<nz;k++)r[k]=a[k]*r[k]-b[k]*(h[k]-h[k-1])*iddz[k];}
  double t=(n+1)*dt,g1=F(t),g0=F(t-dt),q1=F(t-dz1/v),q0=F(t-dt-dz1/v),s1=0,s2=0;
  for(int i=ib0;i<ib1;i++){double*r=Er+(long)i*(nz+1);double w=1/rc[i];
   r[k1]=g1*w+(n1[i]-q0*w)+c1*((r[k1+1]-q1*w)-(o1[i]-g0*w));
   r[k2]=n2[i]+c2*(r[k2-1]-o2[i]);
   s1+=r[k1]*dr[i];s2+=r[k2]*dr[i];}
  V1[n]=s1;V2[n]=s2;double si=0;for(int i=ib0;i<ib1;i++)si+=g1/rc[i]*dr[i];Vi[n]=si;}
 free(Ez);free(Er);free(H);free(o1);free(o2);free(n1);free(n2);}
"""
def grid(brk, h):
    x = np.array(sorted(set(np.round(brk, 7)))); out = [x[0]]
    for a, b in zip(x[:-1], x[1:]):
        s = np.linspace(a, b, 1001); w = 1/h(s); c = np.concatenate([[0], np.cumsum(.5*(w[1:]+w[:-1])*np.diff(s))]); n = max(1, math.ceil(c[-1]-1e-6))
        out += list(np.interp(np.linspace(0, c[-1], n+1)[1:], c, s))
    return np.array(out)
def main():
    t00 = time.time(); cell = m('cell'); R1 = m('bore')/2; Ra = m('arm')/2; D = m('depth'); W = 1e-3; X = 15.875e-3/2; Xi = 6.2e-3
    zc, zr, za = 0., D, D+m('gap')             # cup floor, rim, arm face; coax runs 20 mm behind each face
    CX = .02; zmin, zmax = -.45, za+m('armlen')+.35; rmax = .62
    fr = [A, B]
    r = grid([0, A, B, Xi, X, R1-m('spacer')-m('foam')-m('sleeve'), R1-m('spacer')-m('foam'), R1-m('spacer'), R1, R1+W, Ra-W, Ra, .35, rmax], lambda s: np.minimum(np.where(s < B, .24e-3, .24e-3+.15*(s-B)), cell))
    near = [zc, za, zc+m('pin'), za-m('pin')]
    z = grid([zmin, zmin+.3, -CX, zc-W, zc, zc+m('pin'), D-m('bare'), zr, za-m('pin'), za, za+W, za+CX, za+m('armlen'), zmax-.3, zmax],
             lambda s: np.minimum(cell, np.min([.4e-3+.15*abs(s-q) for q in near], axis=0)))
    nr, nz = len(r)-1, len(z)-1; dr, dz = np.diff(r), np.diff(z); rc, zm = .5*(r[1:]+r[:-1]), .5*(z[1:]+z[:-1]); G, Z = np.meshgrid(rc, zm, indexing='ij')
    eps, sig, met = np.full(G.shape, E0), np.zeros(G.shape), np.zeros(G.shape, bool)
    if P['foam']:
        q = (G > R1-m('spacer')-m('foam')) & (G < R1-m('spacer')) & (Z > 0) & (Z < D-m('bare')); eps[q] = P['er']*E0; sig[q] = P['sig']
        q = (G > R1-m('spacer')) & (G < R1) & (Z > 0) & (Z < D-m('bare')); eps[q] = 1.05*E0
    if P['sleeve']:
        q = (G > R1-m('foam')-m('sleeve')) & (G < R1-m('foam')) & (Z > .5e-3) & (Z < D-m('bare')); eps[q] = 3*E0
    if P['pipe']:
        q = (G > Xi) & (G < X) & (Z > .5e-3) & (Z < za-.5e-3); eps[q] = P['per']*E0
    met |= (G < R1+W) & (Z > -W) & (Z < 0); met |= (G > R1) & (G < R1+W) & (Z > 0) & (Z < D)          # cup
    met |= (G < Ra) & (Z > za) & (Z < za+W); met |= (G > Ra-W) & (G < Ra) & (Z > za) & (Z < za+m('armlen'))   # arm duct
    for lo, hi, l0, h0 in ((-CX, 0., -CX-W, 0.), (za, za+CX, za, za+CX+W)):    # jacks: outer body closed at the far end, insulator, pin
        met |= (G < B+2e-3) & (Z > l0) & (Z < h0) & ~((G < B) & (Z > lo) & (Z < hi)); q = (G < B) & (Z > lo) & (Z < hi); eps[q] = EC*E0; met[q] = False
    met |= (G < A) & (Z > -CX) & (Z < m('pin')); met |= (G < A) & (Z > za-m('pin')) & (Z < za+CX)
    q = (G < B) & (G > A) & (((Z > -W) & (Z < 0)) | ((Z > za) & (Z < za+W))); met[q] = False
    # wire and coax: cells between pin and insulator just outside the faces are air; done above
    s = np.clip((G-.35)/(rmax-.35), 0, 1)**3 + np.clip((zmin+.3-Z)/.3, 0, 1)**3 + np.clip((Z-zmax+.3)/.3, 0, 1)**3; sp = .06*s; sig = sig+sp*(~met)
    ro, ri = np.concatenate([rc, [r[-1]]]), np.concatenate([[0], rc]); area = math.pi*(ro**2-ri**2)
    ring = math.pi*(r[1:]**2-r[:-1]**2)
    def ez(x):                                  # average of the cells either side of a z edge, by area
        a = np.zeros((nr+1, nz)); w1 = math.pi*(rc**2-r[:-1]**2); w2 = math.pi*(r[1:]**2-rc**2); a[:-1] += w1[:, None]*x; a[1:] += w2[:, None]*x; return a/area[:, None]
    def er(x):
        a = np.zeros((nr, nz+1)); w = np.zeros(nz+1); a[:, :-1] += x*dz/2; w[:-1] += dz/2; a[:, 1:] += x*dz/2; w[1:] += dz/2; return a/w
    pz = np.zeros((nr+1, nz), bool); pz[:-1] |= met; pz[1:] |= met; pz[-1] = True
    pr = np.zeros((nr, nz+1), bool); pr[:, :-1] |= met; pr[:, 1:] |= met; pr[:, 0] = pr[:, -1] = True
    k1, k2 = int(np.argmin(abs(z+CX))), int(np.argmin(abs(z-za-CX))); i0, i1 = int(np.argmin(abs(r-A))), int(np.argmin(abs(r-B)))
    dt = .95/(C*math.sqrt(1/dr.min()**2+1/dz.min()**2)); nt = int(P['ns']*1e-9/dt)
    def co(e, s, p): a = (e/dt-s/2)/(e/dt+s/2); b = 1/(e/dt+s/2); a[p] = 0; b[p] = 0; return a, b
    az, bz = co(ez(eps), ez(sig), pz); ar, br = co(er(eps), er(sig), pr)
    am = sp*dt/(2*E0); ha, hb = (1-am)/(1+am), dt/M0/(1+am)
    dd = np.zeros(nz+1); dd[1:-1] = .5*(dz[1:]+dz[:-1]); idd = np.where(dd > 0, 1/np.where(dd > 0, dd, 1), 0)
    d = tempfile.mkdtemp(); open(d+'/k.c', 'w').write(SRC); subprocess.check_call(['clang', '-O3', '-ffast-math', '-shared', '-fPIC', d+'/k.c', '-o', d+'/k.so']); f = ctypes.CDLL(d+'/k.so').run
    keep = []
    def p(x): x = np.ascontiguousarray(x, float); keep.append(x); return x.ctypes.data_as(ctypes.c_void_p)
    D_, I = ctypes.c_double, ctypes.c_int; V1, V2, Vi = np.zeros(nt), np.zeros(nt), np.zeros(nt); O = lambda x: x.ctypes.data_as(ctypes.c_void_p)
    f(I(nr), I(nz), ctypes.c_long(nt), D_(dt), p(az), p(bz), p(ar), p(br), p(ha), p(hb), p(1/dr), p(1/dz), p(rc), p(r), p(2*math.pi/area), p(idd),
      I(i0), I(i1), I(k1), I(k2), D_(C/math.sqrt(EC)), D_(dz[k1]), D_(dz[k2-1]), D_(.45e-9), D_(.13e-9), D_(3.6e9), p(dr), O(V1), O(V2), O(Vi))
    N = 1 << int(math.ceil(math.log2(max(nt, 1/(dt*5e6))))); fr = np.fft.rfftfreq(N, dt); ok = (fr > .3e9) & (fr < 7e9)
    Fi, F2, F1 = (np.fft.rfft(x, N)[ok] for x in (Vi, V2, V1)); fr = fr[ok]; S21, S11 = F2/Fi, (F1-Fi)/Fi
    if P['out']: np.savez(P['out'], f=fr, s21=S21, s11=S11, v2=V2[::20], dt=dt*20)
    bands = ((1, 1.5), (1.5, 2), (2, 2.5), (2.5, 3), (3, 4), (4, 5), (5, 6))
    lv = [10*math.log10(np.mean(abs(S21[(fr >= a*1e9) & (fr < b*1e9)])**2)) for a, b in bands]
    print(json.dumps(dict(case={k: v for k, v in P.items() if k != 'out'}, bands=bands, s21_dB=[round(x, 1) for x in lv], s11_max=round(float(abs(S11).max()), 3), power_max=round(float((abs(S11)**2+abs(S21)**2).max()), 3),
        tail=round(float(np.abs(V2[-nt//20:]).max()/np.abs(V2).max()), 4), cells=nr*nz, steps=nt, wall=round(time.time()-t00, 1))))
if __name__ == '__main__': main()
