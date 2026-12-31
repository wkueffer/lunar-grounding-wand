"""Dimensioned drawings, 17 x 11 in landscape, cut views taken from the real solids. Millimeters. Output: out/drawings.pdf
Run with sheet numbers or 'all' to also write out/sheetN.png."""
import runpy, math, sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, cadquery as cq
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Circle, Rectangle, Polygon, FancyBboxPatch
from params import *
g = runpy.run_path('build.py'); W, Ht = 431.8, 279.4; vec = cq.Vector
plt.rcParams.update({'font.size': 8, 'font.family': 'DejaVu Sans', 'pdf.fonttype': 42, 'axes.unicode_minus': False})
FC = dict(al='#c9d8ea', g10='#ece3b5', peek='#eadcc0', white='#eeeeee', black='#666666', foam='#9a9aa2', res='#86bd90', film='#f0c070')
CUP, WAND = g['cup_items'](True), g['wand_items'](TIP_SEAT)
P = {n: (p.val(), c) for n, p, c in CUP + WAND}
def chain(w):
    segs = []
    for e in w.Edges():
        n = 1 if e.geomType() == 'LINE' else 18; segs.append([e.positionAt(i/n).toTuple() for i in range(n+1)])
    out = segs.pop(0)
    while segs:
        i, r = min(((i, r) for i in range(len(segs)) for r in (0, 1)), key=lambda q: math.dist(out[-1], segs[q[0]][-1 if q[1] else 0])); q = segs.pop(i); out += q[::-1] if r else q
    return out
SHEETS = []
SHEET_IDS = {2: ('cup-shell', 'end-plate', 'angle-clip', 'mount-standoff'), 3: ('post-tube', 'pad-sleeve', 'base-board', 'contact-pad', 'aiming-cone', 'post-socket'), 4: ('collar', 'centering-guide', 'dust-petals', 'petal-keeper'),
             5: ('latch-ridge',), 7: ('resistive-tip', 'grip', 'guard-disc', 'rod-tube'), 8: ('clip-sleeve', 'lead'), 9: ('lamp-box', 'lamp-hood')}
class Sheet:
    def __init__(s, title, material, scale, tol='cut +/-0.5, turned +/-0.1, printed or milled plastic +/-0.3', notes=()):
        s.no = len(SHEETS)+1; SHEETS.append(s); s.f = plt.figure(figsize=(17, 11)); a = s.a = s.f.add_axes([0, 0, 1, 1]); a.set_xlim(0, W); a.set_ylim(0, Ht); a.axis('off')
        a.add_patch(Rectangle((8, 8), W-16, Ht-16, fill=False, lw=1.2))
        x0 = W-198; a.add_patch(Rectangle((x0, 8), 190, 36, fill=False, lw=1.2))
        for y in (20, 32): a.plot([x0, W-8], [y, y], 'k', lw=.6)
        a.text(x0+3, 38, 'Resistive Wand and Shielded Cup', fontsize=11, weight='bold', va='center'); a.text(W-11, 38, 'NASA Lunar Grounding Challenge, Phase 1', fontsize=8, ha='right', va='center')
        a.text(x0+3, 28.5, f'{title}', fontsize=9, weight='bold', va='center'); a.text(W-11, 28.5, f'DWG {DWG}-{s.no:03d}   Rev C', fontsize=9, ha='right', va='center', weight='bold')
        a.text(x0+3, 23, f'Material: {material}', fontsize=7.5, va='center')
        a.text(x0+3, 16, f'Tolerance: {tol}', fontsize=7.5, va='center'); a.text(x0+3, 11.5, f'Units: mm     Scale: {scale} on 17 x 11 in     Sheet {s.no} of 10', fontsize=7.5, va='center')
        ids = SHEET_IDS.get(s.no)
        if ids: a.text(x0, 46, 'Part numbers: '+', '.join(f'{LGC[k]} {k}' for k in ids), fontsize=7, va='bottom')
        if notes: a.text(12, Ht-12, '\n'.join(notes), va='top', fontsize=8.5, linespacing=1.5)
    def at(s, x, y, k, z0=0, flip=False): s.o = (x, y, k, z0, -1 if flip else 1); return s
    def p(s, X, Y): x, y, k, z0, f = s.o; return x+k*f*(X-z0), y+k*Y
    def sec(s, solid, fc, axis='x', at=0.0):
        "cut a solid by a plane holding the cup axis: z runs across the sheet, y (axis='x') or x (axis='y') runs up"
        k = 0 if axis == 'x' else 1; sh = solid.val() if hasattr(solid, 'val') else solid
        o = [-3000, -3000, -3000]; o[k] = at; size = [6000]*3; size[k] = .02
        if not sh.Solids(): return
        bb = sh.BoundingBox()
        if not (getattr(bb, axis+'min') <= at+.02 and getattr(bb, axis+'max') >= at): return
        for f in sh.intersect(cq.Solid.makeBox(*size, vec(*o))).Faces():
            if abs(f.normalAt().toTuple()[k]) < .9 or f.Center().toTuple()[k] > at+.01: continue
            for w, c in [(f.outerWire(), FC.get(fc, fc))]+[(w, 'white') for w in f.innerWires()]:
                s.a.add_patch(Polygon([s.p(q[2], q[1-k]) for q in chain(w)], closed=True, fc=c, ec='k', lw=.55))
    def poly(s, pts, fc='none', **k): s.a.add_patch(Polygon([s.p(*q) for q in pts], closed=True, fc=FC.get(fc, fc), ec='k', **{'lw': .7, **k}))
    def rect(s, x0, y0, x1, y1, fc='none', **k): s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fc, **k)
    def circ(s, X, Y, d, fc='none', **k): s.a.add_patch(Circle(s.p(X, Y), d/2*s.o[2], fc=FC.get(fc, fc), ec='k', **{'lw': .7, **k}))
    def line(s, pts, **k): q = [s.p(*p) for p in pts]; s.a.plot([p[0] for p in q], [p[1] for p in q], **{'color': 'k', 'lw': .7, **k})
    def cl(s, x1, x2, y=0): s.line([(x1, y), (x2, y)], color='#c33', lw=.5, dashes=(10, 3, 2, 3))
    def arr(s, a, b):
        st = '<->' if math.dist(a, b) > 7 else '-'; s.a.annotate('', b, a, arrowprops=dict(arrowstyle=st, lw=.5, shrinkA=0, shrinkB=0, mutation_scale=7))
    def dh(s, x1, x2, y, ref, t=None, fs=8):
        "horizontal dimension: from x1 to x2 (model), line at model height y, witness lines from ref"
        a, b = s.p(x1, y), s.p(x2, y); r = s.p(0, ref)[1]; up = a[1] > r
        for q in (a, b): s.a.plot([q[0], q[0]], [r+(1 if up else -1), a[1]+(1.5 if up else -1.5)], 'k', lw=.3)
        s.arr(a, b); s.a.text((a[0]+b[0])/2, a[1]+.6, t or f'{abs(x2-x1):g}', ha='center', va='bottom', fontsize=fs)
    def dv(s, y1, y2, x, ref, t=None, fs=8, right=False):
        a, b = s.p(x, y1), s.p(x, y2); r = s.p(ref, 0)[0]; east = a[0] > r
        for q in (a, b): s.a.plot([r+(1 if east else -1), a[0]+(1.5 if east else -1.5)], [q[1], q[1]], 'k', lw=.3)
        s.arr(a, b); s.a.text(a[0]+(.8 if right else -.8), (a[1]+b[1])/2, t or f'{abs(y2-y1):g}', rotation=90, ha='left' if right else 'right', va='center', fontsize=fs)
    def note(s, X, Y, tx, ty, t, fs=8, ha='left'):
        s.a.annotate(t, s.p(X, Y), (tx, ty), fontsize=fs, ha=ha, va='center', linespacing=1.4, arrowprops=dict(arrowstyle='-|>', lw=.45, shrinkA=1, shrinkB=0, mutation_scale=6))
    def balloon(s, X, Y, bx, by, n):
        q = s.p(X, Y); s.a.plot([q[0], bx], [q[1], by], 'k', lw=.45); s.a.plot(*q, 'ko', ms=1.8)
        s.a.add_patch(Circle((bx, by), 3.6, fc='white', ec='k', lw=.8, zorder=3)); s.a.text(bx, by, str(n), ha='center', va='center', fontsize=8, zorder=4)
    def txt(s, x, y, t, fs=8.5, **k): s.a.text(x, y, t, fontsize=fs, va='top', linespacing=1.45, **k)
    def table(s, x, y, widths, rows, dy=4.6, fs=7.8):
        for i, r in enumerate(rows):
            cx = x
            for w, c in zip(widths, r):
                s.a.text(cx+1.2, y-dy*i-dy/2, str(c), va='center', fontsize=fs, weight='bold' if i == 0 else 'normal'); cx += w
            s.a.plot([x, x+sum(widths)], [y-dy*(i+1)]*2, 'k', lw=.3)
        cx = x
        for w in list(widths)+[0]: s.a.plot([cx, cx], [y, y-dy*len(rows)], 'k', lw=.3); cx += w
        s.a.plot([x, x+sum(widths)], [y, y], 'k', lw=.3)
