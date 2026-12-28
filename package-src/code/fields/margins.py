import math
V=110.0
# anchors: (name, flashover kV, length cm)
A=('LLNL PEEK 3 cm, DC, conditioned',125,3.0)
B=('NASA 1984 Plexiglas 1 cm piece 1, pulsed, V50',47.6,1.0)
P=('LLNL PEEK 3 cm, partial discharge onset (low end)',60,3.0)
def vf(a,L,n): return a[1]*(L/a[2])**n
def need(a,f,d,n): return a[2]*(f*V/(a[1]*d))**(1/n)
print('PEEK exponent',math.log(125/90)/math.log(2))
print('Vespel exponent 1.5-3',math.log(140/120)/math.log(2),'1.5-4',math.log(170/120)/math.log(4/1.5))
for L in (14.7,14.2,16.0):
    print(f'\nL={L} cm, mean field {V/L:.2f} kV/cm')
    for a in (A,B,P):
        for n in (0.4,0.5):
            v=vf(a,L,n); print(f' {a[0][:30]:30s} n={n}: Vf={v:.0f} kV margin clean {v/V:.2f}, x0.5 {v*.5/V:.2f}, x0.33 {v*.33/V:.2f}')
print('\nlength (cm) for factor 2, n=0.5')
for a in (A,B,P):
    print(a[0][:30],[round(need(a,2,d,.5),1) for d in (1,.5,.33)])
print('n=0.4',[ (a[0][:10],[round(need(a,2,d,.4)) for d in (1,.5,.33)]) for a in (A,B)])
# rod steady
for R in (4.6,3.4):
    v=V*3.4/R; print(f'rod steady {v:.1f} kV over 100 cm = {v/100:.2f} kV/cm; DC-anchor margin clean {vf(A,100,.5)/v:.1f}, x0.5 {vf(A,100,.5)*.5/v:.1f}, x0.33 {vf(A,100,.5)*.33/v:.1f}; B {vf(B,100,.5)/v:.1f}')
# rod at the instant of contact: series-capacitance ladder, stray to cup wall
eps=8.854e-12
cg=2*math.pi*eps/math.log(60.325/7.94)   # F/m
pitch=0.0568; Cg=cg*pitch
print(f'\nstray {cg*1e12:.1f} pF/m, {Cg*1e12:.2f} pF per part')
for Cs in (0.1,0.2,0.5,0.7):
    N=17
    # nodes 0..N, node0 grounded (tip), far end open; change x from initial +V: x0=-V
    k=Cg/(Cs*1e-12)
    # solve (2+k)x_i - x_{i-1} - x_{i+1}=0, last node (1+k)x_N - x_{N-1}=0
    r=[0]*(N+1); r[N]=1/(1+k)
    for i in range(N-1,0,-1): r[i]=1/(2+k-r[i+1])
    x=[-V]
    for i in range(1,N+1): x.append(r[i]*x[-1])
    dv=[x[i]-x[i-1] for i in range(1,N+1)]
    print(f' Cs={Cs} pF: first three parts see {[round(d,1) for d in dv[:3]]} kV; redistribution time about {200e6*(Cs*1e-12+Cg)*1e3:.2f} ms')
    lam=math.sqrt(Cs*1e-12*pitch/cg); print(f'   decay length {lam*1000:.0f} mm, mean field over it {V*(1-math.exp(-1))/(lam*100):.0f} kV/cm')
print('\nwall gap: coax field at rod', V/(0.794*math.log(60.325/7.94)),'kV/cm')
for U in (110,): print('uniform gap mm for breakdown (58 d^0.58):',(U/58)**(1/.58),' at 52 mm (123 d^0.34):',123*52**.34)
g=(110/58)**(1/.58); print('closure time ns at 2.5 cm/us', g/10/2.5*1000)

print('\nsensitivity: stray 0.7 pF per node')
for Cs in (0.1,0.7):
    k=0.7/Cs; r=(2+k-math.sqrt((2+k)**2-4))/2
    print(Cs,'pF first part',round(V*(1-r),1),'kV')
for t in (1e-6,1e-5,1e-4): print('diffusion width mm at',t,math.sqrt(math.pi*t/(3.4e9*27.4e-12))*1000)
print('body margin', [round(125*math.sqrt(2.74/3)/v,2) for v in (104,82)])
