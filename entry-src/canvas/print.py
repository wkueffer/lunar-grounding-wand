"""Print figures for the entry PDF: standalone SVG in points plus 2x PNG. Usage: python3 print.py"""
import subprocess
from r3 import *
from stepsdata import *
OUT=os.path.normpath(os.path.join(ROOT,'..','entry','fig'))
BK='#000000'
def tx(x,y,t,sz=8,anchor='start',bold=False): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""} fill="{BK}">{t}</text>'
def lines(x,y,ts,sz=8,anchor='start',boldfirst=False): return ''.join(tx(x,y+i*(sz+1),t,sz,anchor,boldfirst and i==0) for i,t in enumerate(ts))
def ln(*pts,dot=True):
    o='<path d="M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in pts)+f'" fill="none" stroke="{BK}" stroke-width=".6"/>'
    return o+(f'<circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="1.5" fill="{BK}"/>' if dot else '')
def dim(a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); nx,ny=-dy/L*3,dx/L*3
    return f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} M{a[0]-nx:.1f},{a[1]-ny:.1f} l{2*nx:.1f},{2*ny:.1f} M{b[0]-nx:.1f},{b[1]-ny:.1f} l{2*nx:.1f},{2*ny:.1f}" fill="none" stroke="{BK}" stroke-width=".7"/>'
def save(name,w,h,title,body):
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title}" width="{w}pt" height="{h}pt" viewBox="0 0 {w} {h}" font-family="Arial, Helvetica, sans-serif">'
         f'<title>{title}</title><rect width="{w}" height="{h}" fill="#FFFFFF"/>{body}</svg>\n')
    assert '\u2014' not in svg and '\u2013' not in svg
    open(f'{OUT}/{name}.svg','w').write(svg)
    subprocess.run(['rsvg-convert','-z','2','-o',f'{OUT}/{name}.png',f'{OUT}/{name}.svg'],check=True,timeout=60)
# ---- hero
def hero():
    k=.29; FX,GY=172,214
    S=lambda p:(FX+k*p[0],GY+k*p[1])
    b=(f'<defs><clipPath id="c"><rect x="100" y="0" width="240" height="220"/></clipPath></defs><g clip-path="url(#c)"><rect x="104" y="{GY}" width="232" height="4" fill="#9AA0A8"/>'
       f'<g transform="translate({FX} {GY}) scale({k})">{pose(3)}</g></g>')
    R_=344
    def right(y,ts,to,via=338): return lines(R_,y,ts,boldfirst=True)+ln((R_-3,y-3),(via,y-3),to)
    b+=right(14,['Resistive rail','for the free hand'],S((RAILX,-595)))
    b+=right(40,['Lamp box','neon lamp, amber and green'],S(at(540,-100)))
    b+=right(68,['Foam-lined metal cup','joined to the lander'],S(at(520,58)))
    b+=right(96,['Spark at first touch','42 cm inside the cup'],S(at(420)))
    a,c=S(at(-380,150)),S(at(420,150)); b+=dim(a,c)+f'<path d="M{S(at(-380))[0]:.1f},{S(at(-380))[1]:.1f} L{a[0]:.1f},{a[1]:.1f} M{S(at(420))[0]:.1f},{S(at(420))[1]:.1f} L{c[0]:.1f},{c[1]:.1f}" stroke="{BK}" stroke-width=".4" stroke-dasharray="2 2"/>'
    b+=right(124,['About 0.8 m','glove to spark'],((a[0]+c[0])/2+14,(a[1]+c[1])/2-4))
    b+=right(152,['0.7 m wand ahead of grip','one rigid piece, no joints'],S(at(-190,10)),318)
    y=186; a,c=(S((85,0))[0],y),(S(at(-60))[0],y); b+=dim(a,c)+f'<path d="M{a[0]:.1f},{GY-100} V{y} M{c[0]:.1f},{S(at(-60))[1]+16:.1f} V{y}" stroke="{BK}" stroke-width=".4" stroke-dasharray="2 2"/>'
    b+=lines(R_,183,['About 0.35 m','glove, body to cup'],boldfirst=True)+ln((R_-3,180),(c[0]+3,y),dot=False)
    def left(y,ts,to): return lines(4,y,ts,boldfirst=True)+ln((97,y-3),to)
    b+=left(30,['Second wand','in open clips on','the backpack, flap','over it'],S((-140,-545)))
    b+=left(112,['Hip clip','on a bare eyelet of','the suit'],S(HIP))
    b+=left(166,['1.1 m lead','insulated, with a','resistive clip sleeve'],S((-14,-215)))
    save('hero',496.8,223.2,'An astronaut at the foot of a lander holds a rigid one-piece wand seated in a foam-lined metal cup. A lead runs to a clip at the hip. A second wand rides on the backpack. A resistive rail is beside the cup and the green light is on. About 0.8 metres from glove to spark and 0.35 metres from body to cup mouth.',b)