CLR = P['centering-guide'][0].distance(P['foam-lining'][0]); R = CUP_OD/2; BZ = DEPTH+POST_L; zs = -FLARE_L+SEAT_H; THROAT_Z = GUIDE_L+THROAT_L
# ================= 1 cup assembly
s = Sheet('Cup assembly, cut view, wand seated', 'see parts table', '1:2', 'assembly, see part sheets', ('Cut on the axis. z = 0 is the metal rim. Two cup assemblies per lander. The mouth points 10 to 20 degrees down when mounted.',
          'Nothing has been built or tested yet. All figures are calculated or assumed.'))
s.at(82, 180, .5)
order = ('cup-shell', 'end-plate', 'foam-lining', 'base-board', 'post-socket', 'post-tube', 'contact-pad', 'pad-sleeve', 'aiming-cone', 'collar', 'centering-guide', 'dust-petals-1', 'dust-petals-2', 'petal-keeper', 'lamp-box', 'lamp-hood', 'angle-clip-3', 'post-resistor-1', 'post-resistor-2', 'post-resistor-3')
for n in order: s.sec(P[n][0], P[n][1])
for n in ('rod-tube', 'resistive-tip', 'latch-ridge'): s.sec(P[n][0].intersect(cq.Solid.makeBox(100, 100, 700, vec(-50, -50, -120))), P[n][1])
for i in range(N_ROD): s.sec(P[f'rod-resistor-{i+1}'][0].intersect(cq.Solid.makeBox(100, 100, 700, vec(-50, -50, -120))), 'res')
for z in (120, 480): s.rect(z-STANDOFF_D/2, -(math.sqrt(R*R-35**2)+STANDOFF_L), z+STANDOFF_D/2, -R, 'g10', ls='--')
s.cl(-135, 635)
s.dh(0, DEPTH, -124, -99, f'{DEPTH:g} rim to pad face'); s.dh(DEPTH, BZ, -124, -66, f'{POST_L:g} post'); s.dh(0, CUP_L, -138, -66, '609.6 cup shell, uncut tube'); s.dh(-FLARE_L, 0, -124, -99, '60'); s.dh(FOAM_Z0, FOAM_Z1, -110, -63.5, '518 foam lining'); s.dh(0, FOAM_Z0, -110, -63.5, '90')
s.dv(-FLARE_ID/2, FLARE_ID/2, -83, -60, ' '); s.a.text(*s.p(-86, 45), '180 flare ID', rotation=90, ha='right', va='center', fontsize=8); s.dv(-R, R, 648, 613, '127', right=True)
items = [('cup-shell', 1, '6061-T6 tube', 2, (290, 62), (222, 232)), ('end-plate', 1, '6061-T651', 2, (611, -40), (400, 140)), ('angle-clip', 3, '6061-T6', 2, (600, -57), (366, 134)), ('base-board', 1, 'G-10CR, copper face', 3, (609, 34), (400, 214)),
         ('post-tube', 1, 'G-10CR', 3, (505, 7), (338, 232)), ('post-socket', 1, 'PEEK', 3, (602, 16), (388, 232)), ('contact-pad', 1, 'resistive silicone, hollow', 3, (DEPTH+6, -5), (252, 134)), ('pad-sleeve', 1, 'PEEK, resistive skin', 3, (DEPTH+PAD_T+20, -8), (284, 134)), ('aiming-cone', 1, 'PEEK', 3, (DEPTH, 23), (268, 232)),
         ('foam-lining', 1, 'carbon-loaded foam', 1, (300, -52), (222, 134)), ('collar', 1, 'PEEK', 4, (-30, 84), (60, 238)), ('centering-guide', 1, 'PEEK', '4, 5', (100, 26), (148, 232)), ('dust-petals', 2, 'polyimide film', 4, (-55, 60), (30, 222)),
         ('petal-keeper', 1, 'PEEK', 4, (-59, 90), (40, 243)), ('mount-standoff', 4, 'G-10CR', 2, (120, -78), (132, 134)),
         ('lamp-box', 1, 'PEEK', 9, (590, 130), (400, 252)), ('lamp-hood', 1, 'PEEK, black', 9, (545, 112), (320, 252))]
for i, (n, q, m, sh, pt, b) in enumerate(items, 1): s.balloon(*pt, *b, i)
rows = [('No.', 'Part name', 'Qty', 'Flight material', 'Dwg')] + [(i, n, q, m, sh) for i, (n, q, m, sh, pt, b) in enumerate(items, 1)]
s.table(16, 104, (9, 30, 8, 38, 10), rows[:10]); s.table(120, 104, (9, 30, 8, 38, 10), [rows[0]]+rows[10:])
s.txt(232, 100, 'Also in the cup: three 200 megohm post resistors (purchased, in the post tube),\nM3 and M4 screws, silicone bond.\nHeaters and blanket (flight) go on the shell only, never on collar or mouth.\nThe foam sheds carbon unless coated. No vacuum data was found for it.\nSurface path from the rod to the metal rim, behind the petals and down\nthe flare: 147.0. The latch fingers are the slit rear end of the guide.')
# ================= 2 metal
s = Sheet('Cup shell, end plate, angle clip, standoff', 'shell and clips 6061-T6, plate 6061-T651, standoffs G-10CR', '1:2, 1:1.5, 2:1', notes=('Inside of the tube must be clean and smooth: a burr there can start a spark in the wrong place. Round every metal edge 0.5 or more.',
          'Stock: 5 in OD x 1/8 in wall 6061-T6 tube, 24 in long, used uncut. Plate: 1/8 in.'))
