"""Test log workbook. Expected values are calculated: the circuit model in analysis/ (read only) at the 2.4 gigaohm path, or by hand."""
import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import sys; sys.dont_write_bytecode=True
sys.path.insert(0,ROOT_+'/cad'); sys.path.append(ROOT_+'/analysis')
import math, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L
from bench_checks import sim
from check_workbooks import cache_values
OUT=ROOT_+'/cad/out/test-log.xlsx'
wb=openpyxl.Workbook(); wb.remove(wb.active); H=PatternFill('solid',fgColor='1F3A5F'); IN=PatternFill('solid',fgColor='FFF8DC'); th=Side(style='thin',color='BBBBBB'); B=Border(left=th,right=th,top=th,bottom=th)
def sheet(name,title,note,head,rows,widths,inputs=()):
    """data rows start at 5; '#' in a formula is the row number; the last column is the result"""
    w=wb.create_sheet(name); w['A1']=title; w['A1'].font=Font(bold=True,size=13); w['A2']=note; w['A2'].alignment=Alignment(wrap_text=True,vertical='top'); w.merge_cells(start_row=2,start_column=1,end_row=2,end_column=len(head))
    w.row_dimensions[2].height=max(34,15*math.ceil(len(note)/(sum(widths)*1.0)+1))
    for j,h in enumerate(head,1): c=w.cell(4,j,h); c.font=Font(bold=True,color='FFFFFF'); c.fill=H; c.alignment=Alignment(wrap_text=True,vertical='center'); c.border=B
    for i,r in enumerate(rows,5):
        for j in range(1,len(head)+1):
            v=r[j-1] if j<=len(r) else None; v=v.replace('#',str(i)) if isinstance(v,str) and v.startswith('=') else v
            c=w.cell(i,j,v); c.border=B; c.alignment=Alignment(wrap_text=True,vertical='top')
            if j in inputs and v is None: c.fill=IN
    for j,x in enumerate(widths,1): w.column_dimensions[L(j)].width=x
    w.freeze_panes='A5'; w.page_setup.orientation='landscape'; w.page_setup.fitToWidth=1; w.page_setup.fitToHeight=0; w.sheet_properties.pageSetUpPr=openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    col=L(len(head)); r=f'{col}5:{col}{4+len(rows)}'
    for word,color in (('PASS','C6EFCE'),('FAIL','FFC7CE')): w.conditional_formatting.add(r,FormulaRule(formula=[f'{col}5="{word}"'],fill=PatternFill('solid',bgColor=color)))
    return w
def fmt(w,col,f):
    for r in range(5,w.max_row+1): w[f'{col}{r}'].number_format=f
def between(x,lo,hi): return f'=IF({x}#="","",IF(AND({x}#>={lo},{x}#<={hi}),"PASS","FAIL"))'

w=wb.create_sheet('Read first'); w.column_dimensions['A'].width=115
for i,t in enumerate(['The wand and the cup: bench test log','Nothing has been built or tested yet. Every expected value here is calculated, not measured.',
 'Yellow cells are for readings. The last column marks PASS or FAIL once the reading is in. "Record" means there is no pass line yet.',
 'Where a pass line is our own choice and not a design value, the sheet says "chosen".',
 'Before every powered test: second person present, supply behind its 100 megohm resistor, ground stick ready and used before touching anything.',
 'Nothing above 5 kV on the bench. No one holds the rod while it is energized.',
 'The supply output and the capacitors can hold charge after switch-off. One hand only, ground both.',
 'Write down room temperature and humidity. High resistances read low on damp days.'],1):
    c=w.cell(i,1,t); c.alignment=Alignment(wrap_text=True,vertical='top')
w['A1'].font=Font(bold=True,size=14)

sheet('Build checks','Build checks, no high voltage','Do these before any powered test. Limits assume 2 gigaohm at the base board, then 10 megohm, then 2 gigaohm in the lamp box.',['Check','Low limit','High limit','Reading','Result'],
 [[t,lo,hi,None,'=IF(D#="","",IF(AND(D#>=B#,D#<=C#),"PASS","FAIL"))'] for t,lo,hi in (
  ('Copper to shell, lamp box not yet wired, megohm',1900,2100),('Lead core, end to end, kilohm per meter',10,20),('Copper to shell with the lamp box wired, megohm',950,1070),
  ('Angle clips to end plate and shell, ohm',0,1),('Lamp capacitor and clamp leak at 90 V, bleed lifted: volts on a 10 megohm meter in series (chosen)',0,.9),('Pad cap: presses in by 4 mm and springs back, mm',3,6))],[80,12,14,14,10],(4,))

