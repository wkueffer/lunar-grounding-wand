from model import *
print('A. Entry currents at 2 m2 (nA): electrons minus ions at zero potential')
for reg in DSNE:
    out = []
    for lv, r in DSNE[reg].items():
        ne,Te,v,ni,Ti = r
        je = jth(ne,Te)*2; th = jth(ni,Ti,mp)*2; ram = e*ni*v*1e3/4*2; flux = e*ni*v*1e3*2
        out.append(f'{lv}: e {je*1e9:.0f}, e-th {1e9*(je-th):.0f}, e-ram/4 {1e9*(je-ram):.0f}, e-flux {1e9*(je-flux):.0f}')
    print(reg, ' | '.join(out))
print('\nB. Debye length, m (electrons)')
for reg in DSNE: print(reg, {l: round(float(np.sqrt(eps0*r[1]/(r[0]*e))),1) for l,r in DSNE[reg].items()})
print('photoelectron layer', round(float(np.sqrt(eps0*TPE/(NPE*e))),2))
print('\nC. Isolated shaded surface (flat), floating potential V, without / with secondary emission; DSNE Table 3.4.3-2 value')
for reg, tab in (('lobes',-100),('sheet',-1000),('sw-term',-200),('sw-wake',-100),('sw-day',-500)):
    r = DSNE[reg]['mean']
    print(f'  {reg:8s} {floating(r,see=False,oml=False,kappa=reg=="sw-wake"):7.0f} {floating(r,see=True,oml=False,kappa=reg=="sw-wake"):7.0f}   table {tab}')
h = (12.8e6, 11.13, 327, 12.8e6, 10)
print('  HDBK-4002B Table 12, 1 AU solar wind: shaded', [round(floating(h,see=s,oml=o),1) for s in (False,True) for o in (False,True)], 'table -22.6')
print('  same, sunlit with 20 uA/m2 on a quarter of the area:', round(floating(h,see=False,oml=True,jph=20e-6),1), 'table +7.5 (2 eV photoelectrons give a few V)')
print('\nD. Circuit check: settled |V| at constant current (entry values 95, 240, 410, 450)')
print([ (i, round(F(i*1e-9))) for i in (28,70,137,155)])
print('\nE. Jackson conducting suit: 12 m2, 100 pF, 136 V per step every 2 s, leeward ion current 0.04 nA/m2')
for I in (0.04e-9*12, 40e-9*12):
    V = 0
    for k in range(15): V = -(abs(V)+136); V = min(0, V + I*2/100e-12)
    print(f'  current {I*1e9:.1f} nA: after 30 s {V:.0f} V   (paper: below -2 kV inside the crater; quick return topside)')