s.at(46, 213, .5); s.sec(g['shell'], 'al'); s.cl(-10, 620)
s.dh(0, CUP_L, -88, -63.5, '609.6'); s.dh(CLIP_Z, CUP_L, 80, 63.5, '12'); s.dv(-R, R, -26, 0, '127 OD'); s.dv(-CUP_ID/2, CUP_ID/2, -48, 0, '120.65 ID')
s.note(CLIP_Z, 62, 362, 232, 'CUP SHELL, 1 off\n3 holes 4.5 through the wall,\n12 from the rear end, at\n30, 150 and 270 degrees\n(see end view)', 8)
k = 1/1.5; s.at(78, 112, k); s.circ(0, 0, CUP_OD, 'al')
for a in CLIP_ANG: s.circ(*g['pol'](CLIP_HR, a), 4.5, 'white')
for a in BOARD_ANG: s.circ(*g['pol'](BOARD_HR, a), 2.5, 'white')
for x, y, d in ((0, 0, 10), (35, 0, 10), (-28, 52, 3.3), (28, 52, 3.3)): s.circ(x, y, d, 'white')
s.circ(0, 0, 2*CLIP_HR, ls='--', lw=.35); s.circ(0, 0, 2*BOARD_HR, ls=':', lw=.5)
s.dh(-28, 28, 76, 52, '56'); s.dv(0, 52, -74, -28, '52'); s.dh(0, 35, -76, 0, '35')
s.note(*g['pol'](CLIP_HR, 30), 146, 148, '3 x 4.5 on a 94 circle,\nat 30, 150, 270 (angle clips)'); s.note(*g['pol'](BOARD_HR, 330), 146, 80, '3 x M3 tapped on an 80 circle,\nat 90, 210, 330 (base board)'); s.note(0, -4, 146, 62, '10 hole at center (post lead)'); s.note(36, 0, 146, 114, '10 hole (lamp wire)'); s.note(28, 52, 146, 165, '2 x M4 tapped (lamp box)')
s.txt(36, 54, 'END PLATE, 1 off, 127 disc x 3.175\nSeen from behind the cup. 0 degrees to the right.')
s.at(262, 128, 2.0); s.poly([(0, 0), (CLIP_LEG, 0), (CLIP_LEG, CLIP_T), (CLIP_T, CLIP_T), (CLIP_T, CLIP_LEG), (0, CLIP_LEG)], 'al')
s.dh(0, 20, -6, 0, '20'); s.dv(0, 20, -6, 0, '20'); s.dv(0, 3, 26, 20, '3', right=True); s.dh(0, 3, 23, 20, '3')
s.at(345, 128, 2.0); s.rect(-12.5, 0, 12.5, 20, 'al'); s.circ(0, 12, 3.3, 'white'); s.dh(-12.5, 12.5, -6, 0, '25'); s.dv(0, 12, -18, -12.5, '12')
s.txt(248, 113, 'ANGLE CLIP, 3 off, 20 x 20 x 3 angle, 25 long\nWall leg: tap M4 (drill 3.3), centered, 12 up from the plate face.\nPlate leg: one 4.5 hole, centered, 12 in from the outside of the wall leg.\nOrder: clips to end plate with M4 and nut, then slide into\nthe tube, then one M4 through the shell into each clip.')
s.at(266, 56, 1.0); yb = -(math.sqrt(R*R-35**2)+STANDOFF_L); top = [(u/4, -math.sqrt(R*R-(35+u/4)**2)-yb) for u in range(22, -23, -1)]
s.poly([(-5.65, 0), (5.65, 0)]+top, 'g10'); s.dh(-5.65, 5.65, -4, 0, '11.3'); s.line([(0, 0), (0, 36)], color='#c33', lw=.5, dashes=(10, 3, 2, 3)); s.dv(0, 30, -12, 0, '30')
s.txt(280, 89, 'MOUNT STANDOFF, 4 off, G-10 rod 11.3\n(about 1 cm2). 30 long on its own axis,\none end coped to the 127 shell and bonded.\nAt 35 each side of the axis, z = 120 and\nz = 480, under the cup. A copper bond\nfoil also joins shell and lander (not drawn).')
# ================= 3 post
s = Sheet('Post, base board, contact pad, cone, socket', 'post tube and board G-10CR, pad resistive silicone, cone and socket PEEK', '1:1, 2:1', notes=(f'The spark lands on the contact pad, {DEPTH:g} inside the metal. No metal near the spark: the pad is a hollow resistive cap and is its own spring.',
          'Bench: Ohmite SM104032006FE, rated 10 kV, so 5 kV bench only. Flight: SM108032006FE, 20 kV, 12 week lead time.'))
s.at(46, 185, 1.0, 352)
for n in ('base-board', 'post-socket', 'post-tube', 'contact-pad', 'pad-sleeve', 'aiming-cone', 'post-resistor-1', 'post-resistor-2', 'post-resistor-3'): s.sec(P[n][0].translate((0, 0, 0)), P[n][1])
s.cl(357, 620)
s.dh(PRESS+DEPTH, DEPTH+PAD_T, 36, 8, f'{PAD_T-PRESS:g}'); s.dh(DEPTH+PAD_T, DEPTH+PAD_T+PSL_L, 46, 8, f'{PSL_L:g} sleeve'); s.dh(DEPTH+PAD_T+PSL_L, BZ, 46, 8, f'{POST_TUBE_L:g} post tube'); s.dh(DEPTH, BZ, -76, -49, f'{POST_L:g} pad face (free) to board'); s.dh(BZ, CUP_L, -76, -49, '1.6')
s.dh(DEPTH-2, DEPTH-2+CONE_L, -40, -25, f'{CONE_L:g}'); s.dh(BZ-SOCKET_H, BZ, 36, 20, '12'); s.dv(-25, 25, 354, 368, '50'); s.dv(-SOCKET_D/2, SOCKET_D/2, 621, 608, '40', right=True); s.dv(-49, 49, 640, 610, '98', right=True)
s.note(DEPTH+4, 4, 16, 250, 'CONTACT PAD, hollow cap 16 dia x 24, drawn pressed 4.\nFace 2, side wall 1, rear web 1.5 with a 2.5 hole.\nFree face at z = 370. 1e5 to 1e7 ohm end to end.'); s.note(DEPTH+23, -4.7, 80, 130, 'Rear web bonded to the sleeve with\nresistive silicone. No spring, no copper.\nSoft silicone, about 9 N at 4 (estimate).'); s.note(530, 0, 262, 250, 'Three 200 megohm in series (0.6 gigaohm), 52.8 long x 8.6 tall.\nJoints crimped. Resistor 3 goes to the board copper.'); s.note(DEPTH+12, 11, 112, 250, 'AIMING CONE: mouth 2 ahead of the free pad\nface, 17 bore around the pad, 16.0 on the sleeve.\n1.5 rim, 21 OD hub from 15 back, 38 long')
s.note(DEPTH+PAD_T+40, -8.4, 146, 130, 'PAD SLEEVE: hollow, wall 1, resistive skin on\nthe front 50, bare 20 socket over the post tube.\nResistor 1 lead bonded to its rear shoulder.'); s.note(600, -14, 215, 130, 'POST SOCKET: 16.0 bore, 12 high.\n40 base 3 high, tapers to 24 dia.\nBonded to the board')
s.txt(232, 66, 'Top: side cut through the axis, post tube 15.875 OD x 12.7 ID.\nBelow left: base board seen from behind the cup, the same view\nas the end plate. The copper is on the far face.')
s.at(90, 58, .9); s.circ(0, 0, BOARD_D, 'g10')
for a in CLIP_ANG:
    u, v = g['pol'](1, a), g['pol'](1, a+90); x0 = CLIP_RO-CLIP_LEG-.5; w = CLIP_W/2+.5; x1 = math.sqrt(49**2-w*w)
    s.poly([(x0*u[0]+t*v[0], x0*u[1]+t*v[1]) for t in (-w, w)]+[(x1*u[0]+t*v[0], x1*u[1]+t*v[1]) for t in (w, -w)], 'white', lw=.6)
