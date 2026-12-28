"""Slow drain with the bleed split: 2 gigaohm at the base board (pad node to shell), 2 gigaohm across the lamp capacitor,
and a 1000 V gas tube at the board. Exact matrix exponential between switch events, small fixed step.
States: suit Vs, pad node Vb, lamp node Vl. Nothing here is measured."""
import numpy as np
from scipy.linalg import expm
def sim(V0=110e3,RW=2.4e9,CS=200e-12,CP=0.94e-9,RP=10e6,CL=4.7e-9,RBb=2e9,RBl=2e9,strike=90.,out=60.,lamp=True,RL=4.7e3,
        gdt=1000.,gdt_out=500.,gas300=True,g300_out=150.,Ip=0.,T=60.,dt=1e-4,keep=False):
    gp=0. if RP is None else 1/RP; gb=0. if RBb is None else 1/RBb; gl=0. if RBl is None else 1/RBl
    def step(on):
        A=np.zeros((4,4)); g=gl+(1/RL if on else 0)
        A[0,:2]=[-1/RW/CS,1/RW/CS]; A[1,:3]=[1/RW/CP,-(1/RW+gp+gb)/CP,gp/CP]; A[2,1:3]=[gp/CL,-(gp+g)/CL]; A[0,3]=Ip/CS
        return expm(A*dt)
    M=step(False); x=np.array([V0,0,0,1.]); t=0; fl=[]; gd=[]; vbmax=0; t100=None; rows=[]
    for k in range(int(T/dt)):
        x=M@x; t=(k+1)*dt
        if lamp and x[2]>=strike: x[2]=out; fl.append(t)          # flash is microseconds long: treated as instant
        if gas300 and x[2]>=300: x[2]=g300_out
        vbmax=max(vbmax,x[1])
        if gdt and x[1]>=gdt: x[1]=gdt_out; gd.append(t)
        if t100 is None and abs(x[0])<100: t100=t
        if keep and k%10==0: rows.append((t,*x[:3]))
    return dict(t100=t100,flashes=len(fl),last=fl[-1] if fl else None,board_max=vbmax,gdt=len(gd),end=x[0],rows=rows)
if __name__=='__main__':
    C=[('nominal',{}),('old: 1 gigaohm at the lamp only',dict(RBb=None,RBl=1e9,gdt=None)),('strike 65/50',dict(strike=65,out=50)),('strike 150/100',dict(strike=150,out=100)),
     ('100 kV',dict(V0=100e3)),('150 kV',dict(V0=150e3)),('CS 100 pF',dict(CS=100e-12)),('CS 400 pF',dict(CS=400e-12)),
     ('path 5.5 G',dict(RW=5.5e9)),('lamp dead',dict(lamp=False)),('lamp dead, 5.5 G',dict(lamp=False,RW=5.5e9)),
     ('lamp dead, 5.5 G, board bleed open',dict(lamp=False,RW=5.5e9,RBb=None)),('board bleed open',dict(RBb=None)),('lamp bleed open',dict(RBl=None)),
     ('10 M or lamp wire open',dict(RP=None)),('10 M open, 5.5 G',dict(RP=None,RW=5.5e9)),('10 M open, 150 kV',dict(RP=None,V0=150e3)),
     ('10 M open, gas tube fires at 1200',dict(RP=None,gdt=1200.)),('10 M open, OLD design',dict(RP=None,RBb=None,gdt=None)),
     ('rod bridged',dict(RW=1.2e9)),('rod and post bridged',dict(RW=.6e9)),('rod bridged 150 kV',dict(RW=1.2e9,V0=150e3)),('rod+post bridged 150 kV',dict(RW=.6e9,V0=150e3)),
     ('board tube missing',dict(gdt=None)),('28 nA',dict(Ip=28e-9)),('155 nA',dict(Ip=155e-9))]
    for n,k in C:
        r=sim(**k); print(f"{n:38s} t100 {r['t100'] and round(r['t100'],2)} flashes {r['flashes']} last {r['last'] and round(r['last'],2)} board max {r['board_max']:.0f} tube fires {r['gdt']} suit at 60 s {r['end']:.1f}")
    for tl in (1,2,3):
        r=sim(T=tl); print('lifted at',tl,'keeps',round(r['end']))
    r=sim(T=sim()['last']); print('suit at last blink',round(r['end']))
