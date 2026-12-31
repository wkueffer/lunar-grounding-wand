import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))   # the repository folder
import numpy as np, re, openpyxl
from scipy.linalg import expm
from openpyxl.styles import Font, Alignment
A_=ROOT_+'/analysis'
OUT=ROOT_+'/entry-src/entry/electrical-data.xlsx'
import sys; sys.path.insert(0,A_); sys.path.insert(0,ROOT_+'/entry-src'); import inspect, drain_split as ds
src=inspect.getsource(ds.sim).replace("x[2]=out; fl.append(t)","rows.append((t-1e-7,*x[:3])); x[2]=out; fl.append(t); rows.append((t,*x[:3]))").replace("k%10==0","(k%100==0 or (t<.1 and k%10==0))"); assert src.count("rows.append")==3
ns={'np':np,'expm':expm}; exec(src,ns); r=ns['sim'](keep=True,T=30.); t100=r['t100']
rows=[(0,110e3,0.,0.)]+[q for q in r['rows']]; assert r['flashes']==149 and round(t100,1)==4.0
print('drain',r['flashes'],r['last'],t100,len(rows))
wb=openpyxl.Workbook()
def sheet(name,head,data,widths=None,note=None):
    ws=wb.create_sheet(name); 
    if note: ws.append([note])
    ws.append(head); h=ws.max_row
    for c in ws[h]: c.font=Font(bold=True); c.alignment=Alignment(wrap_text=True,vertical='top')
    for d in data: ws.append(list(d))
    for i,w in enumerate(widths or [16]*len(head)): ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=w
    ws.freeze_panes=ws.cell(h+1,1); return ws
wb.remove(wb.active)
sheet('read me',['Sheet','What it holds'],[
 ('drain curve','Suit voltage, suit current and lamp node voltage against time after contact. 110 kV, 200 pF, 2.4 gigaohm, lamp strikes 90 V and goes out at 60 V, no plasma current. Exact step between lamp flashes; a row just before and just after each flash. The record runs to 30 s.'),
 ('cases','Every slow drain case: time to under 100 V, or voltage kept.'),
 ('first jolt','Every run of two separate field models for the first nanoseconds after the spark, with one or a few assumptions changed.'),
 ('hand and spark law','Runs with a gloved hand on the grip, for our assumed spark and for a published spark law, in both field models.'),
 ('foam','Current into the palm for foam of other conductivity and permittivity, in both field models. The basis for the foam limits.'),
 ('charge balance','What the suit settles at in plasma, how far it charges again, and the sunlit metal the lander needs.'),
 ('waveforms','Current against time for two spark speeds in the declared case and for an instant step, model B, hand and arm included, 1 ns average.'),
 ('electric field','Peak fields with the wand going in (static field model).'),
 ('green light','When the green light comes on, and the suit voltage at that moment, for each case.'),
 ('faults','Single and double faults.'),
 ('wand and post voltage','Voltage along the resistors, ratings and surface flashover margins.'),
 ('heaters','Hand calculation behind the 33 W average heater power.'),
 ('Status','Nothing has been built or tested. Every number is calculated, simulated, assumed or read from a published source.'),
 ('Circuit model','Three nodes: suit 200 pF; pad node behind 2.4 gigaohm, with 0.94 nF, a 2 gigaohm bleed and a 1000 V gas tube on the base board; lamp node behind 10 megohm, with 4.7 nF, a second 2 gigaohm bleed, a 300 V gas tube and the lamp. All return current passes a 100 kilohm sense resistor, too small to change the drain.'),
 ('Field models','Two programs written separately, A and B, solve the same geometry. The declared peak is 0.24 mA into the palm of the glove, under the 1.0 mA limit but over the 0.2 mA target for our assumed spark: the highest of 8 runs with a hand on the grip (0.12 to 0.24, sheet hand and spark law). Over the suit, 10 runs of the same case without a hand read 0.05 to 0.16 mA and the 8 with one 0.07 to 0.16. A 0.085 ns spark reads 1.4 to 2.5 mA into the palm, over the limit. The case: 0.3 ns spark, 0.5 mm channel, resistors at permittivity 20, about 0.67 pF per part (the catalog lists 0.6 pF for this size). Every run is followed for at least 70 ns after the spark; four were repeated to 150 ns and gave the same peaks. Neither program has converged with its grid. Program A lists the net current in the gap, B the current in the spark channel. Neither has been checked against a measurement.'),
 ('Sign','Voltages are magnitudes relative to the lander. The suit is negative.')],[24,120])
