"""Geometry checks on the real solids, rough wand strength, and a cut picture. Writes out/check.txt and out/section-check.png."""
import itertools, runpy, math, sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, cadquery as cq
from matplotlib.patches import Polygon
from params import *
g = runpy.run_path('build.py'); vec = cq.Vector; LOG = []; FAIL = []
def say(*a): t = ' '.join(str(x) for x in a); print(t); LOG.append(t)
def test(ok, what):
    say(('  ok    ' if ok else '  FAIL  ') + what)
    if not ok: FAIL.append(what)
solids = lambda items: {n: p.val() for n, p, _ in items}
cup, seat, wand, entry = (solids(x) for x in (g['cup_items'](), g['cup_items'](True), g['wand_items'](), g['entry_items']()))
def overlap(x, y):
    p, q = x.BoundingBox(), y.BoundingBox()
    if any(getattr(p, a+'max') < getattr(q, a+'min')-.01 or getattr(q, a+'max') < getattr(p, a+'min')-.01 for a in 'xyz'): return 0
    return x.intersect(y).Volume()
def clashes(d):
    bad = []
    for (a, x), (b, y) in itertools.combinations(d.items(), 2):
        if 'petals' in a+b and any(w in a+b for w in ('rod', 'ridge', 'tip')): continue     # petals bend round the wand
        v = overlap(x, y)
        if v > .5: bad.append((a, b, round(v, 2)))
    return bad
say('1. Overlaps over 0.5 mm3 (dust petals against the wand are left out: they bend round it)')
for n, d in (('cup', cup), ('wand', wand), ('wand seated in cup', entry)):
    b = clashes(d); test(not b, f'{n}: {len(d)} solids, overlaps {b if b else "none"}')
say('2. Mating parts, gap in mm (limit)')
E = entry
for a, b, lim, d in (('cup-shell', 'end-plate', .001, cup), ('base-board', 'end-plate', .001, cup), ('angle-clip-1', 'cup-shell', .02, cup), ('angle-clip-2', 'cup-shell', .02, cup), ('angle-clip-3', 'cup-shell', .02, cup), ('angle-clip-1', 'end-plate', .001, cup),
    ('post-socket', 'base-board', .001, cup), ('post-tube', 'post-socket', .07, cup), ('post-tube', 'base-board', .001, cup), ('aiming-cone', 'pad-sleeve', .1, cup), ('contact-pad', 'pad-sleeve', .001, cup), ('pad-sleeve', 'post-tube', .001, cup), ('post-resistor-1', 'pad-sleeve', 3.7, cup),
    ('foam-lining', 'cup-shell', .01, cup), ('foam-lining', 'base-board', .001, cup), ('collar', 'cup-shell', .5, cup), ('centering-guide', 'collar', .4, cup), ('petal-keeper', 'collar', .3, cup), ('dust-petals-1', 'petal-keeper', .001, cup), ('dust-petals-1', 'dust-petals-2', .001, cup),
    ('lamp-box', 'end-plate', .001, cup), ('lamp-hood', 'lamp-box', .001, cup), ('mount-standoff-1', 'cup-shell', .001, cup), ('mount-standoff-4', 'cup-shell', .001, cup),
    ('resistive-tip', 'rod-tube', .05, wand), ('latch-ridge', 'rod-tube', .02, wand), ('guard-disc', 'rod-tube', .07, wand), ('guard-disc', 'grip', .001, wand), ('lead', 'rod-tube', .001, wand), ('clip-sleeve', 'lead', .01, wand),
    ('resistive-tip', 'contact-pad', .001, E), ('latch-ridge', 'centering-guide', .01, E)):
    q = d[a].distance(d[b]); test(q <= lim, f'{a} to {b}: {q:.3f} ({lim})')
say('3. Holes line up: a pin through each stacked pair must touch neither part')
def pin(d, p0, axis, L): return cq.Solid.makeCylinder(d/2, L, p0, axis)
for k, a in enumerate(CLIP_ANG):
    x, y = g['pol'](CLIP_HR, a); p = pin(4.0, vec(x, y, CUP_L-6), vec(0, 0, 1), 12)
    test(overlap(p, cup[f'angle-clip-{k+1}']) < .01 and overlap(p, cup['end-plate']) < .01 and overlap(p, cup['foam-lining']) < .01, f'angle clip {k+1} to end plate, M4 at radius {CLIP_HR}, {a} deg')
    x, y = g['pol'](CLIP_RO-6, a); c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); p = pin(3.2, vec(x, y, CLIP_Z), vec(c, s, 0), 14)
    test(overlap(p, cup[f'angle-clip-{k+1}']) < .01 and overlap(p, cup['cup-shell']) < .01, f'angle clip {k+1} to shell wall, M4 at z {CLIP_Z:.1f}')
