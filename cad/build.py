"""Solid models of every made part and the three assemblies. Writes STEP (all), STL (printed parts) and volumes.json."""
import json, math, os, cadquery as cq
from params import *
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out') + '/'; V = {}
vec = cq.Vector
def WP(z=0): return cq.Workplane('XY', origin=(0, 0, z))
def tube(od, idd, z0, z1): return WP(z0).circle(od/2).circle(idd/2).extrude(z1-z0)
def disc(d, z0, z1, xy=(0, 0)): return WP(z0).center(*xy).circle(d/2).extrude(z1-z0)
def box(x0, x1, y0, y1, z0, z1): return cq.Workplane().add(cq.Solid.makeBox(x1-x0, y1-y0, z1-z0, vec(x0, y0, z0)))
def rev(pts): return cq.Workplane('XZ').polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))
def pol(r, a): return (r*math.cos(math.radians(a)), r*math.sin(math.radians(a)))
def turn(p, a): return p.rotate((0, 0, 0), (0, 0, 1), a)
def radial(d, a, z, r0=40, r1=80):
    "a hole along a radius at angle a"
    return turn(cq.Workplane().add(cq.Solid.makeCylinder(d/2, r1-r0, vec(r0, 0, z), vec(1, 0, 0))), a)
def holes(p, pts, d):
    for x, y in pts: p = p.cut(disc(d, -200, 800, (x, y)))
    return p
def save(n, p, mat, make, stl=False):
    assert p.val().isValid() and p.solids().size() == 1, (n, p.solids().size())
    cq.exporters.export(p, f'{O}{n}.step')
    if stl: cq.exporters.export(p, f'{O}{n}.stl', tolerance=.08, angularTolerance=.15)
    bb = p.val().BoundingBox(); v = p.val().Volume()/1e3
    V[n] = dict(cm3=round(v, 3), mat=mat, g=round(v*RHO[mat], 2), make=make, box=[round(x, 1) for x in (bb.xlen, bb.ylen, bb.zlen)]); return p