for r in wb['read me'].iter_rows(min_row=2):
    r[1].alignment=Alignment(wrap_text=True,vertical='top'); r[0].alignment=Alignment(vertical='top')
sheet('drain curve',['time after contact (s)','suit voltage (V)','suit current (mA)','pad node voltage (V)','lamp node voltage (V)'],
 [(round(float(t),7),round(float(v),2),float(f'{(v-p)/2.4e9*1e3:.5g}'),round(float(p),1),round(float(l),1)) for t,v,p,l in rows],[22,18,18,20,20])
C=[('Design case, 110 kV, 200 pF, 2.4 gigaohm, lamp 90/60 V','under 100 V in 4.0 s; 149 flashes, last at 2.4 s with about 820 V left'),('100 kV','under 100 V in 4.0 s'),('150 kV','under 100 V in 4.3 s'),
('Suit capacitance 100 pF','under 100 V in 2.0 s'),('Suit capacitance 400 pF','under 100 V in 8.0 s'),('Lamp spread (strike 65 to 150 V)','under 100 V in 3.8 to 5.3 s'),
('Path drifts to 5.5 gigaohm','under 100 V in 8.8 s'),('Lamp never lights','under 100 V in 8.7 s'),('5.5 gigaohm and lamp never lights','under 100 V in 12.6 s'),('5.5 gigaohm, lamp never lights, one bleed open','under 100 V in 18.6 s'),
('10 megohm resistor or lamp box wire open','under 100 V in 8.5 s; the 1000 V tube holds the pad node at 1 kV or less'),('10 megohm open and path at 5.5 gigaohm','under 100 V in 12.3 s'),
('Rod resistors bridged (path 1.2 gigaohm)','under 100 V in 2.0 s'),('Clip or post resistors bridged (1.8 gigaohm)','under 100 V in 3.1 s'),('Two strings bridged, rod and post (0.6 gigaohm)','under 100 V in 1.1 s'),
('Contact lost at 1 s','13.9 kV kept'),('Contact lost at 2 s','1.8 kV kept'),('Contact lost at 3 s','290 V kept'),('Contact bounce, wand opens for 1 to 300 ms at any time','suit current never above 0.046 mA, the peak of an unbroken contact. No field model run of the new spark at each re-closing; by linear scaling its jolt is at most the share of 110 kV that the suit still holds'),
('A constant 28, 70, 137 or 155 nA through the whole drain, wand seated (an upper value: a real current falls as the suit goes negative, see sheet charge balance)','settles near 95, 240, 410 or 450 V'),('A constant 320 nA','settles near 850 V; green light never comes'),('Smallest suit voltage that makes the lamp blink once','3.3 kV (2.4 to 5.5 kV for lamps that strike at 65 to 150 V)')]
sheet('cases',['case','result'],C,[62,70])
CB=[('no plasma current','100 V at 4.0 s, 1 V at 30 s','same'),('solar wind wake, mean','1 to 97','5 to 164'),('magnetotail lobes, mean','57 to 127','93 to 180'),('plasma sheet, mean','151 to 211','273 to 355'),('plasma sheet, maximum','407 to 417','1,506 to 1,547'),('plasma sheet, maximum, path drifted to 5.5 gigaohm','595 to 817','not run'),('hand on the 0.6 gigaohm rail: solar wind wake, mean / plasma sheet, maximum','up to 35 / 93','not run / about 500'),
 ('wand out for 30 s, nothing leaking: average rows / plasma sheet, maximum','29 to 550 / 6,500 to 6,900','up to 550 / 8,700 to 10,500')]
