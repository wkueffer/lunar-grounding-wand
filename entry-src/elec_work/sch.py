import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))   # the repository folder
# schematic SVG
o=[]
def L(x1,y1,x2,y2): o.append(f'<path d="M{x1} {y1}L{x2} {y2}"/>')
def T(x,y,s,a='middle',b=False): o.append(f'<text x="{x}" y="{y}" text-anchor="{a}"{" font-weight=\"bold\"" if b else ""}>{s}</text>')
def R(x,y,w=44): o.append(f'<rect x="{x-w/2}" y="{y-7}" width="{w}" height="14" fill="#fff"/>')
def RV(x,y,h=34): o.append(f'<rect x="{x-7}" y="{y-h/2}" width="14" height="{h}" fill="#fff"/>')
def C(x,y): L(x-11,y-4,x+11,y-4); L(x-11,y+4,x+11,y+4)
def dot(x,y): o.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#111"/>')
def box(x,y,w,h,s): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="#888" stroke-dasharray="4 3"/>'); T(x+8,y+15,s,'start',True)
box(4,2,654,94,'On the astronaut: suit and wand (path goes on at A)')
box(4,104,654,182,'On the lander: cup and lamp box')
y=50
dot(40,y); T(46,38,'suit, -110 kV','start'); L(40,y,40,60); C(40,64); L(40,68,40,78); L(30,78,50,78); T(58,70,'200 pF to lander','start')
L(40,y,160,y); o.append(f'<circle cx="166" cy="{y}" r="6" fill="#fff"/>'); T(166,36,'clip jaw'); L(172,y,590,y)
R(232,y); T(232,36,'clip sleeve'); T(232,76,'0.6 gigaohm')
T(320,36,'lead 1.1 m'); T(320,76,'resistive core'); R(415,y,60); T(415,36,'wand rod'); T(415,76,'1.2 gigaohm')
R(525,y,30); T(525,36,'hollow tip'); T(525,76,'0.1 to 10 megohm'); T(600,y+4,'A','start',True)
y=146
T(14,y+4,'A','start',True); L(26,y,42,y); o.append(f'<circle cx="46" cy="{y}" r="4" fill="#fff"/><circle cx="70" cy="{y}" r="4" fill="#fff"/>')
T(52,134,'spark gap'); L(74,y,356,y); o.append(f'<rect x="92" y="{y-10}" width="7" height="20" fill="#111"/>'); T(94,171,'pad')
R(150,y,50); T(150,134,'post'); T(156,171,'0.6 gigaohm')
def tube(x,l1,l2='gas tube'): L(x,y,x,246); o.append(f'<circle cx="{x}" cy="192" r="13" fill="#fff"/>'); L(x,179,x,188); L(x-7,188,x+7,188); L(x-7,196,x+7,196); L(x,196,x,205); T(x,266,l1); T(x,280,l2)
def capv(x,l): L(x,y,x,188); C(x,192); L(x,196,x,246); T(x,266,l)
def bleed(x): L(x,y,x,246); RV(x,192); T(x,266,'2 G'); T(x,280,'bleed')
L(400,y,612,y); dot(215,y); T(222,134,'pad node'); capv(215,'0.94 nF'); dot(268,y); bleed(268); dot(322,y); tube(322,'1000 V')
R(378,y); T(378,134,'10 M'); dot(440,y); T(448,134,'lamp node')
L(440,y,440,246); o.append('<circle cx="440" cy="180" r="12" fill="#fff"/><circle cx="436" cy="180" r="2" fill="#111"/><circle cx="444" cy="180" r="2" fill="#111"/>'); RV(440,220,28); T(424,178,'neon','end'); T(424,192,'lamp','end'); T(428,226,'4.7 k','end')
dot(505,y); capv(505,'4.7 nF'); dot(558,y); bleed(558); tube(612,'300 V')
L(130,246,612,246); R(172,246,30); T(166,232,'100 k sense'); [dot(x,246) for x in (215,268,322,440,505,558)]; L(130,246,130,254); L(118,254,142,254); L(123,259,137,259); L(127,264,133,264); T(112,256,'cup shell,','end'); T(112,270,'lander +100 V','end')
T(290,122,'base board'); T(530,122,'lamp box')
svg=('<svg viewBox="0 0 662 290" role="img" aria-label="Equivalent circuit. The suit, 200 picofarad to the lander, connects through the clip jaw, a 0.6 gigaohm clip sleeve, the resistive-core lead, a 1.2 gigaohm wand rod and a resistive tip to a spark gap. Beyond the gap are the contact pad, a 0.6 gigaohm post and the pad node. On the base board a 0.94 nanofarad capacitor, a 2 gigaohm bleed resistor and a 1000 volt gas tube run from the pad node to the cup shell. A 10 megohm resistor leads to the lamp node, which has four parallel paths to the same return: neon lamp with 4.7 kilohm, 4.7 nanofarad capacitor, a second 2 gigaohm bleed resistor and a 300 volt gas tube. All of the return current passes a 100 kilohm sense resistor to the cup shell." style="font:13px Arial;letter-spacing:.3px">'
 '<g stroke="#111" stroke-width="1.2" fill="none">'+''.join(s for s in o if not s.startswith('<text'))+'</g><g fill="#111" stroke="none">'+''.join(s for s in o if s.startswith('<text'))+'</g></svg>')
open(ROOT_+'/entry-src/elec_work/sch.svg','w').write(svg)