BZ, BE = DEPTH + POST_L, CUP_L                                  # board front face, tube end
# ---------------- cup
shell = tube(CUP_OD, CUP_ID, 0, CUP_L)
for a in CLIP_ANG: shell = shell.cut(radial(4.5, a, CLIP_Z))
save('cup-shell', shell, 'al', 'stock tube, deburr, drill 3 holes 4.5')
clip = box(CLIP_RO-CLIP_T, CLIP_RO, -CLIP_W/2, CLIP_W/2, BE-CLIP_LEG, BE).union(box(CLIP_RO-CLIP_LEG, CLIP_RO, -CLIP_W/2, CLIP_W/2, BE-CLIP_T, BE))
clip = clip.cut(radial(3.3, 0, CLIP_Z)).cut(disc(4.5, BE-10, BE+10, (CLIP_HR, 0)))
save('angle-clip', clip, 'al', 'cut 25 long from 20 x 20 x 3 angle; wall leg tap M4, plate leg drill 4.5')
plate = holes(holes(holes(holes(disc(CUP_OD, BE, BE+PLATE_T), [pol(CLIP_HR, a) for a in CLIP_ANG], 4.5), [pol(BOARD_HR, a) for a in BOARD_ANG], 2.5), [(0, 0), (35, 0)], 10), [(-28, 52), (28, 52)], 3.3)
save('end-plate', plate, 'al', 'cut disc, drill; tap 2.5 holes M3 and 3.3 holes M4')
board = holes(holes(holes(disc(BOARD_D, BZ, BE), [pol(BOARD_HR, a) for a in BOARD_ANG], 3.4), [(0, 0)], 2.5), [(35, 0)], 3.0)
for a in CLIP_ANG: board = board.cut(turn(box(CLIP_RO-CLIP_LEG-.5, 70, -CLIP_W/2-.5, CLIP_W/2+.5, BZ-1, BE+1), a))
save('base-board', board, 'g10', 'FR4 or G-10CR copper clad front, 3 notches for the angle clips')
socket = rev([(POST_OD/2+.06, BZ), (SOCKET_D/2, BZ), (SOCKET_D/2, BZ-3), (12, BZ-SOCKET_H), (POST_OD/2+.06, BZ-SOCKET_H)])
save('post-socket', socket, 'peek', 'print', stl=True)
PE0 = DEPTH + PAD_T; PT0 = PE0 + PSL_L                           # rear of the pad cap; front end of the post tube
post = save('post-tube', tube(POST_OD, POST_ID, PT0, BZ), 'g10', 'cut tube')
def pad_cap(z0): return disc(PAD_D, z0, PE0).cut(disc(PAD_D-2*PAD_WALL, z0+PAD_FACE, PE0-PAD_WEB)).cut(disc(2.5, PE0-PAD_WEB-1, PE0+1))   # hollow, rear web has a hole for the resistor lead
padf = save('contact-pad', pad_cap(DEPTH), 'silicone', 'molded resistive silicone cap (bench: thin printed flexible cap, brushed carbon coat)', stl=True)
padp = pad_cap(DEPTH+PRESS)
ri_, ro_ = POST_OD/2-PSL_WALL, POST_OD/2                         # resistive skin runs from the front web to the post tube; the socket behind it stays bare
psl = rev([(1.25, PE0), (ro_, PE0), (ro_, PT0-4), (PSL_OD/2, PT0), (PSL_OD/2, PT0+PSL_SOCK), (ro_+.04, PT0+PSL_SOCK), (ro_+.04, PT0), (POST_ID/2, PT0), (POST_ID/2, PT0-1.5), (ri_, PT0-1.5), (ri_, PE0+1.5), (1.25, PE0+1.5)])
save('pad-sleeve', psl, 'cfpeek', 'thin PEEK sleeve, resistive skin on the front 50 only (bench: thin print, brushed carbon coat), bonded over the post tube', stl=True)
RES_P0 = PT0 + 3
post_res = [disc(RES_H, RES_P0+i*RES_L, RES_P0+(i+1)*RES_L) for i in range(N_POST)]
c0 = DEPTH - 2                                                    # cone mouth 2 ahead of the pad face
cone = rev([(CONE_D/2-1.5, c0), (CONE_D/2, c0), (10.5, c0+15), (10.5, c0+CONE_L), (POST_OD/2+.08, c0+CONE_L), (POST_OD/2+.08, PE0), (PAD_D/2+.5, PE0), (PAD_D/2+.5, c0+12)])   # 0.5 clear of the pad cap, bonded on the pad sleeve
save('aiming-cone', cone, 'peek', 'print', stl=True)
foam = tube(CUP_ID, FOAM_ID, FOAM_Z0, FOAM_Z1)
for a in CLIP_ANG: foam = foam.cut(turn(box(FOAM_ID/2-2, 70, -CLIP_W/2-.5, CLIP_W/2+.5, BE-CLIP_LEG-4, BZ+1), a))
save('foam-lining', foam, 'foam', 'one 19.1 sheet rolled into the bore, 3 pockets at the rear')
# ---------------- mouth
R = COLLAR_BORE/2; zs = -FLARE_L + SEAT_H
collar = rev([(R, OVERLAP), (R+COLLAR_T, OVERLAP), (R+COLLAR_T, -5), (SEAT_D/2+COLLAR_T, zs-0+4), (SEAT_D/2+COLLAR_T, -FLARE_L),
              (SEAT_D/2, -FLARE_L), (SEAT_D/2, zs), (FLARE_ID/2, zs), (LIP_R, -LIP_L), (LIP_R, 0), (R, 0)])
