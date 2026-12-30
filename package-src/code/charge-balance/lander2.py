"""Suit-to-lander voltage left during a drain when the lander can shed only part of the current."""
from lander import drain
print('CL nF | escaping uA | V at 4 s | V at 6 s | time to stay under 500 V (s)')
for CL in (0.46e-9, 1.2e-9):
    for I in (0, 0.3e-6, 1e-6, 2e-6, 4e-6, 10e-6, 20e-6):
        v4 = drain(CL=CL, Iph=I, T=4.0)['end']; v6 = drain(CL=CL, Iph=I, T=6.0)['end']
        lo, hi = 0.5, 60.0
        for _ in range(10):
            m = (lo+hi)/2
            if abs(drain(CL=CL, Iph=I, T=m, dt=5e-4)['end']) < 500: hi = m
            else: lo = m
        print(f'{CL*1e9:5.2f} | {I*1e6:5.1f} | {abs(v4):6.0f} | {abs(v6):6.0f} | {hi:.1f}')
