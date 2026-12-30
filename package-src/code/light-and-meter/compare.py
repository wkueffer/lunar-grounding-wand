"""Time to LOW: the meter's own check only (after the cup goes quiet), against listening to the cup. python3 compare.py"""
import numpy as np, sim
from multiprocessing import Pool
def one(a):
    name, listen = a
    r = sim.simulate(name, **dict(sim.CASES[name], listen=listen))
    n, f, t = r['low'][:3]
    return f"{name:12s} {'listening' if listen else 'own check only'}: LOW {n}/{r['n']}, false {f}, median {np.median(t):.2f} s, p99 {np.percentile(t, 99):.2f} s"
if __name__ == '__main__':
    with Pool(6) as P: print('\n'.join(P.map(one, [(n, l) for n in ('normal', 'plasma 155', 'path 5.5 G') for l in (False, True)])))
