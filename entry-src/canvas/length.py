from r3 import *
W,H=1800,1130
s=1.34; Z0,AY=800,455; X=lambda z:Z0+s*z; Y=lambda r:AY+s*r; px=1/s
def dim(a,c,y,col=K): return f'<path d="M{a:.0f},{y} H{c:.0f} M{a:.0f},{y-9} v18 M{c:.0f},{y-9} v18" stroke="{col}" stroke-width="2.5" fill="none"/>'
def lead(x1,y1,x2,y2): return f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" stroke="{M}" stroke-width="2"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="4.5" fill="{M}"/>'
g=f'<g transform="translate({Z0} {AY}) scale({s})">{cup_mm(px,"off",latched=False)}{wand_mm(380,px,lead_to=-560)}</g>'
gx=X(-420)
g+=f'<ellipse cx="{gx:.0f}" cy="{AY}" rx="66" ry="58" fill="#8C98A6" fill-opacity=".82" stroke="{K}" stroke-width="3"/>'
g+=f'<circle cx="{X(PAD_Z):.0f}" cy="{AY}" r="30" fill="#FFD27A" opacity=".45"/>'
g+=dim(gx,X(PAD_Z),708)+dim(X(0),X(PAD_Z),662)+''.join(f'<path d="M{x:.0f},{y} V714" stroke="#9AA6B2" stroke-width="1.2" stroke-dasharray="4 4"/>' for x,y in ((gx,AY+60),(X(PAD_Z),AY+14),(X(0),AY+86)))
g+=lead(gx+110,252,gx,AY-56)+lead(X(-150),252,X(-64),Y(-92))+lead(X(60),230,X(0),Y(-62))+lead(X(250),252,X(250),Y(-52))+lead(X(150),552,X(150),Y(5))+lead(X(505),552,X(376),Y(5))
g+=f'<path d="M64,758 H1736" stroke="#B8C3CE" stroke-width="2"/>'
desc='Cutaway to scale of glove, wand and cup. The wand is going in, its tip 40 millimetres short of the pad and the black band still showing. The glove is about 0.8 metres from the contact pad, which lies 42 centimetres inside the metal cup. Calculated electric fields with the wand going in are marked: glove, outside of the flare, metal rim, foam lining, rod in the cup and tip. The field is low at the suit and glove and high at the tip.'
b=f'<svg role="img" aria-label="{desc}" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position: absolute; left: 0px; top: 0px; display: block">{g}</svg>'
b+=f'<h1 style="position: absolute; left: 64px; top: 40px; width: 1500px; margin: 0; font-family: {HEAD}; font-size: 52px; line-height: 1.1; font-weight: 700; color: {K}">Why the spark stays far from the suit</h1>'
b+=T(64,104,1650,'The field is strongest at the tip, deep in the cup, so that is where the spark is wanted. Electric field with the wand going in, tip 40 mm short of the pad, in million volts per metre (MV/m), from a static field model.',21,M)
def F(x,y,name,val,w=250): return T(round(x-w/2),y,w,f'{name}<br><b style="font-weight: 600; color: {K}; font-size: 26px">{val}</b>',19,M,align='center')
b+=F(gx+130,190,'Glove','0.74 to 0.89')+F(X(-150),190,'Outside of flare','0.36 to 0.41',220)+F(X(60),168,'Metal rim','2.8 to 2.9',180)+F(X(250),190,'Foam lining','1.8 to 2.4')+F(X(150),556,'Rod in the cup','7.0 to 8.4',220)+F(X(505),556,'Tip','19',180)
b+=T(64,190,210,'Suit (not drawn)<br><b style="font-weight: 600; color: #14202E; font-size: 26px">0.28 to 0.30</b>',19,M)
b+=T(round(X(0))+8,632,300,'42 cm deep',19,K,600)
b+=T(round((gx+X(PAD_Z))/2)-250,716,500,'About 0.8 m from glove to spark',22,K,600,align='center')
cards=[('Distance','The wand puts about 0.8 m between the glove and the contact pad. Glove and body stay about 0.35 m from the cup mouth.'),
 ('A deep metal cup','The pad sits 42 cm behind the rim of a metal tube joined to the lander, with carbon foam inside. The suit and glove stay under 1 MV/m. Inside the cup the field is higher, on purpose.'),
 ('Resistance on both sides','At the first instant after settling: 27.5 kV across the clip sleeve, 55 kV along the rod and 27.5 kV across the post. The steady current is 0.046 mA at 110 kV.'),
 ('What can go wrong','A spark along the whole wand is the worst fault, and the lining does not help with it. Dust must be tested. So must spark speed: the first jolt puts up to 0.75 mA over the suit for a 0.3 ns spark, 2.1 mA for 0.17 ns and 5.4 mA if that spark is also wide.')]
b+='<div style="position: absolute; left: 64px; top: 784px; width: 1672px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px">'+''.join(f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-family: {HEAD}; font-size: 28px; line-height: 1.15; font-weight: 700; color: {K}">{h}</div><div style="font-size: 19px; line-height: 1.42; color: {M}">{t}</div></div>' for h,t in cards)+'</div>'
b+=T(64,H-52,1672,'Concept drawing, one scale in both directions. Nothing has been built or tested, and all figures are calculated.',17,M)
board('Length','Why the spark stays far from the suit',W,H,b,PAPER)
