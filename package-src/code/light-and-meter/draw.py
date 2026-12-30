"""The two schematics as SVG, in the style of entry-src/elec_work/sch.py. python3 draw.py"""
W = []
def start(): W.clear()
def L(*pts): W.append('<path d="M' + 'L'.join(f'{x} {y}' for x, y in pts) + '" fill="none"/>')
def T(x, y, s, a='middle', b=False, size=None):
    W.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="#111" stroke="none"' + (' font-weight="bold"' if b else '') + (f' font-size="{size}"' if size else '') + f'>{s}</text>')
def rect(x, y, w, h, fill='#fff'): W.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
def Rh(x, y, w=44): rect(x-w/2, y-7, w, 14)
def Rv(x, y, h=36): rect(x-7, y-h/2, 14, h)
def Cv(x, y):                     # capacitor on a vertical wire centred at y
    W.append(f'<rect x="{x-13}" y="{y-4}" width="26" height="8" fill="#fff" stroke="none"/>'); W.append(f'<path d="M{x-13} {y-4}H{x+13}M{x-13} {y+4}H{x+13}" fill="none"/>')
def dot(x, y): W.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#111"/>')
def gnd(x, y): L((x-12, y), (x+12, y)); L((x-7, y+5), (x+7, y+5)); L((x-3, y+10), (x+3, y+10))
def ic(x, y, w, h, *lines):
    rect(x, y, w, h)
    y0 = y + h/2 - (len(lines)-1)*8 + 4
    for i, s in enumerate(lines): T(x+w/2, y0+16*i, s, b=(i == 0))
def box(x, y, w, h, s):
    W.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="#888" stroke-dasharray="4 3"/>'); T(x+8, y+16, s, 'start', True)
def diodes(x1, x2, y):            # an anti-parallel pair on a branch from x1 to x2
    for dy, d in ((-11, 1), (11, -1)):
        L((x1, y), (x1, y+dy), (x2, y+dy), (x2, y)); m = (x1+x2)/2
        W.append(f'<path d="M{m-7*d} {y+dy-7}L{m+7*d} {y+dy}L{m-7*d} {y+dy+7}Z" fill="#fff"/>'); L((m+7*d, y+dy-7), (m+7*d, y+dy+7))
def arrow(x, y, d='r'):
    k = 1 if d == 'r' else -1
    W.append(f'<path d="M{x} {y}l{-9*k} -5v10z" fill="#111"/>')
