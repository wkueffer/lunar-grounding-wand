"""Shared revision 3 drawing parts. Sizes in mm come from rev3-spec.md, section 2, and rev5-spec.md, section 1.
Cup frame: x = depth z (metal rim 0, pad face 370), y = radius (down positive)."""
import math
from lib import *
K='#14202E'; M='#46535F'; PAPER='#EEF2F5'
CUP_R, CUP_RI, CUP_L = 63.5, 60.325, 609.6
PAD_Z, POST_L, BOARD_T = 370, 238, 1.6
LINE_Z, BORE_R = 90, 41.225
ROD_R, GRIP_R, GRIP_L, EXPOSED, ROD_IN, GUARD_R = 7.94, 19.05, 200, 650, 60, 50
TIP, PADL = 200, 24               # hollow resistive tip cap, hollow resistive pad cap
SEAT = 374                       # tip pressed 4 mm into the compliant pad
ANG = 15                         # mouth points 15 deg down (spec: 10 to 20)
assert PAD_Z+POST_L+BOARD_T == CUP_L and LINE_Z+518 == CUP_L-BOARD_T
def R(x0,x1,y0,y1,fill,sw,stroke=K,rx=0,extra=''):
    return f'<rect x="{x0:.2f}" y="{min(y0,y1):.2f}" width="{x1-x0:.2f}" height="{abs(y1-y0):.2f}" rx="{rx:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" {extra}/>'
def P(pts,fill,sw,stroke=K,sg=1):
    return '<path d="M'+' L'.join(f'{a:.2f},{sg*b:.2f}' for a,b in pts)+f'Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
def cup_mm(px,light='off',fine=True,lamp=True,latched=False):
    """cup cut open. px = one output unit in mm (for stroke widths)."""
    s=1.1*px; o=R(0,CUP_L,-CUP_RI,CUP_RI,'#C9D6E4',0,'none')
    for g in (-1,1):
        o+=R(LINE_Z,CUP_L-BOARD_T,g*BORE_R,g*CUP_RI,'#4A4F57',s*.6)
        if fine: o+=''.join(f'<circle cx="{z}" cy="{g*(46+(z//23%3)*5):.1f}" r="1.6" fill="#8A919B"/>' for z in range(104,600,23))
        o+=R(0,CUP_L,g*CUP_RI,g*CUP_R,'#7FA8D6',s)
        o+=P([(60,63.95),(60,67.45),(0,67.45),(-60,93.5),(-60,90),(0,63.95)],'#F4F1E8',s,sg=g)
        o+=P([(0,56),(0,59),(120,19.9),(120,18.9),(140,14),(160,14),(160,8.5),(155,8.5),(147,12),(140,12)],'#F4F1E8',s,sg=g)
        # two petal layers and the keeper ring
        o+=f'<path d="M-60,{g*93.5} V{g*24} Q-60,{g*9} -40,{g*9}" fill="none" stroke="#6B7785" stroke-width="{max(1.8*px,2):.2f}" stroke-linecap="round"/>'
        o+=R(-66,-60,g*88,g*93.5,'#F4F1E8',s*.8)
        o+=P([(368,23.5),(368,25),(383,10.5),(406,10.5),(406,7.94),(394,7.94),(394,8.5),(380,8.5)],'#F4F1E8',s*.8,sg=g)
        o+=R(596,608,g*8,g*20,'#F4F1E8',s*.7)
    o+=R(CUP_L,CUP_L+3.175,-CUP_R,CUP_R,'#7FA8D6',s*.6)
    o+=R(CUP_L-BOARD_T,CUP_L,-49,49,'#C77B3A',s*.4)
    o+=R(444,608,-7.94,7.94,'#D9CF9E',s*.8)+R(444,608,-6.35,6.35,'#F7F4E6',s*.4)
    o+=''.join(R(z,z+50.8,-4.5,4.5,'#C2500A',s*.5,rx=1.5) for z in (447,499.8,552.6))
    pf=PAD_Z+(4 if latched else 0)
    o+=R(394,444,-7.94,7.94,'#2B2B2B',s*.7)+R(395.5,442.5,-6.9,6.9,'#F7F4E6',s*.3)+R(444,464,-9,9,'#D9CF9E',s*.7)          # hollow resistive sleeve behind the pad, and its socket on the post tube
    o+=R(pf,394,-8,8,'#2B2B2B',s*.7,rx=1)+R(pf+2,392.5,-7,7,'#F7F4E6',s*.3)              # hollow resistive pad, pressed 4 when seated
    if lamp:
        o+=R(480,590,-111,-66,'#2A3643',s,rx=4)+P([(480,-111),(440,-111),(440,-103),(480,-98)],'#111111',s)
        o+=f'<circle cx="480" cy="-84" r="9" fill="#5A3A2E" stroke="#D8B4A4" stroke-width="{s:.2f}"/>'
        if light=='green': o+='<circle cx="535" cy="-88" r="30" fill="#5BE39A" opacity=".35"/>'
        o+=f'<circle cx="535" cy="-88" r="13" fill="{dict(green="#5BE39A",amber="#F2A93B").get(light,"#24333F")}" stroke="{K}" stroke-width="{s:.2f}"/>'
        o+=R(505,520,-66,-63.5,'#46535F',s*.5)+R(560,575,-66,-63.5,'#46535F',s*.5)
    return o