for a in BOARD_ANG: s.circ(*g['pol'](BOARD_HR, a), 3.4, 'white')
for x, y, d in ((0, 0, 2.5), (35, 0, 3.0)): s.circ(x, y, d, 'white')
s.note(0, 0, 150, 84, '2.5 center hole: post resistor wire'); s.note(35, 0, 150, 73, '3 hole, 35 from center: two thin wires to the lamp box'); s.note(*g['pol'](BOARD_HR, 330), 150, 56, '3 x 3.4 on an 80 circle at 90, 210, 330.\nClear the copper 5 around each'); s.note(*g['pol'](44, 150), 14, 108, '3 notches 26 wide, from 38.5 out,\nat 30, 150, 270', 7.8)
s.txt(232, 98, 'BASE BOARD, 1 off, 98 disc x 1.6, copper on the front face only.\nThe copper is the node at the bottom of the post resistors.\nFrom it to the sense point, on the board: 0.94 nF (five 4.7 nF in\nseries), 2 gigaohm and a 1000 V gas tube. Sense point to shell: 100\nkilohm with a diode pair. Then 10 megohm to the lamp box wire.\nClear the copper 5 around the notches and the screw holes, so it\ncannot touch shell metal.')
# ================= 4 mouth
s = Sheet('Collar, centering guide, dust petals, petal keeper', 'collar, guide, keeper PEEK (bench: print); petals polyimide film (bench: PTFE sheet)', '1:2', notes=('No metal or carbon-filled filament for any of these. Dry printed parts before voltage tests. PTFE is brittle at 77 K, so it is for the bench only.',))
s.at(62, 190, .5); s.sec(g['collar'], 'white', 'x'); s.cl(-70, 70)
s.dh(-60, 0, -112, -98, '60 forward'); s.dh(0, 60, -112, -67, '60 overlap'); s.dv(-90, 90, -70, -55, '180'); s.dv(-SEAT_D/2-3.5, SEAT_D/2+3.5, -88, -52, '195'); s.dv(-COLLAR_BORE/2, COLLAR_BORE/2, 76, 60, '127.9 bore', right=True)
s.dv(-LIP_R, LIP_R, 30, 0, '118.65', fs=7.5); s.note(-58, 92, 96, 250, 'Seat 188 dia, 4.5 deep,\nfor petals and keeper'); s.note(30, 65.7, 108, 230, '3.5 wall'); s.note(-2, -59.4, 104, 150, 'Inner lip covers the metal\nrim, 4 long')
s.txt(16, 126, 'COLLAR (flare), 1 off. 0.9 loose on the 127 shell at room\ntemperature. At 55 K between 0.14 loose and 0.12 tight, for PEEK\nshrinking 1.0 to 1.2 percent (calculated). Bond with silicone.\n195 across: print in two halves if the printer is smaller.')
s.at(188, 190, .5); s.sec(g['guide'], 'white'); s.cl(-12, THROAT_Z+12)
s.dh(0, GUIDE_L, -80, -59, f'{GUIDE_L:g} to the throat'); s.dh(GUIDE_L, THROAT_Z, -80, -16, f'{THROAT_L:g}'); s.dh(FINGER_Z0, THROAT_Z, 40, 20, '40 fingers'); s.dh(-4, 0, 72, 59, '4'); s.dv(-59, 59, -20, -4, '118'); s.dv(-12, 12, THROAT_Z+14, THROAT_Z, '24 throat', right=True)
s.txt(180, 126, f'CENTERING GUIDE, 1 off, wall 3, last 40 thinned to 2\nand slit into six latch fingers (see DWG 005).\n118 OD at the mouth, {118-2*90*(GUIDE_OD/2-GUIDE_T*0-15)/GUIDE_L:.0f} OD at z = 90. Its first 4 glue inside the collar lip.\nClears the foam lining by {CLR:.1f}.')
s.at(362, 190, .5); s.circ(0, 0, PETAL_D, 'film')
for i in range(PETAL_N): a = math.radians(360/PETAL_N*i); s.line([(4*math.cos(a), 4*math.sin(a)), (SLIT_R*math.cos(a), SLIT_R*math.sin(a))])
s.circ(0, 0, PETAL_HOLE, 'white'); s.dh(-93.7, 93.7, -106, 0, '187.4'); s.note(3, 3, 402, 248, '8 center hole', ha='center')
s.txt(312, 126, 'DUST PETALS, 2 off, film 0.5 thick.\n12 slits from the hole to 84 radius.\nSecond layer turned 15 degrees.')
s.at(92, 56, .34); s.circ(0, 0, PETAL_D, 'peek'); s.circ(0, 0, KEEPER_ID, 'white'); s.dh(-93.7, 93.7, 100, 0, '187.4')
s.txt(128, 72, 'PETAL KEEPER, 1 off\n187.4 OD x 176 ID x 3.5 (mouth: 176 clear).\nHeld over the petals by three dabs of silicone,\nso the petals can be changed.')
# ================= 5 latch
s = Sheet('Latch fingers, latch ridge, seat band', 'PEEK (bench: print)', '2.6:1, 3:1, 1:2.5', notes=('A straight push clicks, a straight pull releases. Calculated with friction 0.3: push in 15 N, hold 33 N (26 to 44 N for friction 0.2 to 0.4). The pad adds 9 N to the push and takes 9 N off the pull. First design, not tested, and not calculated cold.',
          'The six fingers ring the rod, so they also center it: the rod can shift 0.56 inside the bumps and the ridge stands 1.00 past them, so an off-center wand still clicks.',
          'One-sided tolerances keep that true: 17 bore +0/-0.3, 19 ridge +0.3/-0. At the tight limit both forces rise about 30 percent.'))
s.at(80, 186, 2.6); s.circ(0, 0, 2*(THROAT_ID/2+FINGER_T), 'peek'); s.circ(0, 0, BUMP_ID, 'white')
for k in range(FINGER_N):
    a = math.radians(SLIT_A0+60*k); c, d = math.cos(a), math.sin(a); s.poly([(x*c-y*d, x*d+y*c) for x, y in ((7.8, -1), (14.6, -1), (14.6, 1), (7.8, 1))], 'white', lw=0)
    for e in (-1, 1): s.line([(math.sqrt(8.5**2-1)*c-e*d, math.sqrt(8.5**2-1)*d+e*c), (math.sqrt(14**2-1)*c-e*d, math.sqrt(14**2-1)*d+e*c)])