LS=[('none (full shade)',0,0,'3 to 4 s','-16,000 to -33,000 V, and it stays there'),('0.3 microamp',.015,.08,'about 75 s',''),('1 microamp',.05,.25,'23 s',''),('2 microamps',.1,.5,'12 to 13 s','-13,000 to -28,000 V for a moment'),('4 microamps',.2,1.,'7 to 8 s',''),('10 microamps',.5,2.5,'4.5 to 4.7 s','-7,000 to -17,000 V for a moment'),('20 microamps',1.,5.,'4.0 to 4.1 s','-3,000 to -8,000 V for a moment'),('41 to 43 microamps',2.1,10.7,'4.0 s','-100 V')]
w_=sheet('charge balance',['suit in shade, wand seated unless noted','suit to lander, 2 m2 of suit (V)','suit to lander, 12 m2 of suit (V)'],CB,[58,34,34,30,44],
 note='Electrons, ions and suit voltage balanced, with NASA design environments (SLS-SPEC-159 table 3.4.3-1) and the lander at 0 to +100 V. Sizes only: the suit is negative. Secondary electrons left out, which gives the higher voltages. Program and full output: package code, folder charge-balance.')
w_.append([]); w_.append(['Lander: current that sunlight can take off it','bare metal facing the Sun at 20 microamps per m2 (m2)','the same at 4 microamps per m2 (m2)','suit under 100 V from the lander at','lander at its lowest, against the plasma'])
for c in w_[w_.max_row]: c.font=Font(bold=True); c.alignment=Alignment(wrap_text=True,vertical='top')
for q in LS: w_.append(list(q))
import collect
TAU={'step':'true instant step','snap':'jump to 100 kilohm, then about 11 ns','.03':'0.085 ns','.06':'0.17 ns','.1':'0.3 ns','.2':'0.6 ns'}
D={'base':'middle case (resistor permittivity 10), not the declared case','h18':'middle case, finer grid','h125':'middle case, finest grid','h35':'middle case, coarser grid','h50':'middle case, coarsest grid','noarm':'no hand and arm','nofoam':'cup without foam','er3':'resistor capacitance low (permittivity 3)','er20':'Same case as declared, no hand: resistors near catalog capacitance (permittivity 20)','er20h50':'declared case, 0.5 mm grid','er20h35':'declared case, 0.35 mm grid','er20h25':'declared case, grid setting 0.25','er20h18':'declared case, 0.18 mm grid','er20h125':'declared case, grid setting 0.125 (mm in B)','er20t150':'declared case, 0.25 mm grid, followed to 150 ns','er20h50t150':'declared case, 0.5 mm grid, followed to 150 ns','er20wall':'declared case, 0.5 mm grid, outer wall 1.5 m farther out','er20wall25':'declared case, 0.25 mm grid, outer wall 1.5 m farther out','nofoam20':'cup without foam, resistors near catalog capacitance','tip40':'declared case, tip 40 mm long, not 200','foam30':'declared case, foam starts 30 mm behind the rim','thin':'spark channel 0.15 mm radius','wide':'spark channel 2 mm radius',
'worst':'spark 2 mm radius, resistors near catalog capacitance','lead1k':'lead core 1 kilohm per meter','copper':'plain copper lead','nose3':'tip and pad permittivity 3','side.2':'stand-in for a side spark: cup 200 mm deep, bare metal straight ahead, no post','side.3':'stand-in for a side spark: cup 300 mm deep, bare metal straight ahead, no post','flash':'FAULT: flashover along the whole wand'}
FL={'.1':'0.34 ns','.2':'0.66 ns','.5':'1.6 ns'}; J=[]
K=[tuple(l.split()) for l in open(ROOT_+'/entry-src/elec_work/jolt_order.txt')]
assert set(collect.R)==set(K), set(collect.R)^set(K)
for sv,tag,sp in K:
    v=collect.R[(sv,tag,sp)]
    J.append((D[tag],'A' if sv=='1' else 'B',FL[sp] if tag=='flash' else TAU[sp],float('%.3g'%v['pk']),*[float('%.3g'%x) for x in v['w03']+v['w1']]))
