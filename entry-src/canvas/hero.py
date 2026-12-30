from r3 import *
import random
random.seed(4)
W,H=1800,1240; k=1.2; FX,GY=700,940
S=lambda p:(FX+k*p[0],GY+k*p[1])
pts=[(random.randint(20,1780),random.randint(16,620)) for _ in range(150)]
pts=[(x,y) for x,y in pts if not(40<x<820 and 30<y<215)]
stars=''.join(f'<circle cx="{x}" cy="{y}" r="{random.choice([1,1.3,1.8])}" fill="#fff" opacity="{random.choice([.35,.5,.75])}"/>' for x,y in pts)
def lead_line(a,b,c='#E8EDF3'): return f'<path d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}" stroke="{c}" stroke-width="2" fill="none"/><circle cx="{b[0]:.0f}" cy="{b[1]:.0f}" r="4" fill="{c}"/>'
def dim(a,b,off,label=''):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); nx,ny=-dy/L,dx/L
    p,q=(a[0]+nx*off,a[1]+ny*off),(b[0]+nx*off,b[1]+ny*off)
    t=lambda c:f'M{c[0]-nx*10:.0f},{c[1]-ny*10:.0f} L{c[0]+nx*10:.0f},{c[1]+ny*10:.0f}'
    return (f'<path d="M{p[0]:.0f},{p[1]:.0f} L{q[0]:.0f},{q[1]:.0f} {t(p)} {t(q)}" stroke="#F4F7FA" stroke-width="2.5" fill="none"/>'
            f'<path d="M{a[0]:.0f},{a[1]:.0f} L{p[0]:.0f},{p[1]:.0f} M{b[0]:.0f},{b[1]:.0f} L{q[0]:.0f},{q[1]:.0f}" stroke="#F4F7FA" stroke-width="1.5" stroke-dasharray="4 5" opacity=".6"/>')
glv,pad,lip=S(at(-380)),S(at(PAD_Z)),S(at(-60)); g0=S(at(-280)); tip=S(at(SEAT))
front=(FX+k*85,lip[1])
svg=stars+f'<path d="M0,800 L150,742 L330,782 L520,706 L760,776 L960,742 L1180,790 L1420,736 L1800,792 V1000 H0Z" fill="#232B35"/><path d="M0,{GY-44} Q420,{GY-72} 900,{GY-52} T1800,{GY-58} V1000 H0Z" fill="#6A717A"/>'
svg+=(f'<path d="M1384,96 L1800,70 V648 L1430,648 Z" fill="#B98A3C" stroke="{LINE}" stroke-width="4"/><path d="M1384,96 L1800,70 V250 L1398,262Z" fill="#D9DEE4" stroke="{LINE}" stroke-width="4"/>'
      f'<path d="M1500,648 L1330,{GY-30} M1690,648 L1352,{GY-34}" stroke="{LINE}" stroke-width="30" stroke-linecap="round"/><path d="M1500,648 L1330,{GY-30} M1690,648 L1352,{GY-34}" stroke="#C5CCD4" stroke-width="22" stroke-linecap="round"/><ellipse cx="1330" cy="{GY-16}" rx="112" ry="20" fill="#9AA3AE" stroke="{LINE}" stroke-width="4"/>')
