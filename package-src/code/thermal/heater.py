import math
S=5.67e-8; Ts=55.0
def rad(A,e,T): return S*e*A*(T**4-Ts**4)          # small body in large 55 K enclosure
# geometry of one cup (drawing sizes) and one lamp box
A_shell=math.pi*0.127*(0.582-0.060)+math.pi*0.127**2/4   # side not under collar + end plate
A_collar=math.pi*0.196*0.120                              # outside of insulating collar/flare (no MLI)
A_mouth=math.pi*0.176**2/4                                # collar opening
A_box=2*(0.11*0.07+0.11*0.09+0.07*0.09)
e_collar=0.9; T_collar_frac=1.0                           # worst: collar at cup temperature
def mli(e_outer,estar=0.03): return 1/(1/estar+1/e_outer-1)
# conduction per assembly, W/K
def G(k,A,L,n=1): return n*k*A/L
G_cup = G(0.45,1.0e-4,0.030,4) + G(16,0.5e-6,0.30) + G(400,0.1e-6,0.5)   # 4 G10 standoffs, stainless bond strap 0.5 mm2, 1 thin copper signal wire
G_box = G(0.45,0.5e-4,0.020,4) + G(400,0.2e-6,0.5)
def budget(T,Tstruct,case,mouth):
    if case=='mli': es=mli(0.9); eb=es; lab_estar=0.03
    else: es=eb=float(case)
    shell=rad(A_shell,es,T); collar=rad(A_collar,e_collar,T)
    ap={'open':1.0,'petals':0.5,'lid':0.05}[mouth]*rad(A_mouth,1.0,T)
    cup=shell+collar+ap+G_cup*(T-Tstruct)
    box=rad(A_box,eb,T)+G_box*(T-Tstruct)
    return shell,collar,ap,G_cup*(T-Tstruct),cup,box
for T in (218,233,243,253):
  for Tst in (55,200):
    print(f"\nsetpoint {T} K, mounting structure {Tst} K")
    print("case        mouth   shell collar mouth cond | cup   box  | 2 cups+2 boxes")
    for case in ('mli','0.05','0.3','0.9'):
      for mouth in ('open','petals','lid'):
        s,c,a,g,cup,box=budget(T,Tst,case,mouth)
        print(f"{case:10s} {mouth:7s} {s:5.1f} {c:5.1f} {a:5.1f} {g:5.1f} | {cup:5.1f} {box:5.1f} | {2*(cup+box):6.1f}")
# saddles as drawn instead of standoffs (block assumed 160 x 30 mm, 12 mm mean path)
print("\nsaddles as drawn, extra W per cup at 233 K, 55 K structure:", round(G(0.25,0.16*0.03,0.012,2)*(233-55),1))
# warm up from 55 K: NIST 6061 cp fit; plastics mean cp 800 J/kg K (assumed)
c=[46.6467,-314.292,866.662,-1298.3,1162.27,-637.795,210.351,-38.3094,2.96344]
def cp(T):
    L=math.log10(T); return 10**sum(a*L**i for i,a in enumerate(c))
for T in (218,233,243,253):
    N=500; dT=(T-55)/N
    h=sum(cp(55+(i+.5)*dT) for i in range(N))*dT
    m_al,m_pl=2.2,1.0
    E_cup=m_al*h+m_pl*800*(T-55); E_box=0.1*h+0.15*800*(T-55)
    print(f"warm up to {T}: cup {E_cup/3600:.0f} Wh, box {E_box/3600:.0f} Wh (Al enthalpy {h/1000:.0f} kJ/kg)")
    for Pcup,Pbox in ((20,5),(40,8)):
        s,cc,a,g,cup,box=budget(T,55,'mli','petals')
        print(f"   {Pcup} W cup heater: about {E_cup/(Pcup-cup/2)/3600:.1f} h;  {Pbox} W box heater: {E_box/(Pbox-box/2)/3600:.1f} h")
# collar fit at 55 K (diametral, mm)
al=0.00405*127.0
for name,s in (('PEEK 0.917%',0.00917),('PEEK 1.048%',0.01048)):
    for bore in (127.4,127.8):
        print(name,'bore',bore,'clearance at 55 K %.2f mm'%((bore*(1-s))-(127.0-al)))
# lead bend: outer strain d/(2R+d)
d=17.5
for eps in (0.044,0.025): print('strain',eps,'min centreline radius mm',round(d/(2*eps)))