print('jolt rows',len(J))
sheet('first jolt',['case (changes from the middle case)','model','spark rise time, 10 to 90 percent','peak spark current at tip (A)','lead, 0.3 ns average (mA)','over the suit, 0.3 ns average (mA)','lead, 1 ns average (mA)','over the suit, 1 ns average (mA)'],J,[52,8,18,16,16,18,16,18],
 note='110 kV. Hand and arm, foam lining, hollow tip and pad, carbon-core lead (16 kilohm per meter), spark channel 0.5 mm radius and resistor permittivity 10 unless the case says otherwise. Over the suit means the net rate of change of charge on the top, sides and arm of the body cylinder; it is not current in the fabric. Case names from grid runs give the grid of that run; the other declared-case rows use 0.25 mm in B and the 0.18 setting in A.')
sys.path.insert(0,ROOT_+'/package-src/code/first-jolt'); import law_table as lt; LD=ROOT_+'/package-src/code/results/spark-law'; LAW=[]
SPK={'P1':('published law, pointed cathode',1),'P2':('published law, pointed cathode',2),'P3':('published law, pointed cathode',3),'P5':('published law, pointed cathode',5),'F1':('published law, flat cathode',1),'F2':('published law, flat cathode',2),'ref':('assumed, 0.085 ns',None),'ref6':('assumed, 0.17 ns',None),'s3':('assumed, 0.3 ns',None)}
for q in sorted(_os.listdir(LD)):
    if not q.endswith('.txt'): continue
    m=re.fullmatch(r'([AB])h(\d+)(g|nh|t40|t160|r2|r015|solid)?_(\w+)\.txt',q); v=lt.read(LD+'/'+q); assert m and v,q
    law,gap=SPK[m[4]]; g=int(m[2])/1000; g3=lambda x: None if x is None else float('%.3g'%x)
    LAW.append((law+(', solid tip and pad' if m[3]=='solid' else ''),gap,m[1],g,gap if m[3]=='g' else 4,{'r2':2.0,'r015':.15}.get(m[3],.5) if m[1]=='B' else round((5 if g<.15 else 3)*g,2),{'t40':40,'t160':160}.get(m[3],200),'no' if m[3]=='nh' else 'yes',g3(v['A']),*[g3(v[k][i]) for i in (1,0) for k in ('net','palm','wrist')]))
LAW.sort(key=lambda r:(r[0],r[1] or 0,r[4],r[6],r[7],r[2],r[3])); print('law rows',len(LAW))
sheet('hand and spark law',['spark','gap used by the law (mm)','model','grid setting (mm)','modeled gap (mm)','spark radius (mm)','tip length (mm)','hand on the grip','peak spark current (A)','over the suit, 1 ns average (mA)','into the palm, 1 ns average (mA)','along the arm, 1 ns average (mA)','over the suit, 0.3 ns average (mA)','into the palm, 0.3 ns average (mA)','along the arm, 0.3 ns average (mA)'],LAW,[32,12,8,12,12,12,12,12,14,16,16,16,16,16,16],
 note='110 kV, declared resistor capacitance, foam lining, metal arm, carbon-core lead. The hand is a metal ring 110 mm long on the grip. Along the arm is charge moving inside the suit, just behind the hand. The law is from Litvinov, Mesyats and Proskurovskii, 1983, equations 4.4 and 4.5, plasma speed 3 million cm/s, for bare metal. The spark radius in model A follows its grid, so its two coarsest grids model a wider spark. Peak spark current in A is the net current in the gap, in B the current in the channel.')