for a in BOARD_ANG:
    x, y = g['pol'](BOARD_HR, a); p = pin(2.4, vec(x, y, DEPTH+POST_L-2), vec(0, 0, 1), 9)
    test(overlap(p, cup['base-board']) < .01 and overlap(p, cup['end-plate']) < .01, f'base board to end plate, M3 at {a} deg')
for x, y, d, n in ((0, 0, 2.4, 'post resistor lead'), (35, 0, 2.9, 'lamp wire')):
    p = pin(d, vec(x, y, DEPTH+POST_L-1), vec(0, 0, 1), 8); test(overlap(p, cup['base-board']) < .01 and overlap(p, cup['end-plate']) < .01, f'{n} through board and plate')
for x in (-28, 28):
    p = pin(3.2, vec(x, 52, CUP_L-.5), vec(0, 0, 1), 8); test(overlap(p, cup['end-plate']) < .01 and overlap(p, cup['lamp-box']) < .01, f'lamp box foot to end plate, M4 at x {x}')
say('4. Centering guide, foam and rod')
q = cup['centering-guide'].distance(cup['foam-lining']); test(q > 2, f'guide clears the foam lining by {q:.2f} mm (closest at the front of the lining, z {FOAM_Z0:g})')
gap_ = DEPTH-2-(GUIDE_L+THROAT_L); say(f'        guide wall leans {math.degrees(math.atan((g["ri"](0)-THROAT_ID/2)/GUIDE_L)):.1f} degrees from the axis; the tip then runs {gap_:g} on its own to the aiming cone, which takes a lean of {math.degrees(math.atan((CONE_D/2-1.5-W_OD/2)/gap_)):.1f} degrees')
q = seat['centering-guide'].distance(E['rod-tube']); test(.4 < q < 1 and THROAT_ID > RIDGE_D, f'the finger bumps ({BUMP_ID:g} bore) ring the rod with {q:.2f} mm radial play; the {THROAT_ID:g} throat lets the {RIDGE_D:g} ridge through')
say('5. Resistor bodies (52.8 long, 8.6 across, modeled as round, the worst case)')
for n, pref, tubes, count, bore, avail in (('rod', 'rod-resistor', 'rod-tube', N_ROD, W_ID, EXPOSED+IN_GRIP-TIP_L-TIP_STEM-2), ('clip sleeve', 'clip-resistor', 'clip-sleeve', N_CLIP, CLIP_SID, CLIP_SL), ('post tube', 'post-resistor', 'post-tube', N_POST, POST_ID, POST_L-PAD_T-PSL_L-3)):
    d = cup if 'post' in n else wand; rs = [s for k, s in d.items() if k.startswith(pref)]
    test(len(rs) == count and all(overlap(s, d[tubes]) < .01 for s in rs) and count*RES_L <= avail and RES_H < bore, f'{n}: {count} bodies = {count*RES_L:.1f} long in {avail:.1f} of space, {(bore-RES_H)/2:.2f} mm radial room')
say('6. Latch: ridge and fingers')
gd = cup['centering-guide']; rd = g['ridge'].val()
at = lambda tz, dx=0: rd.moved(cq.Location(vec(dx, 0, tz)))
play = (BUMP_ID-W_OD)/2
for tz, name in ((DEPTH, 'tip just touches the pad'), (TIP_SEAT-.5, '0.5 mm short'), (TIP_SEAT, f'pressed {PRESS:g} mm')):
    s = at(tz); v = overlap(s, gd); say(f'        tip at {tz:.1f} ({name}): ridge into fingers {v:.3f} mm3, gap {s.distance(gd):.3f} mm')
    test(v > .05 if tz < TIP_SEAT else (v < .01 and s.distance(gd) < .01), 'fingers still pushed aside' if tz < TIP_SEAT else 'fingers have just sprung back behind the ridge and touch it')
