"""A voltmeter as a backup to the green light: where to put it, and does a battery in each box help? Every combination of 1, 2 and 3 faults on the return trip, then weighted with random failure chances.
Same voltages, drain model and rule as crew_rule.py (count six, then the backup pairings). The meter has two jobs: VETO a green that is wrong, and STAND IN for a light that never comes.
  veto: green counts only if the meter does not read HIGH or NO PATH. A blank meter does not veto.
  stand in: no green, but this same meter was seen to fall from HIGH to LOW during the push, and shows a path if it can.
PLACES  cup current: volts worked out from the current through the wand. An open path reads 0, just like an empty suit.
        cup current + check: same, with its own contact check, so an open path reads NO PATH.
        wand current + check: same, in the grip, one on each wand, on its own battery, checked indoors before each walk.
        cup field: a sensor on the cup's face that looks at the suit and never touches it. It sees an open path. It also sees charge on the cloth, so its line is 3 kV, not 1.1.
Nothing here is designed. Failure chances are guesses: 1 in 10,000 to 1 in 100 per part and walk, evenly spread on a log scale. COMMON is the chance that whatever turns the light green by mistake fools a meter in the same box too: 0 to 20 percent.
python3 meter_backup.py [draws]"""
import itertools, sys, numpy as np, procedure_check as pc
TEN, LEAST, FALSE, BOTH = 10, 6, 'green at 1 s', 'green at 1 s, meter low too'
PLACES = ('none', 'cup current', 'cup current + check', 'wand current + check', 'cup field')
METER = ['blank', 'stuck low', 'stuck high']; CLOTH = 5000.
def faults(place, battery):
    o = {k: list(v) for k, v in pc.opts.items()}
    for k in ('light1', 'light2'): o[k] += [FALSE] + ([BOTH] if place.startswith('cup') else [])
    if place != 'none': o['meter1'] = METER; o['meter2'] = METER
    if place == 'cup field': o['cloth'] = ['charged', 'charged the other way']
    if battery: o['batt1'] = ['dead']; o['batt2'] = ['dead']
    return o
def read(place, f, m, V, path, on):
    "what the meter shows. m = its number, path = joined to the suit now, on = has power"
    s = f.get('meter%d' % m, 'ok')
    if not on or s == 'blank': return 'BLANK'
    if s == 'stuck low': return 'LOW'                                          # worst kind: also says there is a path
    if s == 'stuck high': return 'HIGH'
    if place == 'cup field': return 'HIGH' if abs(V + {'charged': CLOTH, 'charged the other way': -CLOTH}.get(f.get('cloth'), 0)) > 3000 else 'LOW'
    if not path: return 'NO PATH' if 'check' in place else 'LOW'
    return 'HIGH' if V > pc.CHARGED else 'LOW'
def walk(f, V0=110e3, place='none', battery=False, veto=True, stand=True):
    f = dict(f); V = V0; fl = pc.floor(f['plasma'])
    live = {c: f['power'] == 'ok' or (battery and f.get('batt%d' % c, 'ok') == 'ok') for c in (1, 2)}
    look = {c: 'dark' if not live[c] else {'ok': 'amber', 'stuck amber': 'amber', 'dark': 'dark', 'stuck green': 'green'}.get(f['light%d' % c], 'amber') for c in (1, 2)}
    first = list(zip((1, 2), [c for c in (1, 2) if look[c] == 'amber'])); n = 0
    for w, c in first + [p for p in ((1, 2), (2, 1), (1, 1), (2, 2)) if p not in first]:
        if n: V += f['plasma']*1e-9/pc.CS*20
        n += 1
        if f['cup%d' % c] == 'no latch': continue
        L = f['light%d' % c]; m = w if place.startswith('wand') else c; on = live[c] or place.startswith('wand')
        parts = ('wand%d' % w, 'cup%d' % c); path = f['eyelet'] == 'ok' and all(f[k] != 'open' for k in parts); mid = [k for k in parts if f[k] == 'opens at 1 s']
        before = read(place, f, m, V, path, on); V1 = pc.drain(V, 1, fl) if path else V                # V1: after 1 s, for a meter that is fooled from then on
        if path: V = pc.drain(V, 1 if mid else LEAST, fl)
        end = path and not mid
        fooled = L == BOTH and live[c]; after = 'LOW' if fooled else read(place, f, m, V, end, on)
        true = look[c] == 'amber' and L == 'ok' and end and f['plasma'] < 200; false = look[c] == 'amber' and L in (FALSE, BOTH)
        if (true or false) and not (veto and after in ('HIGH', 'NO PATH')): return 'climb', V
        if end: V = pc.drain(V, TEN - LEAST, fl)
        after = 'LOW' if fooled else read(place, f, m, V, end, on)
        if path and mid:
            for k in mid: f[k] = 'open'
        if place != 'none' and stand and before == 'HIGH' and after == 'LOW': return 'climb', V
    return 'stay', V