svg+=f'<path d="M{FX-40},{GY+4} L{FX+80},{GY+2} L{FX+700},{GY+30} L{FX+40},{GY+20}Z" fill="#2B323B" opacity=".55"/>'
svg+=f'<g transform="translate({FX} {GY}) scale({k})">{pose(3)}</g>'
# dimensions
svg+=dim(glv,pad,104)+dim(g0,tip,-92)
y35=832
svg+=f'<path d="M{front[0]:.0f},{y35} H{lip[0]:.0f} M{front[0]:.0f},{y35-10} v20 M{lip[0]:.0f},{y35-10} v20" stroke="#F4F7FA" stroke-width="2.5" fill="none"/><path d="M{front[0]:.0f},640 V{y35-10} M{lip[0]:.0f},{lip[1]+60:.0f} V{y35-10}" stroke="#F4F7FA" stroke-width="1.5" stroke-dasharray="4 5" opacity=".6"/>'
# numbered callouts
def call(n,x,y,to): return lead_line((x,y),to)+num(n,x,y)
svg+=call(1,968,572,S(at(-190)))+call(2,565,790,S((-20,-180)))+call(3,462,300,S((-140,-570)))+call(4,1190,585,S(at(200,66)))+call(5,1215,330,S(at(535,-105)))+call(6,930,180,S((RAILX,-590)))
svg+=lead_line((1190,718),(pad[0],pad[1]+4),'#FFD27A')
desc=('An astronaut stands at the foot of a lander ladder holding a rigid one-piece 0.65 metre wand with no joints. The wand tip is seated in a foam-lined metal cup fixed beside the ladder, drawn cut open, with the mouth pointing slightly down. '
      'An insulated lead runs from the rear of the wand to a clip at the astronaut&#39;s hip. A second wand sits upright in open clips on the side of the backpack. A resistive rail is beside the cup, a lamp box with a hood sits on the cup, and its green light is on. '
      'Dimensions: about 0.75 metres from glove to the contact pad, 0.65 metres of wand ahead of the grip, and about 0.35 metres from the body to the cup mouth.')
body=f'<svg role="img" aria-label="{desc}" width="1800" height="1000" viewBox="0 0 1800 1000" style="position: absolute; left: 0px; top: 0px; display: block"><rect width="1800" height="1000" fill="{INK}"/>{svg}</svg>'
body+=f'<h1 style="position: absolute; left: 64px; top: 48px; width: 1000px; margin: 0; font-family: {HEAD}; font-size: 68px; line-height: 1.05; font-weight: 700; color: #F4F7FA">Keep the spark in the cup</h1>'
body+=T(64,132,510,'A crew member drains the charge on their suit through a short resistive wand before touching the lander.',24,'#C9D3DE')
def lab(x,y,w,t,al='left',c='#F4F7FA'): return T(x,y,w,t,24,c,400,align=al)
body+=lab(1000,648,240,'<b style="font-weight: 600">About 0.75 m</b><br>glove to spark')
body+=lab(928,268,205,'<b style="font-weight: 600">0.65 m wand</b><br>ahead of grip')
body+=lab(lip[0]+18,808,260,'<b style="font-weight: 600">About 0.35 m</b><br>glove and body to cup mouth')
body+=T(1020,724,230,'<b style="font-weight: 600">Spark spot</b>, 37 cm deep in the cup, at first touch',22,'#FFD27A')
body+=T(40,300,180,'Suit before contact<br><b style="font-weight: 600; color: #FFA95C">110,000 V from<br>the lander</b>',20,'#E8EDF3')
body+=T(1560,560,200,'<b style="font-weight: 600">Lander</b>',24,'#0C1420',500)
items=[('One-piece wand','Rigid, 0.9 m overall. No joint, slide or lock.'),('Lead and hip clip','1.1 m insulated lead to a bare eyelet on the hip.'),('Second wand','Same as the first, in open clips on the backpack.'),('Lined cup','Metal tube joined to the lander, carbon foam inside.'),('Lamp box','Neon lamp runs on the discharge. Green light and tone say done.'),('Resistive rail','For the free hand. Never a backup for a charged suit.')]
cells=''.join(f'<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-family: {HEAD}; font-size: 26px; font-weight: 600; color: #F4F7FA">{i+1}&ensp;{a}</div><div style="font-size: 20px; line-height: 1.35; color: #C9D3DE">{b}</div></div>' for i,(a,b) in enumerate(items))
body+=f'<div style="position: absolute; left: 0px; top: 1000px; width: 1800px; height: 240px; box-sizing: border-box; padding: 32px 64px 24px; background: #0C1420; display: flex; flex-direction: column; gap: 22px"><div style="display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 32px">{cells}</div><div style="font-size: 17px; color: #9FB0C2">Shown after the drain, with the green light on. Cup drawn cut open. Concept only: nothing has been built or tested, and all figures are calculated.</div></div>'
board('Main','In use at the lander',W,H,body,INK)