def wand_mm(tip,px,cut=False,lead_to=None):
    """one-piece wand. tip = z of the tip front. cut shows the resistors."""
    s=1.1*px; g0=tip-EXPOSED; back=g0-GRIP_L; o=''
    if lead_to is not None:
        o+=f'<path d="M{back},0 H{lead_to}" stroke="{K}" stroke-width="{17.5+2*px:.2f}"/><path d="M{back},0 H{lead_to}" stroke="#FF8A1F" stroke-width="17.5"/>'
    o+=R(back,g0,-GRIP_R,GRIP_R,'#3D5A50',s,rx=6)
    o+=R(g0-ROD_IN,tip-TIP,-ROD_R,ROD_R,'#D9CF9E',s)
    if cut:
        o+=R(g0-ROD_IN,tip-TIP,-6.35,6.35,'#F7F4E6',s*.4)
        step=52.8
        o+=''.join(R(tip-TIP-27-9*step+i*step,tip-TIP-27-9*step+i*step+50.8,-4.5,4.5,'#C2500A',s*.5,rx=1.5) for i in range(9))
    o+=f'<path d="M{tip-TIP},{-ROD_R} H{tip-4} Q{tip},{-ROD_R} {tip},{-ROD_R+4} V{ROD_R-4} Q{tip},{ROD_R} {tip-4},{ROD_R} H{tip-TIP}Z" fill="#2B2B2B" stroke="{K}" stroke-width="{s*.6:.2f}"/>'
    if cut: o+=R(tip-TIP,tip-1.5,-6.9,6.9,'#F7F4E6',s*.3,rx=2)              # hollow resistive cap
    rz=tip-SEAT+159.5
    o+=R(rz,rz+6,-9.5,9.5,'#7A4A9E',s*.6,rx=2)                       # latch ridge, just behind the spring fingers when seated
    o+=R(tip-SEAT-53,tip-SEAT-23,-ROD_R,ROD_R,'#111111',s*.4)          # black seat band, hidden inside the flare lip when seated
    o+=R(g0,g0+8,-GUARD_R,GUARD_R,'#E7E2D4',s,rx=3)
    return o
# ---- whole scene in the astronaut's units (340 per metre), feet at 0,0, facing right
U=.34                                   # units per mm
LIP=(204,-368)
u=(math.cos(math.radians(ANG)),-math.sin(math.radians(ANG)))
def at(z,r=0):
    """scene point of cup-frame (z,r)"""
    d=(z+60)*U; return (LIP[0]+d*u[0]-r*U*u[1], LIP[1]+d*u[1]+r*U*u[0])