# ---- section
def section():
    s=.40; Z0,AY=216,92; X=lambda z:Z0+s*z; Y=lambda r:AY+s*r; px=1.5
    b=(f'<g transform="translate({Z0} {AY}) scale({s})">{cup_mm(px,"off",latched=True)}{wand_mm(SEAT,px,cut=True,lead_to=-515)}</g>')
    b+=f'<path d="M{X(560)},{Y(63.5)} V{Y(63.5)+11} h14 v-6 v12 m3,-10 v8 m3,-6 v4" fill="none" stroke="{BK}" stroke-width=".8"/>'+tx(X(560)+23,Y(63.5)+14,'lander')
    b+=dim((X(0),26),(X(420),26))+tx(X(210),22,'420 mm, metal rim to contact pad',anchor='middle')
    b+=f'<path d="M{X(0)},29 V{Y(-66):.1f} M{X(420)},29 V{Y(-10):.1f}" stroke="{BK}" stroke-width=".4" stroke-dasharray="2 2"/>'
    b+=lines(4,11,['Black band on the rod,','hidden once seated'],boldfirst=True)+ln((100,8),(X(-44),Y(-7)))+lines(262,56,['Spring fingers','click at the ridge'],boldfirst=True,anchor='middle')+ln((272,68),(X(200),Y(-12)))
    b+=lines(4,38,['Lead, 1.1 m'],boldfirst=True)+ln((24,41),(X(-500),Y(-9)))
    b+=lines(64,56,['Grip and','guard disc'],boldfirst=True)+ln((88,68),(X(-330),Y(-17)))
    b+=lines(X(-175),Y(-46),['Rod 1.2 G,','10 resistors'],anchor='middle',boldfirst=True)
    b+=lines(398,11,['Lamp box: hood,','neon lamp, green light'],boldfirst=True)+ln((470,23),(X(585),Y(-90)))
    def low(x,y,ts,to,frm=None): return lines(x,y,ts,boldfirst=True)+ln(frm or (x+14,y-9),to)
    b+=low(4,126,['Flare and two','layers of petals'],(X(-61),Y(50)),(68,123))
    b+=low(150,146,['Centering','guide'],(X(70),Y(34)),(178,137))
    b+=low(214,146,['Foam lining 19 mm,','from 90 mm in'],(X(190),Y(53)),(250,137))
    b+=low(316,146,['Hollow tip,','160 mm, on pad'],(X(415),Y(4)),(340,137))
    b+=low(390,143,['Post, 0.6 gigaohm,','three resistors'],(X(520),Y(5)),(420,134))
    b+=lines(472,66,['127','mm','tube'],boldfirst=False)+ln((470,70),(X(606),Y(-61)))
    b+=dim((X(-480),171),(X(-280),171))+tx(X(-380),182,'200 mm grip',anchor='middle')+dim((X(-280),171),(X(SEAT),171))+tx(X(70),182,'700 mm of wand ahead of the grip',anchor='middle')
    save('section',496.8,187.2,'Cutaway of the cup with the wand seated, to true proportions. A metal tube 127 millimetres across with carbon foam lining, flare, dust petals, centering guide with spring fingers, black seat band, contact pad 420 millimetres deep, resistive post with three resistors, and the lamp box. The rod holds ten resistors behind a tip 160 millimetres long.',b)
# ---- steps
def steps():
    w=496.8/7; b=''
    for i,(n,cap,_,likely,lo,hi) in enumerate(STEPS):
        x=i*w; t=f'{i+1} {n}'+(f', {likely} s' if likely else '')
        b+=tx(x+w/2,8,t,8,'middle',True)
        b+=f'<svg x="{x+1:.2f}" y="11" width="{w-2:.2f}" height="55" viewBox="-215 -760 690 770" overflow="hidden"><rect x="-300" y="0" width="900" height="14" fill="#9AA0A8"/>{pose(i+1)}</svg>'
        b+=lines(x+w/2,75,cap.split('|'),8,'middle')
        if i: b+=f'<path d="M{x:.2f},12 V100" stroke="#BBBBBB" stroke-width=".5"/>'
    b+=tx(248.4,111,f'Likely {TOTAL[0]} s in all with a {MARGIN[0]} s margin (low {TOTAL[1]}, high {TOTAL[2]}). Climbing not timed. Estimates.',8,'middle')
    b+=tx(248.4,120,'Red line: the mark. Look for amber first. If it fails: push once more, then the second wand at the other cup.',8,'middle')
    save('steps',496.8,122.4,'Seven steps: draw the wand from its backpack clips, step to the mark and push it into the cup until it clicks, hold for the green light, free hand on the rail, step back and pull the wand out, stow it, and climb.',b)
hero(); section(); steps()
