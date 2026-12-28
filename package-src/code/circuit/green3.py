"""Green rule: path current under 200 nA for 1 s without a break, then the 40 V step. Prints light-on time and suit voltage then."""
import numpy as np
from drain_split import sim
from green2 import C
for n,k in C+[('150 kV 155 nA',dict(V0=150e3,Ip=155e-9)),('lifted at 1 s',dict(T=1.)),]:
    k=dict(k); T=k.pop('T',40.)
    if T<40: continue
    R=np.array(sim(T=T,keep=True,**k)['rows']); RW=k.get('RW',2.4e9); I=(R[:,1]-R[:,2])/RW; run=0; on=None
    for i,x in enumerate(I):
        run=run+1 if x<200e-9 else 0
        if run>=1000: on=i; break
    print(f'{n:24s}', 'never' if on is None else f'{R[on,0]:.2f} s, suit {R[on,1]:.0f} V, 1 s later {R[on+1000,1]:.0f} V')
