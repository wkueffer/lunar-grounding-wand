"""Q3: suit and lander together through a drain. The entry circuit (drain_split.sim) plus one lander node."""
from model import *
from scipy.linalg import expm

def drain(CL=1.2e-9, Iph=0.0, phi0=0.0, T=60., dt=2e-4, CS_=200e-12, RW=2.4e9, CP=0.94e-9, RP=10e6, CLl=4.7e-9, RBb=2e9, RBl=2e9,
          strike=90., out=60., RL=4.7e3, gdt=1000., gdt_out=500.):
    """x = [suit-to-lander volts (positive = suit below), board node, lamp node, lander potential, 1]."""
    gp, gb, gl = 1/RP, 1/RBb, 1/RBl
    il = 0.0 if CL is None else 1/CL
    def step(on, ph):
        A = np.zeros((5, 5)); g = gl + (1/RL if on else 0); I = np.array([1/RW, -1/RW, 0, 0, 0])
        A[0] = -I*(1/CS_ + il); A[3] = -I*il
        if ph: A[0, 4] = Iph*il; A[3, 4] = Iph*il
        A[1, :3] = [1/RW/CP, -(1/RW+gp+gb)/CP, gp/CP]; A[2, 1:3] = [gp/CLl, -(gp+g)/CLl]
        return expm(A*dt)
    M = step(False, False)
    x = np.array([110e3, 0, 0, phi0, 1.]); last = 0.0; low = phi0; vmax = 0; imax = 0; back = 0.0
    for k in range(int(T/dt)):
        x = M @ x; t = (k+1)*dt
        if x[3] < 0:                                   # photoemission escapes only below plasma potential
            dq = min(Iph*il*dt, -x[3]); x[3] += dq; x[0] += dq
        if x[2] >= strike: x[2] = out
        if x[2] >= 300: x[2] = 150
        if x[1] >= gdt: x[1] = gdt_out
        if abs(x[0]) >= 100: last = t
        if x[3] < -100: back = t
        low = min(low, x[3]); vmax = max(vmax, abs(x[0])); imax = max(imax, abs(x[0]-x[1])/RW)
    return dict(t100=None if last > T-0.01 else last, low=low, vmax=vmax, imax=imax, back=None if back > T-0.01 else back, end=x[0], Lend=x[3])

if __name__ == '__main__':
    import sys
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if part in ('shed', 'all'):
        r = drain(CL=None, T=6.); print(f"check, lander held: under 100 V at {r['t100']:.2f} s (entry 4.0), peak {r['imax']*1e6:.1f} uA")
        print('check, charge sharing with no photoemission, lander shift from start (V):',
              [f"{CL*1e9} nF: model {drain(CL=CL, T=20.)['low']:.0f}, formula {-110e3*CS/(CS+CL):.0f}" for CL in (0.46e-9, 1.2e-9)])
        print('\nTABLE 3. Photoelectron current escaping (uA) | sunlit metal at 4 / 20 uA per m2 (m2) | lander low (V, start 0) | suit-lander under 100 V (s) | lander back above -100 V (s) | peak path current (uA) | largest suit-lander V')
        for CL in (0.46e-9, 1.2e-9):
            for Iph in (0, 2e-6, 8e-6, 10e-6, 20e-6, 40e-6, 45e-6, 46e-6, 50e-6, 100e-6, 400e-6):
                r = drain(CL=CL, Iph=Iph, T=40.)
                f = lambda v: 'not in 40 s' if v is None else f'{v:.1f}'
                print(f"  CL {CL*1e9:4.2f} nF  Iph {Iph*1e6:5.0f} | {Iph/4e-6:6.1f} / {Iph/20e-6:5.1f} | {r['low']:8.0f} | {f(r['t100']):>11s} | {f(r['back']):>11s} | {r['imax']*1e6:.1f} | {r['vmax']/1e3:.0f} kV")

    if part in ('area', 'all'):
        print('\nSunlit area from 0.5 to 20 m2, shift of lander (V) and drain time (s); lander starts at +100 V as given')
        for A in (0.5, 2, 5, 11.5, 20):
            for j in (4e-6, 20e-6):
                for CL in (0.46e-9, 1.2e-9):
                    r = drain(CL=CL, Iph=j*A, phi0=100., T=60.)
                    print(f"  A {A:5.1f} m2, {j*1e6:2.0f} uA/m2, {CL*1e9:.2f} nF: low {r['low']:8.0f} V, moved {100-r['low']:7.0f} V | under 100 V at {'not in 60 s' if r['t100'] is None else format(r['t100'],'.1f')+' s'}")
        print('\nSmallest escaping current that keeps the lander within 100 V of its start (0 V start), and that keeps suit-lander under 100 V by 4.05 s')
        for CL in (0.46e-9, 1.2e-9):
            for name, ok in (('within 100 V', lambda r: r['low'] >= -100), ('100 V by 4.05 s', lambda r: r['t100'] is not None and r['t100'] <= 4.05)):
                lo, hi = 0.0, 200e-6
                for _ in range(14):
                    m = (lo+hi)/2
                    if ok(drain(CL=CL, Iph=m, T=8.)): hi = m
                    else: lo = m
                print(f'  {CL*1e9} nF, {name}: {hi*1e6:.1f} uA = {hi/20e-6:.1f} m2 at 20, {hi/4e-6:.1f} m2 at 4')
        print('\nOther things that could return charge to a dark lander held at -20 kV')
        for reg in ('lobes', 'sheet', 'sw-day', 'sw-wake'):
            row = DSNE[reg]['mean']
            for A in (20, 100):
                a, b = (currents(-20e3, row, A, oml=o) for o in (False, True))
                print(f'  ions, {reg} mean, {A} m2 collecting: {a*1e6:.3g} (flat) to {b*1e6:.3g} (orbit, upper bound) uA; 22 uC takes {22e-6/b:.2g} to {22e-6/a:.2g} s')
        for T in (100, 300, 390):
            s = 6e-18*np.exp(0.037*T); G = 4*4*s*0.45
            print(f'  regolith at {T} K: conductivity {s:.1g} S/m, four 0.45 m pads {1/G:.1g} ohm, {20e3*G*1e9:.3g} nA')
