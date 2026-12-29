"""Crew rule with a backup table, walked through every combination of 1, 2 and 3 faults on the return trip. Same voltages and drain model as procedure_check.py.
Same faults too, plus one that its list leaves out: a light that turns green by itself 1 s into the drain.
RULE   Amber light: push until it clicks, count six. Green: climb. Not green by ten: other wand, other cup. Still no green: stay and call.
BACKUP Read out on the call. Never lets anyone climb without green. It adds pushes: every other pairing of wand and cup, dark boxes too, since a cup drains without its light.
least = the count before green is believed. 1 = leave as soon as it shows. How people behave is not modeled. battery=True: each box keeps its own battery."""
import procedure_check as pc
TEN = 10; FALSE = 'green at 1 s'
OLD = dict(pc.opts); NEW = {**OLD, **{k: OLD[k]+[FALSE] for k in ('light1','light2')}}
def push(s,w,c,least):
    "one push of wand w in cup c. Returns True if the crew sees green and leaves"
    f=s['f']; L=f['light%d'%c]; pre='dark' if f['power']=='out' else {'ok':'amber','stuck amber':'amber','dark':'dark','stuck green':'green',FALSE:'amber'}[L]
    if f['cup%d'%c]=='no latch': return False
    fl=pc.floor(f['plasma']); parts=('wand%d'%w,'cup%d'%c); path=f['eyelet']=='ok' and all(f[k]!='open' for k in parts); mid=[k for k in parts if f[k]=='opens at 1 s']
    false=pre=='amber' and L==FALSE; true=pre=='amber' and L=='ok' and path and not mid and f['plasma']<200
    if path: s['V']=pc.drain(s['V'],1 if mid else least if false else TEN,fl)
    if path and mid:
        for k in mid: f[k]='open'
    return true or false
def wait(s,t=20): s['V']+=s['f']['plasma']*1e-9/pc.CS*t
def amber(f,c): return f['power']=='ok' and f['light%d'%c] in ('ok','stuck amber',FALSE)
def rule(f,V0,backup=False,battery=False,least=6):
    s=dict(f=dict(f),V=V0); g=s['f']
    if battery: g['power']='ok'
    order=[c for c in (1,2) if amber(g,c)]; tries=0; done=set(zip((1,2),order))
    more=[(w,c) for w,c in ((1,2),(2,1),(1,1),(2,2)) if (w,c) not in done] if backup else []
    for w,c in list(zip((1,2),order))+more:           # first amber cup, then the other wand in the other amber cup; then, on the call, the pairings not yet tried
        if tries: wait(s)
        tries+=1
        if push(s,w,c,least): return 'climb',s['V'],tries
    return 'stay off',s['V'],tries
def score(fn,k,V0,opts):
    pc.opts=opts; n=bad=held=charged=0; w=[]; b=[]
    for d in pc.cases(k):
        a,V,_=fn({**pc.base,**d},V0); n+=1; bad+=a=='climb' and V>pc.CHARGED
        if a=='climb' and V>pc.CHARGED: b.append((d,round(V)))
        if a!='climb': held+=1; charged+=V>pc.CHARGED; w.append((d,round(V)))
    return n,bad,held,charged,w,b
if __name__=='__main__':
    F=(('old nine-row table',pc.run),('rule, leave when green shows',lambda f,V:rule(f,V,least=1)),('rule, count six first',rule),('count six, then backup',lambda f,V:rule(f,V,True)),('same, battery in each box',lambda f,V:rule(f,V,True,True)))
    for title,opts in (('Fault list of procedure_check.py',OLD),('With a light that turns green by itself added',NEW)):
        for V0 in (110e3,10e3,2e3):
            print(f'{title}. Suit comes back at {V0/1e3:g} kV')
            for nm,fn in F:
                for k in (1,2,3):
                    n,b,h,c,w,bl=score(fn,k,V0,opts); print(f'  {nm:30s} {k} fault{"s" if k>1 else " "} {n:5d} cases: {b:4d} climb charged, {h:4d} told to stay ({c} still charged)','held '+str(w)+(' CLIMBS CHARGED '+str(bl) if bl else '') if k==1 and V0>1e5 else '')
    pc.opts=NEW; print('charged climbs, two faults, count six then backup, 110 kV:',score(lambda f,V:rule(f,V,True),2,110e3,NEW)[5])
    pc.TAU=1.1; print('Same with a drifted path of 5.5 gigaohm (time constant 1.1 s):')
    for nm,fn in (('leave when green shows',lambda f,V:rule(f,V,least=1)),('count five',lambda f,V:rule(f,V,least=5)),('count six',rule),('count six, then backup',lambda f,V:rule(f,V,True))):
        for k in (1,2,3):
            n,b,h,c,w,bl=score(fn,k,110e3,NEW); print(f'  {nm:30s} {k} fault{"s" if k>1 else " "} {n:5d} cases: {b:4d} climb charged',bl if k==1 else '')
