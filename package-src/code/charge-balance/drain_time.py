"""Drain time with a voltage-dependent plasma current, rail, drifted path, dark-lander drain times, crew summary."""
from model import *
from suit import variants, rng
from lander import drain
from itertools import product
from scipy.linalg import expm
from scipy.optimize import brentq

def plasma_drain(row, A, phiL, T=20., dt=1e-3, **kw):
    """Entry circuit plus I(phi). Returns last time |V|>=100 (None if still above at T), and V at T."""
    gp, gb, gl = 1/10e6, 1/2e9, 1/2e9
    def step(on):
        M = np.zeros((3, 3)); g = gl + (1/4.7e3 if on else 0)
        M[0, :2] = [-1/2.4e9/CS, 1/2.4e9/CS]; M[1, :3] = [1/2.4e9/.94e-9, -(1/2.4e9+gp+gb)/.94e-9, gp/.94e-9]; M[2, 1:3] = [gp/4.7e-9, -(gp+g)/4.7e-9]
        return expm(M*dt)
    M = step(False); x = np.array([110e3, 0, 0.]); last = 0
    V = np.concatenate([-np.logspace(5.1, -1, 500), [0], np.logspace(-1, 3, 100)])   # V = suit - lander
    tab = np.array([currents(phiL+v, row, A, **kw) for v in V])
    for k in range(int(T/dt)):
        x = M @ x
        x[0] -= np.interp(-x[0], V, tab)*dt/CS        # positive current into the suit lowers |V|
        if x[2] >= 90: x[2] = 60
        if x[1] >= 1000: x[1] = 500
        if abs(x[0]) >= 100: last = (k+1)*dt
    return (None if last > T-0.01 else last), x[0]

if __name__ == '__main__':
    print('Drain from 110 kV with plasma current that depends on suit potential (shaded, 2 and 12 m2, secondary off/on, orbit/flat). Time to stay under 100 V, s')
    for reg in DSNE:
        row = DSNE[reg]['mean']; 
        for phiL in (0, 100):
            out = []
            for A in (2, 12):
                t = [plasma_drain(row, A, phiL, **k)[0] for k in variants(reg, False)]
                t = [np.inf if x is None else x for x in t]
                out.append(f'{A} m2: {rng(t)}')
            print(f'  {reg:12s} mean, lander {phiL:3d}: ' + '; '.join(out))
    t, v = plasma_drain(DSNE['sw-wake']['mean'], 2, 0, see=False, oml=False, kappa=True)
    print(f'  check against entry (19 s at a constant 28 nA in wake): curve gives {t:.1f} s at lander 0')

    print('\nDrain time (suit-lander under 100 V) when little charge can leave the lander (dark, ions only, or a tiny sunlit patch)')
    for CL in (0.46e-9, 1.2e-9):
        for i in (0, 0.1e-6, 0.2e-6, 0.3e-6, 0.5e-6, 1e-6, 2e-6, 4e-6):
            r = drain(CL=CL, Iph=i, T=130., dt=1e-3)
            print(f"  CL {CL*1e9} nF, {i*1e6:4.1f} uA: {'over 130 s' if r['t100'] is None else format(r['t100'],'.0f')+' s'}; lander still at {r['Lend']:.0f} V at 130 s")

