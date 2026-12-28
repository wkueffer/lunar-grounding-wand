from r3 import *
from stepsdata import *
W,H=1800,1290
PW,PH=400,380; GAP=(1800-128-4*PW)//3
desc=['The astronaut stands 0.3 metres back from the mark and peels the wand out of its clips on the backpack.',
 'The astronaut aims the wand at the white flare of the cup with its tip at the mouth, still 0.3 metres back from the mark. The black band still shows.',
 'The wand is seated, the black band is hidden and the green light is on.',
 'With the wand still seated, the free hand rests on the resistive rail.',
 'The astronaut has stepped back and pulled the wand straight out of the cup, with the free hand still on the rail.',
 'Both wands are back in their clips on the backpack and the flap is closed. The free hand is on the rail.',
 'The astronaut climbs the ladder with one hand on the resistive rail.']
def pos(i): return 64+(i%4)*(PW+GAP), 132+(i//4)*560
b=f'<h1 style="position: absolute; left: 64px; top: 40px; width: 1600px; margin: 0; font-family: {HEAD}; font-size: 52px; line-height: 1.1; font-weight: 700; color: {K}">Seven steps at the ladder foot</h1>'
for i,(n,_,long,likely,lo,hi) in enumerate(STEPS):
    x,y=pos(i)
    b+=(f'<svg role="img" aria-label="Step {i+1}. {desc[i]}" width="{PW}" height="{PH}" viewBox="-296 -790 870 826" style="position: absolute; left: {x}px; top: {y}px; display: block; background: {INK}; border-radius: 6px">'
        f'<rect x="-700" y="0" width="1700" height="60" fill="#6A717A"/>{pose(i+1)}</svg>')
    t=f'Likely {likely} s ({lo} to {hi})' if likely else 'Not timed'
    b+=T(x,y+PH+12,PW,f'{i+1}. {n}',30,K,700,HEAD)+T(x+PW-240,y+PH+18,240,t,19,'#1F5FA8',600,align='right')+T(x,y+PH+54,PW,long,19,M)
x,y=pos(7)
b+=f'<div style="position: absolute; left: {x}px; top: {y}px; width: {PW}px; height: {PH}px; box-sizing: border-box; border: 2px solid #B8C3CE; border-radius: 6px; background: #FFFFFF; padding: 24px 26px; font-size: 20px; line-height: 1.42; color: {M}"><div style="font-family: {HEAD}; font-size: 30px; font-weight: 700; color: {K}; margin-bottom: 10px">If something fails</div><div style="margin-bottom: 12px"><b style="color: {K}">First:</b> push once more.</div><div style="margin-bottom: 12px"><b style="color: {K}">Then:</b> stow it, step across, and use the second wand at the other cup. A drained suit gives no new blink.</div><div style="margin-bottom: 12px"><b style="color: {K}">No lamp and no green</b>: treat as not connected, and do not count.</div><div><b style="color: {K}">Both tries fail:</b> keep off all metal and call the lander.</div></div>'
b+=T(x,y+PH+12,PW,f'Total {TOTAL[0]} s likely',30,K,700,HEAD)+T(x,y+PH+54,PW,f'Low {TOTAL[1]} s, high {TOTAL[2]} s. Includes a {MARGIN[0]} s margin ({MARGIN[1]} to {MARGIN[2]}). Climbing is not timed.',19,M)
b+=T(64,H-92,1672,'<b style="font-weight: 600; color: #14202E">Indoors first:</b> clip both jaws to the hip eyelet, meter each wand from eyelet to tip, lay the wands in the clips, close the flaps. Cup heaters on at least 12 hours before first use.',19,M)
b+=T(64,H-52,1672,'Times are estimates and nobody has tried the steps. Nothing has been built or tested, and all figures are calculated. Green light and tone mean done. The lamp, band and click do not prove the suit is safe.',17,M)
board('Steps','Seven steps at the ladder foot',W,H,b,PAPER)