save('collar', collar, 'peek', 'print', stl=True)
r0, rt = GUIDE_OD/2, THROAT_ID/2 + GUIDE_T
tr = GUIDE_T/math.cos(math.atan((r0-rt)/GUIDE_L))                 # radial thickness for a 3 wall
ri = lambda z: THROAT_ID/2 + (r0-tr-THROAT_ID/2)*(GUIDE_L-z)/GUIDE_L; rq = lambda z: rt + (r0-rt)*(GUIDE_L-z)/GUIDE_L; ze = GUIDE_L+THROAT_L
guide = rev([(r0, -LIP_L), (r0, 0), (rq(FINGER_Z0), FINGER_Z0), (ri(FINGER_Z0)+FINGER_T*tr/GUIDE_T, FINGER_Z0), (THROAT_ID/2+FINGER_T, GUIDE_L), (THROAT_ID/2+FINGER_T, ze),
             (BUMP_ID/2, BUMP_Z1), (BUMP_ID/2, BUMP_Z0), (THROAT_ID/2, BUMP_RAMP0), (THROAT_ID/2, GUIDE_L), (r0-tr, 0), (r0-tr, -LIP_L)])
for k in range(FINGER_N): guide = guide.cut(turn(box(0, 40, -SLIT_W/2, SLIT_W/2, FINGER_Z0, ze+1), SLIT_A0+360/FINGER_N*k))
save('centering-guide', guide, 'peek', 'print or mill; saw six slits for the latch fingers', stl=True)
petals = disc(PETAL_D, 0, PETAL_T).cut(disc(PETAL_HOLE, -1, 2))
for k in range(PETAL_N): petals = petals.cut(turn(box(PETAL_HOLE/2-1, SLIT_R, -.3, .3, -1, 2), 360/PETAL_N*k))
save('dust-petals', petals, 'polyimide', 'cut film 0.5, use two layers turned 15 degrees')
keeper = save('petal-keeper', tube(PETAL_D, KEEPER_ID, -FLARE_L, -FLARE_L+KEEPER_T), 'peek', 'print', stl=True)
so = []
for x in (-35, 35):
    for z in (120, 480):
        yb = -(math.sqrt((CUP_OD/2)**2 - x*x) + STANDOFF_L)
        s = cq.Workplane().add(cq.Solid.makeCylinder(STANDOFF_D/2, STANDOFF_L+8, vec(x, yb, z), vec(0, 1, 0))).cut(disc(CUP_OD, z-20, z+20)); so.append(s)