HIP=(-34,-318); SW=(-132,-300)          # hip eyelet; grip bottom of the stowed wand
def ladder():
    o=''.join(f'<path d="M462,{y} H548" stroke="{LINE}" stroke-width="13"/><path d="M462,{y} H548" stroke="#AEB8C3" stroke-width="8"/>' for y in range(-700,0,100))
    for x in (462,548): o+=f'<path d="M{x},-760 V0" stroke="{LINE}" stroke-width="17"/><path d="M{x},-760 V0" stroke="#DCE2E8" stroke-width="11"/>'
    return o
RAILX=170; BACK=102                       # hand rail 230 mm ahead of the standing mark; crew start and finish 300 mm behind the mark
def rail():
    o=''.join(f'<path d="M{RAILX},{y} L462,{y-24}" stroke="{LINE}" stroke-width="11"/><path d="M{RAILX},{y} L462,{y-24}" stroke="#AEB8C3" stroke-width="6"/>' for y in (-600,-450))
    o+=f'<path d="M462,-760 V-500" stroke="{LINE}" stroke-width="23"/><path d="M462,-760 V-500" stroke="#8E6FB8" stroke-width="17"/>'
    o+=f'<path d="M{RAILX},-615 V-440" stroke="{LINE}" stroke-width="25" stroke-linecap="round"/><path d="M{RAILX},-615 V-440" stroke="#8E6FB8" stroke-width="18" stroke-linecap="round"/>'
    return o
def mount():
    a=at(200,CUP_R); b=at(560,CUP_R)
    return ''.join(f'<path d="M{p[0]:.0f},{p[1]:.0f} L462,{p[1]+30:.0f}" stroke="{LINE}" stroke-width="12"/><path d="M{p[0]:.0f},{p[1]:.0f} L462,{p[1]+30:.0f}" stroke="#AEB8C3" stroke-width="7"/>' for p in (a,b))
def cup_scene(light='off',latched=False,px=2.5):
    return f'<g transform="translate({LIP[0]} {LIP[1]}) rotate({-ANG}) scale({U}) translate(60 0)">{cup_mm(px,light,fine=False,latched=latched)}</g>'
def wand_scene(glove_xy,ang,px=2.5):
    """wand held at glove_xy (middle of the grip), ang up from horizontal"""
    return f'<g transform="translate({glove_xy[0]:.1f} {glove_xy[1]:.1f}) rotate({-ang}) scale({U})">{wand_mm(EXPOSED+GRIP_L/2,px)}</g>'
def lead2(d,sleeve=True):
    o=f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#FF8A1F" stroke-width="6" stroke-linecap="round"/>'
    if sleeve:   # last 350 of 1100 mm is the clip sleeve; sampled so every renderer draws it
        v=[float(a) for a in re.findall(r'-?\d+(?:\.\d+)?',d)]; p=[(v[i],v[i+1]) for i in range(0,8,2)]
        q=[tuple((1-t)**3*p[0][k]+3*(1-t)**2*t*p[1][k]+3*(1-t)*t*t*p[2][k]+t**3*p[3][k] for k in (0,1)) for t in (i/200 for i in range(201))]
        n=[0]
        for a,b in zip(q,q[1:]): n.append(n[-1]+math.dist(a,b))
        o+='<path d="M'+' L'.join(f'{x:.1f},{y:.1f}' for (x,y),l in zip(q,n) if l>=n[-1]*750/1100)+'" fill="none" stroke="#F6D9C2" stroke-width="7" stroke-linecap="round"/>'
    return o
def stowed(x,y,flap=True,ang=90):
    """wand in its open clips on the side of the backpack. (x,y) = rear of the grip"""
    o=''.join(f'<path d="M{x-24},{yy} H{x+24}" stroke="{LINE}" stroke-width="13" stroke-linecap="round"/><path d="M{x-24},{yy} H{x+24}" stroke="#9AA6B3" stroke-width="7" stroke-linecap="round"/>' for yy in (-354,-520))
    o+=f'<g transform="translate({x} {y}) rotate({-ang}) scale({U})">{wand_mm(EXPOSED+GRIP_L,2.5)}</g>'
    if flap: o+=f'<rect x="{x-29}" y="-610" width="58" height="262" rx="14" fill="#E3E8ED" fill-opacity=".38" stroke="{LINE}" stroke-width="3" stroke-dasharray="9 6"/>'
    return o