def save(name, w, h):
    open(name, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="font:13px Arial" stroke="#111" stroke-width="1.2"><rect width="{w}" height="{h}" fill="#fff" stroke="none"/>' + ''.join(W) + '</svg>')

# ------------------------------------------------ circuit 1
start()
T(20, 24, 'Circuit 1: the green light on the cup (lamp box and base board, lander power)', 'start', True, 15)
box(10, 40, 1080, 225, 'Path, as now, except the flash pickup')
y = 100
T(20, y+18, 'from the post', 'start'); L((20, y), (430, y)); dot(110, y); dot(190, y); dot(270, y)
Rh(330, y); T(330, y-14, '10 M'); T(150, y-14, 'pad node')
for x, a, b in ((110, '0.94 nF', ''), (190, '2 G', 'bleed'), (270, '1000 V', 'gas tube')):
    L((x, y), (x, 215)); (Cv(x, 155) if a.endswith('nF') else Rv(x, 155)); T(x-18, 152, a, 'end'); T(x-18, 168, b, 'end'); dot(x, 215)
for x, a, b in ((430, 'neon lamp', '+ 4.7 k'), (540, '4.7 nF', ''), (620, '2 G', 'bleed'), (700, '300 V', 'gas tube')):
    L((x, y), (x, 215)); (Cv(x, 155) if a.endswith('nF') else Rv(x, 155)); T(x+17, 152, a, 'start'); T(x+13, 168, b, 'start'); dot(x, 215)
L((430, y), (700, y)); dot(430, y); dot(540, y); dot(620, y); T(430, y-14, 'lamp node')
L((110, 215), (900, 215)); dot(900, 215); T(900, 203, 'SENSE POINT', b=True)
ic(770, 85, 170, 62, 'flash pickup', 'photodiode at the neon', 'light only, no wire'); T(0, 0, '')

box(10, 280, 1080, 280, 'The new electronics')
L((900, 215), (900, 350)); dot(900, 310); dot(900, 350)
# R_inj: two 200 k in parallel, vertical
L((900, 350), (900, 420)); Rv(900, 385); L((900, 350), (935, 350), (935, 420), (900, 420)); Rv(935, 385); dot(900, 420)
T(950, 382, 'R inj', 'start', True); T(950, 398, '2 x 200 k', 'start'); T(950, 414, '(100 k)', 'start')
T(912, 434, 'node M', 'start', True)
# floating source across R_inj
ic(690, 292, 150, 36, 'AQY212EH switch'); L((840, 310), (900, 310)); L((690, 310), (660, 310))
ic(510, 286, 150, 48, '40 V regulator', 'TPS7A4001-EP'); L((510, 310), (480, 310))
ic(300, 286, 180, 48, '2 x TMA 2415D', 'in series, floating 60 V'); L((300, 310), (270, 310)); T(265, 306, '24 V', 'end'); T(265, 322, 'from 28 V bus', 'end')
L((390, 334), (390, 362), (860, 362), (860, 420), (900, 420)); T(640, 356, 'source return, tied to M'); T(875, 303, '+', 'middle', True)
# sense resistor and diodes, M to shell
L((900, 420), (900, 520)); Rv(900, 470); gnd(900, 520); T(915, 466, 'R s 100 k 0.1%', 'start', True); T(915, 482, 'sense, to shell', 'start')
L((900, 438), (1040, 438), (1040, 448)); L((1040, 492), (1040, 520), (900, 520)); diodes(1015, 1065, 448) if False else None
for x, d in ((1028, 1), (1055, -1)):
    L((1040, 448), (x, 448), (x, 492), (1040, 492))
    W.append(f'<path d="M{x-7} {470-7*d}L{x} {470+7*d}L{x+7} {470-7*d}Z" fill="#fff"/>'); L((x-7, 470+7*d), (x+7, 470+7*d))
T(1040, 540, 'BAS416 pair')
L((1040, 438), (1115, 438), (1115, 473)); Cv(1115, 477); L((1115, 481), (1115, 520), (1040, 520)); T(1125, 500, '100 nF', 'start')
# readout chain
dot(900, 438); L((900, 438), (790, 438)); Rh(775, 438, 30); L((760, 438), (740, 438)); T(775, 424, '10 k'); arrow(740, 438, 'l')
ic(620, 410, 120, 56, 'OPA189', 'gain 50'); L((620, 438), (580, 438)); arrow(580, 438, 'l')
ic(470, 410, 110, 56, 'ADS1220', '175 per s'); L((470, 438), (430, 438)); arrow(430, 438, 'l')
ic(250, 390, 180, 112, 'MSP430FR5969-SP', 'times the pulses,', 'fits each 1 s record,', 'drives the lights')
L((340, 390), (340, 376), (765, 376), (765, 328)); arrow(765, 328, 'r') if False else None; T(536, 390, 'pulse on / off (to AQY212EH input)')
L((840, 310), (840, 510), (600, 510)); dot(840, 310); Rh(720, 510); T(720, 498, '40 V readback divider'); L((600, 510), (430, 495)) if False else L((600, 510), (445, 510), (445, 490), (430, 490))
L((330, 502), (330, 530), (460, 530)); Rh(500, 530, 80); L((540, 530), (870, 530), (870, 438), (900, 438)); T(500, 548, 'self-test: 200 M from a logic pin')
ic(40, 388, 150, 56, 'two switches', 'in series per light'); L((250, 416), (190, 416)); arrow(190, 416, 'l')
T(40, 468, 'green, amber (LEDs),', 'start'); T(40, 484, 'tone line to suit audio.', 'start'); T(40, 500, 'One switch from a pin,', 'start'); T(40, 516, 'one from an AC-coupled', 'start'); T(40, 532, 'heartbeat.', 'start')
T(20, 585, 'Power in: lander 28 V to regulators and to isolated converters (+/-5 V and +/-2.5 V analog rails, 3.3 V logic). Nothing built; values calculated.', 'start')
save('circuit1-green-light.svg', 1180, 600)

# ------------------------------------------------ circuit 2
start()
T(20, 24, 'Circuit 2: the voltmeter in the grip (own cells, floats with the wand)', 'start', True, 15)
box(130, 45, 760, 440, 'Meter cartridge, behind the hand, inside the G-10 grip')
y = 130
T(20, y-30, 'lead from', 'start'); T(20, y-14, 'clip sleeve', 'start'); L((20, y), (230, y)); dot(190, y)
T(190, y-14, 'node L', b=True)
# CD4053B selector: L to G or to +14.4
W.append(f'<circle cx="230" cy="{y}" r="4" fill="#fff"/>'); L((233, y-2), (284, 160)); W.append('<circle cx="290" cy="158" r="4" fill="#fff"/><circle cx="290" cy="102" r="4" fill="#fff"/>')
T(262, 80, 'CD4053B (20 V, -55 C)', b=True)
L((294, 158), (600, 158), (600, y)); T(640, 176, 'off: L joined to G', 'start')
L((294, 102), (380, 102), (380, 190)); T(300, 93, 'check: L raised to +14.4 V', 'start')
# cells
ic(345, 190, 180, 48, 'voltage doubler', 'diodes + CD4053B, read back')
L((380, 238), (380, 262))
for i in range(2):
    yy = 262 + 30*i; L((368, yy), (392, yy)); L((374, yy+9), (386, yy+9)); L((380, yy+9), (380, yy+30 if i < 1 else yy+28))
T(400, 282, '2 x LS14250', 'start', True); T(400, 298, '7.2 V', 'start')
L((380, 320), (380, 330), (600, 330), (600, 158)); dot(600, 158)
dot(600, y); L((600, y), (650, y)); Rh(690, y, 80); L((730, y), (960, y)); T(702, y+24, 'R s 100 k 0.1%', b=True)
T(600, y-14, 'node G', b=True); T(905, y-30, 'to rod', 'start'); T(905, y-14, '1.2 G', 'start')
# clamps
L((600, y), (600, 62), (850, 62), (850, y)) if False else None
dot(645, y); dot(760, y); L((645, y), (645, 82)); L((760, y), (760, 82)); diodes(645, 760, 82); T(702, 58, 'BAS416 pair')
dot(190, y); L((190, y), (190, 270)); gnd(190, 270) if False else None
ic(150, 270, 160, 62, 'clamp diodes', 'L to +14.4 and to G', 'BAS416')
L((310, 290), (325, 290), (325, 180), (380, 180)); dot(380, 180)
# readout
L((760, y), (760, 215)); arrow(760, 215, 'r') if False else W.append('<path d="M760 215l-5 -9h10z" fill="#111"/>')
ic(690, 215, 140, 56, 'OPA2333A-EP', 'x1 and x50')
L((760, 271), (760, 300)); W.append('<path d="M760 300l-5 -9h10z" fill="#111"/>')
ic(660, 300, 200, 96, 'MSP430FR5969-SP', 'ADC12, 200 per s', 'reads the cup pulses,', 'or makes its own')
L((660, 320), (630, 320), (630, 150), (300, 150)) if False else None
L((660, 345), (550, 345), (550, 120), (300, 120)); W.append('<path d="M300 120l9 -5v10z" fill="#111"/>'); T(545, 362, 'select, level-shifted', 'end')
ic(420, 390, 190, 56, 'TPS7A4001-EP', '3.0 V for logic'); L((380, 330), (380, 418), (420, 418)); dot(380, 330); L((610, 418), (660, 380)) if False else L((610, 418), (640, 418), (640, 370), (660, 370))
ic(150, 380, 190, 80, 'heater + sensor', 'holds 233 K', 'from the same cells'); L((340, 418), (380, 418)); dot(380, 418)
L((760, 396), (760, 425)); W.append('<path d="M760 425l-5 -9h10z" fill="#111"/>')
ic(650, 425, 225, 48, 'red HIGH, amber NO PATH,', 'green LOW (rear face)')
T(20, 512, 'All circuit returns go to node G. Nothing connects to the lander: the loop closes only through suit, lead, rod and cup. Nothing built; values calculated.', 'start')
save('circuit2-grip-meter.svg', 980, 525)
