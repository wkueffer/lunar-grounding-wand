from r3 import *
W,H=1800,1250; k=.36   # px per mm, one scale for all four
PW,GAP=400,24
def tube(x0,x1,y,d,fill='#D9CF9E'): return R(x0,x1,y-d/2,y+d/2,fill,2,rx=3)
def grip(x0,x1,y): return tube(x0,x1,y,15,'#3D5A50')
def guard(x,y): return tube(x,x+6,y,36,'#E7E2D4')
def L(mm): return mm*k
def panel(i,inner,label):
    x=64+i*(PW+GAP)
    return f'<svg role="img" aria-label="{label}" width="{PW}" height="330" viewBox="0 0 {PW} 330" style="position: absolute; left: {x}px; top: 180px; display: block; border-radius: 6px"><rect width="{PW}" height="330" fill="#FFFFFF"/>{inner}</svg>'
def cap(x,y,t): return f'<text x="{x}" y="{y}" font-family="Barlow, Arial, sans-serif" font-size="18" fill="{M}">{t}</text>'
x0=38
# folding: five parts, shown part folded
pts=[(40,240),(104,200),(168,250),(232,200),(296,250),(360,215)]
fold=''.join(f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="{K}" stroke-width="11" stroke-linecap="round"/><path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="#D9CF9E" stroke-width="7" stroke-linecap="round"/>' for a,b in zip(pts,pts[1:]))
fold+=''.join(f'<circle cx="{a}" cy="{b}" r="10" fill="#FFFFFF" stroke="#B42318" stroke-width="3"/>' for a,b in pts[1:-1])
p1=cap(x0,36,'Unfolded')+grip(x0,x0+L(200),90)+tube(x0+L(200),x0+L(900),90,8)+''.join(tube(x0+L(200+140*n)-7,x0+L(200+140*n)+7,90,14,'#FFFFFF') for n in range(1,5))+guard(x0+L(200),90)+cap(x0,170,'Being folded')+fold+cap(x0,304,'Four joints')
# roll-out
coil=''.join(f'<circle cx="105" cy="232" r="{r}" fill="none" stroke="#8A6D3B" stroke-width="4"/>' for r in (14,24,34,44))
p2=cap(x0,36,'Unrolled')+grip(x0,x0+L(200),90)+tube(x0+L(200),x0+L(900),90,18,'#E5DCC0')+guard(x0+L(200),90)+cap(x0,170,'Rolled up')+coil+''.join(R(190+n*42,190+n*42+L(52.8)*1.6,222,240,'#C2500A',2,rx=3) for n in range(4))+cap(190,270,'rigid resistors')+cap(x0,304,'Resistors cannot roll')
# sliding grip: 900 long out, 790 stowed
p3=cap(x0,36,'Out, 900 mm')+tube(x0+L(60),x0+L(900),90,8)+grip(x0,x0+L(200),90)+guard(x0+L(200),90)+cap(x0,170,'Stowed, 790 mm')+f'<rect x="{x0}" y="214" width="{L(790):.0f}" height="36" rx="4" fill="none" stroke="{M}" stroke-width="2" stroke-dasharray="7 5"/>'+cap(x0+18,238,'stowed length only')+cap(x0,276,'Mechanism not drawn')+cap(x0,304,'One sliding part')
# fixed
p4=cap(x0,36,'In use and stowed, 900 mm')+grip(x0,x0+L(200),90)+tube(x0+L(200),x0+L(900),90,8)+guard(x0+L(200),90)+f'<path d="M{x0},130 H{x0+L(900)} M{x0},120 v20 M{x0+L(900)},120 v20" stroke="{K}" stroke-width="2.5" fill="none"/>'+cap(x0+120,158,'900 mm')+cap(x0,304,'No joint, slide or lock')
b=f'<h1 style="position: absolute; left: 64px; top: 40px; width: 1600px; margin: 0; font-family: {HEAD}; font-size: 52px; line-height: 1.1; font-weight: 700; color: {K}">Why the wand is one fixed piece</h1>'
b+=T(64,108,1672,'Four ways to carry a wand that keeps 0.7 m ahead of the glove. The cup is the same for all four. Drawings show the idea, not finished designs.',21,M)
b+=panel(0,p1,'Folding wand: a straight wand in five parts, and the same wand partly folded at four joints.')
b+=panel(1,p2,'Roll-out wand: a thicker tube unrolled, and the same tube rolled up, beside rigid resistor bodies that cannot roll.')
b+=panel(2,p3,'Sliding grip wand: 900 millimetres long when out and an outline of its 790 millimetre stowed length. The mechanism is not drawn.')
b+=panel(3,p4,'Fixed wand: one rigid piece 900 millimetres long, the same in use and stowed.')
cards=[('Folding','Not chosen','Shorter to carry.','The twelve rod resistors are rigid and fill most of the rod. Every joint would have to carry the resistive path, survive cold and stay clean.'),
 ('Roll-out','Not chosen','Smallest to carry.','Rigid resistor bodies, 52.8 mm long, do not roll. It would need a different resistive path that is not designed.'),
 ('Sliding grip','Fallback','790 mm stowed.','It adds a moving part that could bind with dust or cold. Kept as the fallback if carrying 900 mm fails in the mock-up.'),
 ('Fixed','Chosen','Draw it and use it. Nothing to set up or lock.','The longest to carry. Two ride in open clips on the backpack side, grip at the hip, under one flap each. The carry position still has to pass a mock-up.')]
b+=f'<div style="position: absolute; left: 64px; top: 534px; width: 1672px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: {GAP}px">'
for n,tag,good,why in cards:
    row=lambda h,t: f'<div style="font-size: 19px; line-height: 1.42; color: {M}"><b style="font-weight: 600; color: {K}">{h}</b> {t}</div>'
    b+=f'<div style="display: flex; flex-direction: column; gap: 10px; padding-right: 8px"><h2 style="margin: 0; font-family: {HEAD}; font-size: 34px; line-height: 1.15; font-weight: 700; color: {K}">{n}</h2><div style="font-size: 20px; font-weight: 600; color: {"#1B7F4B" if tag=="Chosen" else "#1F5FA8"}">{tag}</div>{row("For.",good)}{row("Against." if tag!="Chosen" else "The cost.",why)}</div>'
b+='</div>'
b+=T(64,868,1672,'Concept drawing, wands to one length scale with thickness enlarged. Reasons are design judgments. Nothing has been built or tested, and all figures are calculated.',17,M)
board('Options','Why the wand is one fixed piece',W,920,b,PAPER)