defl = RIDGE_D/2-BUMP_ID/2
test(defl > play + .2, f'off-center wand cannot miss: ridge stands {defl:.2f} past the bumps, the rod can only shift {play:.2f} inside them, so at least {defl-play:.2f} still catches on the far side')
bb = E['latch-ridge'].BoundingBox(); test(bb.zmin > cup['dust-petals-1'].BoundingBox().zmax and bb.zmax < cup['aiming-cone'].BoundingBox().zmin, f'seated ridge at z {bb.zmin:.1f} to {bb.zmax:.1f}, between petals and cone; it passes the petals on the way in')
say(f'        ridge runs from {-RIDGE_Z:.1f} to {-RIDGE_Z-ridge_len():.1f} behind the tip face; black band from {-BAND_REAR:.0f} to {-BAND_REAR-BAND_L:.0f} behind the tip face')
zp = -FLARE_L+SEAT_H; test(BAND_Z0 > zp and BAND_Z0-PRESS < zp, f'black band starts {BAND_Z0-zp:.1f} mm behind the outside of the petals when seated (hidden) and shows once the wand backs out {BAND_Z0-zp:.1f} mm or more')
# spring estimate: six curved cantilevers, PEEK E 3.8 GPa
Lf = (BUMP_Z0+BUMP_Z1)/2-FINGER_Z0; Rm = THROAT_ID/2+FINGER_T/2; ha = math.pi/FINGER_N-SLIT_W/2/Rm
If = Rm**3*FINGER_T*(ha+math.sin(ha)*math.cos(ha)-2*math.sin(ha)**2/ha) + 2*ha*Rm*FINGER_T**3/12
Ff = 3*3800*If*defl/Lf**3; Fr = FINGER_N*Ff; yb = Rm+FINGER_T/2-Rm*math.sin(ha)/ha*1.0
for mu in (.2, .3, .4):
    ax = lambda ang: Fr*(math.tan(math.radians(ang))+mu)/(1-mu*math.tan(math.radians(ang)))
    say(f'        calc, friction {mu}: six fingers open {defl:.2f} mm with {Fr:.0f} N in all; push in {ax(RAMP_IN):.0f} N, pull out {ax(RAMP_OUT):.0f} N')
say(f'        calc: finger {Lf:.1f} long, {2*ha*Rm:.1f} wide, {FINGER_T:g} thick; stress at the root about {Ff*Lf*max(yb, FINGER_T)/If:.0f} MPa (PEEK yields near 90 at room temperature; stiffer when cold, not calculated)')
say('7. Cold fit at 55 K (6061 shrinks 0.405 percent, PEEK about 1.0, G-10 about 0.25 assumed)')
# press left on the pad, latch face to pad face, every part in the loop. Total shrink from room temperature, assumed: 55 K aluminum .405 percent, PEEK 1.0, G-10 .25, silicone 2.0; at 233 K .14, .28, .07, 1.5
Lr = -RIDGE_Z; wsh = TIP_L*.010+(Lr-TIP_L)*.0025
for nm, al, pk, g10, si in (('cup at 55 K too', .00405, .010, .0025, .020), ('cup heated to 233 K', .0014, .0028, .0007, .015)):
    open_ = -(DEPTH+POST_L)*al + POST_TUBE_L*g10 + PSL_L*pk + PAD_T*si + (GUIDE_L+THROAT_L)*pk; left = TIP_SEAT-DEPTH-wsh-open_
    test(left > 0, f'wand at 55 K, {nm}: ridge to tip shrinks {wsh:.1f} mm, latch to pad grows {open_:.1f}, so a latched wand still presses the pad by {left:.1f} mm of {TIP_SEAT-DEPTH:g}')
for k in (.010, .011, .012):
    c = COLLAR_BORE*(1-k) - CUP_OD*(1-.00405); say(f'        collar bore on shell with PEEK {100*k:.1f} percent: {c:+.3f} mm on diameter ({c/2:+.3f} radial)')
