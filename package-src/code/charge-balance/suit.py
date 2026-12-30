"""Q1 and Q2: settled suit voltage with the wand seated, and recharge after it is pulled."""
from model import *
from itertools import product
X = (100, 500, 1000)

def variants(reg, sunlit):
    k = reg == 'sw-wake'
    depl = (1.0, 0.01) if reg == 'sw-wake' else (1.0,)     # DSNE p263 footnote: up to 2 orders less
    for see, oml, d in product((False, True), (False, True), depl):
        if sunlit:
            for j in (4e-6, 20e-6): yield dict(see=see, oml=oml, depl=d, kappa=k, sunlit=True, jph=j)
        else:
            yield dict(see=see, oml=oml, depl=d, kappa=k)

def t_reach(row, A, phiL, Xv, kw):
    f = lambda u: -currents(phiL-u, row, A, **kw)          # u = -V, collected electron current
    u = np.unique(np.concatenate([np.linspace(0, Xv, 400), [min(max(phiL, 0), Xv)]]))
    I = np.array([f(x) for x in u])
    if (I <= 0).any(): return np.inf
    g = CS/I
    return float(np.sum(0.5*(g[1:]+g[:-1])*np.diff(u)))

def v_after(row, A, phiL, t, kw):
    lo, hi = 0.0, 1.0
    def tt(x): return t_reach(row, A, phiL, x, kw)
    while tt(hi) < t:
        lo, hi = hi, hi*4
        if hi > 1e6: break
    for _ in range(30):
        m = 0.5*(lo+hi)
        if tt(m) < t: lo = m
        else: hi = m
    return lo

def rng(v):
    a, b = min(v), max(v)
    f = lambda x: 'never' if np.isinf(x) else (f'{x:.2g}' if abs(x) < 10 else f'{x:.0f}')
    return f(a) if f(a) == f(b) else f'{f(a)} to {f(b)}'

if __name__ == '__main__':
    import sys
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if part in ('floor', 'all'):
        print('TABLE 1. Settled |V| suit below lander, wand seated (V). Negative = suit above lander.')
        print('const = entry method (electrons minus ions at zero potential x area, through the entry circuit model)')
        print('curve = same circuit, current depends on suit potential; range over secondary emission off/on, flat/orbit collection (and depth 1 or 0.01 in wake)')
        print(f"{'row':18s}{'A':>3s} {'const':>8s} | {'shade, lander +100':>18s} | {'shade, lander 0':>18s} | {'sunlit suit, +100':>18s} | {'sunlit, 0':>14s} | {'isolated shaded suit, vs plasma':>30s}")
        for reg in DSNE:
            for lv, r in DSNE[reg].items():
                for A in (2, 12):
                    c0 = F(max(const_current(r, A), 0)); cells = ['  >100kV' if c0 > 1e5 else f'{c0:8.0f}']
                    for phiL in (100, 0): cells.append(f"{rng([-floor(r, A, phiL, **k) for k in variants(reg, False)]):>18s}")
                    for phiL, w in ((100, 18), (0, 14)):
                        cells.append(f"{rng([-floor(r, A, phiL, **k) for k in variants(reg, True)]) if reg in DAY else '-':>{w}s}")
                    cells.append(f"{rng([floating(r, A, **k) for k in variants(reg, False)]):>30s}")
                    print(f'{reg+" "+lv:18s}{A:3d} ' + ' | '.join(cells))


    if part in ('recharge', 'all'):
        print('\nTABLE 2. Wand out, suit starts at lander potential, 200 pF, shaded, nothing else leaking. Seconds until |V| passes 100 / 500 / 1000 V')
        print(f"{'row':18s}{'A':>3s} {'const (100/500/1000)':>22s} | {'curve, lander +100':>44s} | {'curve, lander 0':>44s} | |V| at 30 s, lander +100 / 0")
        for reg in DSNE:
            for lv, r in DSNE[reg].items():
                for A in (2, 12):
                    I = const_current(r, A)
                    c = '/'.join(f'{CS*x/I:.2g}' for x in X)
                    cells, v30 = [], []
                    for phiL in (100, 0):
                        t = [[t_reach(r, A, phiL, x, k) for k in variants(reg, False)] for x in X]
                        cells.append(' / '.join(rng(q) for q in t))
                        v30.append(rng([v_after(r, A, phiL, 30.0, k) for k in variants(reg, False)]))
                    print(f'{reg+" "+lv:18s}{A:3d} {c:>22s} | {cells[0]:>44s} | {cells[1]:>44s} | {v30[0]} / {v30[1]}')

        print('\nHand on the 0.6 gigaohm rail, shaded, lander +100 or 0: |V| (V); the first revision 5 text said 17 and 93')
        for reg in DSNE:
            out = []
            for lv, r in DSNE[reg].items():
                v = []
                for phiL, A, k in product((100, 0), (2, 12), list(variants(reg, False))):
                    g = lambda V: V - currents(phiL+V, r, A, **k)*0.6e9
                    v.append(-brentq(g, -1e6, 1e6))
                out.append(f'{lv} {rng(v)}')
            print(f'  {reg:12s}', ' | '.join(out))
        print('\nCurrent needed to stop the green light is 200 nA, which the circuit holds at |V| =', round(F(200e-9)), 'V')
