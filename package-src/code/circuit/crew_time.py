"""Crew time from random draws. Every step time is our own untried estimate (low, likely, high, in seconds) from the concept of operations. Nobody has timed anything.
Two curve shapes, because the ranges do not say which: beta (PERT) and triangular. Moon factor 1.4 to 1.7 (Apollo 15 and 16 against training) goes on every step but the hold, which the circuit and the count set.
The wand always comes back out of the cup and is stowed: the next astronaut needs the cup. Steps are only removed, merged or moved off the clock. No step is made faster because the wand is shorter."""
import numpy as np
N=200000; rg=np.random.default_rng(20261229)
T=dict(grip=(2,4,10),level=(1,3,6),aim=(2,4,12),push=(1,2,4),hold=(4,5,11),rail=(1,1,3),pull=(1,2,4),stow=(2,4,20),margin=(1,2,5),
       count6=(6,7,11),                                   # hold with the rule's count of six before green is believed
       ten=(10,10,12),across=(4,5,8),                   # count of ten with no green; then pull out, stow, step to the other cup
       grip2=(2,4,10),level2=(1,3,6),aim2=(2,4,12),push2=(1,2,4),holdb=(6,7,11))
NOW=['grip','level','aim','push','hold','rail','pull','stow','margin']
less=lambda *x:[k for k in NOW if k not in x]
RULE=[{'hold':'count6'}.get(k,k) for k in NOW]             # the new rule: count six before green is believed
rless=lambda *x:[k for k in RULE if k not in x]
SECOND=['pull','stow','across','grip2','aim2','push2','holdb','rail','pull','stow','margin']
P=[('today: grip to stowed',NOW),('with the count of six',RULE),
   ('A. and the flap becomes a slit the wand pulls through',rless('level')),
   ('B. A, clock started with the wand in the hand at the mark',rless('level','grip')),
   ('C. A, clock stopped when the wand is out of the cup (stowed after)',rless('level','stow')),
   ('D. B and C together',rless('level','grip','stow')),
   ('A, first try gives no green: the second try alone',SECOND),
   ('A, first try gives no green: both tries, from the first grip',['grip','aim','push','ten']+SECOND)]
def draw(a,b,c,sh): return rg.triangular(a,b if c>b or b>a else b+1e-9,c,N) if sh=='triangular' else a+(c-a)*rg.beta(1+4*(b-a)/(c-a),1+4*(c-b)/(c-a),N)
if __name__=='__main__':
    D={sh:{k:draw(*v,sh) for k,v in T.items()} for sh in ('beta','triangular')}; M=rg.uniform(1.4,1.7,N); fixed=('hold','count6','holdb','ten')
    print('average s (nine in ten under), share within 30 s | same with the Moon factor')
    for n,s in P:
        o=[]
        for moon in (0,1):
            t=[sum(D[sh][k]*(M if moon and k not in fixed else 1) for k in s) for sh in D]
            o.append('%.0f to %.0f (%.0f to %.0f), %.0f to %.0f%%'%(*(x.mean() for x in t),*(np.percentile(x,90) for x in t),*sorted(100*np.mean(x<=30) for x in t)))
        print(f'{n:76s} {len([k for k in s if k!="margin"])} steps | {o[0]:44s} | {o[1]}')
