import math,os,re
ROOT=os.path.dirname(os.path.abspath(__file__)); S=340.0
INK='#0C1420'; SUIT='#F1F4F7'; SHADE='#BFC8D3'; LINE='#1A2533'; OR='#FF8A1F'; BL='#58ABFF'
FONT="'Barlow', 'Segoe UI', Arial, sans-serif"; HEAD="'Barlow Semi Condensed', 'Arial Narrow', Arial, sans-serif"
def limb(pts,w,fill=SUIT,line=LINE,rings=()):
    d='M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in pts)
    o=f'<path d="{d}" fill="none" stroke="{line}" stroke-width="{w+7}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{fill}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    for i,t in rings:
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; x,y=x0+(x1-x0)*t,y0+(y1-y0)*t; L=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/L*w/2,(x1-x0)/L*w/2
        o+=f'<path d="M{x-nx:.0f},{y-ny:.0f} L{x+nx:.0f},{y+ny:.0f}" stroke="{line}" stroke-width="3" opacity=".55"/>'
    return o
def boot(x,y,fill=SUIT):
    return (f'<path d="M{x-36},{y-62} L{x+30},{y-62} Q{x+36},{y-40} {x+62},{y-32} Q{x+78},{y-26} {x+78},{y-12} L{x-40},{y-12} Q{x-44},{y-40} {x-36},{y-62}Z" fill="{fill}" stroke="{LINE}" stroke-width="3.5"/>'
            f'<rect x="{x-44}" y="{y-14}" width="124" height="15" rx="5" fill="#59636F" stroke="{LINE}" stroke-width="3"/>')
def glove(x,y,fill='#8C98A6'):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="27" fill="{fill}" stroke="{LINE}" stroke-width="3.5"/><path d="M{x-14:.0f},{y-6:.0f} Q{x:.0f},{y-16:.0f} {x+16:.0f},{y-8:.0f}" fill="none" stroke="{LINE}" stroke-width="3" opacity=".6"/>'
def astro_back(far_arm=None,legs='stand'):
    """parts drawn behind the wand. Feet at (0,0), facing right, 340 px per metre."""
    L={'stand':([(-14,-300),(-16,-170),(-42,-60)],[(12,-300),(38,-172),(26,-60)]),
       'walk':([(-10,-300),(-34,-175),(-96,-78)],[(12,-300),(66,-182),(62,-60)])}[legs]
    o=''
    if far_arm: o+=limb([(22,-462)]+far_arm,56,SHADE)+glove(*far_arm[-1],'#6E7A88')
    b=L[0][-1]; o+=limb(L[0],78,SHADE,rings=[(1,.25),(1,.5)])+(f'<g transform="rotate({22 if legs=="walk" else 0} {b[0]} {b[1]+60})">'+boot(b[0],b[1]+60,SHADE)+'</g>')
    o+=limb(L[1],84,SUIT,rings=[(0,.8),(1,.12),(1,.3)])+boot(L[1][-1][0],0)
    # life support pack
    o+=f'<rect x="-196" y="-566" width="142" height="246" rx="26" fill="{SHADE}" stroke="{LINE}" stroke-width="3.5"/><path d="M-196,-486 H-60 M-176,-540 H-96 M-176,-522 H-120" stroke="{LINE}" stroke-width="3" opacity=".45"/>'
    # torso
    o+=f'<path d="M-72,-500 Q-82,-400 -66,-306 Q0,-276 70,-306 Q88,-400 74,-496 Q44,-540 0,-540 Q-48,-540 -72,-500Z" fill="{SUIT}" stroke="{LINE}" stroke-width="3.5"/>'
    o+=f'<path d="M-72,-330 Q0,-302 78,-330" fill="none" stroke="{LINE}" stroke-width="5" opacity=".6"/><path d="M-69,-498 Q-79,-400 -63,-308 Q-46,-300 -34,-297 Q-52,-400 -42,-527 Q-60,-514 -69,-498Z" fill="{SHADE}" opacity=".8"/>'
    o+=f'<rect x="38" y="-470" width="52" height="76" rx="9" fill="#D7DDE4" stroke="{LINE}" stroke-width="3"/><path d="M50,-452 h28 M50,-438 h28" stroke="{LINE}" stroke-width="3" opacity=".6"/>'
    # helmet
    o+=f'<ellipse cx="6" cy="-532" rx="52" ry="14" fill="#8C98A6" stroke="{LINE}" stroke-width="3.5"/><circle cx="10" cy="-586" r="62" fill="{SUIT}" stroke="{LINE}" stroke-width="3.5"/>'
    o+=f'<path d="M22,-636 Q72,-630 74,-584 Q72,-544 24,-540 Q2,-588 22,-636Z" fill="#B9812E" stroke="{LINE}" stroke-width="3.5"/><path d="M36,-622 Q60,-612 62,-586" fill="none" stroke="#FFE3AE" stroke-width="5" stroke-linecap="round"/>'
    return o
