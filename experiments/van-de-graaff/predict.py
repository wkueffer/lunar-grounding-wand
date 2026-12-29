"""Expected readings for every test, from a circuit model. Needs numpy and scipy:  python3 predict.py > predictions.txt
Dummy suit C charged to V0, a 2.4 gigaohm wand path, a 4.7 nF capacitor with a neon lamp across it, then the charge meter.
Two states between flashes, stepped exactly. A flash drops the lamp capacitor from its lighting voltage to its going-out voltage at once.
The stray capacitance of the wand lead (about 10 to 25 pF) is left out. It adds up to 12 percent to charge and flashes. Put your own C and R in and run it again."""
import numpy as np
from scipy.linalg import expm
C = 206e-12; R = 2.4e9; CL = 4.7e-9
def drain(V0, C=C, R=R, CL=CL, strike=90., out=60., leak=1e9, T=8., dt=5e-4):
    A = np.array([[-1/(R*C) - 1/leak, 1/(R*C)], [1/(R*CL), -1/(R*CL)]]); M = expm(A*dt); x = np.array([V0, 0.]); q = 0.; f = []; V = {0.: V0}
    for k in range(int(round(T/dt))):
        i = (x[0] - x[1])/R; x = M@x; q += i*dt; t = (k + 1)*dt
        if x[1] >= strike: x[1] = out; f.append(t)
        V[round(t, 4)] = x[0]
    return dict(q=q, f=f, V=V)
if __name__ == '__main__':
    kV = (6e3, 12e3, 18e3, 24e3); D = {v: drain(v) for v in kV}
    print('Dummy suit, two foils of 20 x 44 inches on 1 inch foam, pF: %.0f' % (8.854e-12*1.03*.508*1.1176/.0254*1e12), '(206 with the edges) | time constant %.2f s' % (R*C))
    print('\nTests 4 and 5. Start kV | first current uA | charge uC, mV on meter 1 | flashes (lamps lighting at 65 to 95 V) | volts left after 0.5 1 1.5 2 3 4 5 s')
    for v, r in D.items():
        n = [len(drain(v, strike=s, out=o)['f']) for s, o in ((65, 50), (95, 65))]
        print(f"{v/1e3:4.0f} | {v/R*1e6:4.1f} | {r['q']*1e6:5.2f}, {r['q']/50e-6*1e3:5.1f} | {len(r['f'])} ({n[1]} to {n[0]}) |", *[round(r['V'][t]) for t in (.5, 1., 1.5, 2., 3., 4., 5.)])
    print('Fastest flashes, per second, from 24 kV: %.0f (lamp 90/60 V), %.0f (lamp 65/50 V)' % tuple(24e3/R/(CL*d) for d in (30, 15)))
    print('Volts after 1 and 2 s from 24 kV with C and R each 5 percent low, then high:', *[(round(v[1.]), round(v[2.])) for v in (drain(24e3, C=C*a, R=R*a)['V'] for a in (.95, 1.05))])
    print('\nTest 2. Dump charge on meter 2, mV, no wait:', *['%.0f from %.0f kV' % (C*v/4.7e-6*1e3, v/1e3) for v in (12e3, 24e3)])
    print('Test 3. Motor on, wand beside the full holding string. Belt uA | dome kV | wand uA | flashes per s | meter 1 V per s')
    for b in (5e-6, 10e-6): print(f'  {b*1e6:.0f} | {b*1.2e9/1e3:.0f} | {b/2*1e6:.1f} | {b/2/(CL*30):.0f} | {b/2/50e-6:.2f}')
    print('Test 6. Two dummies from 12 kV: each ends at 6 kV, each dump adds %.0f mV' % (C*6e3/4.7e-6*1e3))
    print('\nWhat 55 to 91 V left on the dummy reads on meter 2, mV: %.1f to %.1f' % tuple(C*v/4.7e-6*1e3 for v in (60, 90)))
    print('Meter 2 loses in 5 s, percent: %.0f. Meter 1: %.0f' % tuple(100*(1 - np.exp(-5/(10e6*c))) for c in (4.7e-6, 50e-6)))
    print('9.00 V through one module, 570 to 630 megohms, into 10 megohms: %.3f to %.3f V. Through the wand pipe, 1,140 to 1,260: %.4f to %.4f V' % tuple(90/(m + 10) for m in (630, 570, 1260, 1140)))
    print('Voltage meter: %.1f kV per volt with four modules, %.2f with one' % tuple(n*.6e9/(1/(1/1e5 + 1/1e7))/1e3 for n in (4, 1)))
    print('Light box: the 45 V step through 2.4 gigaohms is %.1f nA. 100 V on the dummy is %.0f nA' % (45/R*1e9, 100/R*1e9))
    print('Energy at 26 kV in dummy and dome, 221 pF: %.3f J' % (.5*221e-12*26e3**2))
