"""Slow current through the glove after contact. A circuit estimate, after the first microsecond. The nanosecond part is not computed.
The hand is at suit voltage and couples to the lead and rod through the insulating grip wall. Whatever enters the wand there must leave through the rest of the rod and the post.
Bound: 110 kV over the rod without its first 100 megohm part, and the post (1.7 gigaohm), because the grip end is close to the first rod part. It holds for any grip capacitance and if the grip wall breaks down.
Assumed: 5, 10 or 30 pF from hand to lead (a coaxial estimate for a hand on the grip gives about 9), 0 to 100 pF from lead to suit, 0.5 pF from each rod joint to the lander, 0.6 pF per resistor.
Usage: python3 glove_current.py"""
import numpy as np
V0 = 110e3
def run(hand, lead, Cp=.6e-12, stray=.5e-12, Cs=200e-12):
    """Nodes: 0 suit and hand, 1 lead, 2 to 10 rod joints (10 is the tip on the pad), 11 and 12 post joints. Rod parts from the grip: 100, three of 200, then five of 100 megohm. Peaks in mA: glove, all paths out of the suit."""
    n = 13; G = np.zeros((n, n)); C = np.zeros((n, n))
    def part(a, b, R, c):
        for M, v in ((G, 1/R), (C, c)):
            M[a, a] += v
            if b is not None: M[b, b] += v; M[a, b] -= v; M[b, a] -= v
    part(0, 1, .6e9, Cp/6)
    for k in range(9): part(1+k, 2+k, 2e8 if k in (1, 2, 3) else 1e8, Cp)
    part(10, 11, 2e8, Cp); part(11, 12, 2e8, Cp); part(12, None, 2e8, Cp); C[0, 0] += Cs
    for a, c in ((1, hand+lead), (2, .3*hand)): C[a, a] += c; C[0, 0] += c; C[a, 0] -= c; C[0, a] -= c
    for k in range(2, 11): C[k, k] += stray
    y0 = np.full(n, V0); y0[11:] = 0; A = -np.linalg.solve(C, G); w, P = np.linalg.eig(A); c = np.linalg.solve(P, y0.astype(complex)); t = np.logspace(-6, 1, 1500)
    Y = ((P*c) @ np.exp(np.outer(w, t))).real; D = ((P*(c*w)) @ np.exp(np.outer(w, t))).real
    g = hand*(D[0]-D[1])+.3*hand*(D[0]-D[2]); tot = g+lead*(D[0]-D[1])+(Y[0]-Y[1])/.6e9
    return 1e3*abs(g).max(), 1e3*t[abs(g).argmax()], 1e3*abs(tot).max()
BOUND = V0/1.7e9*1e3
if __name__ == '__main__':
    print(f'bound for the glove, and for the glove, lead and clip together: {BOUND:.3f} mA')
    for h in (5e-12, 10e-12, 30e-12):
        for l in (0, 20e-12, 50e-12, 100e-12):
            g, t, a = run(h, l); print(f'hand to lead {h*1e12:2.0f} pF, lead to suit {l*1e12:3.0f} pF: glove peak {g:.3f} mA at {t:.1f} ms, all paths together {a:.3f} mA')
