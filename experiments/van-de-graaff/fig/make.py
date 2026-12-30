"""Writes the four drawings: rig.svg, floor.svg, wand.svg, circuits.svg.  python3 make.py"""
INK, FOAM, SOFT, HOT = '#1d1719', '#f8cfd5', '#fdf0f2', '#b8320a'
def svg(name, w, h, label, body, text):
    t = ''.join('<text x="%g" y="%g" text-anchor="%s"%s%s>%s</text>' % (x, y, {'m': 'middle', 'e': 'end', 's': 'start'}[a], ' font-weight="600"' if 'b' in o else '', ' font-size="17"' if 's' in o else '', s) for x, y, a, o, s in text)
    open(name + '.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" font-family="Barlow,Helvetica,Arial,sans-serif" font-size="20" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"><rect width="{w}" height="{h}" fill="#fff" stroke="none"/>{body}<g fill="{INK}" stroke="none">{t}</g></svg>\n')
P = lambda d, **k: '<path d="%s"%s/>' % (d, ''.join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()))
B = lambda x, y, w, h, f='#fff', **k: '<rect x="%g" y="%g" width="%g" height="%g" fill="%s"%s/>' % (x, y, w, h, f, ''.join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()))
O = lambda x, y, r, f='#fff', **k: '<circle cx="%g" cy="%g" r="%g" fill="%s"%s/>' % (x, y, r, f, ''.join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()))
DASH = dict(stroke_dasharray='10 8')

# ---- rig
b = B(30, 556, 1230, 12, INK, stroke='none') + P('M155 165H60V200M60 235v10M60 280v10M60 325v10M60 370v36M60 442v114') + ''.join(B(50, y, 20, 35) for y in (200, 245, 290, 335)) + O(60, 424, 18)
b += B(215, 238, 30, 264, SOFT) + P('M224 238v264M236 238v264', stroke_width=1.5) + B(170, 502, 120, 54, SOFT) + O(230, 165, 75, SOFT) + P('M302 276V556M352 254V556') + O(302, 262, 14) + O(352, 240, 14)
b += P('M322 165H478', stroke=HOT, stroke_width=7) + P('M400 160V56', stroke_dasharray='3 8') + P('M392 68l8-14 8 14') + O(500, 165, 12) + P('M500 177V300') + B(450, 305, 250, 46, FOAM, stroke_width=1.5) + P('M475 302H675M475 354H675', stroke_width=6, stroke_linecap='butt') + P('M575 357V556')
b += P('M600 292V250M600 190V100H1235V282M1235 318V556', **DASH) + B(590, 190, 20, 60) + O(1235, 300, 18)
b += P('M660 300V235H680M740 235C755 235 755 262 768 262S780 235 792 235M850 235h12M920 235h18') + B(680, 225, 60, 20) + B(792, 225, 58, 20) + B(862, 225, 58, 20) + O(950, 235, 12, HOT, stroke='none')
b += O(1012, 235, 12) + P('M1024 235h8M1092 235h38v55M1130 350v38M1130 424v36M1130 500v56') + B(1032, 225, 60, 20) + B(1095, 290, 70, 60) + O(1130, 320, 15, HOT, stroke='none') + O(1130, 406, 18) + B(1095, 460, 70, 40, FOAM, **DASH)
b += P('M786 268h142M800 268v18M914 268v18M944 286h34M968 278l12 8-12 8') + P('M680 178v-10h412v10', stroke_width=1.5)
svg('rig', 1290, 620, 'The generator dome charges a foil and foam dummy through a pull-away link. A resistor string from the dome to ground sets the voltage. The wand then slides in and drains the dummy through a lamp and a charge meter.', b, [
 (230, 162, 'm', 'b', 'Dome'), (230, 186, 'm', '', 'negative'), (230, 536, 'm', '', 'Motor'), (82, 262, 's', 'b', 'Holding'), (82, 286, 's', 'b', 'string'), (82, 312, 's', '', '5 to 8'), (60, 431, 'm', '', 'V'), (88, 431, 's', '', 'voltage'),
 (414, 84, 's', '', 'cord'), (414, 136, 's', 'b', 'Link, lifts off'), (368, 440, 's', 'b', 'Safety gaps'), (368, 464, 's', '', '10 and 15 mm'), (575, 335, 'm', 'b', 'Dummy suit'), (592, 420, 's', '', 'foil, foam, foil'), (616, 88, 's', 'b', 'Dump hook, module 9'), (620, 226, 's', 's', '9'),
 (886, 156, 'm', 'b', 'Wand path, 2.4 gigaohms'), (710, 212, 'm', '', '1 clip'), (856, 212, 'm', '', '2, 3 wand'), (950, 212, 'm', '', 'tip'), (1006, 212, 'm', '', 'pad'), (1062, 212, 'm', '', '4 post'), (786, 316, 's', '', 'slides in by cord'), (1082, 327, 'e', 'b', 'Lamp box'),
 (1130, 413, 'm', '', 'Q'), (1100, 413, 'e', 'b', 'Charge meter 1'), (1082, 487, 'e', 'b', 'Light box, test 8 only'), (1235, 307, 'm', '', 'Q'), (1208, 276, 'e', '', 'Meter 2'), (645, 600, 'm', '', 'Ground plates, wired to the generator’s ground terminal and to a real earth ground')])