s.circ(0, 0, W_OD, 'g10'); s.circ(0, 0, RIDGE_D, ls='--', lw=.5); s.dh(-14, 14, -18, 0, '28 OD'); s.dv(-8.5, 8.5, -18, 0, '17 +0/-0.3 bump bore')
s.txt(34, 128, 'FINGERS (2.6:1), seen from the pad end.\nSix slits 2 wide, at 15 degrees and every 60.\nDashed circle: ridge 19 behind the bumps.')
s.at(290, 186, 2.6, THROAT_Z-17)
gz = cq.Solid.makeBox(60, 60, 62, vec(-30, -30, THROAT_Z-41))
for n in ('centering-guide', 'latch-ridge', 'rod-tube'): s.sec(P[n][0].intersect(gz), P[n][1])
s.cl(THROAT_Z-50, THROAT_Z+16)
s.dh(FINGER_Z0, THROAT_Z, 27, 20, '40 finger, 2 thick'); s.dh(BUMP_Z0, BUMP_Z1, -20, -14, '5'); s.dh(BUMP_RAMP0, BUMP_Z0, -20, -12, '8'); s.dv(-12, 12, THROAT_Z+22, THROAT_Z, '24 throat', right=True)
s.txt(212, 128, 'SEATED (2.6:1), cut on the axis. Tip pressed 4 into the pad: the ridge has just\npassed the bumps and rests on them. z = 160 is 160 behind the metal rim.\nBump: inward to 17 bore, 8 long lead-in, 5 flat, square rear corner (break 0.1 only).')
s.at(48, 80, 3.0); L1 = RIDGE_DZ/math.tan(math.radians(RAMP_OUT)); L3 = RIDGE_DZ/math.tan(math.radians(RAMP_IN)); LT = L1+RIDGE_FLAT+L3
for sg in (1, -1): s.poly([(0, sg*W_OD/2), (L1, sg*RIDGE_D/2), (L1+2, sg*RIDGE_D/2), (LT, sg*W_OD/2)], 'peek')
s.cl(-4, 10); s.dh(0, LT, -13, -W_OD/2, f'{LT:.2f}'); s.dv(-W_OD/2, W_OD/2, -5, 0, '15.875'); s.dv(-RIDGE_D/2, RIDGE_D/2, 14, L1+2, '19 +0.3/-0', right=True)
s.note(.6, 8.7, 22, 113, '50 deg to axis (pull out)'); s.note(4.6, 8.7, 102, 112, '30 deg to axis\n(push in)')
s.txt(108, 96, f'LATCH RIDGE (3:1)\n1 per wand, bonded on the rod.\nRear face {-RIDGE_Z:.1f} behind the\ntip face; flat 2 long.')
s.at(232, 76, .4, -470); s.rect(-470, -W_OD/2, -350, W_OD/2, 'white'); s.rect(-BAND_L+BAND_REAR+BAND_L, -W_OD/2, BAND_REAR+BAND_L, W_OD/2, 'black'); s.line([(BAND_Z0-2.5-TIP_SEAT, -30), (BAND_Z0-2.5-TIP_SEAT, 24)], ls='--', lw=.6)
s.dh(BAND_REAR, BAND_REAR+BAND_L, -22, -8, '30')
s.txt(290, 100, f'SEAT BAND (1:2.5). Black ceramic paint on the white-painted rod,\n{-BAND_REAR-BAND_L:.0f} to {-BAND_REAR:.0f} behind the tip face. Seated, it sits 2.5 behind the\npetals (dashed line) and cannot be seen. If any black shows, the\nwand is not seated. It hides about 2 before the click,\nso feel for the click. Set the final place on the mock-up.')
# ================= 6 wand assembly
s = Sheet('Wand assembly, cut view', 'see parts table', '1:2.5', 'assembly, see DWG 005, 007, 008', ('Four wands: two identical per crew member, both clipped to the same hip eyelet indoors. 850 overall, no joint, slide or lock.',))
s.at(56, 190, .4, -900)
W0 = {n: (p.val(), c) for n, p, c in g['wand_items']()}
for n, (sh, c) in W0.items():
    if n == 'lead': sh = sh.intersect(cq.Solid.makeBox(100, 100, 320, vec(-50, -50, -965)))
    if n.startswith('clip'): continue
    s.sec(sh, c)
s.cl(-995, 15)
s.dh(-EXPOSED-200, -EXPOSED, -88, -19, '200 grip'); s.dh(-EXPOSED, 0, -88, -51, f'{EXPOSED:g} grip front to tip face'); s.dh(-EXPOSED-200, 0, -108, -19, f'{EXPOSED+200:g} overall'); s.dh(-EXPOSED-60, -EXPOSED, 68, 19, '60 in grip'); s.dh(RIDGE_Z, 0, 68, 10, f'{-RIDGE_Z:.1f} rear of ridge to tip face'); RZ = -TIP_L-TIP_STEM-2; s.dh(RZ-N_ROD*RES_L, RZ, 36, 8, f'{N_ROD*RES_L:g}: nine resistors, 52.8 pitch'); s.dh(-TIP_L, 0, 52, 8, f'{TIP_L:g}')
for n, (pt, b) in enumerate([((-480, -7.5), (250, 166)), ((-5, -4), (378, 166)), ((-652, 40), (178, 236)), ((-770, 18), (112, 222)), ((RIDGE_Z+4, 9), (322, 236)), ((-885, 0), (42, 214)), ((-245, 0), (330, 167))], 1): s.balloon(*pt, *b, n)
s.table(22, 128, (9, 36, 8, 60, 14), [('No.', 'Part name', 'Qty', 'Flight material', 'Dwg'), (1, 'rod-tube', 1, f'G-10CR, {EXPOSED+60-TIP_L:g} long', '007'), (2, 'resistive-tip', 1, 'hollow PEEK, resistive skin', '007'), (3, 'guard-disc', 1, 'PEEK, 100 dia x 8', '007'), (4, 'grip', 1, 'G-10CR', '007'),
    (5, 'latch-ridge', 1, 'PEEK', '005'), (6, 'lead', 1, 'silicone insulated, carbon core', '008'), (7, 'rod resistors', N_ROD, '6 x 100, 3 x 200 megohm', 'bought'), (8, 'clip-sleeve (not shown)', 1, 'G-10CR, six resistors inside', '008')])