import foam_table as ft; o_=ft.table(); rs_={'.1':'0.3 ns','.06':'0.17 ns','.03':'0.085 ns'}
sheet('foam',['spark rise time, 10 to 90 percent','foam conductivity (S/m)','foam relative permittivity','into the palm, 1 ns average, model B (mA)','into the palm, 1 ns average, model A (mA)'],
 [(rs_[s_],g_,e_,*[(None if (v_:=o_.get((p_,s_,g_,e_))) is None else float('%.3g'%v_)) for p_ in 'BA']) for s_,g_,e_ in sorted({k_[1:] for k_ in o_},key=lambda k_:(-float(k_[0]),k_[2],k_[1]))],[18,18,18,26,26],
 note='The declared case with only the foam changed. One grid: 0.5 mm in B, the 0.25 setting in A. Design foam: 0.2 S/m, 1.55. Read from the maker\'s plots: LS-16 is about 0.095 S/m and 1.45, LS-18 0.2 and 1.55 (0.22 and 1.85 at 2 GHz), LS-20 0.23 and 3, LS-22 1.0 and 4.5. The newer sheet\'s printed table (Laird, RFP-DS-LS 070116), worked back at 3 GHz with foam_maker.py, disagrees: LS-18 0.26 and 1.41, LS-20 0.37 and 1.5. That is our reading: the same sum gives an impossible value for LS-22. No foam has been measured.')
E_=[('suit','0.28 to 0.30'),('glove','0.75 to 0.89'),('outside of the flare','0.37 to 0.41'),('metal rim of the cup','2.8 to 2.9'),('foam lining','1.9 to 2.4'),('rod and tip wall inside the cup','6.3 to 7.9'),('tip face','19')]
G=[tuple(x.strip() for x in l.rsplit(':',1)) for l in []]
import re as _re
for l in open(A_+'/out/green3.txt'):
    m=_re.match(r'(.{24}) (?:(never)|([\d.]+) s, suit (-?\d+) V)',l)
    if m: G.append((m[1].strip(),'never' if m[2] else float(m[3]),None if m[2] else int(m[4])))
def nm(n):
    for a,b in (('nominal','design case, no plasma current'),('strike 65/50','lamp strikes at 65 V, out at 50 V'),('strike 150/100','lamp strikes at 150 V, out at 100 V'),('300 V clamp short','300 V gas tube shorted'),('lamp wire open','lamp box wire open'),('rod bridged','rod resistors bridged'),('5.5 G','path at 5.5 gigaohm'),('400 pF','suit 400 pF'),('100 pF','suit 100 pF')): n=n.replace(a,b)
    return _re.sub(r'(\d+) nA',r'with \1 nA plasma current',n)
G=[(nm(a),b,c) for a,b,c in G]+[('with 70 nA plasma current',3.82,292),('with 137 nA plasma current',4.21,425),('lamp dead, path at 5.5 gigaohm, 155 nA (two failures)',7.70,1189),('lamp wire open, path at 5.5 gigaohm, 155 nA (two failures)',8.46,1522)]; print('green rows',len(G),G[1],G[12])
sheet('green light',['case','green light comes on (s after contact)','suit voltage then (V)'],G,[62,38,24],
 note='Rule: path current under 0.2 microamp for 1 s without a break, and a 40 V test pulse finds the suit connected. 110 kV and 200 pF unless the case says otherwise. Circuit model; the light circuit is simulated in the supplement, not built.')