# ---- floor plan
b = B(150, 40, 900, 400, 'none', rx=16, stroke=HOT, stroke_dasharray='14 10') + B(240, 160, 180, 200, SOFT, stroke_width=1.5) + B(480, 130, 530, 270, SOFT, stroke_width=1.5) + P('M420 345h60') + O(350, 280, 48) + P('M302 280h-30v46') + O(328, 212, 8) + O(372, 212, 8)
b += B(500, 150, 100, 215, FOAM) + P('M386 316H524', stroke=HOT, stroke_width=7) + O(526, 316, 8)
b += P('M588 220h30c14 0 14 18 26 18s8-18 20-18M784 220h12') + B(664, 210, 120, 20) + O(804, 220, 8, HOT, stroke='none') + O(858, 220, 8) + P('M866 220h16') + B(882, 190, 110, 60) + O(76, 250, 24) + O(530, 490, 24) + P('M530 466V375', stroke_dasharray='4 9') + O(937, 490, 24) + P('M937 466V262', stroke_dasharray='4 9')
svg('floor', 1200, 560, 'Floor plan seen from above. Generator, dummy and wand sit in a row inside a dashed 4 foot line. The switch person stands outside the line behind the generator, the rig person beside the dummy, and the camera beside the meters.', b, [
 (350, 287, 'm', 'b', 'Dome'), (350, 190, 'm', 's', 'safety gaps'), (272, 346, 'm', 's', 'string'), (550, 262, 'm', 'b', 'Dummy'), (450, 304, 'm', '', 'link'), (734, 196, 'm', '', 'wand, slides'), (937, 216, 'm', '', 'meters,'), (937, 238, 'm', '', 'lights'), (745, 118, 'm', '', '4 x 8 ft ground plate'), (330, 148, 'm', '', '2 x 2 ft plate'),
 (600, 74, 'm', 'b', 'Line on the floor, 4 feet from anything that can be charged'), (76, 306, 'm', 'b', 'Switch'), (530, 540, 'm', 'b', 'Rig person, cords and hooks'), (937, 540, 'm', 'b', 'Record')])

# ---- wand, module, pad stand. 26 px to the inch in the lower drawing
def pipe(x, y, w, n):                                      # a pipe with n resistors, caps, screws
    s = P(f'M{x-22} {y}H{x+w+22}', stroke_width=2) + B(x, y-15, w, 30, 'none') + B(x-8, y-20, 24, 40, SOFT) + B(x+w-16, y-20, 24, 40, SOFT); g = (w-60)/n
    return s + ''.join(B(x+30+g*i+g*.14, y-9, g*.72, 18, FOAM, stroke_width=2) for i in range(n))
b = pipe(60, 92, 300, 3)
b += P('M30 470H1250', stroke_width=8, stroke_linecap='butt')
for x in (482, 768): b += P(f'M{x-16} 316v148h-24v6h80v-6h-24V316', fill='#fff') + P(f'M{x-16} 318v-26M{x+16} 318v-26')
b += pipe(170, 302, 676, 6) + O(859, 302, 14, HOT, stroke='none') + P('M148 302C104 302 116 250 60 250', stroke_width=4)
b += P('M1172 270v194h28v6H1000v-6h26V330h96V270z', fill='#fff') + P('M1026 330h-30l-8-14h134', fill='#fff') + O(1080, 302, 14) + P('M1094 302h110') + P('M1096 292l5 20 5-20 5 20 5-20 5 20', stroke_width=2) + P('M1182 290v24M1190 290v24')
b += P('M206 280V244H128M812 280V244H920', stroke_dasharray='3 7') + P('M138 237l-14 7 14 7M910 237l14 7-14 7', stroke_width=2)
b += P('M859 356h221M859 349v14M1080 349v14M482 496h598M482 489v14M768 489v14M1080 489v14', stroke_width=1.5) + P('M640 306v158M634 318l6-12 6 12M634 452l6 12 6-12', stroke_width=1.5)
svg('wand', 1280, 540, 'Top: a resistor module, three resistors in an 8 inch pipe with a screw through each cap. Bottom: the wand, a 26 inch pipe with six resistors and a knob for a tip, on two printed stands, facing the spring-loaded pad knob in the printed pad stand.', b, [
 (52, 52, 's', 'b', 'Resistor module, make 7'), (52, 142, 's', '', '8 in pipe, three 200 megohm resistors, 600 megohms'), (420, 86, 's', '', '10-32 screw through each cap, ring terminal inside, nut outside'), (420, 112, 's', '', 'Smooth solder joints. Caps pressed on, not glued'),
 (510, 256, 'm', 'b', 'Wand: 26 in pipe, six resistors, 1,200 megohms'), (40, 232, 's', '', 'to module 1'), (866, 232, 'm', '', 'cord'), (166, 232, 's', '', 'cord'), (884, 336, 's', '', 'tip'), (1090, 252, 'm', 'b', 'Pad stand (mock cup)'), (1066, 280, 'm', '', 'pad'), (1276, 280, 'e', 's', 'to module 4'), (930, 384, 'm', '', 'parked: 8 in or more'),
 (652, 400, 's', '', '6 1/2 in'), (625, 522, 'm', '', '11 in'), (924, 522, 'm', '', '12 in'), (1240, 510, 'e', '', 'ground plate')])