save('mount-standoff', so[0], 'g10', 'cut G10 rod 11.3, cope one end to the shell, bond')
# ---------------- lamp box: lid toward the mouth, rear wall extends down as a foot on the end plate
bx, by, bz = LAMP; yc = CUP_OD/2 + 3 + by/2; y0 = yc - by/2
zb1 = BE + PLATE_T + 2.5; zb0 = zb1 - (bz - 3)                    # box without lid
lb = box(-bx/2, bx/2, y0, y0+by, zb0, zb1).edges('|Z').fillet(5)
lb = lb.cut(box(-bx/2+2.5, bx/2-2.5, y0+2.5, y0+by-2.5, zb0-1, zb1-2.5))
cor = [(sx*(bx/2-7), yc+sy*(by/2-7)) for sx in (-1, 1) for sy in (-1, 1)]
for c in cor: lb = lb.union(disc(8.4, zb0, zb1-1, c))
for c in cor: lb = lb.cut(disc(2.5, zb0-1, zb0+14, c))
lb = lb.union(box(-40, 40, 44, y0+4, BE+PLATE_T, zb1).cut(box(-bx/2+2.5, bx/2-2.5, y0+2.5, y0+by, zb0, zb1-2.5)))
lb = holes(lb.cut(box(-bx, bx, -10, y0, zb0-5, BE+PLATE_T)), [], 1)
for x in (-28, 28): lb = lb.cut(disc(4.5, BE, zb1+1, (x, 52)))
for dy, d in ((-12, 6), (12, 4.5)): lb = lb.cut(cq.Workplane().add(cq.Solid.makeCylinder(d/2, 10, vec(bx/2-6, yc+dy, (zb0+zb1)/2), vec(1, 0, 0))))
lb = lb.clean(); save('lamp-box', lb, 'peek', 'print', stl=True)
hood = box(-bx/2, bx/2, y0, y0+by, zb0-3, zb0).edges('|Z').fillet(5).union(disc(HOOD_OD, zb0-3-HOOD_L, zb0-3, (0, yc)))
hood = hood.cut(disc(HOOD_ID, zb0-60, zb0+1, (0, yc))).cut(disc(8, zb0-5, zb0+1, (35, yc)))
for c in cor: hood = hood.cut(disc(3.4, zb0-5, zb0+1, c))
save('lamp-hood', hood, 'peek', 'print in black; 23 window for the neon lamp, 8 hole for the green light', stl=True)
# ---------------- wand (local z=0 at the tip face)
ZR = -(EXPOSED + IN_GRIP)
rod = save('rod-tube', tube(W_OD, W_ID, ZR, -TIP_L), 'g10', 'cut tube')
tip = disc(W_OD, -TIP_L, 0).faces('>Z').edges().fillet(4).union(disc(W_ID-.1, -TIP_L-TIP_STEM, -TIP_L+1))
tip = tip.cut(disc(W_OD-2*TIP_WALL-2, -5, -TIP_WALL-.5)).cut(disc(W_OD-2*TIP_WALL, -TIP_L+1.5, -5)).cut(disc(W_ID-.1-2*TIP_WALL, -TIP_L-TIP_STEM-1, -TIP_L+1.6)).clean()   # hollow, 1 wall, 1.5 face
save('resistive-tip', tip, 'cfpeek', 'thin PEEK cap with a resistive skin (bench: thin print, brushed carbon coat), bonded', stl=True)
RR0 = -TIP_L-TIP_STEM-2
rod_res = [disc(RES_H, RR0-(i+1)*RES_L, RR0-i*RES_L) for i in range(N_ROD)]
RL, rr, ro = RIDGE_Z, W_OD/2, RIDGE_D/2
a1 = RL + RIDGE_DZ/math.tan(math.radians(RAMP_OUT)); a2 = a1 + RIDGE_FLAT; a3 = a2 + RIDGE_DZ/math.tan(math.radians(RAMP_IN))
ridge = rev([(rr, RL), (ro, a1), (ro, a2), (rr, a3)])
save('latch-ridge', ridge, 'peek', 'print or turn, bond on the rod', stl=True)
gf = -EXPOSED                                                     # front face of the grip tube
gz0 = gf - GROOVE; gz1 = gz0 + GUARD_T
guard = disc(GUARD_D, gz0, gz1).edges().fillet(3)
guard = guard.cut(tube(GRIP_OD+.3, GRIP_ID-.1, gz0, gf)).union(disc(GRIP_ID-.1, ZR, gz0)).cut(disc(W_OD+.1, ZR-1, gz1+1)).clean()
save('guard-disc', guard, 'peek', 'print; its rear plug holds 60 of the rod inside the grip', stl=True)
grip = save('grip', tube(GRIP_OD, GRIP_ID, gf-GRIP_L, gf), 'g10', 'cut tube')
sleeve0 = tube(CLIP_SOD, CLIP_SID, 0, CLIP_SL); save('clip-sleeve', sleeve0, 'g10', 'cut 3/4 x 5/8 tube, fill with cryogenic epoxy')
clip_res = [disc(RES_H, 16.6+i*RES_L, 16.6+(i+1)*RES_L) for i in range(N_CLIP)]
def curve_lead(curved):
    "lead from the back of the rod, out of the grip, then 750 behind it; returns lead solid, end point, end direction"
    a = vec(0, 0, ZR); b = vec(0, 0, gf-GRIP_L)
    if not curved:
        e = vec(0, 0, gf-GRIP_L-LEAD_L); w = cq.Wire.assembleEdges([cq.Edge.makeLine(a, e)]); d = vec(0, 0, -1)
    else:
        d = vec(0, -math.sin(math.radians(50)), -math.cos(math.radians(50)))
        lo, hi = 300.0, 900.0
        for _ in range(40):
            m = (lo+hi)/2; e = b + vec(0, -.36*m, -m*.90)
            sp = cq.Edge.makeSpline([b, e], tangents=[vec(0, 0, -1), d])
            lo, hi = (m, hi) if sp.Length() < LEAD_L else (lo, m)
        w = cq.Wire.assembleEdges([cq.Edge.makeLine(a, b), sp])
    prof = cq.Wire.makeCircle(LEAD_OD/2, a, vec(0, 0, -1))
    s = cq.Solid.sweep(cq.Face.makeFromWires(prof), w, isFrenet=False)
    return cq.Workplane().add(s), e, d.normalized(), w.Length()