sheet('Tip resistance','Resistive tip: end to end resistance','Ohmmeter, flat contact on the front face and on the back of the tip. Design range 1e5 to 1e7 ohm. No metal in the tip. Measure again after the dry ice test.',
 ['Tip','Reading before cold, ohm','Reading after cold, ohm','Result'],[[f'Tip {i}',None,None,'=IF(B#="","",IF(AND(B#>=100000,B#<=10000000,OR(C#="",AND(C#>=100000,C#<=10000000))),"PASS","FAIL"))'] for i in range(1,5)],[14,24,24,10],(2,3))

w=sheet('1a Handling','Stage 1a: handling times, no voltage','Thick gloves, dim light, mock-up. Start 0.3 m behind the mark, step to it as the wand goes in, step back to pull out with the free hand still on a rail 230 mm ahead of the mark; note whether the hand can stay on it. Five timed tries of the whole sequence. Low, likely and high are the design estimates; nobody has tried it. Pass: the longest try of a step is no more than its high figure (chosen). Total: the sum of the average step times against our estimated average of 35 to 40 s and high total of 75 s.',
 ['Step','Low, s','Likely, s','High, s','Try 1, s','Try 2, s','Try 3, s','Try 4, s','Try 5, s','Average, s','Longest, s','Result'],
 [[n,lo,m,hi]+[None]*5+['=IF(COUNT(E#:I#)=0,"",SUM(E#:I#)/COUNT(E#:I#))','=IF(COUNT(E#:I#)=0,"",MAX(E#:I#))','=IF(K#="","",IF(K#<=D#,"PASS","FAIL"))'] for n,lo,m,hi in (
  ('Open flap, grip, release',2,4,10),('Bring level',1,3,6),('Aim, step, enter',2,4,12),('Push to click',1,2,4),('Count six and verify',6,7,11),('Free hand to rail',1,1,3),('Withdraw',1,2,4),('Restow in open clips',2,4,20),('Margin',1,2,5))]
 +[['Total','=SUM(B5:B13)','=SUM(C5:C13)','=SUM(D5:D13)',None,None,None,None,None,'=IF(COUNT(J5:J13)<8,"",SUM(J5:J13))',None,'=IF(J14="","",IF(J14<=D14,"PASS","FAIL"))']],[30,8,10,8,9,9,9,9,9,11,11,10],range(5,10))
fmt(w,'J','0.0')

sheet('1a Seating','Stage 1a: does it seat','20 tries per person. Seated means the click is heard or felt and the black band is hidden. Pass: 19 of 20 (chosen).',['Person','Tries','Times seated','Notes','Result'],
 [[None,20,None,None,'=IF(C#="","",IF(C#>=0.95*B#,"PASS","FAIL"))'] for _ in range(6)],[16,8,14,50,10],(1,3,4))

sheet('1a Latch','Stage 1a: latch force and click','Spring gauge, mock-up with the real ridge and the six printed fingers. Calculated at room temperature: a straight push of about 15 N (13 to 18) clicks, a straight pull of about 33 N (26 to 44) releases, for friction 0.2 to 0.4. That is the latch alone, so leave the soft pad out; with it, expect about 9 N more push and 9 N less pull. Pass: a click on every try, the black band hidden, and a pull-out force of 26 to 44 N. Push force is record only. The fingers center the rod, so an off-center wand should still click: the off-center rows test that.',
 ['How the wand is held','Tries','Clicks heard','Highest push force, N','Lowest pull-out force, N','Highest pull-out force, N','Band hidden (yes or no)','Result'],
 [[p,10,None,None,None,None,None,'=IF(OR(C#="",E#="",F#="",G#=""),"",IF(AND(C#>=B#,E#>=26,F#<=44,G#="yes"),"PASS","FAIL"))'] for p in ('Guided down the axis','Held hard left','Held hard right','Held hard up','Held hard down','With both dust petal layers fitted')],[34,8,12,16,16,16,14,10],range(3,8))

res=[('Rod, 6 x 100 and 3 x 200 megohm',1.2),('Clip sleeve, 6 x 100 megohm',0.6),('Post, 3 x 200 megohm',0.6),('Whole path, clip to pad to copper',2.4)]
w=sheet('1b Resistance','Stage 1b: resistance in gigaohms','Supply, its 100 megohm resistor, the part, and a 10 megohm meter, all in series: R = 0.010 x (supply volts / meter volts - 1) - 0.100 gigaohm. Pass: within 5% at each voltage (chosen).',
 ['Item','Design, gigaohm','Supply, V','Meter reading, V','Resistance, gigaohm','Off by','Result'],
 [[n,r,v,None,'=IF(D#="","",0.01*(C#/D#-1)-0.1)','=IF(D#="","",E#/B#-1)','=IF(D#="","",IF(ABS(F#)<=0.05,"PASS","FAIL"))'] for n,r in res for v in (500,1000)],[36,16,12,16,18,10,10],(4,))
