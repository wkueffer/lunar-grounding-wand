"""Draws radio.svg. python3 make.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)); K = .72; X0 = 70; Y = 95
x = lambda mm: X0+mm*K; y = lambda mm: Y-mm*K
o = []; A = o.append
rect = lambda a, b, lo, hi, c, s='#1d1719', w=1: A(f'<rect x="{x(a):.1f}" y="{y(hi):.1f}" width="{(b-a)*K:.1f}" height="{(hi-lo)*K:.1f}" fill="{c}" stroke="{s}" stroke-width="{w}"/>')
line = lambda a, b, c, d, s='#1d1719', w=1, e='': A(f'<line x1="{x(a):.1f}" y1="{y(b):.1f}" x2="{x(c):.1f}" y2="{y(d):.1f}" stroke="{s}" stroke-width="{w}" {e}/>')
text = lambda a, b, t, c='middle', s=13, w=400: A(f'<text x="{x(a):.1f}" y="{y(b):.1f}" text-anchor="{c}" font-size="{s}" font-weight="{w}">{t}</text>')
for k in range(4):
    for sg in (1, -1): rect(70*k+1, 70*k+69, min(sg*44.4, sg*63.5), max(sg*44.4, sg*63.5), '#8d8488', '#5b5356')
for sg in (1, -1): rect(0, 370, min(sg*63.5, sg*67), max(sg*63.5, sg*67), '#c9d3dc'); rect(650, 1250, min(sg*47.3, sg*50.8), max(sg*47.3, sg*50.8), '#c9d3dc')
rect(-4, 0, -67, 67, '#c9d3dc'); rect(650, 654, -50.8, 50.8, '#c9d3dc'); rect(1, 649, -7.9, 7.9, '#fdf0f2', '#a3324b')
line(0, 0, 25, 0, '#a3324b', 3); line(625, 0, 650, 0, '#a3324b', 3); rect(-18, -4, -7, 7, '#e8b04a'); rect(654, 668, -7, 7, '#e8b04a')
line(668, 0, 1330, 0, '#1d1719', 2); line(1330, 0, 1330, -60, '#1d1719', 2); line(-18, 0, -60, 0, '#1d1719', 2); line(-60, 0, -60, -150, '#1d1719', 2); line(-60, -150, 1300, -150, '#1d1719', 2); line(1300, -150, 1300, -125, '#1d1719', 2)
rect(1262, 1398, -125, -60, '#fff'); text(1330, -88, 'Analyzer', s=13, w=700); text(1330, -108, '1 to 6.3 GHz', s=11); text(500, -143, 'long cable, along the floor', s=12)
def dim(a, b, h, t): line(a, h, b, h); [line(q, h-6, q, h+6) for q in (a, b)]; text((a+b)/2, h+7, t)
dim(0, 370, 92, 'cup 370 mm'); dim(370, 650, 92, '280 mm'); dim(650, 1250, 92, 'arm, 4 inch duct, 600 mm')
text(140, -85, 'foam rings, 70 mm each'); text(325, -85, 'bare 90'); text(510, 16, 'wand: plastic pipe'); text(510, -30, 'wire probe, 25 mm, inside each end', s=12); text(950, -28, 'cable with ferrites, inside the arm', s=12)
W, HH = 1090, 200
open(H+'/radio.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HH+20}" font-family="Helvetica,Arial,sans-serif" fill="#1d1719" role="img" aria-label="Radio test: a capped 5 inch duct lined with foam rings faces a capped 4 inch duct, joined by a plastic pipe, with the analyzer cabled to both"><rect width="{W}" height="{HH+20}" fill="#fff"/>{"".join(o)}</svg>')
