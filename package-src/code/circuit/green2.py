"""Green light set by the path current (all of it returns through one sense resistor at the shell), not by a node voltage.
Prints: time the path current drops under the threshold and stays there, and the suit voltage at that moment."""
import numpy as np
from drain_split import sim
C=[('nominal',{}),('28 nA',dict(Ip=28e-9)),('155 nA',dict(Ip=155e-9)),('strike 65/50',dict(strike=65,out=50)),('strike 150/100',dict(strike=150,out=100)),
   ('150 kV',dict(V0=150e3)),('5.5 G',dict(RW=5.5e9)),('5.5 G 28 nA',dict(RW=5.5e9,Ip=28e-9)),('5.5 G 155 nA',dict(RW=5.5e9,Ip=155e-9)),
   ('lamp dead',dict(lamp=False)),('lamp dead 28 nA',dict(lamp=False,Ip=28e-9)),('lamp dead 155 nA',dict(lamp=False,Ip=155e-9)),('lamp dead 5.5 G 28 nA',dict(lamp=False,RW=5.5e9,Ip=28e-9)),
   ('400 pF 28 nA',dict(CS=400e-12,Ip=28e-9)),('100 pF 28 nA',dict(CS=100e-12,Ip=28e-9)),
   ('lamp wire open 28 nA',dict(RP=None,Ip=28e-9)),('lamp wire open 155 nA',dict(RP=None,Ip=155e-9)),('rod bridged 28 nA',dict(RW=1.2e9,Ip=28e-9)),('300 V clamp short 28 nA',dict(RBl=1.,Ip=28e-9))]
if __name__=='__main__':
    TH=(100e-9,150e-9,180e-9,200e-9)
    print('threshold nA:',[round(t*1e9) for t in TH],' -> time s / suit V')
    for n,k in C:
        R=np.array(sim(T=40.,keep=True,**k)['rows']); RW=k.get('RW',2.4e9); I=(R[:,1]-R[:,2])/RW; o=[]
        for th in TH:
            b=np.where(I>=th)[0]; o.append('never' if b[-1]>=len(I)-2 else f"{R[b[-1]+1,0]:.2f}/{R[b[-1]+1,1]:.0f}")
        print(f'{n:24s}',o,'max after',round(R[-1,1]))
