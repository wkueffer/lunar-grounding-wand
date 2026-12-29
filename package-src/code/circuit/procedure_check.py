"""Walk the ConOps failure table for every combination of faults on the return trip.
Physical truth in, crew observations out, table followed literally, suit voltage at the end checked.
This checks our own table against our own circuit numbers. It says nothing about how people behave.
Left out: a wand pulled early by the crew, a light that fails part way, and both wands at one cup.
  open = never connects; opens at 1 s = a part breaks 1 s into the drain and stays broken; plasma in nA is current into the suit."""
import itertools, math
TAU, CS, BLINK, CHARGED = .48, 200e-12, 3300., 1100.      # BLINK: least suit voltage for one blink (plasma_and_lamp.py). CHARGED: our threshold
def floor(nA): return {28:95., 155:450., 320:850.}[nA]
def drain(V,t,f): return f+(V-f)*math.exp(-t/TAU) if V>f else V
WAND=['open','opens at 1 s']; CUP=['open','no latch','opens at 1 s']; LIGHT=['stuck amber','dark','stuck green']
def run(f,V0=110e3):
    V=V0; blinked=False; nA=f['plasma']; fl=floor(nA)
    def pre(c):
        if f['power']=='out': return 'dark'
        return {'ok':'amber','stuck amber':'amber','dark':'dark','stuck green':'green','green at 1 s':'amber'}[f['light%d'%c]]
    def push(w,c,secs=15):
        """returns: lamp blinked, light after 15 s, click"""
        nonlocal V
        click=f['cup%d'%c]!='no latch'
        path=f['eyelet']=='ok' and f['wand%d'%w]!='open' and f['cup%d'%c] in ('ok','opens at 1 s')
        lit=path and (V>BLINK or nA>90) and f['lamp%d'%c]=='ok'
        still=path
        if path:
            mid=[k for k in ('wand%d'%w,'cup%d'%c) if f[k]=='opens at 1 s']
            if mid:
                V=drain(V,1,fl); still=False
                for k in mid: f[k]='open'
            else: V=drain(V,secs,fl)
        L=f['light%d'%c]
        if f['power']=='out' or L=='dark': a='dark'
        elif L in ('stuck green','green at 1 s'): a='green'        # green at 1 s: used by crew_rule.py only
        elif L=='stuck amber': a='amber'
        else: a='green' if still and nA<200 else 'amber'
        return lit,a,click
    first=1; bad=False
    if pre(1)!='amber':
        if pre(2)=='amber': first=2
        else: bad=True                        # both lights wrong before the push: go by the lamp
    for n,(w,c) in enumerate([(1,first),(2,3-first)],1):
        if n==2: V+=nA*1e-9/CS*20             # about 20 s to change cups, plasma keeps charging the suit
        wrong=bad or pre(c)!='amber'; new=False
        for p in (1,2):                       # push once more
            lit,a,click=push(w,c); blinked|=lit; new|=lit
            if click and (lit or (a=='green' and not wrong)): break
        if not click: continue
        if wrong or a=='dark':                # light not to be trusted: 15 s from the first blink, or no go
            if new: return 'climb',V,n
            continue
        if a=='green': return 'climb',V,n
        if n==2 and blinked and not new: return 'climb',V,n   # second try, no new blink: drained
    return 'stay off',V,2
base=dict(eyelet='ok',wand1='ok',wand2='ok',cup1='ok',cup2='ok',lamp1='ok',lamp2='ok',light1='ok',light2='ok',power='ok',plasma=28)
opts=dict(eyelet=['open'],wand1=WAND,wand2=WAND,cup1=CUP,cup2=CUP,lamp1=['dead'],lamp2=['dead'],light1=LIGHT,light2=LIGHT,power=['out'],plasma=[155,320])
def cases(k):
    for ks in itertools.combinations(opts,k):
        for vs in itertools.product(*(opts[x] for x in ks)): yield dict(zip(ks,vs))
if __name__=='__main__':
    for V0 in (110e3,10e3,2e3):
        print(f'Suit comes back at {V0/1e3:g} kV')
        for k in (0,1,2):
            n=bad=stuck=0
            for d in cases(k):
                act,V,tr=run({**base,**d},V0); n+=1
                if act=='climb' and V>CHARGED: bad+=1; print('    CLIMBS CHARGED',d,round(V),'V')
                if act=='stay off' and V<=CHARGED:
                    stuck+=1
                    if k<2: print('    drained but told to stay off',d,round(V),'V')
                if act=='stay off' and V>CHARGED and k<2: print('    still charged, stays off',d,round(V),'V')
            print(f'  {k} faults: {n} cases, {bad} climb charged, {stuck} drained but held')