def astro_arm(pts): return limb([(4,-462)]+pts,64,SUIT,rings=[(0,.75),(1,.2),(1,.42)])+glove(*pts[-1])
def wand(gx,gy,ang,grid='w',handle=.40,res=1.5,sc=S,stow=False):
    """gx,gy = front of the grip (guard). ang in degrees up from horizontal."""
    H,R=handle*sc,res*sc; t=.016*sc*1.9   # drawn 1.9x thick so it reads
    return (f'<g transform="translate({gx:.1f} {gy:.1f}) rotate({-ang})">'
      f'<rect x="{-H:.0f}" y="{-t*.95:.1f}" width="{H:.0f}" height="{t*1.9:.1f}" rx="{t*.9:.1f}" fill="#39485A" stroke="{LINE}" stroke-width="2.5"/>'
      f'<rect x="0" y="{-t/2:.1f}" width="{R:.0f}" height="{t:.1f}" rx="{t/2:.1f}" fill="url(#volt{grid})" stroke="{LINE}" stroke-width="2"/>'
      f'<path d="M{R-7:.0f},{-t/2:.1f} h2 a{t/2:.1f},{t/2:.1f} 0 0 1 0,{t:.1f} h-2 z" fill="#E9EEF3" stroke="{LINE}" stroke-width="1.5"/>'
      f'<rect x="-7" y="{-t*2.5:.1f}" width="12" height="{t*5:.1f}" rx="6" fill="#39485A" stroke="{LINE}" stroke-width="2.5"/></g>')
def cup(tx,ty,ang,sc=S):
    """tx,ty = where the wand tip rests (the pad face). Shell 16 cm wide inside, 46 cm deep, pad 42 cm in."""
    a=.42*sc; b=.04*sc; r=.08*sc; w=8; f=a-.17*sc
    o=f'<g transform="translate({tx:.1f} {ty:.1f}) rotate({-ang})"><rect x="{-a:.0f}" y="{-r-w/2:.0f}" width="{a+b:.0f}" height="{2*r+w:.0f}" fill="#23405E"/>'
    o+=f'<path d="M{-a:.0f},{-r-w/2:.0f} H{b+w/2:.0f} V{r+w/2:.0f} H{-a:.0f}" fill="none" stroke="{INK}" stroke-width="{w+5}" stroke-linejoin="round"/><path d="M{-a:.0f},{-r-w/2:.0f} H{b+w/2:.0f} V{r+w/2:.0f} H{-a:.0f}" fill="none" stroke="{BL}" stroke-width="{w}" stroke-linejoin="round"/>'
    o+=f'<rect x="1" y="{-r*.55:.0f}" width="7" height="{r*1.1:.0f}" rx="2" fill="#F4F7FA"/>'
    for g in (-1,1):
        o+=f'<path d="M{-a:.0f},{g*r:.0f} L{-a:.0f},{g*(r-7):.0f} L{-f:.0f},{g*7} L{-f:.0f},{g*12} L{-a+26:.0f},{g*r:.0f}Z" fill="#DCE3EA"/>'
        o+=f'<rect x="{-a-9:.0f}" y="{min(g*(r-4),g*(r+w+7)):.0f}" width="34" height="{w+11}" rx="8" fill="#DCE3EA" stroke="{INK}" stroke-width="2.5"/>'
    return o+'</g>'
def clip(x,y,k=1.0):
    """suit clip: ring on the suit, 20 cm resistor sleeve hanging from it"""
    return (f'<g transform="translate({x} {y}) rotate(-4) scale({k})"><rect x="-11" y="4" width="22" height="68" rx="11" fill="#F6D9C2" stroke="{LINE}" stroke-width="3.5"/>'
            f'<path d="M0,14 l0,5 l-6,4 l12,7 l-12,7 l12,7 l-12,7 l6,4 v6" fill="none" stroke="#C2500A" stroke-width="3" stroke-linejoin="round"/><circle cx="0" cy="0" r="10" fill="#AEB8C3" stroke="{LINE}" stroke-width="3.5"/></g>')
def spark(x,y,k=1.0):
    p=[(0,-26),(6,-8),(24,-12),(10,2),(22,18),(2,9),(-8,26),(-8,7),(-26,8),(-11,-3),(-20,-18),(-4,-9)]
    return f'<circle cx="{x}" cy="{y}" r="{46*k}" fill="#FFD27A" opacity=".22"/><circle cx="{x}" cy="{y}" r="{28*k}" fill="#FFE2A3" opacity=".35"/><path d="M'+' L'.join(f'{x+a*k:.1f},{y+b*k:.1f}' for a,b in p)+'Z" fill="#FFF6DC" stroke="#FFB52E" stroke-width="2"/>'