# ---- circuits
Rv = lambda x, y: B(x-10, y-28, 20, 56)                                  # resistor in a vertical line, centered on y
Rh = lambda x, y: B(x-28, y-10, 56, 20)
Cv = lambda x, y: B(x-20, y-5, 40, 10, '#fff', stroke='none') + P(f'M{x-20} {y-6}h40M{x-20} {y+6}h40')
lamp = lambda x, y: O(x, y, 16) + P(f'M{x-5} {y-8}v16M{x+5} {y-8}v16')
def led(x, y, up): return P(f'M{x-14} {y+12}h28l-14-24z' if up else f'M{x-14} {y-12}h28l-14 24z', fill=HOT, stroke_width=2) + P(f'M{x-14} {y-12 if up else y+12}h28')
dot = lambda x, y: O(x, y, 5, INK)
b = P('M60 90H330M60 440H330M110 90V440M220 90V440M320 90V440') + Rv(110, 190) + lamp(110, 300) + Cv(220, 265) + lamp(320, 215) + lamp(320, 300) + dot(60, 90) + dot(60, 440) + P('M400 40V520', stroke='#d9b9be', stroke_width=2)
b += P('M480 90H920M480 250H920M530 90V250M610 90V250M680 90V250M860 90V250') + Rv(530, 170) + led(610, 170, False) + led(680, 170, True) + Rh(780, 90) + Cv(860, 170) + dot(480, 90)
b += B(920, 60, 130, 220, SOFT) + P('M1050 110h70M1050 150h70') + B(1120, 60, 140, 330, SOFT) + B(920, 320, 130, 60, SOFT) + P('M1050 350h70')
b += P('M500 250V480M440 480H880') + Rv(500, 370) + dot(440, 480) + P('M600 250V320') + dot(600, 320) + P('M600 320L583 372', stroke_width=4) + dot(580, 380) + P('M580 380V480') + dot(630, 380) + P('M630 380H760M760 380V480') + Rh(700, 380) + B(745, 424, 30, 18, '#fff', stroke='none') + P('M738 424h44M748 434h24M738 444h44M748 454h24', stroke_width=2.5) + B(562, 304, 90, 92, 'none', stroke_dasharray='6 6', stroke_width=1.5)
b += P('M1155 390V440M1225 390V440') + O(1155, 456, 14, '#f0a500') + O(1225, 456, 14, '#2e8b3d')
svg('circuits', 1290, 540, 'Left: the lamp box. Right: the light box, with a 100 kilohm sense resistor, a converter, an Arduino, and a relay that puts 45 volts in series for the contact check.', b, [
 (46, 40, 's', 'b', 'Lamp box'), (46, 97, 'e', '', 'in'), (46, 447, 'e', '', 'out'), (128, 196, 's', 's', '4.7 k'), (134, 306, 's', 's', 'count'), (246, 262, 's', 's', '4.7'), (246, 282, 's', 's', 'nF'), (344, 264, 's', 's', 'guard'),
 (480, 40, 's', 'b', 'Light box'), (468, 97, 'e', '', 'IN'), (546, 236, 's', 's', '100 k'), (645, 122, 'm', 's', ''), (645, 80, 'm', 's', 'two red LEDs'), (780, 72, 'm', 's', '10 k'), (836, 200, 'e', 's', '10 nF'), (690, 274, 's', 's', 'REF, held at 2.5 V by two'), (690, 296, 's', 's', '10 k and 10 µF, see table'),
 (985, 176, 'm', 'b', 'ADS1115'), (932, 98, 's', 's', 'A0'), (932, 256, 's', 's', 'A1'), (1085, 104, 'm', 's', 'SDA'), (1085, 144, 'm', 's', 'SCL'), (1190, 210, 'm', 'b', 'Arduino'), (1190, 234, 'm', 'b', 'Uno'), (985, 357, 'm', '', 'Display'),
 (482, 376, 'e', 's', '100 k'), (662, 340, 's', 's', 'relay: 5V, GND, pin 7'), (612, 336, 's', 's', ''), (570, 420, 'e', 's', 'NC'), (622, 420, 's', 's', 'NO'), (700, 362, 'm', 's', ''), (712, 414, 'm', 's', '1 k'), (794, 446, 's', 's', '45 V, five 9 V'), (440, 508, 's', '', 'PLATE, to the ground plate'), (1155, 496, 'm', 's', 'amber'), (1225, 496, 'm', 's', 'green'), (1190, 518, 'm', 's', '330 ohm each')])
