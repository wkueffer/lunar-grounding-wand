"""Conductivity and permittivity of each Eccosorb LS grade, worked back from the maker's printed table. python3 foam_maker.py
Source: Laird, Eccosorb LS, sheet RFP-DS-LS 070116 (file of June 2020), page 1: attenuation in dB/cm and relative impedance |Z|/Z0, at 3 and 10 GHz.
Assumes a non-magnetic foam and that |Z| is the wave impedance inside it. Then |g| = k0/(|Z|/Z0) and Re(g) is the attenuation, and g*g gives both.
This is our reading. The sheet states neither value, and says its figures are for guidance only. A negative permittivity means the row cannot be read this way."""
import cmath, math
ROWS = {'LS-14': (1.0, .83, 1.7, .89), 'LS-16': (1.5, .78, 2.3, .87), 'LS-18': (3.2, .69, 4.7, .82), 'LS-20': (4.2, .61, 7.0, .78),
        'LS-22': (7.4, .55, 14.9, .74), 'LS-24': (11, .25, 24, .44), 'LS-26': (16, .18, 34, .31), 'LS-28': (20, .16, 40, .27), 'LS-30': (24, .13, 46, .22)}
def back(db_cm, z, ghz):
    w = 2*math.pi*ghz*1e9; k0 = w/299792458; a = db_cm*100/8.685889638; g = k0/z
    if a >= g: return float('nan'), float('nan')
    e = -complex(a, math.sqrt(g*g-a*a))**2/k0**2          # relative permittivity, e' - j sigma/(w e0)
    return e.real, -e.imag*w*8.8541878e-12
if __name__ == '__main__':
    print('grade | 3 GHz: permittivity, S/m | 10 GHz: permittivity, S/m')
    for n, (a3, z3, a10, z10) in ROWS.items():
        print(f'{n} | ' + ' | '.join('%5.2f, %.2f%s' % (e, s, '' if e >= 1 else '  (not possible)') for e, s in (back(a3, z3, 3), back(a10, z10, 10))))