s.txt(184, 128, 'Rod resistors: 1.2 gigaohm in all: six SM108031006FE and three SM108032006FE, the three second to\nfourth from the grip. Joints crimped (tin-rich solder turns brittle in the cold; cold test the terminals).\nPath, clip to shell: clip sleeve 0.6 + rod 1.2 + post 0.6 = 2.4 gigaohm.\nSteady current at contact: 0.046 mA at 110 kV (calculated). Suit drains to 100 V in about 4 s\n(circuit model).\nTip: hollow, 1e5 to 1e7 ohm end to end, no metal. Check with an ohmmeter.\nRough wand strength (assumed G-10 values): own-weight sag 0.1 on the Moon, 0.8 on Earth;\n10 N sideways at the tip bends 31 with 28 MPa; buckling about 150 N with the tip free.\nCarried in open snap clips at the side of the backpack under one flap. Carry position is\nstill to be proven on a mock-up. Fallback if it fails: a sliding grip, 740 stowed.')
# ================= 7 tip, grip, guard, rod
s = Sheet('Resistive tip, grip, guard disc, rod tube', 'tip PEEK with resistive skin; grip and rod G-10CR; guard PEEK', '1:1, 1:2', notes=('Bench: rod FR4 or CPVC tube; grip FR4 or CPVC; tip a thin print with a brushed carbon coat; guard printed.',))
W1 = {n: p.val() for n, p, c in g['wand_items']()}
s.at(262, 226, 1.0, 0); s.sec(g['tip'], 'black'); s.cl(-TIP_L-TIP_STEM-6, 6)
s.dh(-TIP_L, 0, 16, 8, f'{TIP_L:g}'); s.dh(-TIP_L-TIP_STEM, -TIP_L, 16, 6.3, f'{TIP_STEM:g} stem'); s.dv(-W_OD/2, W_OD/2, 9, 0, '15.875', right=True); s.dv(-W_ID/2+.05, W_ID/2-.05, -TIP_L-TIP_STEM-8, -TIP_L-TIP_STEM, '12.6'); s.note(-1.2, -6.8, 233, 204, 'nose radius 4'); s.note(-60, -7.4, 147, 204, 'wall 1, face 1.5, hollow all the way')
s.txt(290, 246, 'RESISTIVE TIP (1:1). Thin hollow cap with a carbon-loaded skin, 1e5\nto 1e7 ohm end to end, no metal. Hollow because plastic near the spark\nstores charge that feeds the first jolt: averaged over the 15.9 circle,\ndielectric constant 2 or less. Stem bonded into the rod bore with\nconductive adhesive; the front resistor lead seats in it. At 10 N\nsideways the joint takes about 120 N. Cold data not found.')
s.at(100, 140, 1.0, -EXPOSED-200)
for n in ('grip', 'guard-disc', 'rod-tube'): s.sec(W1[n].intersect(cq.Solid.makeBox(120, 120, 270, vec(-60, -60, -EXPOSED-200))), P[n][1])
s.cl(-EXPOSED-215, -EXPOSED+80)
G_ = -EXPOSED; s.dh(G_-200, G_, -54, -19, '200'); s.dh(G_-6, G_+2, 60, 50, '8'); s.dh(G_-60, G_-6, 36, 16, '54 plug'); s.dv(-19.05, 19.05, G_-218, G_-200, '38.1 OD'); s.dv(-GRIP_ID/2, GRIP_ID/2, G_-180, G_-200, '31.75 ID', right=True); s.dv(-50, 50, G_+28, G_+2, '100', right=True)
s.txt(344, 188, 'GRIP, 1 off: tube 38.1 OD x 31.75 ID x 200.\nGUARD DISC, 1 off: 100 x 8, edge radius 3.\nGroove 38.4 OD, 6 deep in its rear face takes\nthe grip end. Plug 31.65 OD with a 15.97 bore\nholds 60 of the rod. Bond all three.\nThe lead joins the rod behind the plug and\nleaves through the open rear of the grip\n(a strain relief is still to be designed).')
s.at(44, 66, .5, G_-60); s.sec(g['rod'], 'g10'); s.cl(G_-75, 0); s.dh(G_-60, -TIP_L, 24, 8, f'{EXPOSED+60-TIP_L:g} rod tube'); s.dh(G_, -TIP_L, -28, -8, f'{EXPOSED-TIP_L:g} ahead of the grip'); s.dh(G_-60, G_, -28, -8, '60'); s.dv(-W_OD/2, W_OD/2, G_-75, G_-60, '15.875')
s.txt(44, 49, 'ROD TUBE, 1 off, 15.875 OD x 12.7 ID. Break both ends, no burrs.')
# ================= 8 clip sleeve and lead
s = Sheet('Clip sleeve and lead', 'sleeve G-10CR; lead silicone insulated, carbon core', '1:1, 1:4', notes=('Lead: rear of the grip to the suit clip is 1100, clip sleeve included. The lead cannot enter the 15.875 sleeve bore, so it ends at the sleeve.', 'The voltmeter LGC-220 is not drawn. It sits in the grip behind the hand, so the lead must then end behind it, about 40 inside the grip.'))
s.at(46, 205, 1.0); s.sec(g['sleeve0'], 'g10')
for i in range(N_CLIP): s.rect(16.6+i*RES_L, -RES_H/2, 16.6+(i+1)*RES_L, RES_H/2, 'res')
s.cl(-10, 360); s.dh(0, 350, -30, -10, '350'); s.dh(16.6, 16.6+6*RES_L, 24, 5, '316.8: six resistors, 52.8 each'); s.dv(-CLIP_SOD/2, CLIP_SOD/2, -14, 0, '19.05'); s.dv(-CLIP_SID/2, CLIP_SID/2, 362, 350, '15.875', right=True)
s.txt(46, 172, 'CLIP SLEEVE, 1 per wand. Six 100 megohm Ohmite SM108031006FE in series (0.6 gigaohm), crimped joints, filled full with cryogenic epoxy, no bubbles.\nOne end: the lead. Other end: the suit clip, a metal jaw on a bare hip eyelet joined to the inner conductor of the suit (bench: alligator clip; flight: to design).')
s.at(60, 108, .25); s.rect(0, -19, 200, 19, 'g10'); 
s.rect(200, -8.75, 950, 8.75, 'black'); s.rect(950, -9.5, 1300, 9.5, 'g10'); s.poly([(1300, -6), (1350, -14), (1375, -5), (1340, 0), (1375, 5), (1350, 14), (1300, 6)], 'al')
s.dh(200, 1300, -80, -19, '1100 rear of grip to suit clip'); s.dh(200, 950, 44, 9, '750 lead outside the grip'); s.dh(950, 1300, 44, 10, '350 clip sleeve'); s.dh(0, 200, 44, 19, '200 grip')
s.note(100, -15, 36, 80, 'grip'); s.note(560, -8, 170, 80, 'lead 17.5 OD, plus 140 more inside the grip (890 cut length)'); s.note(1370, -6, 408, 80, 'suit clip', ha='right')
s.txt(46, 68, 'LEAD: insulated for 110 kV, with a carbon core of 10 to 20 kilohm per meter, not copper: the\nresistance damps the first jolt. Flight: thick silicone, to be specified; cold bend not proven.\nBench: 8 mm carbon-core spark plug wire (5 kV tests only). Keep the lead and the sleeve\nfrom lying side by side.')
# ================= 9 lamp box and wiring
s = Sheet('Lamp box, hood and wiring', 'box and hood PEEK (bench: print, hood black)', '1:2, circuit not to scale', notes=('One per cup, on the end plate, lamp facing the crew. The neon lamp runs only on the discharge. Amber and green light, tone and contact check use lander power.',))
y0 = CUP_OD/2+3; yc = y0+35; zb1 = CUP_L+PLATE_T+2.5; zb0 = zb1-42
s.at(56, 150, .5, 505)
for n in ('lamp-box', 'lamp-hood', 'end-plate', 'cup-shell'): s.sec(P[n][0].intersect(cq.Solid.makeBox(200, 200, 135, vec(-100, -20, 500))), P[n][1], 'x', 0)
s.dh(zb0, zb1, 152, 136.5, '42'); s.dh(zb0-3, zb0, 152, 136.5, '3'); s.dh(zb0-43, zb0-3, 162, 130, '40 hood'); s.dh(zb0-3, zb1, 174, 136.5, '45'); s.dv(y0, y0+70, 638, 616, '70', right=True); s.dv(63.5, y0, 500, 560, '3 gap')
s.txt(24, 148, 'Side cut: box on the end plate, above the shell.\nThe rear wall runs down to 44 above the axis as a\nfoot: two M4 into the end plate at x = +/-28.')
s.at(195, 172, .5); 
def rbox(fc): s.a.add_patch(FancyBboxPatch(s.p(-50, -30), 100*.5, 60*.5, boxstyle=f'round,pad={5*.5}', fc=FC[fc], ec='k', lw=.8))
rbox('black'); s.circ(0, 0, HOOD_OD, 'black'); s.circ(0, 0, HOOD_ID, 'white'); s.circ(35, 0, 8, 'white')
for sx in (-48, 48):
    for sy in (-28, 28): s.circ(sx, sy, 3.4, 'white')