fmt(w,'F','0.0%'); fmt(w,'E','0.000')

sheet('1c Capacitance','Stage 1c: capacitance of one resistor (only if a meter can be borrowed)','The maker lists 0.6 pF per part. Meter with 0.01 pF steps, three-wire guarded fixture. Record only: compare with 0.6 pF and write down the difference.',
 ['Item','Reading, pF','Fixture empty, pF','Part alone, pF','Minus 0.6 pF','Record'],[[f'100 megohm resistor {i}',None,None,'=IF(OR(B#="",C#=""),"",B#-C#)','=IF(D#="","",D#-0.6)',None] for i in (1,2,3)],[28,14,16,14,14,20],(2,3,6))

rows=[]
for V in (1000,2000,5000):
    i0=V/2.4e9*1e6
    for k in (1,2): rows.append(['A: board copper (foot of the post) jumpered to shell',V,k,round(i0,3),f'={2.4e9*200e-12*math.log(10):.3f}*$B$3/200',f'={2.4e9*200e-12*math.log(V/100):.3f}*$B$3/200'])
for V in (1000,2000,5000):
    x=sim([dict(V=V,RW=2.4e9,CP=.94e-9,Vs=90,Ve=60)],8)[0]
    for k in (1,2): rows.append(['B: lamp box connected',V,k,round(V/2.4e9*1e6,3),f'={x["t_i10"]:.2f}*$B$3/200',f'={x["t100"]:.2f}*$B$3/200'])
w=sheet('2a Drain','Stage 2a: drain curve, 2.4 gigaohm and 200 pF','Put 100 kilohm between the cup shell and ground: 0.1 V there is 1 microamp. Never probe the suit side or the pad. Type the measured capacitance of the stand-in in B3; expected times scale with it (approximate for the lamp box runs). Pass: start current, and time for the current to fall to one tenth, both within 10% (chosen). Times to 100 V need a field meter and are optional. The bench post uses 10 kV resistors: 5 kV at most.',
 ['Setup','Start, V','Run','Expected start current, microamp','Expected time, current to one tenth, s','Expected time, suit to 100 V, s','Start current, microamp','Time, current to one tenth, s','Time, suit to 100 V, s (optional)','Result'],
 [r+[None,None,None,'=IF(OR(G#="",H#=""),"",IF(AND(ABS(G#/D#-1)<=0.1,ABS(H#/E#-1)<=0.1),"PASS","FAIL"))'] for r in rows],[28,9,6,16,16,16,16,16,16,10],(7,8,9))
w['A3']='Stand-in capacitance, pF'; w['B3']=200; w['B3'].fill=IN; w['B3'].border=B; fmt(w,'E','0.00'); fmt(w,'F','0.00')

sheet('Lamps','Lamp sorting','Current-limited 0 to 150 V source through 1 megohm, never the 5 kV supply. Keep lamps that light between 65 and 95 V, in light and after 10 minutes in the dark (chosen).',['Lamp','Lights at in room light, V','Lights at after 10 min dark, V','Goes out at, V','Result'],
 [[i,None,None,None,'=IF(OR(B#="",C#=""),"",IF(AND(B#>=65,B#<=95,C#>=65,C#<=95),"PASS","FAIL"))'] for i in range(1,21)],[8,22,24,14,10],(2,3,4))

# 2b: 4.7 nF at 4680 V through 100 megohm holds the suit's 22 microcoulombs and starts at 47 microamp with 0.47 s time constant
base=dict(CS=4.7e-9,V=4680,RW=1e8,CP=.94e-9,RS=2e9)
lit=sim([dict(base,Vs=v,Ve=e) for v,e in ((65,52),(76,56),(90,60),(120,65),(150,70))],14); dead=sim([dict(base,Vs=300,Ve=70)],14)[0]
q=round(sum(x['n']*(v-e) for x,(v,e) in zip(lit,((65,52),(76,56),(90,60),(120,65),(150,70))))/5,-1)
lo,hi=round(min(x['last'] for x in lit)*.75,1),round(max(x['last'] for x in lit)*1.25,1)
rows=[[f'2b Lamp, run {k}',q,lo,hi,None,None,None,None,'=IF(OR(E#="",F#="",G#=""),"",G#*(E#-F#))','=IF(OR(I#="",H#=""),"",IF(AND(ABS(I#/B#-1)<=0.2,H#>=C#,H#<=D#),"PASS","FAIL"))'] for k in (1,2,3)]
rows.append(['2d Lamp removed, gas tube only: 12 to 30 flashes','not used',0.9,1.9,'not used','not used',None,None,None,'=IF(OR(G#="",H#=""),"",IF(AND(G#>=12,G#<=30,H#>=C#,H#<=D#),"PASS","FAIL"))'])
sheet('2b Lamp show','Stages 2b and 2d: lamp flashes at low voltage',f'4.7 nF charged to 4,680 V (supply set to 4,914 V) through 100 megohm (two 200 megohm in parallel) into the lamp box, with a 2 gigaohm bleed always across the 4.7 nF. This is the same charge and nearly the same current as the suit case. 51 millijoules: keep it closed in a box. Flashes times (lights at - goes out at) comes to about {q:.0f} V for a working lamp (model). At 90 and 60 V that is about {lit[2]["n"]} flashes; the suit case gives about 150. Pass: within 20%, last flash inside the window (chosen).',
 ['Case','Expected flashes x volts','Earliest last flash, s','Latest last flash, s','Lights at, V','Goes out at, V','Flashes','Last flash, s','Flashes x volts','Result'],rows,[44,14,12,12,12,12,10,12,14,10],(5,6,7,8))