def cases(o, k):
    for ks in itertools.combinations(o, k):
        for vs in itertools.product(*(o[x] for x in ks)): yield dict(zip(ks, vs))
def table(place, battery, V0=110e3, veto=True, stand=True):
    o = faults(place, battery); out = {}
    for k in (0, 1, 2, 3):
        L = [(d, *walk({**pc.base, **d}, V0, place, battery, veto, stand)) for d in cases(o, k)]
        out[k] = len(L), [d for d, a, V in L if a == 'climb' and V > pc.CHARGED], [d for d, a, V in L if a == 'stay']
    return o, out
def odds(o, lists, lp, com):
    "chance of the listed cases for each draw. lp: failure chance of each part (draws x parts), split evenly over its kinds of fault"
    names = list(o); P = {n: lp[:, KEYS.index(n)] for n in names}; none = np.prod([1 - P[n] for n in names], axis=0); t = np.zeros(len(com))
    for d in lists:
        x = none.copy()
        for n, v in d.items():
            kinds = [z for z in o[n] if z != BOTH]; q = P[n]/(1 - P[n])/len(kinds)
            x *= q*com if v == BOTH else q*(1 - com) if v == FALSE and BOTH in o[n] else q
        t += x
    return t
KEYS = list(pc.opts) + ['meter1', 'meter2', 'cloth', 'batt1', 'batt2']
if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000; rg = np.random.default_rng(20261229); lp = np.exp(rg.uniform(np.log(1e-4), np.log(1e-2), (N, len(KEYS)))); com = rg.uniform(0, .2, N); ref = {}
    import crew_rule as cr
    pc_opts = dict(pc.opts)
    for k in (1, 2, 3):                                       # no meter and no battery must match crew_rule.py
        n, b, h, *_ = cr.score(lambda f, V: cr.rule(f, V, True), k, 110e3, cr.NEW); pc.opts = pc_opts; x = table('none', False)[1][k]; print(f'check against crew_rule.py, {k} faults: {n, b, h} and {x[0], len(x[1]), len(x[2])}')
    for V0 in (110e3, 10e3, 2e3):
        print(f'\nSuit comes back at {V0/1e3:g} kV. Cases that climb over 1.1 kV / told to stay, for 1, 2, 3 faults | per million walks, middle draw (8 in 10 draws)')
        for place in PLACES:
            for bat in (False, True):
                o, t = table(place, bat, V0); b, h = (odds(o, [d for k in (1, 2, 3) for d in t[k][i]], lp, com)*1e6 for i in (1, 2)); q = lambda v: '%6.0f (%.0f to %.0f)' % tuple(np.percentile(v, (50, 10, 90))) if np.median(v) >= 10 else '%6.1f (%.1f to %.1f)' % tuple(np.percentile(v, (50, 10, 90)))
                print(f"  {place:22s} {'battery' if bat else 'no battery':10s} climb " + ' '.join(f'{len(t[k][1])}/{t[k][0]}' for k in (1, 2, 3)) + '  stay ' + ' '.join(str(len(t[k][2])) for k in (1, 2, 3)) + f'  | climb charged {q(b)}   held {q(h)}')
                if V0 > 1e5:
                    if t[1][1]: print('      ONE fault climbs charged:', t[1][1])
                    print('      one fault that still holds a person outside:', '; '.join(' '.join(f'{a} {v}' for a, v in d.items()) for d in t[1][2]))
    print('\nEach job by itself, 110 kV, battery in each box: climb charged / told to stay, 1 2 3 faults')
    for place in PLACES[1:]:
        for nm, v, s in (('veto only', True, False), ('stand in only', False, True)):
            t = table(place, True, 110e3, v, s)[1]; print(f'  {place:22s} {nm:14s}', ' '.join(str(len(t[k][1])) for k in (1, 2, 3)), '/', ' '.join(str(len(t[k][2])) for k in (1, 2, 3)))