s.dh(-55, 55, -48, -35, ' '); s.a.text(s.p(-28, 0)[0], s.p(0, -48)[1]+.6, '110', ha='center', va='bottom', fontsize=8); s.dv(-35, 35, -68, -55, '70'); s.dh(-48, 48, 46, 28, '96'); s.dv(-28, 28, 68, 48, '56', right=True); s.dh(0, 35, -62, 0, '35')
s.txt(240, 190, 'LID WITH HOOD, seen from behind (from the box side).\nHood 28 OD, 23 ID (neon). 8 hole: one two-color light, amber then green.\n4 x 3.4 holes. Box corner posts take M3.\nBox side wall: 6 hole (two wires), 4.5 hole (ground lug), at mid\ndepth, 12 each side of center. Box walls and rear 2.5, corner\nradius 5; corner posts 8.4 dia with 2.5 holes 14 deep.')
a = s.a
def bx(x, y, w, h, t, fc='#fff', fs=8): a.add_patch(Rectangle((x, y), w, h, fc=fc, ec='k', lw=.9)); a.text(x+w/2, y+h/2, t, ha='center', va='center', fontsize=fs, linespacing=1.35)
def ln(*p): a.plot([q[0] for q in p], [q[1] for q in p], 'k', lw=1)
y = 104; a.text(16, 123, 'WIRING, from the suit to the cup shell', weight='bold', fontsize=10)
bx(16, y-10, 34, 20, 'suit\n200 pF', FC['al']); ln((50, y), (58, y)); bx(58, y-10, 40, 20, 'clip sleeve\n0.6 gigaohm', FC['g10']); ln((98, y), (106, y)); bx(106, y-10, 22, 20, 'lead'); ln((128, y), (136, y)); bx(136, y-10, 38, 20, 'rod\n1.2 gigaohm', FC['g10']); ln((174, y), (180, y)); a.text(186, y, 'tip\nto pad', ha='center', va='center', fontsize=7.8); ln((192, y), (198, y)); bx(198, y-10, 38, 20, 'post\n0.6 gigaohm', FC['g10']); ln((236, y), (268, y)); a.plot([252], [y], 'ko', ms=4); a.text(252, y+4, 'board copper', ha='center', fontsize=7.8)
ln((252, y), (252, 84)); bx(236, 68, 17, 16, '0.94\nnF', fs=7.4); ln((244, 84), (274, 84)); ln((244, 68), (244, 58)); bx(254, 68, 18, 16, '2 giga-\nohm', fs=7.4); ln((263, 68), (263, 58)); bx(273, 68, 18, 16, '1000 V\ngas tube', fs=7.4); ln((274, 84), (282, 84)); ln((282, 68), (282, 58)); bx(268, y-8, 30, 16, '10 megohm'); X = (313, 338, 364, 396); ln((298, y), (X[-1], y))
for x, t, w in zip(X, ('4.7 nF', '2 gigaohm\nbleed', '300 V\ngas tube', '4.7 kilohm\n+ neon lamp'), (20, 22, 22, 30)):
    a.plot([x], [y], 'ko', ms=4); ln((x, y), (x, 84)); bx(x-w/2, 68, w, 16, t, '#ffd9a0' if 'neon' in t else '#fff', 7.8); ln((x, 68), (x, 58))
