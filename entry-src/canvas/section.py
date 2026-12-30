from r3 import *
W,H=1800,1210; WH='#FFFFFF'
s=1.4; Z0,AY=792,520; X=lambda z:Z0+s*z; Y=lambda r:AY+s*r; px=1/s
def dim(x1,y1,x2,y2,c=K):
    v=x1==x2; t=(lambda x,y:f'M{x-8},{y} H{x+8}') if v else (lambda x,y:f'M{x},{y-8} V{y+8}')
    return f'<path d="M{x1},{y1} L{x2},{y2} {t(x1,y1)} {t(x2,y2)}" stroke="{c}" stroke-width="2" fill="none"/>'
def lead(x1,y1,x2,y2): return f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" stroke="{M}" stroke-width="2"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="4.5" fill="{M}"/>'
g=f'<g transform="translate({Z0} {AY}) scale({s})">{cup_mm(px,"off",latched=True)}{wand_mm(SEAT,px,cut=True,lead_to=-505)}</g>'
g+=f'<path d="M{X(-505)-4},{AY-22} l10,14 l-14,14 l10,16" fill="none" stroke="{K}" stroke-width="2"/>'
# lander bond and ground
g+=f'<path d="M{X(560)},{Y(63.5)} V{AY+150} H{X(650)} v-24 v48 m10,-40 v32 m10,-24 v16" stroke="#1F5FA8" stroke-width="3.5" fill="none"/>'
# dimensions
g+=dim(X(-60),172,X(0),172)+dim(X(0),172,X(PAD_Z),172)+dim(X(90),212,X(608),212)+dim(X(PAD_Z),252,X(608),252)+dim(X(0),292,X(609.6),292)
g+=''.join(f'<path d="M{X(z):.0f},{y} V{y2}" stroke="#9AA6B2" stroke-width="1.2" stroke-dasharray="4 4"/>' for z,y,y2 in ((-60,172,Y(-93)),(0,172,Y(-66)),(PAD_Z,172,Y(-10)),(90,212,Y(-60)),(608,212,Y(-63))))
g+=dim(X(-280),796,X(SEAT),796)+dim(X(-480),796,X(-280),796)
# leaders
g+=lead(330,250,X(-43),Y(-6))+lead(330,372,X(158),Y(-12))+lead(330,665,X(-60),Y(55))+lead(700,672,X(90),Y(24))+lead(980,706,X(260),Y(53))
g+=lead(1500,700,X(470),Y(9))+lead(1215,704,X(SEAT-5),Y(4))+lead(1668,360,X(586),Y(-92))+lead(1704,495,X(600),Y(-61))
# ---- electrical path and lamp box circuit
g+=f'<path d="M64,856 H1736" stroke="#B8C3CE" stroke-width="2"/>'
y0=975; yb=1090
def w(d): return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="3"/>'
def res(x,y,ww,col='#C2500A',vert=False):
    return f'<rect x="{x-15}" y="{y-26}" width="30" height="52" rx="5" fill="#FFFFFF" stroke="{K}" stroke-width="3"/>' if vert else f'<rect x="{x-ww/2}" y="{y-16}" width="{ww}" height="32" rx="6" fill="#F6E3D2" stroke="{K}" stroke-width="3"/>'
def cap(x,y): return f'<rect x="{x-16}" y="{y-7}" width="32" height="14" fill="{PAPER}"/><path d="M{x-20},{y-7} h40 M{x-20},{y+7} h40" stroke="{K}" stroke-width="4"/>'
g+=f'<circle cx="80" cy="{y0}" r="14" fill="#AEB8C3" stroke="{K}" stroke-width="4"/>'+w(f'M94,{y0} H1100')
g+=res(225,y0,120)+res(420,y0,150)+res(690,y0,110)
g+=f'<path d="M540,{y0} h56" stroke="{PAPER}" stroke-width="10"/><circle cx="540" cy="{y0}" r="7" fill="#2B2B2B"/><path d="M590,{y0-13} v26" stroke="{K}" stroke-width="8"/><path d="M549,{y0} l12,-8 l8,14 l12,-12 l8,6" fill="none" stroke="#B42318" stroke-width="3"/>'
g+=w(f'M1100,{y0} H1420')+w(f'M800,{y0} V{yb} M885,{y0} V{yb} M970,{y0} V{yb} M1160,{y0} V{yb} M1245,{y0} V{yb} M1330,{y0} V{yb} M1420,{y0} V{yb} M800,{yb} H1456 M1456,{yb-20} v40 M1464,{yb-13} v26 M1472,{yb-6} v12')
tube=lambda x: f'<path d="M{x-16},1010 h32 l-16,22z M{x-16},1056 h32 l-16,-22z" fill="{PAPER}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
g+=cap(800,1032)+res(885,1032,0,vert=True)+tube(970)+res(1064,y0,80)
g+=res(1160,1008,0,vert=True)+f'<circle cx="1160" cy="1058" r="22" fill="#FFE3D3" stroke="{K}" stroke-width="3"/><path d="M1160,1036 V1050 M1150,1050 h20 M1150,1066 h20 M1160,1066 V1080" stroke="#C2500A" stroke-width="4"/>'
g+=cap(1245,1032)+res(1330,1032,0,vert=True)+tube(1420)
g+=f'<rect x="1500" y="926" width="236" height="186" rx="12" fill="none" stroke="{M}" stroke-width="2" stroke-dasharray="7 5"/>'
desc=('Cutaway of the cup with the wand seated, drawn to true proportions. A metal tube 127 millimetres across and 609.6 millimetres long holds a carbon foam lining 19 millimetres thick that starts 90 millimetres behind the rim. '
 'At the mouth are a flare, two layers of dust petals, and a centering guide whose throat ends in spring fingers. The guide leads the hollow resistive tip to a hollow resistive contact pad 370 millimetres deep on a 238 millimetre post holding three resistors. The wand holds nine resistors in series behind its 200 millimetre tip. '
 'Below, the circuit: hip clip, 0.6 gigaohm clip sleeve, 1.2 gigaohm rod, spark at the pad, 0.6 gigaohm post, then on the base board a 0.94 nanofarad capacitor, a 2 gigaohm bleed and a 1000 volt gas tube, each to the shell. A 10 megohm resistor leads to the lamp box, where a neon lamp, a 4.7 nanofarad capacitor, a second 2 gigaohm bleed and a 300 volt gas tube also go to the shell.')
