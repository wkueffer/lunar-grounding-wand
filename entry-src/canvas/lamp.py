import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))   # the repository folder
from r3 import *
import sys; sys.path.insert(0,os.environ.get('ANALYSIS',ROOT_+'/analysis'))
from drain_split import sim
W,H=1800,1130; O='#C2500A'; B='#1F5FA8'; G='#1B7F4B'; LAMP='#FF7A3C'; RW=2.4e9
import drain_split as ds
ds_rows=lambda r: [(0,110e3)]+[(a[0],a[1]) for a in r['rows']]
r1=sim(keep=True,T=11.); r2=sim(keep=True,T=11.,lamp=False); live,dead=ds_rows(r1),ds_rows(r2); t100,t100d,tl=r1['t100'],r2['t100'],r1['last']; vl=min(live,key=lambda q:abs(q[0]-tl))[1]
fl=[]
ds_src=__import__('inspect').getsource(sim).replace("flashes=len(fl)","flashes=len(fl),fl=fl"); ns={'np':ds.np,'expm':ds.expm}; exec(ds_src,ns); fl=[(t,0) for t in ns['sim'](T=11.)['fl']]
print(len(fl),'flashes, last',tl,vl,'100 V at',t100,'| dead lamp',t100d)
assert (len(fl),round(tl,1),round(vl,-1),round(t100,1),round(t100d,1))==(149,2.4,820,4.0,8.7)
# --- circuit
x0,y0,yb=84,290,480
s=''
def wire(d): return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="3"/>'
def zig(x,y,v=True): return f'<g transform="translate({x} {y}) rotate({0 if v else -90})"><rect x="-12" y="-28" width="24" height="56" fill="{PAPER}"/><path d="M0,-29 v6 l-9,5 l18,9 l-18,9 l18,9 l-18,9 l9,5 v6" fill="none" stroke="{K}" stroke-width="3" stroke-linejoin="round"/></g>'
def cap(x,y): return f'<rect x="{x-14}" y="{y-6}" width="28" height="12" fill="{PAPER}"/><path d="M{x-18},{y-6} h36 M{x-18},{y+6} h36" stroke="{K}" stroke-width="4"/>'
s+=wire(f'M{x0+10},{y0} H770 '+' '.join(f'M{x},{y0} V{yb}' for x in (140,232,322,512,602,688,770))+f' M140,{yb} H806 M806,{yb-18} V{yb+18}')
s+=f'<path d="M814,{yb-12} v24 M822,{yb-6} v12" stroke="{K}" stroke-width="3"/><rect x="{x0-8}" y="{y0-44}" width="18" height="88" rx="5" fill="#F4F7FA" stroke="{K}" stroke-width="3"/><path d="M30,{y0} H{x0-10} M{x0-26},{y0-8} l14,8 l-14,8" fill="none" stroke="{O}" stroke-width="4"/>'
tube=lambda x: f'<path d="M{x-16},362 h32 l-16,22z M{x-16},410 h32 l-16,-22z" fill="{PAPER}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M{x-18},392 l6,-6 h24 l6,-6" fill="none" stroke="{K}" stroke-width="3"/>'
s+=cap(140,386)+zig(232,386)+tube(322)+zig(416,y0,False)+cap(602,386)+zig(688,386)+tube(770)
s+=f'<g transform="translate(512 326) scale(.62)"><rect x="-14" y="-28" width="28" height="56" fill="{PAPER}"/><path d="M0,-29 v6 l-9,5 l18,9 l-18,9 l18,9 l-18,9 l9,5 v6" fill="none" stroke="{K}" stroke-width="4.6" stroke-linejoin="round"/></g>'
s+=f'<circle cx="512" cy="386" r="44" fill="{LAMP}" opacity=".22"/><circle cx="512" cy="386" r="27" fill="#FFE3D3" stroke="{K}" stroke-width="3"/><path d="M512,359 V376 M500,376 h24 M500,396 h24 M512,396 V413" stroke="{O}" stroke-width="4"/>'
s+=f'<path d="M96,590 H368 M464,590 H806" stroke="{M}" stroke-width="2"/><path d="M96,582 v8 M368,582 v8 M464,582 v8 M806,582 v8" stroke="{M}" stroke-width="2"/>'
# --- chart
cx,cy,cw,ch=960,236,760,392; tmax=11; X=lambda t: cx+t/tmax*cw; Y=lambda v: cy+ch*(math.log10(2e5)-math.log10(max(v,30)))/(math.log10(2e5)-math.log10(30))
s+=f'<rect x="{cx}" y="{Y(100):.0f}" width="{cw}" height="{cy+ch-Y(100):.0f}" fill="{G}" opacity=".10"/>'
for v in (100,1e3,1e4,1e5): s+=f'<path d="M{cx},{Y(v):.1f} H{cx+cw}" stroke="{G if v==100 else "#CBD4DD"}" stroke-width="{2.5 if v==100 else 1.5}"/>'
def curve(p):
    q=[]
    for t,v in p:
        if t>tmax or v<34: break
        if not q or X(t)-q[-1][0]>2: q.append((X(t),Y(v)))
    return 'M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in q)