ln((222, 58), (412, 58)); bx(196, 50, 26, 16, '100 kilohm\nsense', fs=6.6); ln((196, 58), (188, 58)); a.text(186, 58, 'cup shell\n(lander)', ha='right', va='center', fontsize=8.5); a.add_patch(Rectangle((302, 62), 118, 52, fill=False, ls='--', lw=.7)); a.text(418, 116, 'in the lamp box', ha='right', va='bottom', fontsize=8)
s.txt(16, 87, '0.94 nF: five 4.7 nF in series. That, one 2 gigaohm, the 1000 V gas tube and the 10\nmegohm sit at the board, so an open wire or part in the lamp box cannot stop the drain.\nLamp: about 150 flashes, steady about 1 s, then blinks, last at 2.4 s with about\n820 V left (circuit model). It shows charge flowed. It does not show the suit is safe.\nLander power: amber and green light, suit-audio tone, 40 V contact check, 0.5 W idle, 3 W\nactive (estimate). Green: current through the 100 kilohm sense part (with a diode pair\nacross it, on the base board) under 0.2 microamp for 1 s, and a 40 V pulse read through\nthe same part finds the suit. Must show amber before the push. Not built:\nschematic in the supplement, code/light-and-meter.')
# ================= 10 system layout
s = Sheet('System layout at the ladder', 'two cups, two lamp boxes, four wands, rail and rung covers', '1:12 (views are schematic)', 'layout only, not for manufacture', ('One cup on each side of the ladder foot, fitted before launch, at least 2 m from the hatch. Used with the hatch closed. Mounting height (mouth about 1.1 m) is an assumption.',))
k = 1/12; s.at(150, 62, k)
T = math.radians(15); O_ = (900, 1100)                             # metal rim center; cup axis rises 15 degrees away from the mouth
rot = lambda z, y: (O_[0]+z*math.cos(T)-y*math.sin(T), O_[1]+z*math.sin(T)+y*math.cos(T))
def R_(z0, y0_, z1, y1, fc, **kw): s.poly([rot(z0, y0_), rot(z1, y0_), rot(z1, y1), rot(z0, y1)], fc, **kw)
s.line([(-900, 0), (2600, 0)], lw=1.2); R_(0, -63.5, 609.6, 63.5, 'al'); s.poly([rot(0, -64), rot(-60, -97), rot(-60, 97), rot(0, 64)], 'white'); R_(530, 66.5, 615, 136.5, 'peek')
s.line([rot(300, -63.5), (rot(300, -63.5)[0], 0)], lw=2, color='#888')
for x0 in (1750, 2150): s.line([(x0-150, 0), (x0+250, 2350)], lw=1.6, color='#777')
for i in range(1, 7): yy = 330*i; s.line([(1600+yy*.17, yy), (2000+yy*.17, yy)], lw=1.2, color='#777')
RX, DX, BACK = 750, 500, 300                                      # hand rail 230 ahead of the standing mark, on arms from the ladder; crew start and finish 300 behind the mark
for (r0, r1) in ((1290, 1370), (1800, 1900)): s.line([(RX, r0), (1600+r1*.17, r1)], lw=1.4, color='#777')
s.line([(RX, 1260), (RX, 1830)], lw=4.5, color='#7a4fa3'); s.line([(1600+1260*.17, 1260), (2000, 2350)], lw=3.2, color='#7a4fa3')
gl = rot(TIP_SEAT-EXPOSED-100, 0); rim = O_; sp = rot(TIP_SEAT, 0)
R_(TIP_SEAT-EXPOSED, -8, TIP_SEAT, 8, 'g10'); R_(TIP_SEAT-EXPOSED-200, -19, TIP_SEAT-EXPOSED, 19, 'g10'); R_(TIP_SEAT-EXPOSED-6, -50, TIP_SEAT-EXPOSED+2, 50, 'peek')
hip = (-150+DX, 960); tail = rot(TIP_SEAT-EXPOSED-200, 0)
import matplotlib.path as mp, matplotlib.patches as mpp
q = [s.p(*p) for p in (tail, (tail[0]-10, tail[1]-560), (hip[0]-60, hip[1]-560), hip)]; a = s.a; a.add_patch(mpp.PathPatch(mp.Path(q, [1, 4, 4, 4]), fill=False, lw=1.8, ec='#c60', zorder=6))
man = lambda *q: s.poly([(x+DX, y) for x, y in q], 'white')
s.circ(-250+DX, 1780, 330, 'white'); man((-430, 1600), (-80, 1600), (-70, 930), (-430, 930)); man((-600, 1580), (-430, 1580), (-430, 1000), (-600, 1000))
man((-380, 930), (-260, 930), (-250, 0), (-400, 0)); man((-200, 930), (-90, 930), (20, 0), (-140, 0)); s.line([(-150+DX, 1470), (-110+DX, 1180), gl], lw=5, color='#999'); s.line([(-150+DX, 1470), (RX-190, 1330), (RX, 1520)], lw=3, color='#999', dashes=(2, 1)); s.circ(RX, 1520, 90, 'white'); s.circ(*gl, 110, 'white'); s.circ(*hip, 60, 'al')
G0 = rot(-60-EXPOSED-100, 0)                                              # entry pose, dashed: tip at the flare mouth, body 300 behind the mark
for q_ in ([(-430, 1600), (-80, 1600), (-70, 930), (-430, 930), (-430, 1600)], [(-380, 930), (-400, 0)], [(-90, 930), (20, 0)]): s.line([(x+DX-BACK, y) for x, y in q_], lw=.7, color='#2468a8', dashes=(5, 3))
s.line([rot(-60, 0), rot(-60-EXPOSED-200, 0)], lw=1.1, color='#2468a8', dashes=(5, 3)); s.a.add_patch(mpp.Circle(s.p(*G0), 55*k, fill=False, ec='#2468a8', lw=1, ls='--', zorder=7)); s.circ(*sp, 34, '#c33')
def dim(p, r, off, t):
    u = ((r[0]-p[0])/math.dist(p, r), (r[1]-p[1])/math.dist(p, r)); n = (-u[1], u[0]); P1 = (p[0]+n[0]*off, p[1]+n[1]*off); P2 = (r[0]+n[0]*off, r[1]+n[1]*off)
    for A, B in ((p, P1), (r, P2)): s.line([A, B], lw=.35)
    s.arr(s.p(*P1), s.p(*P2)); mid = s.p((P1[0]+P2[0])/2+n[0]*75, (P1[1]+P2[1])/2+n[1]*75); a.text(*mid, t, ha='center', va='center', rotation=15, fontsize=8.5, weight='bold', bbox=dict(fc='white', ec='none', pad=.5))
dim(gl, sp, -430, '0.75 m glove to spark'); dim(gl, rim, -230, 'about 0.35 m')
s.line([(DX+20, 0), (DX+20, 90)], lw=1.2, color='#c33'); s.line([(RX, 1260), (RX, 60)], lw=.35); s.arr(s.p(DX+20, 70), s.p(RX, 70)); s.a.text(s.p((DX+20+RX)/2, 0)[0], s.p(0, 95)[1], '230', ha='center', va='bottom', fontsize=8.5); s.line([(DX+20-BACK, 0), (DX+20-BACK, 90)], lw=.6, color='#2468a8'); s.arr(s.p(DX+20-BACK, 70), s.p(DX+20, 70)); s.a.text(s.p(DX+20-BACK/2, 0)[0], s.p(0, 95)[1], '300 step', ha='center', va='bottom', fontsize=8)
s.note(*rot(560, -63.5), 262, 112, 'cup, mouth 10 to 20\ndegrees down'); s.note(*sp, 254, 202, 'spark, 37 cm inside\nthe metal'); s.note(RX, 1780, 214, 240, 'rail beside each cup, for the free hand\n(570 long, bottom at 1260)'); s.note(DX+20-BACK, 420, 26, 62, 'dashed blue: start and finish,\n300 behind the mark, wand tip\nat the mouth of the flare'); s.note(*hip, 36, 148, 'hip eyelet:\nsuit clip'); s.note(400, 545, 80, 84, 'lead with\nclip sleeve'); s.note(1900, 2000, 364, 240, 'ladder to the hatch,\nresistive covers on\nrail and rungs'); s.note(-500+DX, 1400, 26, 200, 'second wand in\nsnap clips on\nthe backpack')
# plan view
s.at(372, 112, 1/20)
s.a.text(372, 190, 'PLAN VIEW (1:20)', ha='center', fontsize=9, weight='bold')
for y_ in (-200, 200): s.line([(150, y_), (750, y_)], lw=1.6, color='#777')
for x_ in (250, 420, 590): s.line([(x_, -200), (x_, 200)], lw=1.2, color='#777')
for y_ in (-550, 550):
    s.rect(-250, y_-63.5, 360, y_+63.5, 'al'); s.poly([(-250, y_-64), (-310, y_-97), (-310, y_+97), (-250, y_+64)], 'white'); r_ = math.copysign(300, y_); s.line([(-400, r_), (150, math.copysign(200, y_))], lw=1.4, color='#777'); s.circ(-400, r_, 70, '#7a4fa3'); s.line([(-630, y_-190), (-630, y_+190)], lw=1.6, color='#c33')
s.a.text(372, 66, 'each side of the ladder foot: a cup, a rail (dot)\nand a standing mark (red)', ha='center', fontsize=8)
s.txt(16, 46, f'Rail and rung covers: resistive in bulk, 0.55 to 0.65 gigaohm to the lander. Never a backup\nfor a charged suit. The glove must pass 1e5 to 4e7 ohm for the rail to work as stated.\nThe tip travels {FLARE_L+DEPTH+PRESS:g} from flare mouth to pad: 300 is the step to the mark, the rest is the arm. The free\nhand can hold the rail at the mark and 300 behind it (shoulder to rail about 400 and 700). Wand in the\nouter hand, rail in the inner. All reaches are assumptions for the mock-up to check.')
only = sys.argv[1:]
with PdfPages('out/drawings.pdf', metadata={'Title': 'Resistive Wand and Shielded Cup, drawings', 'Creator': None, 'Producer': None, 'CreationDate': None}) as pdf:
    for sh in SHEETS:
        pdf.savefig(sh.f)
        if str(sh.no) in only or 'all' in only: sh.f.savefig(f'out/sheet{sh.no}.png', dpi=110)
print(len(SHEETS), 'sheets')