b=f'<svg role="img" aria-label="{desc}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; display: block">{g}</svg>'
b+=f'<h1 style="position: absolute; left: 64px; top: 40px; width: 1400px; margin: 0; font-family: {HEAD}; font-size: 52px; line-height: 1.1; font-weight: 700; color: {K}">The wand in the cup, cut open</h1>'
b+=T(64,104,1600,'True proportions: one scale in both directions. Wand fully seated, black band hidden. In use the mouth points 10 to 20 degrees down.',21,M)
def L(x,y,w_,h,t='',al='left'): return T(x,y,w_,f'<b style="font-weight: 600; color: {K}">{h}</b>'+(f'<br>{t}' if t else ''),19,M,400,align=al)
C=lambda a,c,y,t: T(round((X(a)+X(c))/2)-200,y,400,t,19,K,600,align='center')
b+=C(0,PAD_Z,143,'370 mm to the contact pad')+T(round(X(-60))-200,158,190,'60 mm flare',19,K,600,align='right')+C(90,608,183,'518 mm of foam lining')+C(PAD_Z,608,223,'238 mm post')+C(0,609.6,263,'609.6 mm metal tube')
b+=C(-280,SEAT,800,'650 mm of wand ahead of the grip')+C(-480,-280,800,'200 mm grip')
b+=L(64,228,262,'Black seat band','Painted on the wand. Hidden inside the flare once seated.')+L(64,350,262,'Spring fingers','They ring the rod at the guide throat. A ridge clicks past them. A straight pull releases.')
b+=L(64,640,262,'Flare and dust petals','180 mm mouth. Two slit layers close round the rod.')
b+=L(590,674,230,'Centering guide','Cone to a 24 mm throat.')+L(880,708,260,'Foam lining, 19 mm','From 90 mm behind the rim.<br>Bore 82 mm.')
b+=L(1140,706,236,'Hollow tip and pad','Thin resistive caps, 200 and 24 mm. No metal near the spark.')+L(1420,702,320,'Post, 0.6 gigaohm','Three 200 megohm resistors. A hollow sleeve joins them to the pad, which gives 4 mm.')
b+=L(1672,330,110,'Lamp box','Hood and<br>green light')+L(1690,504,90,'Tube','127 mm')
b+=T(round(X(-170))-150,round(Y(22)),300,'Rod: 1.2 gigaohms<br>nine resistors in a row',18,K,600,align='center')
b+=T(1614,AY+160,110,'Lander',19,'#1F5FA8',600)
P=lambda x,y,w_,h,t='': T(x-w_//2,y,w_,f'<b style="font-weight: 600; color: {K}">{h}</b>'+(f'<br>{t}' if t else ''),18,M,align='center')
b+=T(64,876,900,'The electrical path, 2.4 gigaohms in all',24,K,700,HEAD)+T(770,876,290,'Base board',24,K,700,HEAD)+T(1130,876,360,'Lamp box',24,K,700,HEAD)
b+=P(88,1000,80,'Hip eyelet','and jaw')+P(225,1000,130,'Clip sleeve','0.6 G, six parts')+P(420,920,190,'Rod, 1.2 G')+P(420,1000,190,'nine parts')+P(572,1000,120,'Tip to pad','spark')+P(690,1000,120,'Post, 0.6 G','three parts')
b+=P(800,1100,84,'0.94 nF')+P(885,1100,84,'2 giga-','ohm')+P(970,1100,84,'Gas tube','1000 V')+P(1064,1000,96,'10 meg-','ohm')+P(1160,1100,90,'Neon lamp','4.7 kilohm')+P(1245,1100,76,'4.7 nF')+P(1330,1100,84,'2 giga-','ohm')+P(1420,1100,84,'Gas tube','300 V')+T(1478,1116,50,'Shell',18,M)
b+=T(1518,940,206,'<b style="font-weight: 600; color: #14202E">Run from lander power</b><br>Amber and green light, suit-audio tone, 40 V contact check.<br>0.5 W idle, 3 W active (estimate).',18,M)
b+=T(64,H-40,1672,'Lead: 1.1 m with the clip sleeve, shown broken off at the left. Concept drawing: nothing has been built or tested, and all figures are calculated.',17,M)
board('Section','The wand in the cup, cut open',W,H,b,PAPER)
