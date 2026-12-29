"""Crew rule with a backup table, walked through every combination of 1, 2 and 3 faults on the return trip. Same faults, voltages and drain model as procedure_check.py.
RULE   Amber light: push, hold. Green: climb. No green by a count of ten: other wand, other cup. Still no green: stay and call.
BACKUP Read out on the call. Never lets anyone climb without green. It adds pushes: swap the wands between the cups, and push at a dark box too, since a cup drains without its light.
Green is taken as a true sensor: it needs power, a working box, a path that holds, and plasma under 200 nA. How people behave is not modeled. battery=True: each box keeps its own battery."""
import sys
import procedure_check as pc
TEN = 10
def push(s,w,c):
    "one push of wand w in cup c. Returns True if the light turns green"
    f=s['f']; pre='dark' if f['power']=='out' else {'ok':'amber','stuck amber':'amber','dark':'dark','stuck green':'green'}[f['light%d'%c]]
    if f['cup%d'%c]=='no latch': return False
    fl=pc.floor(f['plasma']); parts=('wand%d'%w,'cup%d'%c); path=f['eyelet']=='ok' and all(f[k]!='open' for k in parts); mid=[k for k in parts if f[k]=='opens at 1 s']
    if path: s['V']=pc.drain(s['V'],1 if mid else TEN,fl)
    if path and mid:
        for k in mid: f[k]='open'
    return pre=='amber' and f['light%d'%c]=='ok' and path and not mid and f['plasma']<200
def wait(s,t=20): s['V']+=s['f']['plasma']*1e-9/pc.CS*t
def amber(f,c): return f['power']=='ok' and f['light%d'%c] in ('ok','stuck amber')
def rule(f,V0,backup=False,battery=False):
    s=dict(f=dict(f),V=V0); g=s['f']
    if battery: g['power']='ok'
    order=[c for c in (1,2) if amber(g,c)]; tries=0
    for w,c in zip((1,2),order):                      # first amber cup, then the other wand in the other amber cup
        if tries: wait(s)
        tries+=1
        if push(s,w,c): return 'climb',s['V'],tries
    if backup:
        done=set(zip((1,2),order))
        for w,c in ((1,2),(2,1),(1,1),(2,2)):         # swap first, then whatever pair has not been tried; dark boxes included, for the drain
            if (w,c) in done: continue
            wait(s); tries+=1
            if push(s,w,c): return 'climb',s['V'],tries
    return 'stay off',s['V'],tries
def score(fn,k,V0):
    n=bad=held=charged=0; w=[]
    for d in pc.cases(k):
        a,V,_=fn({**pc.base,**d},V0); n+=1; bad+=a=='climb' and V>pc.CHARGED
        if a!='climb':
            held+=1; charged+=V>pc.CHARGED
            if k==1: w.append((d,round(V)))
    return n,bad,held,charged,w
if __name__=='__main__':
    F=(('old nine-row table',pc.run),('rule alone',rule),('rule, then backup',lambda f,V:rule(f,V,True)),('rule, then backup, battery in each box',lambda f,V:rule(f,V,True,True)))
    for V0 in (110e3,10e3,2e3):
        print(f'Suit comes back at {V0/1e3:g} kV')
        for nm,fn in F:
            for k in (1,2,3):
                n,b,h,c,w=score(fn,k,V0); print(f'  {nm:40s} {k} fault{"s" if k>1 else " "} {n:5d} cases: {b:4d} climb charged, {h:4d} told to stay ({c} still charged)',w if k==1 and V0>1e5 else '')