def grad(i,x2=1.5*S,a=OR,b=BL): return f'<linearGradient id="volt{i}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{x2:.0f}" y2="0"><stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="#C9A58F"/><stop offset="1" stop-color="{b}"/></linearGradient>'
def T(x,y,w,txt,size=20,color='#E8EDF3',weight=400,fam=FONT,align='left',lh=1.35,extra=''):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-family: {fam}; font-size: {size}px; line-height: {lh}; font-weight: {weight}; color: {color}; text-align: {align}; {extra}">{txt}</div>'
def board(name,title,w,h,body,bg):
    html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Semi+Condensed:wght@600;700&display=swap">
<style>
body{{margin:0}}
a{{color:#1F5FA8}}a:hover{{color:#174A84}}
</style>
</helmet>
<div style="position: relative; width: {w}px; height: {h}px; overflow: hidden; background: {bg}; font-family: {FONT}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
    assert '—' not in html and '–' not in html
    open(f'{ROOT}/project/{name}.dc.html','w').write(html)
    pv=html.replace('<script src="./support.js"></script>','').replace('<x-dc>','').replace('</x-dc>','').replace('<helmet>','').replace('</helmet>','')
    pv=re.sub(r'<script type="text/x-dc".*?</script>','',pv,flags=re.S); open(f'{ROOT}/{name}.preview.html','w').write(pv)
def num(n,x,y,on='dark'):
    f,t=('#F1F4F7','#0C1420') if on=='dark' else ('#14202E','#FFFFFF')
    return f'<circle cx="{x}" cy="{y}" r="19" fill="{f}" stroke="{t}" stroke-width="2"/><text x="{x}" y="{y+7}" text-anchor="middle" font-family="Barlow, Arial, sans-serif" font-size="21" font-weight="600" fill="{t}">{n}</text>'
# --- hidden-wand parts (2026-12-27)
def joints(n=5,res=1.5,sc=S,t=.016*S*1.9):
    """collars where the folding tubes meet, in the wand's own frame"""
    return ''.join(f'<rect x="{i*res*sc/n-6:.0f}" y="{-t*.72:.1f}" width="12" height="{t*1.44:.1f}" rx="3" fill="#DCE3EA" stroke="{LINE}" stroke-width="1.8"/>' for i in range(1,n))
def fwand(gx,gy,ang,grid='w',**k):
    return wand(gx,gy,ang,grid,**k)[:-4]+joints()+'</g>'
def pouch(col=None,open_=False,x=23,y=-246,rot=-11):
    """strap-on thigh pouch, 40 x 13 cm. col = colour of the ghosted wand inside when closed"""
    o=f'<g transform="translate({x} {y}) rotate({rot})">'
    o+=f'<path d="M-40,-34 H40 M-38,42 H38" stroke="{LINE}" stroke-width="12"/><path d="M-40,-34 H40 M-38,42 H38" stroke="#9AA6B3" stroke-width="6"/>'
    o+=f'<rect x="-25" y="-66" width="50" height="136" rx="12" fill="#CFD7DF" stroke="{LINE}" stroke-width="3.5"/>'
    if open_:
        o+=f'<rect x="-19" y="-61" width="38" height="20" rx="8" fill="#26313D"/><path d="M-25,-58 L-34,-92 Q-32,-98 -24,-98 L14,-98 Q22,-98 22,-92 L25,-58" fill="#E3E8ED" stroke="{LINE}" stroke-width="3"/><rect x="-14" y="-108" width="18" height="16" rx="4" fill="{OR}" stroke="{LINE}" stroke-width="2.5"/>'
    else:
        if col: o+=''.join(f'<rect x="{-17+i*7}" y="-24" width="5" height="86" rx="2.5" fill="{col}" opacity=".95"/>' for i in range(5))
        o+=f'<path d="M-25,-54 Q-25,-66 -13,-66 H13 Q25,-66 25,-54 V-30 Q0,-20 -25,-30Z" fill="#E3E8ED" stroke="{LINE}" stroke-width="3"/><rect x="-9" y="-34" width="18" height="15" rx="4" fill="{OR}" stroke="{LINE}" stroke-width="2.5"/>'
    return o+'</g>'
def hood(x,y,k=1.0,on=True):
    """flash lamp under a black hood, facing left toward the crew"""
    g=f'<circle cx="-6" cy="0" r="30" fill="#FF7A3C" opacity=".28"/>' if on else ''
    return (f'<g transform="translate({x} {y}) scale({k})">{g}<path d="M-26,-20 H22 Q28,-20 28,-14 V14 Q28,20 22,20 H-6 V-6 L-26,-12Z" fill="#111A25" stroke="#AEB8C3" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cx="-7" cy="3" r="10" fill="{"#FF7A3C" if on else "#4A2A1E"}" stroke="{"#FFD2B8" if on else "#8A6A5C"}" stroke-width="2.5"/></g>')
