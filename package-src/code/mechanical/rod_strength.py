"""First hand check of the wand as a beam (2026-12-27), for longer rods with no long tip. Section 10 of check.py replaces it for the present wand. FR4/G-10 5/8 x 1/2 in tube. E 18.6 GPa and 260 MPa bending strength are my conservative assumptions, to be replaced by the maker's sheet."""
import math
D,d=.015875,.0127; I=math.pi/64*(D**4-d**4); A=math.pi/4*(D*D-d*d); E=18.6e9; S=260e6; w=A*1850+17*1.5e-3
print(f"I {I*1e12:.0f} mm4, bare tube {A*1850*1e3:.0f} g/m")
for n,L in (('B, 1.0 m past the grip',1.0),('A, 1.5 m past the grip',1.5)):
    P=math.pi**2*E*I/(2*L)**2
    for F in (10,20): print(f"{n}: {F} N sideways at the tip: bends {1e3*F*L**3/(3*E*I):.0f} mm, stress {F*L*D/2/I/1e6:.0f} MPa, {S/(F*L*D/2/I):.1f} times under strength")
    print(f"{n}: pushing force that would buckle it with the tip free: {P:.0f} N; with the tip held in the funnel: {math.pi**2*E*I/(.7*L)**2:.0f} N")
    for g,p in ((1.62,'Moon'),(9.81,'Earth')): print(f"   own-weight droop {p}: {1e3*w*g*L**4/(8*E*I):.1f} mm")