def eyelet(): return f'<circle cx="{HIP[0]}" cy="{HIP[1]}" r="10" fill="#AEB8C3" stroke="{LINE}" stroke-width="4"/><path d="M{HIP[0]-6},{HIP[1]+6} l-10,14 l10,6 l8,-14z" fill="#59636F" stroke="{LINE}" stroke-width="2.5"/>'
def shoulder_arm(glove_xy,elbow): return astro_arm([elbow,glove_xy])
def hipleads(active_rear):
    a=f'M{active_rear[0]:.0f},{active_rear[1]:.0f} C{active_rear[0]-55:.0f},{active_rear[1]+175:.0f} {HIP[0]-55},{HIP[1]+185} {HIP[0]},{HIP[1]}'
    b=f'M{SW[0]},{SW[1]} C{SW[0]-14},{SW[1]+150} {HIP[0]-14},{HIP[1]+130} {HIP[0]},{HIP[1]}'
    return lead2(b)+lead2(a)
def rear_of(glove_xy,ang):
    d=100*U; a=math.radians(ang); return (glove_xy[0]-d*math.cos(a), glove_xy[1]+d*math.sin(a))
def pose(step):
    """the astronaut at crew step 1..7; step 3 is the main picture"""
    light='green' if step in (3,4) else 'amber'
    latched=step in (3,4); o=ladder()+rail()+mount()+cup_scene(light,latched)
    if step==7:   # boots on the rung, near glove on the covered side rail; the cup is left out of this view
        lad=''.join(f'<path d="M340,{y} H456" stroke="{LINE}" stroke-width="13"/><path d="M340,{y} H456" stroke="#AEB8C3" stroke-width="8"/>' for y in range(-700,0,100))
        for x,c in ((340,'#DCE2E8'),(456,'#8E6FB8')): lad+=f'<path d="M{x},-760 V0" stroke="{LINE}" stroke-width="23"/><path d="M{x},-760 V0" stroke="{c}" stroke-width="17"/>'
        body=astro_back([(96,-430),(136,-570)])+stowed(*SW)+stowed(SW[0]+22,SW[1]+4)
        return lad+f'<g transform="translate(320 -100)">{body}{hipleads2()}{eyelet()}{shoulder_arm((136,-500),(62,-418))}</g>'
    back=BACK if step in (1,2,5) else 0
    far={4:[(96,-428),(RAILX,-505)],5:[(150,-440),(RAILX+BACK,-505)],6:[(96,-428),(RAILX,-505)]}.get(step)
    if step==1: g,ang,el=(-52,-316),32,(-70,-372)
    elif step==2: g,ang=(at(-790)[0]+back,at(-790)[1]),ANG; el=(-70,-372)
    elif step in (3,4): g,ang,el=at(-380),ANG,(-24,-358)
    elif step==5: g,ang,el=(at(-850)[0]+back,at(-850)[1]),ANG,(-76,-374)
    else: g,ang,el=(-92,-336),90,(-76,-392)
    o+=f'<path d="M92,2 V-24" stroke="#D24A3A" stroke-width="8"/><g transform="translate({-back} 0)">'+astro_back(far)     # red line: the standing mark
    if step==6:
        o+=stowed(*SW)+stowed(SW[0]+22,SW[1]+4)+hipleads2()+eyelet()+shoulder_arm((-100,-345),(-88,-398))+glove(*far[1],'#6E7A88')+'</g>'
        return o
    o+=stowed(*SW)+hipleads(rear_of(g,ang))+eyelet()+wand_scene(g,ang)+shoulder_arm(g,el)
    if far: o+=glove(*far[1],'#6E7A88')
    return o+'</g>'
def hipleads2():
    return ''.join(lead2(f'M{x},{SW[1]} C{x-14},{SW[1]+150} {HIP[0]-14},{HIP[1]+130} {HIP[0]},{HIP[1]}') for x in (SW[0],SW[0]+22))
