"""Drain time with a voltage-dependent plasma current, rail, drifted path, dark-lander drain times, crew summary."""
from model import *
from suit import variants, t_reach, v_after, rng
from lander import drain
from itertools import product
from scipy.linalg import expm
from scipy.optimize import brentq

if __name__ == '__main__':
    import sys
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if part in ('rail', 'all'):
        print('\nRail 0.6 gigaohm, shaded, 2 m2 only, |V| by lander potential')
        for reg, lv in (('sw-wake','mean'), ('lobes','mean'), ('sheet','mean'), ('sheet','max')):
            for phiL in (0, 100):
                v = []
                for k in variants(reg, False):
                    g = lambda V: V - currents(phiL+V, DSNE[reg][lv], 2, **k)*0.6e9
                    v.append(-brentq(g, -1e6, 1e6))
                print(f'  {reg} {lv}, lander {phiL}: {rng(v)} V')

        print('\nSheet max with path drifted to 5.5 gigaohm (plus 1 of bleeds), shaded, 2 m2, |V| (V); the first revision 5 text said about 930')
        for phiL in (0, 100):
            v = []
            for k in variants('sheet', False):
                g = lambda V: V - currents(phiL+V, DSNE['sheet']['max'], 2, **k)*6.5e9
                v.append(-brentq(g, -1e6, 1e6))
            print(f'  lander {phiL}: {rng(v)}')


    if part in ('crew', 'all'):
        print('\nCrew summary: fastest time out of the cup to exceed each level, over all rows, shaded, all variants (s)')
        for A in (2, 12):
            for phiL in (0, 100):
                for X in (100, 500, 1000):
                    best = min((t_reach(DSNE[reg][lv], A, phiL, X, k), reg, lv) for reg in DSNE for lv in DSNE[reg] for k in variants(reg, False))
                    print(f'  {A:2d} m2 lander {phiL:3d}: {X:4d} V in {best[0]:.2g} s ({best[1]} {best[2]})')
                for tt in (30, 60):
                    w = max((v_after(DSNE[reg]['max'], A, phiL, tt, dict(see=False, oml=True, kappa=reg=='sw-wake')), reg) for reg in ('lobes','sheet','sheath-day','sw-wake'))
                    print(f'     largest |V| after {tt} s: {w[0]:.0f} V ({w[1]} max)')
        print('  most common case, mean rows (lobes, sheet, sw-wake): largest |V| after 30 s')
        for A in (2, 12):
            for phiL in (0, 100):
                print(f'    {A} m2 lander {phiL}: ' + ', '.join(f"{reg} {max(v_after(DSNE[reg]['mean'],A,phiL,30,k) for k in variants(reg,False)):.0f}" for reg in ('lobes','sheet','sw-wake')))

    if part in ('crew', 'all'):
        print('\nSheet max, collecting area against the 557 V green light limit (|V| range, lander 0 and 100)')
        for A in (2, 2.6, 3, 4, 6, 8, 12):
            v = [-floor(DSNE['sheet']['max'], A, p, **k) for p in (0, 100) for k in variants('sheet', False)]
            print(f'  {A:4} m2: {min(v):.0f} to {max(v):.0f}')
