"""Plasma floors, green light, when the lamp can blink, and how fast it blinks. Same circuit model as drain_split.py. Nothing here is measured."""
import numpy as np
from drain_split import sim
def green(**k):
    R=np.array(sim(T=14.,keep=True,**k)['rows']); I=(R[:,1]-R[:,2])/k.get('RW',2.4e9); n=0
    for i,x in enumerate(I):
        n=n+1 if x<200e-9 else 0
        if n>=1000: return R[i,0],R[i,1]
    return None
def show(label,**k):
    g=green(**k); r=sim(T=60.,**k); v4=sim(T=4.,**k)['end']
    print(f"{label:58s} suit at 4 s {v4:6.0f} V | under 100 V at {'never' if r['t100'] is None else format(r['t100'],'.1f')+' s':>7s} | at 60 s {r['end']:7.0f} V | green {'never' if g is None else f'{g[0]:.2f} s, {g[1]:.0f} V'}")
print('Plasma current into the suit, wand seated, 2.4 gigaohm')
for i in (0,28,50,70,105,137,155,190,200,320,1200): show(f'{i} nA',Ip=i*1e-9)
print('Same, path drifted to 5.5 gigaohm')
for i in (0,28,70,137,155): show(f'{i} nA, 5.5 gigaohm',Ip=i*1e-9,RW=5.5e9)
print('Two things wrong at once, 155 nA')
show('lamp dead, 5.5 gigaohm, 155 nA',lamp=False,RW=5.5e9,Ip=155e-9); show('lamp wire open, 5.5 gigaohm, 155 nA',RP=None,RW=5.5e9,Ip=155e-9)
print('Smallest suit voltage that can make the lamp blink once')
for s,o in ((65,50),(90,60),(150,100)):
    lo,hi=500.,20000.
    while hi-lo>10:
        m=(lo+hi)/2; f=sim(V0=m,strike=s,out=o,T=8.)['flashes']
        if f: hi=m
        else: lo=m
    print(f'  strikes at {s} V: {hi:.0f} V')
print('Lamp strike and go-out voltage, time to 100 V')
for s,o in ((65,50),(90,60),(120,60),(150,100),(150,60)): print(f'  {s}/{o} V: {sim(strike=s,out=o,T=20.)["t100"]:.2f} s')
R=sim(T=6.,keep=True)['rows']; f=[]; p=0
for r in R:
    if r[3]<p-10: f.append(r[0])
    p=r[3]
f=np.array(f); g=np.diff(f)
for x in (.02,.05,.1): print(f'  gap between blinks first passes {x*1000:.0f} ms at {f[1:][g>x][0]:.2f} s')