def along(p, e, d):
    "move a part built on +z so it starts at point e and runs along direction d"
    ax = vec(0, 0, 1).cross(d); ang = math.degrees(math.acos(max(-1, min(1, d.z))))
    if ax.Length < 1e-9: ax = vec(1, 0, 0)
    return cq.Workplane().add(p.val().rotate(vec(0, 0, 0), ax, ang).translate(e))
lead_s = curve_lead(False)[0]; save('lead', lead_s, 'lead', 'silicone insulated lead, carbon core, 17.5, includes 140 inside the grip')
# ---------------- assemblies: lists of (name, solid in place, color)
C = dict(al=(.75, .78, .82), g10=(.82, .78, .5), peek=(.9, .85, .7), white=(.95, .95, .95), black=(.12, .12, .14), cu=(.8, .5, .3), foam=(.25, .25, .28), res=(.3, .6, .35), film=(.9, .65, .2))
def cup_items(pressed=False):
    I = [('cup-shell', shell, 'al'), ('end-plate', plate, 'al'), ('base-board', board, 'g10'), ('post-socket', socket, 'peek'), ('post-tube', post, 'g10'),
         ('contact-pad', padp if pressed else padf, 'black'), ('pad-sleeve', psl, 'black'), ('aiming-cone', cone, 'peek'),
         ('foam-lining', foam, 'foam'), ('collar', collar, 'white'), ('centering-guide', guide, 'white'),
         ('dust-petals-1', petals.translate((0, 0, zs-2*PETAL_T)), 'film'), ('dust-petals-2', turn(petals.translate((0, 0, zs-PETAL_T)), 15), 'film'),
         ('petal-keeper', keeper, 'white'), ('lamp-box', lb, 'peek'), ('lamp-hood', hood, 'black')]
    I += [(f'angle-clip-{i+1}', turn(clip, a), 'al') for i, a in enumerate(CLIP_ANG)]
    I += [(f'post-resistor-{i+1}', p, 'res') for i, p in enumerate(post_res)]
    I += [(f'mount-standoff-{i+1}', p, 'g10') for i, p in enumerate(so)]
    return I
def wand_items(tip_z=0.0, curved=False):
    ls, e, d, _ = curve_lead(curved); m = lambda p: p.translate((0, 0, tip_z))
    I = [('rod-tube', rod, 'g10'), ('resistive-tip', tip, 'black'), ('latch-ridge', ridge, 'peek'), ('guard-disc', guard, 'white'), ('grip', grip, 'g10'), ('lead', ls, 'black')]
    I += [(f'rod-resistor-{i+1}', p, 'res') for i, p in enumerate(rod_res)]
    I += [('clip-sleeve', along(sleeve0, e, d), 'white')] + [(f'clip-resistor-{i+1}', along(p, e, d), 'res') for i, p in enumerate(clip_res)]
    return [(n, m(p), c) for n, p, c in I]
def entry_items(): return cup_items(True) + wand_items(TIP_SEAT, True)
def asm(name, items):
    a = cq.Assembly(name=name)
    for n, p, c in items: a.add(p, name=n, color=cq.Color(*C[c]))
    a.export(O+name+'.step')
if __name__ == '__main__':
    asm('ASSEMBLY-cup', cup_items()); asm('ASSEMBLY-wand', wand_items()); asm('ENTRY-wand-in-cup', entry_items())
    json.dump(V, open(O+'volumes.json', 'w'), indent=1)
    for n, d in V.items(): print(f"{n:16s} {d['mat']:9s} {d['g']:8.1f} g  box {d['box']}")
    print('lead centerline', round(curve_lead(True)[3], 1), 'curved;', round(curve_lead(False)[3], 1), 'straight')