sheet('electric field',['place','peak field, tip 20 to 250 mm from the pad (MV/m)'],E_,[28,36])
F=[('Rod resistor string bridged','single',0.092,'drains in 2.0 s. Clip part 9.2 kV (rating 15.8), post part 18.3 kV (rating 20); at 150 kV a post part sees 25 kV'),
('Clip sleeve bridged','single',0.061,'drains in 3.1 s. Rod part 6.1 kV, post part 12.2 kV'),('Post bridged','single',0.061,'drains in 3.1 s. Clip and rod parts 6.1 kV'),
('One resistor shorted (100 or 200 megohm)','single','0.048 to 0.050','negligible change'),('Suit eyelet or its bond open','single',0,'no drain by either wand: no backup'),('Any resistor in the clip, rod or post, or the lead, open','single',0,'no drain, suit stays charged. No lamp. Use the second wand at the other cup'),
('10 megohm or lamp box wire open','single',0.046,'drains in 8.5 s through the base board. No lamp'),('Base board capacitor, bleed or tube shorted','single',0.046,'drains; no lamp'),('Lamp never lights','single',0.046,'drains in 8.7 s'),
('One bleed resistor open','single',0.046,'drains in 4.0 s'),('Sense resistor shorted or open','single',0.046,'drains; the test pulse reads no suit, so the light stays amber (by design rule, circuit not built). A diode pair carries the current if it is open'),('Lead cracked and touching lander metal, or arc at a dusty mouth','single','0.18 at most','held by the clip sleeve (0.6 gigaohm) alone; first jolt not modelled'),('Lamp box gas tube shorted','single',0.046,'drains; no lamp'),('Wand lifted early','single',0.046,'keeps 13.9 kV, 1.8 kV or 290 V if lifted at 1, 2 or 3 s'),
('Foam lining missing','single',0.046,'first jolt as for the unlined cup: 1.8 to 5.1 mA at 0.3 ns and 5.0 to 19 mA at 0.17 ns over the suit'),
('Whole wand surface flashover','single','0.092 steady; 1,400 to 3,600 first jolt','over the 1.0 mA limit'),('Spark to side of cup, tip 200 to 300 mm deep','single','0.061 steady','first jolt over the suit 0.25 to 0.98 mA at 0.3 ns, 1.3 to 2.9 mA at 0.17 ns (model A, spark straight to metal)'),
('Rod and post strings both bridged','double',0.183,'drains in 1.1 s. Clip part 18.3 kV against 15.8'),('Rod string and clip sleeve both bridged','double',0.183,'post part 36.7 kV against 20'),('Clip sleeve and post both bridged','double',0.092,'100 megohm rod part 9.2 kV against 15.8, 200 megohm rod part 18.3 kV against 20')]
sheet('faults',['fault','kind','steady current at 110 kV (mA)','result'],F,[46,8,34,100])
W=[('clip sleeve (six 100 megohm)','steady (settled)',27.5,4.6,15.8,''),('wand rod (six 100 megohm parts)','steady (settled)',27.5,4.6,15.8,''),('wand rod (three 200 megohm parts)','steady (settled)',27.5,9.2,20,''),('post (three 200 megohm)','steady (settled)',27.5,9.2,20,''),
('rod, worst 27 mm','transient peak',21,'','',''),('rod, worst 31 mm (margin case)','transient peak',23,'','','5.5 (4.7 to 7.1)'),('rod, one 53 mm part','transient peak, over rating for up to 0.18 ms','23 to 31','23 to 31',15.8,''),('rod, worst 100 mm','transient peak',33,'','',''),
('post, whole 238 mm','transient peak',76,'','',''),('post, worst 32 mm (margin case)','transient peak',52,'','','2.5 (2.0 to 3.6)'),('post, one 53 mm length','transient peak, over rating for up to about 4 ms','46 to 71','46 to 71',20,''),
('mouth, 147 mm over petals and flare, clean','steady 110 kV',110,'','','2.5 to 1.0'),('mouth, dust derating 0.5 to 0.33 (assumed)','steady 110 kV',110,'','','1.3 to 0.3')]
sheet('wand and post voltage',['place','kind','voltage (kV)','voltage on one part (kV)','part rating (kV)','flashover margin'],W,[46,24,14,22,18,18],
 note='Margins scale the 125 kV at which 30 mm of PEEK flashed over in vacuum (LLNL, 2005) as the square root of length, our assumption. Ranges for rod and post cover resistor capacitance; ranges for the mouth cover other published starting points (60 kV first discharge on the same sample, 47.6 kV on 10 mm of acrylic) and a weaker length law. The rod and post are glass-epoxy, for which no data were used.')
