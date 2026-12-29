"""Crew time from random draws. Every step time is our own untried estimate (low, likely, high, in seconds) from the concept of operations. Nobody has timed anything.
Two curve shapes, because the ranges do not say which: beta (PERT) and triangular. Moon factor 1.4 to 1.7 (Apollo 15 and 16 against training) goes on every step but the hold, which the circuit sets.
Steps are only removed, merged or moved off the clock. No step is made faster because the wand is shorter."""
import numpy as np
N=200000; rg=np.random.default_rng(20261229)
T=dict(grip=(2,4,10),level=(1,3,6),aim=(2,4,12),push=(1,2,4),hold=(4,5,11),rail=(1,1,3),pull=(1,2,4),stow=(2,4,20),margin=(1,2,5),
       release=(1,1,3),                                   # new: free hand opens the hip clip by its handle, after green
       hold2=(3,4,8),                                     # half the resistance: green at 2.5 s, not 3.6 (drain_split.py, RW=1.2e9)
       ten=(10,10,12),grip2=(2,4,10),level2=(1,3,6),aim2=(2,4,12),push2=(1,2,4),holdb=(4,5,11))
NOW=['grip','level','aim','push','hold','rail','pull','stow','margin']
less=lambda *x:[k for k in NOW if k not in x]
LADDER=['aim','push','hold','release','rail','margin']      # wand already in the hand at the start mark
P=[('now: grip to stowed',NOW),('now, if the clock stops when the wand is out of the cup',less('stow')),
   ('1. wand stays in the cup, hip clip opened by hand after green',less('pull','stow')+['release']),
   ('2. as 1, and the flap becomes a slit the wand pulls through',less('pull','stow','level')+['release']),
   ('3. as 1, and the wand is drawn before the start mark',LADDER),
   ('4. as 3, with half the resistance (0.09 mA)',[k for k in LADDER if k!='hold']+['hold2']),
   ('3, first try fails: the second try alone, from drawing the other wand',['grip2','level2','aim2','push2','holdb','release','rail','margin']),
   ('3, first try fails: both tries, from the start mark',['aim','push','ten','grip2','level2','aim2','push2','holdb','release','rail','margin'])]
def draw(a,b,c,sh): return rg.triangular(a,b if c>b or b>a else b+1e-9,c,N) if sh=='triangular' else a+(c-a)*rg.beta(1+4*(b-a)/(c-a),1+4*(c-b)/(c-a),N)
if __name__=='__main__':
    D={sh:{k:draw(*v,sh) for k,v in T.items()} for sh in ('beta','triangular')}; M=rg.uniform(1.4,1.7,N); fixed=('hold','hold2','holdb','ten')
    print('average s (nine in ten under), share within 30 s | same with the Moon factor')
    for n,s in P:
        o=[]
        for moon in (0,1):
            t=[sum(D[sh][k]*(M if moon and k not in fixed else 1) for k in s) for sh in D]
            o.append('%.0f to %.0f (%.0f to %.0f), %.0f to %.0f%%'%(*(x.mean() for x in t),*(np.percentile(x,90) for x in t),*sorted(100*np.mean(x<=30) for x in t)))
        print(f'{n:70s} {len([k for k in s if k!="margin"])} steps | {o[0]:44s} | {o[1]}')
