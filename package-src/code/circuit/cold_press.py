"""How hard a latched wand still presses the pad when everything has shrunk, from random draws. python3 cold_press.py
Same stack as check 7 of cad/check.py: latch ridge to tip face on the wand, latch to pad face through guide, shell, post, sleeve and pad on the cup. All of it is calculated from assumed shrinkage; nothing is measured.
Shrinkage from room temperature to 55 K, percent (range drawn evenly): aluminum .40 to .41, PEEK .90 to 1.05, carbon-filled PEEK tip .60 to 1.05, glass-epoxy lengthwise .21 to .30, silicone 1.5 to 2.5. A cup heated to 233 K keeps .33 to .36 of the aluminum figure, .25 to .31 of the PEEK and glass-epoxy figures, .65 to .85 of the silicone figure.
Machining and glue lines: 0.25 mm (one standard deviation) on the whole stack."""
import numpy as np
N=400000; rg=np.random.default_rng(20261229); U=lambda a,b:rg.uniform(a,b,N)
DEPTH,PAD,RIDGE,TIP=370.,24.,213.5,200.
AL,PK,CP,GL,SI=U(.0040,.0041),U(.0090,.0105),U(.0060,.0105),U(.0021,.0030),U(.015,.025); HA,HP,HS=U(.33,.36),U(.25,.31),U(.65,.85); TOL=rg.normal(0,.25,N)
def press(cup,guide,p,hot,nominal=False):
    al,pk,cp,gl,si,ha,hp,hs,tol=(.00405,.010,.010,.0025,.020,.0014/.00405,.28,.75,0) if nominal else (AL,PK,CP,GL,SI,HA,HP,HS,TOL)
    a,b,s=(ha,hp,hs) if hot else (1,1,1); post,sl=(238.,50.) if cup=='sleeve' else (188.,0.); ring=40. if guide=='glass' else 160.      # glass: only the finger ring stays PEEK
    wand=TIP*cp+(RIDGE+p-3-TIP)*gl; grow=-(DEPTH+post)*al*a+(post-PAD-sl)*gl*b+sl*pk*b+PAD*si*s+ring*pk*b+(160-ring)*gl*b
    return p-wand-grow+tol
if __name__=='__main__':
    print('nominal, sleeve, PEEK guide, 3 mm: cup at 55 K %.2f, at 233 K %.2f (cad/check.py prints 0.4 and 0.8)'%tuple(press('sleeve','peek',3,h,True) for h in (0,1)))
    print('press left, mm: middle (1 in 100 below)                  cup heated to 233 K                 cup also at 55 K')
    for cup in ('sleeve','shorter cup'):
        for guide in ('peek','glass'):
            for p in (3,4,5):
                o=[]
                for h in (1,0): x=press(cup,guide,p,h); o.append(f'{np.median(x):.1f} ({np.percentile(x,1):.1f}), under 0.5: {100*np.mean(x<.5):5.1f}%')
                print(f'  {cup:12s} {guide:6s} guide, pressed {p} mm warm      '+'     '.join(o))