test(COLLAR_BORE*.99 - CUP_OD*.99595 > 0, f'collar bore {COLLAR_BORE} still clears the shell at 55 K (room temperature {COLLAR_BORE-CUP_OD:.2f} on diameter)')
say(f'        guard-disc groove {GRIP_OD+.3:.2f} over grip {GRIP_OD}: {(GRIP_OD+.3)*.99-GRIP_OD*.9975:+.3f} mm at 55 K; guard bore {W_OD+.1:.2f} on rod: {(W_OD+.1)*.99-W_OD*.9975:+.3f} mm; ridge bore {W_OD} on rod: {W_OD*.99-W_OD*.9975:+.3f} mm (bonded ring, slight squeeze)')
say('8. Surface path, rod to metal rim')
col = cup['collar']
path = [(W_OD/2, -FLARE_L+SEAT_H), (FLARE_ID/2, -FLARE_L+SEAT_H), (LIP_R, -LIP_L), (LIP_R, 0), (CUP_ID/2, 0)]
on = max(col.distance(cq.Vertex.makeVertex(x, 0, z)) for x, z in path[1:4]); L = sum(math.dist(p, q) for p, q in zip(path, path[1:]))
test(on < .01 and L >= 147, f'behind the petals and down the flare: {L:.2f} mm (need 147); corners lie on the collar solid within {on:.3f}')
say('9. Uncut 609.6 tube')
inside = ('base-board', 'post-socket', 'post-tube', 'contact-pad', 'pad-sleeve', 'aiming-cone', 'foam-lining', 'angle-clip-1', 'angle-clip-2', 'angle-clip-3', 'centering-guide')
zmax = max(cup[n].BoundingBox().zmax for n in inside); sb = cup['cup-shell'].BoundingBox()
test(abs(sb.zlen-609.6) < .01 and zmax <= sb.zmax+.01, f'shell {sb.zlen:.1f} long; rearmost inside part ends at z {zmax:.1f}; stack {DEPTH:g} + {POST_L:g} + {BOARD_T} = {DEPTH+POST_L+BOARD_T:.1f}')
test(cup['end-plate'].BoundingBox().zmin >= 609.59, 'end plate sits on the tube end, outside it')
test(cup['centering-guide'].distance(cup['aiming-cone']) > 100, f'guide ends at z {cup["centering-guide"].BoundingBox().zmax:g}, cone starts at {cup["aiming-cone"].BoundingBox().zmin:g}')
mouth = KEEPER_ID; say(f'        mouth {mouth:g} clear; aim room for the tip from a glove 0.8 to 0.9 m back: {math.degrees(math.atan((mouth-W_OD)/2/900)):.1f} to {math.degrees(math.atan((mouth-W_OD)/2/800)):.1f} degrees either way')
wb = [wand[n].BoundingBox() for n in ('resistive-tip', 'grip')]
say(f'        wand: tip to rear of grip {wb[0].zmax-wb[1].zmin:.1f}; tip to front of grip tube {-g["grip"].val().BoundingBox().zmax:.1f}; tip to guard front {-g["guard"].val().BoundingBox().zmax:.1f}; rear of grip to clip end {LEAD_L+CLIP_SL:.0f}')
# ---- rough strength of the wand as a cantilever from the front of the grip
say('10. Wand strength, rough hand calculation (E 18.6 GPa and 260 MPa assumed for G-10, not from a maker sheet)')
D, d, E_, S, Lc = W_OD/1000, W_ID/1000, 18.6e9, 260e6, EXPOSED/1000
I = math.pi/64*(D**4-d**4); A = math.pi/4*(D*D-d*d); wt = A*1850; wr = ROD_MASS_RES/(RES_L/1000); w = wt+wr; mt = .005
say(f'        I {I*1e12:.0f} mm4; tube {wt*1000:.0f} g/m + resistors {wr*1000:.0f} g/m (4 g each assumed)')
# two pieces: G-10 rod, then the thin PEEK tip (E 3.8 GPa, yield near 90 MPa at room temperature). Finite differences along the exposed length
import numpy as np
Et, St, Lt = 3.8e9, 90e6, TIP_L/1000; dt_ = (W_OD-2*TIP_WALL)/1000; It = math.pi/64*(D**4-dt_**4); wtip = math.pi/4*(D*D-dt_**2)*1400; mt = .001
n = 1400; x = np.linspace(0, Lc, n+1); h = Lc/n; on = x > Lc-Lt; EI = np.where(on, Et*It, E_*I); lin = np.where(on, wtip, w)     # x from the front of the grip
def bend(M): th = np.concatenate([[0], np.cumsum((M/EI)[:-1]+(M/EI)[1:])*h/2]); return np.concatenate([[0], np.cumsum(th[:-1]+th[1:])*h/2])
say(f'        tip I {It*1e12:.0f} mm4, {1000*wtip:.0f} g/m')
for gg, p in ((1.62, 'Moon'), (9.81, 'Earth')):
    M = np.array([np.sum(lin[i:]*(x[i:]-x[i]))*h for i in range(n+1)])*gg + mt*gg*(Lc-x); say(f'        own-weight tip sag, {p}: {1000*bend(M)[-1]:.2f} mm')
Is = math.pi*(POST_OD**4-(POST_OD-2*PSL_WALL)**4)/64; say(f'        10 N sideways on the pad: {10*(PAD_T+PSL_L)*POST_OD/2/Is:.1f} MPa in the pad sleeve at the post tube')
for F in (10,):
    s = F*Lc*D/2/I; st = F*Lt*D/2/It; say(f'        {F} N sideways at the tip: bends {1000*bend(F*(Lc-x))[-1]:.0f} mm, stress {s/1e6:.0f} MPa in the rod, {S/s:.1f} times under the assumed strength, and {st/1e6:.0f} MPa in the tip, {St/st:.1f} times under yield')
    say(f'        force on the grip from that: {F*Lc/.06:.0f} N couple across the 60 mm held inside the grip; {F*Lt/(TIP_STEM/1500):.0f} N couple across the {TIP_STEM:g} mm tip stem')