s+=f'<path d="{curve(dead)}" fill="none" stroke="{M}" stroke-width="2.5" stroke-dasharray="8 6"/><path d="{curve(live)}" fill="none" stroke="{B}" stroke-width="4"/>'
fy=cy+ch+16; s+=f'<rect x="{cx}" y="{fy}" width="{cw}" height="34" rx="4" fill="#14202E"/>'+''.join(f'<path d="M{X(t):.1f},{fy+4} v26" stroke="{LAMP}" stroke-width="2.4"/>' for t,_ in fl)
s+=f'<path d="M{X(tl):.1f},{fy} V{Y(vl):.1f}" stroke="{O}" stroke-width="2" stroke-dasharray="4 4"/><circle cx="{X(tl):.1f}" cy="{Y(vl):.1f}" r="8" fill="{PAPER}" stroke="{O}" stroke-width="3.5"/><circle cx="{X(t100):.1f}" cy="{Y(100):.1f}" r="8" fill="{G}" stroke="{PAPER}" stroke-width="2"/><circle cx="{X(t100d):.1f}" cy="{Y(100):.1f}" r="7" fill="{PAPER}" stroke="{M}" stroke-width="3"/>'
s+=f'<path d="M64,776 H1736" stroke="#B8C3CE" stroke-width="2"/>'
b=f'<svg role="img" aria-label="Left: the lamp circuit. On the base board behind the post, a 0.94 nanofarad capacitor, a 2 gigaohm bleed and a 1000 volt gas tube each join the pad circuit to the cup shell. A 10 megohm resistor leads to the lamp box, where a neon lamp with a 4.7 kilohm resistor, a 4.7 nanofarad capacitor, a second 2 gigaohm bleed and a 300 volt gas tube also join the shell. Right: chart of suit voltage over 11 seconds. It falls from 110,000 volts to 100 volts in {t100:.1f} seconds. The lamp makes about 150 flashes and the last comes at {tl:.1f} seconds with the suit still at about 820 volts. If the lamp never lights the suit reaches 100 volts at {t100d:.1f} seconds." width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; display: block">{s}</svg>'
b+=f'<h1 style="position: absolute; left: 64px; top: 40px; width: 1500px; margin: 0; font-family: {HEAD}; font-size: 52px; line-height: 1.1; font-weight: 700; color: {K}">The discharge lights its own lamp</h1>'
b+=T(64,106,1400,'It needs no lander power. A glow means charge is flowing. It does not mean the suit is safe.',21,M)
Pl=lambda x,y,w,h,t='',al='left',sz=18: T(x,y,w,f'<b style="font-weight: 600; color: {K}">{h}</b>'+(f'<br>{t}' if t else ''),sz,M,align=al)
b+=Pl(28,192,150,'Contact pad','through the post')+Pl(356,228,120,'10 megohms','','center')+Pl(94,502,92,'0.94 nF','','center',17)+Pl(188,502,88,'2 giga- ohms','bleed','center',17)+Pl(277,502,90,'Gas tube','1000&nbsp;V','center',17)
b+=Pl(462,502,100,'Neon lamp','near 90 V','center',17)+Pl(562,502,80,'4.7 nF','stores a flash','center',17)+Pl(644,502,88,'2 giga- ohms','bleed','center',17)+Pl(726,502,88,'Gas tube','300&nbsp;V','center',17)+Pl(786,440,60,'Shell','','left',17)
b+=T(96,598,272,'On the base board, behind the post',17,M,align='center')+T(464,598,342,'In the lamp box',17,M,align='center')
b+=T(64,644,780,f'<b style="font-weight: 600; color: {K}">No single break stops the drain.</b> If the 10 megohm part or the lamp wire opens, the board drains the suit alone in about 8.5 s, with no lamp.',19,M)
b+=T(64,712,800,f'<b style="font-weight: 600; color: {K}">The path.</b> 2.4 gigaohms from hip clip to base board: 0.6 clip sleeve, 1.2 rod, 0.6 post.',19,M)
b+=T(cx,178,cw,'Suit voltage after contact (110,000 V, 200 pF)',22,K,600)
for v,t in ((1e5,'100,000 V'),(1e4,'10,000 V'),(1e3,'1,000 V'),(100,'100 V')): b+=T(cx-118,round(Y(v))-12,106,t,17,G if v==100 else M,600 if v==100 else 400,align='right')
for t in range(0,12,1): b+=T(round(X(t))-30,fy+40,60,f'{t} s',17,M,align='center')
b+=T(cx-118,fy+4,106,'Lamp',17,O,600,align='right')
b+=T(round(X(tl))+16,round(Y(vl))-40,330,f'<b style="font-weight: 600; color: {O}">Last blink, {tl:.1f} s.</b> About 820 V left',18,M)
b+=T(round(X(t100))-128,round(Y(100))+6,116,f'<b style="font-weight: 600; color: {G}">{t100:.1f} s</b>',18,M,align='right')+T(round(X(t100d))-120,round(Y(100))-62,190,f'Lamp never lights:<br>{t100d:.1f} s',18,M)
cards=[('It shows that charge flowed','About 150 flashes: a steady glow for about 1 s, then slowing blinks. If contact is lost at 1, 2 or 3 s, the suit keeps about 13,900 V, 1,800&nbsp;V or 290&nbsp;V.'),
       ('Dark does not mean safe','The last blink comes at 2.4 s with about 820 V left. Wait for the green light and tone, due at about 4 s. If the lights are dark at both cups, push anyway and count 15 from the first blink. No blink: treat the suit as not connected.'),
       ('Still to test','Whether the glow can be seen in sunlight under its black hood. The lamp and its parts in cold: the box is heated to 233 K. The firing voltages of real lamps.')]
b+='<div style="position: absolute; left: 64px; top: 806px; width: 1672px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">'+''.join(f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-family: {HEAD}; font-size: 28px; line-height: 1.15; font-weight: 700; color: {K}">{h}</div><div style="font-size: 19px; line-height: 1.42; color: {M}">{t}</div></div>' for h,t in cards)+'</div>'
b+=T(64,1052,1672,'Circuit model: 200 pF suit at 110,000 V, 2.4 gigaohms in the path, lamp firing at 90 V and going out at 60 V. Across the lamp spread, 100 V comes at 3.8 to 5.3 s. Plasma current is left out: with 28 nA the suit is at about 180 V at 4 s and reaches 100 V at about 19 s. Nothing has been built or tested, and all figures are calculated.',17,M)
board('Lamp','The discharge lights its own lamp',W,H,b,PAPER)
