"""How fast would our spark's current rise if it followed the published law for sparks across vacuum gaps?  A hand estimate, not used for any peak in the entry.
Law: Litvinov, Mesyats and Proskurovskii, Sov. Phys. Usp. 26(2), 1983, pages 148 and 149, equations 4.4 (point cathode) and 4.5 (flat cathode).
  point: i = 37e-6 U^1.5 x/(1-x)     flat: i = 44e-6 U^1.5 x^2     x = v t / d, U in volts, i in amperes, v = 1 to 3 million cm/s
The charge comes only from the metal around the tip, taken as one capacitor charged to 110 kV: 0.04 or 0.055 pF (4.4 nC on the tip, 6.0 nC through the channel in program B).
Limits: bare metal, not our resistive coating. One lumped capacitor. The pulse is over when the plasma has crossed about a hundredth of the gap or less,
much earlier in the spark's growth than the published tests timed (tens of nanoseconds). Usage: python3 spark_rise.py"""
import numpy as np
def rise(d_mm, v, flat, C, U0=110e3):
    """10 to 90 percent rise time (ns), peak current (A) and share of the gap crossed at the peak."""
    s = 5e-14; U = U0; I = []; k = 0; d = d_mm*.1
    while U > 30 and k*s < 80e-9:
        x = min(v*k*s/d, .99); i = 44e-6*U**1.5*x*x if flat else 37e-6*U**1.5*x/(1-x)
        U = max(U-i*s/C, 0); I.append(i); k += 1
    I = np.array(I); p = I.argmax()
    return (np.argmax(I >= .9*I[p])-np.argmax(I >= .1*I[p]))*s*1e9, I[p], v*p*s/d
if __name__ == '__main__':
    for flat in (0, 1):
        print('flat cathode, eq. 4.5' if flat else 'point cathode, eq. 4.4')
        for d in (2, 4, 5, 10):
            r = [rise(d, v, flat, C) for v in (1e6, 2e6, 3e6) for C in (.04e-12, .055e-12)]
            print(f'  gap {d:2d} mm: rise {min(a[0] for a in r):.2f} to {max(a[0] for a in r):.2f} ns, peak {min(a[1] for a in r):.1f} to {max(a[1] for a in r):.1f} A, gap crossed at the peak {100*min(a[2] for a in r):.2f} to {100*max(a[2] for a in r):.2f} percent')