def buckle(held):     # EI y'' + P y = R (L-x), clamped at the grip; power iteration on y = double integral of the moment
    y = 1-np.cos(np.pi*x/(2*Lc)) if not held else np.sin(np.pi*x/Lc)
    for _ in range(200):
        if held: a, b = bend(y), bend(Lc-x); m = a-b*a[-1]/b[-1]          # tip pinned: side force cancels the tip movement
        else: m = bend(y[-1]-y)
        P = np.max(abs(y))/np.max(abs(m)); y = m/np.max(abs(m))
    return P
say(f'        buckling, tip free {buckle(False):.0f} N; tip held in the guide {buckle(True):.0f} N')
f1 = np.array([bend(np.array([np.sum(lin[i:]*q[i:]*(x[i:]-x[i]))*h for i in range(n+1)]) + mt*q[-1]*(Lc-x)) for q in [(x/Lc)**2]])[0]
for _ in range(6): q = f1/f1[-1]; f1 = bend(np.array([np.sum(lin[i:]*q[i:]*(x[i:]-x[i]))*h for i in range(n+1)]) + mt*q[-1]*(Lc-x))
say(f'        first bending frequency, grip held solid: {1/math.sqrt(f1[-1])/(2*math.pi):.1f} Hz (a gloved hand will be softer)')
# ---- picture: cut the real solids
colr = {c: v for c, v in g['C'].items()}
cols = {n: g['C'][c] for n, _, c in g['entry_items']()}
def chain(wire):
    segs = []
    for e in wire.Edges():
        n = 1 if e.geomType() == 'LINE' else 16; segs.append([e.positionAt(i/n).toTuple() for i in range(n+1)])
    out = segs.pop(0)
    while segs:
        i, r = min(((i, r) for i in range(len(segs)) for r in (0, 1)), key=lambda q: math.dist(out[-1], segs[q[0]][-1 if q[1] else 0])); q = segs.pop(i); out += q[::-1] if r else q
    return out
def cut(ax, axis, at, xl, yl, title):
    "axis 'y': cut plane y=at, shows z across and x up. axis 'x': plane x=at, shows z across and y up"
    k = 1 if axis == 'y' else 0; o = [-2000, -2000, -2000]; o[k] = at; size = [4000, 4000, 4000]; size[k] = .02
    slab = cq.Solid.makeBox(*size, vec(*o))
    for n, s in entry.items():
        bb = s.BoundingBox()
        if not (getattr(bb, axis+'min') <= at+.02 and getattr(bb, axis+'max') >= at): continue
        for f in s.intersect(slab).Faces():
            nv = f.normalAt()
            if abs((nv.y if k else nv.x)) < .9 or (f.Center().toTuple()[k] > at+.01): continue
            for wr_, fc in [(f.outerWire(), cols[n])]+[(w_, (1, 1, 1)) for w_ in f.innerWires()]:
                ax.add_patch(Polygon([(p[2], p[1-k]) for p in chain(wr_)], closed=True, fc=fc, ec='k', lw=.4))
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect('equal'); ax.grid(alpha=.25); ax.set_title(title, fontsize=10)
fig = plt.figure(figsize=(16, 15))
cut(fig.add_axes([.04, .66, .93, .32]), 'y', 0, (-500, 640), (-110, 145), 'Wand seated, cut on the axis (plane y = 0). z = 0 is the metal rim')
cut(fig.add_axes([.04, .35, .44, .29]), 'y', 0, (150, 215), (-24, 24), 'Latch: fingers and ridge, cut on the axis')
cut(fig.add_axes([.53, .35, .44, .29]), 'y', 0, (370, 620), (-70, 70), 'Post end: tip, pressed pad cap, cone, resistors')
cut(fig.add_axes([.04, .02, .44, .29]), 'x', 0, (550, 625), (-68, 25), 'Rear end: cut at x = 0 (angle clip, board notch, foam pocket)')
cut(fig.add_axes([.53, .02, .44, .29]), 'y', 0, (-80, 30), (50, 105), 'Mouth: collar, petals, keeper, shell rim')
fig.savefig('out/section-check.png', dpi=110)
say(f'\n{len(FAIL)} failed checks' + (': ' + '; '.join(FAIL) if FAIL else ''))
open('out/check.txt', 'w').write('\n'.join(LOG)+'\n'); sys.exit(1 if FAIL else 0)