w=sheet('2c Early pull','Stage 2c: pull the tip out early','Run 2b ten times. Pull the stick contact off at a time the observer does not know, or let it finish. The observer writes cut off or finished from the lamp alone, then the other person writes yes or no. Pass: 9 of 10 right (chosen). A lamp that stops does not prove the suit is safe.',
 ['Try','Pulled off at, s (or: finished)','Observer said','Right? (yes or no)'],[[i] for i in range(1,11)]+[['Right out of 10',None,'=IF(COUNTA(D5:D14)<10,"",COUNTIF(D5:D14,"yes"))','=IF(C15="","",IF(C15>=9,"PASS","FAIL"))']],[18,30,24,18],(2,3,4))

w=sheet('3a Cold','Stage 3a: resistance change on dry ice','Ventilated room, trained person, no high voltage near cold gas. Keep the part bagged against frost. A published figure for this resistor family is +6.9% at 87 K; dry ice is about 195 K. Pass for resistors: change of 6.9% or less. The tip, lamp and capacitor are record only.',
 ['Item','Room reading','On dry ice','Back at room','Largest change','Cracks or notes','Result'],
 [[n,None,None,None,'=IF(OR(B#="",C#="",D#=""),"",MAX(ABS(C#/B#-1),ABS(D#/B#-1)))',None,'=IF(E#="","",IF(E#<=0.069,"PASS","FAIL"))'] for n in ('100 megohm resistor, gigaohm','200 megohm resistor 1, gigaohm','200 megohm resistor 2, gigaohm')]
 +[[n,None,None,None,'=IF(OR(B#="",C#="",D#=""),"",MAX(ABS(C#/B#-1),ABS(D#/B#-1)))',None,None] for n in ('Resistive tip, ohm','Film capacitor, nF','Neon lamp, lights at, V','Latch fingers, pull-out force, N')],[34,14,14,14,14,34,10],(2,3,4,6))
fmt(w,'E','0.0%')

w=sheet('Foam','Foam sheet resistance check','Cut two strips 50 wide, full 19.1 thickness, 100 and 50 long. Press copper strips across both ends with the same weight. Measure ohms at low voltage. Conductivity = 52.4 / (R100 - R50) S/m; the difference takes out most of the contact resistance. The field model used 0.2 S/m, which is a radio frequency figure: a DC reading can differ a lot. Record only. Repeat on dry ice.',
 ['Sample','R, 100 long, ohm','R, 50 long, ohm','Conductivity, S/m','Ratio to model 0.2 S/m','Record'],
 [[n,None,None,'=IF(OR(B#="",C#=""),"",0.05/((B#-C#)*0.05*0.0191))','=IF(D#="","",D#/0.2)',None] for n in ('Room, pair 1','Room, pair 2','On dry ice')],[18,18,18,18,22,24],(2,3,6))
fmt(w,'D','0.000'); fmt(w,'E','0.00')

sheet('3c Dust','Stage 3c: dust left on coupons (optional)','Sealed box, P100 respirator, wet wiping. LHS-1D simulant. Coupons the same size, compared with bare 6061. Record only: no dust percentage is claimed.',
 ['Coupon','Clean, mg','Dusted, mg','After tilt and taps, mg','Dust left, mg','Ratio to bare 6061','Record'],
 [[n,None,None,None,'=IF(OR(B#="",D#=""),"",D#-B#)','=IF(OR(E#="",$E$5="",$E$5=0),"",E#/$E$5)',None] for n in ('Bare 6061 (baseline)','PEEK','PTFE','Polyimide film','PETG print','Foam strip')],[26,12,12,20,14,18,20],(2,3,4,7))
wb.active=0; wb.save(OUT); cache_values(OUT)
print(wb.sheetnames); print('lamp: flashes x volts',q,'window',lo,hi,'dead',dead['n'],dead['last'],'lit',[(x['n'],x['last']) for x in lit])
