"""Mass of the whole system: CAD volumes (flight materials) plus stated allowances. Writes out/mass.txt."""
import json, os
from params import *
H = os.path.dirname(os.path.abspath(__file__)); V = json.load(open(H+'/out/volumes.json')); LOG = []
def say(t=''): print(t); LOG.append(t)
def block(title, cad, allow):
    say(f'\n{title}'); c = a = 0
    for n, q in cad: m = V[n]['g']*q; c += m; say(f'  CAD  {f"{n} x {q}":44s} {m/1000:7.3f}')
    for n, m in allow: a += m; say(f'  est  {n:44s} {m/1000:7.3f}')
    say(f'  {"total":49s} {(c+a)/1000:7.3f}'); return c+a
say('Mass roll-up, kg. CAD = computed from the solid models with flight materials. est = allowance, not designed or assumed.')
say('Densities g/cm3: ' + ', '.join(f'{k} {v}' for k, v in RHO.items()))
one = block('One cup assembly (foam and standoffs are listed further down; the latch fingers are part of the guide)', [('cup-shell', 1), ('angle-clip', 3), ('end-plate', 1), ('base-board', 1), ('post-tube', 1), ('post-socket', 1), ('contact-pad', 1), ('pad-sleeve', 1), ('aiming-cone', 1), ('collar', 1), ('centering-guide', 1), ('dust-petals', 2), ('petal-keeper', 1)],
            [('three post resistors (4 g each)', 12), ('screws, copper, bond silicone, band clamp', 60)])
box = block('One lamp box', [('lamp-box', 1), ('lamp-hood', 1)], [('board, capacitors, resistors, lamp, light, wires', 90)])
res = (V['clip-sleeve']['box'][2], 3.14159/4*(CLIP_SID**2-RES_H**2)*CLIP_SL/1000*1.2)
w = block('One wand set', [('rod-tube', 1), ('resistive-tip', 1), ('latch-ridge', 1), ('guard-disc', 1), ('grip', 1), ('lead', 1), ('clip-sleeve', 1)],
          [(f'{N_ROD} rod + {N_CLIP} clip resistors (4 g each)', 4*(N_ROD+N_CLIP)), ('epoxy filling the clip sleeve', round(res[1])), ('crimps, end fittings, suit clip', 60), ('carry clips and flap', 100)])
foam = 2*V['foam-lining']['g']; so = 8*V['mount-standoff']['g']
rows = [('2 cup assemblies', 2*one), ('2 lamp boxes', 2*box), ('4 wand sets', 4*w), ('electronics (stated allowance)', 1000), ('mounts (stated allowance)', 500), ('rail and rung covers (stated allowance)', 2000),
        (f'blankets, standoffs, heaters (allowance 0.6; CAD standoffs are {so/1000:.3f} of it)', 600),
        (f'foam lining x 2, from CAD at {RHO["foam"]*1000:.0f} kg/m3 assumed', foam)]
say('\nWhole system: 2 cups, 2 lamp boxes, 4 wand sets')
for n, m in rows: say(f'  {n:92s} {m/1000:6.2f}')
s = sum(m for _, m in rows)
say(f'  {"subtotal":92s} {s/1000:6.2f}\n  {"with 20 percent growth":92s} {1.2*s/1000:6.2f}\n  {"limit":92s} {20:6.2f}\n  {"margin under the limit with growth":92s} {20-1.2*s/1000:6.2f}')
if 1.2*s > 20000: say(f'OVER the limit by {(1.2*s-20000)/1000:.2f} kg. Lightest change: thinner collar wall or lightening holes.')
else: say('Within the limit, so no weight cut is needed.')
open(H+'/out/mass.txt', 'w').write('\n'.join(LOG)+'\n')