X=[]
for key,lab in (('er20_.06','0.17 ns spark'),('er20_.1','0.3 ns spark'),('er20_step','true instant step (energy off 1.8 percent)')):
    z=np.load(f'{ROOT_}/analysis/out/run3B/{key}.npz'); t=z['t']; dt=t[1]-t[0]; n=int(round(1e-9/dt)); av=lambda k:(lambda c:np.abs(c[n:]-c[:-n])/(n*dt)*1e3)(np.concatenate([[0],np.cumsum(z[k])*dt]))
    out,lead=av('out'),av('lead'); g=np.abs(z['gap']); t0=t[np.argmax(g>.02*g.max())]; tt=t[n-1:][:len(out)]; m=len(tt); step=int(np.ceil(m/500)); g=g[n-1:]
    for j in range(0,m,step): X.append((lab,round(float((tt[j]-t0)*1e9),3),float('%.4g'%g[j:j+step].max()),float('%.4g'%lead[j:j+step].max()),float('%.4g'%out[j:j+step].max())))
    print(lab,'peak lead',lead.max(),'out',out.max(),m)
sheet('waveforms',['case','time after spark starts (ns), end of 1 ns window','net current in the gap (A)','lead current, 1 ns average (mA)','outside of suit current, 1 ns average (mA)'],X,[18,30,22,28,34],
 note='Model B, declared case on the 0.25 mm grid (one of the 10 runs, peak 0.10 mA), hand and arm included, 110 kV. The spark itself is over before the first 1 ns window ends in the fast cases, so read its peak from the first jolt sheet. Each row is the largest value in its short time bin, so peaks are kept.')
import contextlib, io, math
sys.path.insert(0,ROOT_+'/package-src/code/thermal')
with contextlib.redirect_stdout(io.StringIO()): import heater as H_
H_.A_shell=math.pi*0.127*(0.6096-0.060)+math.pi*0.127**2/4; H_.A_collar=math.pi*0.195*0.120
sh,co,ap,cd,cup,box=H_.budget(233,55,'mli','petals'); tot=2*(cup+box); assert 32.5<tot<33
sheet('heaters',['heat lost, holding 233 K in 55 K surroundings','per unit (W)','both (W)','basis'],[
 ('cup shell and end plate, under a blanket',sh,2*sh,'radiation, 0.232 m2, effective emissivity 0.03 (assumed blanket)'),('flare and collar, no blanket',co,2*co,'radiation, 0.074 m2, emissivity 0.9, at cup temperature (worst case)'),
 ('cup mouth, half closed by the petals',ap,2*ap,'radiation, 176 mm opening, 0.5 of a black opening (assumed)'),('standoffs, bond foil and wire',cd,2*cd,'conduction, four G-10 standoffs 1 cm2 x 30 mm at 0.45 W/m K, plus metal'),
 ('lamp box',box,2*box,'blanket radiation and four small standoffs'),('all heaters, average',None,tot,'about 33 W. 37 W if the petals are torn away'),('lights and contact check, idle / active',None,'0.5 / 3','estimate'),('everything, idle / active',None,'33 / 36','capped at 40 W by one controller. Warm-up from 55 K under the cap: about 11 h')],[46,14,14,80],
 note='Hand calculation of the lander heater power. Not a thermal model, and not tested.')
wb.save(OUT)
