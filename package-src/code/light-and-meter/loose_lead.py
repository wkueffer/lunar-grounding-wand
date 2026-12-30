"""How much capacitance can stay on the wand after the hip eyelet breaks? Over about 120 pF it would pass for a suit. Upper bounds by formula, not measured.
Lead: 1.1 m, silicone of relative permittivity 3, 17.5 mm outside, core 2 to 4 mm (assumed; the core of 8 mm plug wire). The rest of the wand end adds about 10 pF (cap.py).
Every bound takes the field as all in silicone, which is too high wherever there is a vacuum gap. python3 loose_lead.py"""
import math
E0, ER, OD, L, REST, SUIT = 8.854, 3.0, 17.5, 1.1, 10.0, 200.0      # pF/m, -, mm, m, pF, pF
k = 2*math.pi*E0*ER*L
print('core, mm | flat on lander metal | wrapped in lander metal, full length | flat on the suit | wrapped in the suit     (pF, all with the wand end)')
for d in (2, 3, 4):
    flat, wrap = k/math.acosh(OD/d), k/math.log(OD/d); s = lambda c: c*SUIT/(c+SUIT)      # on the suit: in series with the suit's own 200 pF
    print(f'{d:8d} | {flat+REST:20.0f} | {wrap+REST:36.0f} | {s(flat)+REST:16.0f} | {s(wrap)+REST:12.0f}')
