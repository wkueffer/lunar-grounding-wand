"""Printed parts for the Van de Graaff bench, in mm. Run with CadQuery: python build.py  (writes the STL files here and checks them)
AXIS is the height of the wand above the ground plate, 6.5 inches: the tip knob then clears it by 6. PIPE is 1/2 inch CPVC, 5/8 inch outside."""
import cadquery as cq
AXIS, PIPE, KNOB, BOLT = 165.1, 15.9, 25.4, 5.2      # 10-32 bolt clearance 5.2
def base(w, d, t=6): return cq.Workplane('XY').box(w, d, t, centered=(True, True, False)).edges('|Z').fillet(8)
def column(w, d, h): return cq.Workplane('XY').box(w, d, h, centered=(True, True, False)).edges('|Z').fillet(4)
def stand():                                          # open-top saddle: the pipe drops in and slides
    s = base(90, 80).union(column(36, 30, AXIS + 12)); r = PIPE/2 + .8
    s = s.cut(cq.Workplane('YZ').center(0, AXIS).circle(r).extrude(40, both=True)).cut(cq.Workplane('XY').workplane(offset=AXIS).box(80, 2*r, 60, centered=(True, True, False)))
    return s.cut(cq.Workplane('XY').pushPoints([(-33, 28), (33, 28), (-33, -28), (33, -28)]).circle(2.5).extrude(6))
def pad_stand():                                      # the cup: a trough open at the top that centers the wand tip on the pad knob
    r = KNOB/2 + 1.0; L = 70.0
    s = base(110, 80).union(column(30, 44, AXIS + 20).translate((-30, 0, 0)))                                             # back wall, x -45 to -15
    t = cq.Workplane('YZ').workplane(offset=-16).center(0, AXIS).circle(r + 4).extrude(L)
    s = s.union(t).union(cq.Workplane('XY').box(16, 20, AXIS - 10, centered=(True, True, False)).translate((40, 0, 0)))    # trough and its front leg
    s = s.cut(cq.Workplane('YZ').workplane(offset=-15).center(0, AXIS).circle(r).extrude(L))                              # bore for the two knobs
    s = s.cut(cq.Solid.makeCone(r, r + 5, 18, pnt=cq.Vector(L - 16 - 18, 0, AXIS), dir=cq.Vector(1, 0, 0)))              # lead-in
    s = s.cut(cq.Workplane('XY').workplane(offset=AXIS + 4).box(L + 2, 60, 60, centered=(False, True, False)).translate((-15, 0, 0)))  # open top
    s = s.cut(cq.Workplane('YZ').workplane(offset=-60).center(0, AXIS).circle(BOLT/2).extrude(60))                        # pad bolt
    s = s.cut(cq.Workplane('YZ').workplane(offset=-25).center(0, AXIS).circle(6).extrude(10))                             # spring pocket behind the pad knob
    return s.cut(cq.Workplane('XY').pushPoints([(-48, 32), (48, 32), (-48, -32), (48, -32)]).circle(2.5).extrude(6))
def gauge(t): return cq.Workplane('XY').box(40, 40, t, centered=(True, True, False)).edges('|Z').fillet(5).union(cq.Workplane('XY').box(140, 14, t, centered=(False, True, False)).translate((15, 0, 0)))
if __name__ == '__main__':
    for n, s, q in (('wand-stand', stand(), 2), ('pad-stand', pad_stand(), 1), ('gap-gauge-10mm', gauge(10), 1), ('gap-gauge-15mm', gauge(15), 1)):
        cq.exporters.export(s, n + '.stl', tolerance=.05, angularTolerance=.15); b = s.val().BoundingBox(); v = s.val().Volume()/1000
        assert s.solids().size() == 1 and s.val().isValid(), n
        print(f'{n:16s} print {q} | {b.xlen:.0f} x {b.ylen:.0f} x {b.zlen:.0f} mm | solid volume {v:.0f} cm3')
    # fit: a knob on the axis must touch nothing, the pipe must drop in
    k = cq.Workplane('XY').sphere(KNOB/2)
    print('knob against trough, overlap mm3:', [round(pad_stand().intersect(k.translate((x, 0, AXIS))).val().Volume() if pad_stand().intersect(k.translate((x, 0, AXIS))).solids().size() else 0, 2) for x in (-2, 10, 25, 40)])
    p = cq.Workplane('YZ').center(0, AXIS).circle(PIPE/2).extrude(60, both=True); i = stand().intersect(p); print('pipe against stand, overlap mm3:', round(i.val().Volume(), 2) if i.solids().size() else 0)
