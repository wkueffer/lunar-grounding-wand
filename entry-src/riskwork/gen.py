import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))   # the repository folder
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
E=ROOT_+'/entry-src/entry'
T,O,N='Technical','Operational','Environmental'
# id,risk,type,cause,effect,L,C,fault current,noticed,mitigation,backup,t30,arc,ma,residual,test
R=[
('R01','First jolt exceeds 1.0 mA',T,'The spark at the pad sends a brief pulse through the grip into the palm. Our assumed 0.3 ns spark stays under the limit; a much faster one, or one both faster and wider, does not','1 ns average into the palm 0.12 to 0.24 mA at a 0.3 ns spark, 0.32 to 0.56 at 0.17 ns, 1.4 to 2.5 at 0.085 ns; with a spark 2 mm in radius 0.80 mA at 0.3 ns, 2.0 mA at 0.17 ns and 8.6 mA at 0.085 ns. Over the suit 4.8 to 5.9 mA for an instant spark (model)',3,4,'Normal sequence, not a fault. Declared peak 0.24 mA into the palm at 0.3 ns: the highest of 8 runs with a gloved hand on the grip (0.12 to 0.24), as 1 ns averages. Over 0.3 ns it reads 0.53 to 1.3 mA. Over the suit 0.05 to 0.16 mA at 0.3 ns and up to 0.63 mA at 0.17 ns. Through the lead, for sparks of 0.17 ns or slower, 0.03 mA or less with a 0.5 mm spark, 0.05 with a 2 mm one, 0.24 if the model leaves out hand and arm. If tip and pad store more charge than assumed (permittivity 3), 0.61 mA into the palm. With a published spark law for bare metal and a 1 mm gap: at most 0.10 mA into the palm and 0.06 mA over the suit. Likelihood is 3 because our assumed spark and the published law are both under and nobody has measured the spark. After the first microsecond, 0.065 mA at most through the glove. The voltmeter planned for the grip is not in these runs, so its effect is not known','Not noticeable in use; only by vacuum test','Spark 37 cm deep in a foam-lined cup; hollow resistive tip and pad with no metal; carbon-core lead; resistance in clip, rod and post','No backup: every cup and wand has the same spark','no backup','no backup','no backup','High until measured','V02'),
('R02','Flashover along the whole wand',T,'Rod surface breaks down, for example from a dust or frost track','First jolt 1.4 to 3.6 amperes over the suit surface, 1 ns average (model). Worst fault',2,5,'1,400 to 3,600 mA for about a nanosecond, then 0.092 mA steady','Lamp and green light may still work; look for tracks indoors','Long resistor string; 23 kV worst on 31 mm of rod at contact, a clean margin of 5.5 (4.7 to 7.1), scaled from PEEK data, not from glass-epoxy','No backup once it happens. Inspect wands indoors and retire a marked one','no backup','no backup','no backup','Medium; surface hold not tested','V09'),
('R03','Dusty cup mouth flashes over',N,'Dust on petals and flare between rod and metal rim','Current skips part of the rod and the post; spark at the mouth, nearer the glove',3,4,'At most 0.18 mA steady (clip resistors alone); first jolt not modelled','Lamp dim or irregular; flash seen at the mouth','147 mm surface path (0.75 MV/m average); two petal layers; mouth tilted down','Second cup, 4 s drain','yes','not shown','not shown','High: with assumed dust the margin is 1.3 to 0.3, depending on the published sample it is scaled from','V08'),
('R04','Wand broken or lead open',T,'Impact, cracked part, failed crimp','No drain; suit stays charged',2,3,'None: path open','No lamp, no green light; meter check indoors','Crimped joints; both wands metered before each walk','Second wand at the other cup: 4 s drain, 45 to 54 s for the whole second try','yes','yes','not shown','Low for total loss; 30 s is missed on the wide reading','V14'),
('R05','Crew member touches bare lander metal first',O,'Fatigue, trip, habit; cup not used first','Spark through or over the glove onto the suit at full voltage',3,5,'Not modelled. Order of magnitude: 100 A or more for well under a microsecond (110 kV across an assumed 50 to 1,000 ohm of spark and suit); no series resistor in this path','Seen or felt; suit reads drained without a lamp flash','Wand drawn 0.3 m back from the standing mark; free hand down until green; resistive covers on rail and rungs up to the hatch; cups at the ladder foot','No backup. The covers limit current only where they are (rail grab 0.18 mA steady, if the cover, not yet designed, holds the voltage)','no backup','no backup','no backup','High: depends on layout and training','V18'),
('R06','Wand slips out late or is pulled early',O,'No click, bumped wand, weak fingers','13.9 kV kept if contact is lost at 1 s, 1.8 kV at 2 s, 290 V at 3 s',2,3,'Not above the peak of an unbroken contact (circuit model)','Black band shows; no green light; the grip meter says NO PATH','Six spring fingers in the guide throat hold the rod; the green light needs a test pulse through the wand to find the suit','Push it back and hold for green; then the second wand at the other cup','yes','yes','not shown','Low','V13'),
('R07','No lander power',T,'Lander fault or cable fault','No amber or green light, tone or contact check; drain itself needs no power',2,2,'No change: 0.046 mA','Amber light out','The voltmeter in the grip has its own battery and path check. The neon lamp runs from the discharge, but a blink is no proof','Grip meter: if it fell from HIGH to LOW during a push, climb. If it was LOW from the start, that is no proof: try each pairing of wand and cup, then stay','no','yes','not shown','Low if the meter works; its circuit is simulated, not built','V11'),
('R08','Neon lamp dead or slow to start',T,'Broken lamp, open 10 megohm resistor or broken lamp wire; neon can also start late in the dark and cold','Drain slows to 8.5 to 8.7 s; no flash cue. Arcs of lamp and gas tubes stay inside sealed bulbs',2,2,'No change in peak; lamp arcs are held in sealed cells in the box on the cup','No flash while the green light works, or neither','Two bleeds and two gas tubes: the base board drains the suit alone (8.5 s) if the lamp box is cut off, so no single break there stops the drain','Go on green with the meter at LOW (green can then mean up to about 1,000 V); other cup','yes','yes','not shown','Low','V11'),
('R09','Foam outgasses or sheds carbon',N,'No vacuum data for the polyurethane foam','Carbon on pad, post or suit; if foam is lost the first jolt rises 37 to 59 times. A sample under 0.2 or over 0.6 S/m also weakens it: 0.97 mA into the palm at 0.1 S/m',3,4,'Cup without foam, over the suit: 1.8 to 5.1 mA for a 0.3 ns spark, 5.0 to 19 mA for 0.17 ns','Inspection of cup; mass loss in test','Foam sits behind the centering guide; a coated or other foam would replace it, none chosen yet','No backup for a foam material fault: the second cup has the same foam. Second cup only if one lining is damaged','yes','not shown','not shown','Medium until outgassing test','V16'),
('R10','Resistor pulse overload at contact',T,'The long tip is charged before contact, and that charge lands on the post: one 53 mm part there sees 46 to 71 kV for up to about 4 ms, 2.3 to 3.6 times its rating. A rod part sees 23 to 31 kV, up to twice its rating, for up to 0.2 ms','A part degrades, shorts or opens over repeated drains',4,3,'One section bridged: 0.092 mA (rod) or 0.061 mA (clip or post). Rod and post both: 0.18 mA','Meter check of wands indoors (the post is not metered on each walk)','Series parts; published test of a related part is only suggestive (in liquid argon); more capacitance along the post, or a longer post, if the test fails','Second cup or second wand, which sees the same pulse','yes','yes','not shown','Medium to high: the calculated range reaches past the 3.2 times at which the weakest published part failed','V10'),
('R11','Cold lead cannot bend, or cracks',N,'Lead not selected. A comparable copper-core silicone lead is rated to 208 K; surroundings go down to 55 K','Wand cannot be brought to the cup, or insulation cracks',3,4,'Crack touching lander metal beyond the clip sleeve: at most 0.18 mA steady (0.6 gigaohm); first jolt not modelled','Stiff lead; visible crack','0.6 gigaohm clip sleeve at the suit end','Second wand (same lead, same cold)','not shown','not shown','not shown','High until bent cold','V15'),
('R12','Cup or lamp box heater lost',N,'Strip, thermostat or lander supply fails','Cup cools below foam (-70 C) and lamp guidance ratings',2,3,'No change in steady current','Lander temperature telemetry (needed from lander)','Two 20 W strips per cup; blanket; G10 standoffs','Second cup with its own strips. One strip alone holding 233 K is not shown','yes','yes','not shown','Medium if both cups share one supply','V17'),
('R13','Wand clips hard to reach',O,'Stiff suit, backpack geometry','Sequence runs long (open and grip 2 to 10 s; whole job 17 to 75 s)',4,2,'None','Mock-up trial; crew report','Open clips at the hip, one flap; fallback is a grip that slides forward','No in-walk backup shown. Crewmate help not assessed','not shown','not shown','not shown','Medium; carry position is a mock-up gate','V12'),
('R14','Insulating glove: rail does not hold the suit drained',O,'Glove palm outside 1e5 to 4e7 ohm','Shaded suit recharges while climbing: it settles under 0.6 kV in average plasma, but reaches 5.5 to 10 kV within 30 s in the strongest plasma sheet; enters hatch charged',3,4,'Rail current none; suit voltage rises','Glove resistance check before flight','Stated requirement on the suit; cups can be used again','Drain again at a cup before climbing does not stop later recharge','no backup','no backup','no backup','Medium to high until glove is defined','V19'),
('R15','Suit recharges in shadow after the drain',N,'Plasma current; hand off the rail','Wand seated, 2 m2 of suit: under 100 V in the average wake, up to 130 V in the lobes, 210 V in the average plasma sheet, 420 V in the worst; up to 1,550 V for 12 m2. After withdrawal it settles under 0.6 kV in average plasma',3,2,'Plasma current only (28 to 155 nA)','Not noticed by the crew','Free hand to rail before pulling out; climb one hand on rail','Rail covers hold up to 35 V in the average wake, 93 V in the worst plasma sheet (2 m2), if the glove condition holds','yes','not shown','yes','Low with a conductive glove','V19'),
('R16','Early spark to the side of the cup, metal or foam',T,'Burr, dust or off-center wand; tip passes the wall before the pad. The foam conducts, so it can be struck too; not shown that the pad breaks down first','Spark to bare metal skips the post. Over the suit 0.25 to 0.98 mA at 0.3 ns, 1.3 to 2.9 mA at 0.17 ns, over the limit. From a stand-in model with metal straight ahead of the tip, not a sideways spark',2,4,'Steady 0.061 mA; first jolt as at left (one model)','Flash before the click','Guide and foam cover the metal everywhere except the first 90 mm; ends deburred. Vacuum shot records where the spark lands; fallback is a thin polyimide liner over the foam','Same spark risk in the second cup','yes','yes','not shown','Medium','V02'),
('R17','Charged wand near a crewmate',O,'Wand drawn while suit is charged; tip touches the other person','Crewmate takes current from the charged suit',2,3,'At most 0.061 mA steady (1.8 gigaohm); first jolt not modelled','Crew callout','Tip only 1e5 to 1e7 ohm, no metal; resistors behind it; guard disc; one person at the cup at a time (procedure)','No backup','no backup','no backup','no backup','Medium: first instant not modelled','V20'),
('R18','Charge on outer fabric or a carried item (wand, tool) enters an oxygen-rich cabin',O,'No bond wire drains charge held on insulating fabric or item surfaces','Small spark inside the cabin; ignition hazard',3,5,'Not estimated: no fabric charge data. For scale, NASA reports cotton lit at 9 to 20 mJ in oxygen at 16.5 psia and not at up to 170 mJ at 6.2 psia (ICES-2024-475); the whole suit stores 1.21 J','Not noticed by the crew','Cups at least 2 m from the hatch, used with hatch closed. This does not remove the charge','No backup. Needs suit fabric data and a cabin entry method','no backup','no backup','no backup','High and open','V21'),
('R19','Suit eyelet or inner conductor open (shared single point)',T,'Loose eyelet, broken suit conductor','No path for any wand; suit stays charged',2,4,'None: path open','No lamp, no green light on either wand','Inspect and meter eyelet to jaw indoors','No backup. Second wand uses the same eyelet and conductor','no backup','no backup','no backup','Medium: suit interface not yet designed','V14'),
('R20','Dust fools the 40 V contact check',N,'Dust on tip or pad','Crew told there is no contact when there may be, or the reverse',3,2,'No change','Check disagrees with lamp','Soft springy pad; petals wipe the rod. The drain is passive, so the check cannot block it','Lamp and green light; second push or cup','yes','yes','not shown','Medium: dust on the pad not tested','V22'),
('R21','Green light wrong: never comes, or comes too early',T,'A part fault, leakage, noise or a drifted path. A break that leaves over 120 pF on the loose end fools light and meter together (simulated)','Crew waits, or climbs with more charge than thought. Early by a part fault at 1 s: 13.9 kV left. Path at 5.5 gigaohm at 155 nA of plasma: green at 7.7 s with about 1,030 V, or up to 1,500 V with a dead lamp circuit too. Plasma current over 0.2 microamp (3 to 4 m2 of shaded suit in the strongest plasma sheet), or a lander that cannot shed the charge: late or never',3,3,'No change: 0.046 mA','Dark or green before the push, a grip meter that disagrees, or amber after ten seconds','Green needs path current under 0.2 microamp for 1 s and a 40 V test pulse that finds the suit, read through the same sense resistor, so a shorted sense part stays amber. Light must be amber before the push, and the crew count six before they trust it: by then a sound path has drained. The drain does not depend on it','A voltmeter in the grip, which shares no parts with the light. Not green by ten: other wand, other cup. Still not green: stay and call. If the meter fell from HIGH to LOW during a push, the suit is drained: climb','yes','yes','not shown','Medium until both circuits are built and tested','V26'),
('R22','Two crew touch before both have drained',O,'Helping a partner, a fall, or crowding at the ladder while one suit is drained and the other is charged','Spark from suit to suit. The drained suit goes back up to about half the voltage and must drain again',2,5,'Not modelled. No resistor in this path. At 110 kV about 0.6 J is released if both are off the lander, 1.2 J if one is still joined to it','Seen or felt; no other sign','Procedure only: one at a time at the cup, no touching until both have drained. A resistive link between suits is a possible addition, not designed','No backup. The drained suit can use its cup again','no backup','no backup','no backup','Medium: rests on procedure. No published data on voltage between two suits was found','V28'),
('R23','Lander cannot shed the drained charge',N,'Too little bare metal in sunlight, or the lander in shade. The drain moves 22 microcoulombs onto it','The lander swings negative, 16 to 33 kV in full shade (0.46 to 1.2 nF). The drain to 100 V takes 7 to 8 s with a tenth of the sunlit metal it needs, 23 s with 1 microamp leaving. Anyone not joined to the lander can be at that voltage from it, with no resistor between',2,5,'No change: 0.046 mA through the wand. A bystander who touches the lander is not modelled','Not by the green light, which reads only suit to lander and can come on while the lander is still kilovolts from the ground','Requirement on the lander: 2.1 m2 of bare metal facing the Sun at 20 microamps per m2, 11 m2 at 4, joined to the cup. Nobody touches the lander except through their own wand first, charged or not','For a bystander, their own wand, which joins them to the lander through 2.4 gigaohms. For the slow drain, none: both cups are on the same lander','no','not shown','not shown','Medium: calculated, and no real lander was checked','V29'),
]
B={'R03':'discharge yes (4 s); whole sequence not shown','R04':'discharge yes (4 s); whole second try no (45 to 54 s)','R06':None,'R07':'discharge yes (4 s); whole sequence no (35 to 40 s on average)',
'R08':'discharge yes (8.5 to 8.7 s); whole sequence not shown','R09':'not shown','R10':None,'R12':None,'R20':None,'R21':None,'R15':'not shown'}
def fixrow(r):
    r=list(r)
    if r[0]=='R16': r[10]='No backup: the second cup has the same side-spark risk'; r[11]=r[12]=r[13]='no backup'
    elif r[0] in B: r[11]=B[r[0]] or 'discharge yes (4 s); whole sequence not shown'
    if r[12]=='yes': r[12]='not shown'
    return tuple(r)
R=[fixrow(r) for r in R]
assert len(R)==23
byid={r[0]:r for r in R}

wb=openpyxl.Workbook(); wb.properties.creator='Entry team'; wb.properties.lastModifiedBy='Entry team'
th=Side(style='thin',color='999999'); bd=Border(left=th,right=th,top=th,bottom=th)
def sheet(ws,title,note,head,rows,widths):
    ws.title=title
    ws['A1']=note; ws['A1'].alignment=Alignment(wrap_text=True,vertical='top')
    ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=len(head)); ws.row_dimensions[1].height=48
    ws.append(head)
    for r in rows: ws.append(r)
    for i,w in enumerate(widths): ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment=Alignment(wrap_text=True,vertical='top'); c.border=bd
            if c.row==2: c.font=Font(bold=True); c.fill=PatternFill('solid',fgColor='DDDDDD')
    ws.freeze_panes='C3'; ws.print_title_rows='2:2'
    ws.page_setup.orientation='landscape'; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToHeight=0

head=['ID','Risk','Type','Cause','Effect on the crew','Likelihood (1 to 5)','Consequence (1 to 5)','Score','Current if it happens','How it would be noticed','Mitigation in the design','Backup or redundant path','Backup done within 30 s?','Backup keeps arc off suit?','Backup stays under 1.0 mA?','Residual risk','Owner test (Verification sheet)']
rows=[[r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[5]*r[6],*r[7:]] for r in R]
sheet(wb.active,'Risk matrix',
 'Resistive Wand and Shielded Cup. Nothing has been built or tested; all figures are calculated, assumed or published. Likelihood and consequence are our own judgement, not data. Likelihood: 1 remote, 3 possible during a mission, 5 expected. Consequence is scored after the listed backup, if there is one: 1 nuisance, 2 delay with a working backup, 3 loss of one device or a brief rise in current, 4 suit not drained or current above 1.0 mA, 5 high current or spark at the crew. Backup columns: yes = supported by calculation, not tested; no; not shown; no backup. In normal use the spark is inside the cup by geometry, but no backup has been shown by test to keep every arc off the suit. The 30 s is judged for the discharge and, where noted, the whole sequence. Every fresh spark depends on the unmeasured spark speed (R01), so under 1.0 mA reads not shown.',
 head,rows,[6,30,13,28,34,11,12,7,30,24,34,34,13,13,13,22,13])

g=wb.create_sheet('Grid'); g['A1']='Risk IDs placed by likelihood (rows) and consequence (columns). Our own judgement. Dark: score 12 or more. Light: 8 to 10.'
g.merge_cells('A1:F1'); g['A1'].alignment=Alignment(wrap_text=True,vertical='top'); g.row_dimensions[1].height=36
g.append(['Likelihood \\ Consequence',1,2,3,4,5])
for L in range(5,0,-1):
    g.append([L]+[', '.join(r[0] for r in R if r[5]==L and r[6]==C) for C in range(1,6)])
for row in g.iter_rows(min_row=2,max_row=7):
    for c in row:
        c.border=bd; c.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center')
        if c.row>2 and c.column>1:
            s=(8-c.row)*(c.column-1)
            c.fill=PatternFill('solid',fgColor='E8A09A' if s>=12 else 'F7DFA6' if s>=8 else 'E3EFD9')
        else: c.font=Font(bold=True)
g.column_dimensions['A'].width=26
for x in 'BCDEF': g.column_dimensions[x].width=20
for i in range(3,8): g.row_dimensions[i].height=40
g.page_setup.orientation='landscape'

M=[
('No drain on one cup (pad, post, both bleeds)','Cup 1','Cup 2, or a second push','Eyelet, suit conductor, wand','R04, R10'),
('Foam outgasses, sheds or is lost','Foam lining','NO BACKUP for a material fault; second cup if only one lining is damaged','Same material in both cups','R09'),
('Sense resistor, base board part or lamp box gas tube shorted or open','Lamp box and base board parts','Drain continues (4.0 to 8.7 s); lamp or green light lost: grip meter, or second wand at the other cup','Post, base board','R08, R21'),
('Resistor section bridged or shorted (steady current stays 0.05 to 0.18 mA)','Clip, rod or post string','The sections still whole carry the voltage; second wand or cup','Same part in every string','R02, R10'),
('Resistors over their rating at contact','Series resistor string','Second wand or cup, which sees the same pulse','Same part in every wand and post','R10'),
('Wand clips hard to reach','Open clips at the hip','No backup shown in the walk; sliding grip is a design fallback','Same carry position for both wands','R13'),
('Suit recharges in shadow','Hand on the rail','Rail covers, only with the glove condition; drain again at a cup','Glove and suit conductor','R15'),
('Dust fools the contact check','40 V contact check','Lamp and green light; the passive drain is not blocked','Dust on the same pad','R20'),
('One wand broken or open','Wand 1','Wand 2 at the other cup, 45 to 54 s for the whole second try','Eyelet, suit conductor, cup','R04'),
('Latch not engaged or wand slips','Spring fingers and ridge','Black band, push it back, second wand at the other cup','Same guide design in both cups','R06'),
('Lamp dead, or lamp box cut off','Neon flash; lamp box bleed','Green light and tone (lander power); base board bleed and 1000 V tube drain the suit in 8.5 s','Post and base board','R08'),
('No lander power','Green light and tone','Voltmeter in the grip, on its own battery: climb if it fell from HIGH to LOW during a push','Both cups may share the supply; the meter does not','R07'),
('Lamp dead and no lander power together','Flash and light','Voltmeter in the grip; then the second wand at the other cup, which has its own lamp','Lander supply','R07, R08'),
('Green light stays off or is wrong','Green light circuit','Voltmeter in the grip. Amber before the push proves the light can change, and the count of six covers a light that turns early. Second wand at the other cup, with its own light','Same circuit design in both cups; the meter must share no parts with it','R21'),
('Heater lost on one cup','Cup heaters','Other cup','Lander supply','R12'),
('SHARED SINGLE POINT: suit eyelet open','Eyelet and clip jaw','NO BACKUP. Both wands clip to the same eyelet','Every drain','R19'),
('SHARED SINGLE POINT: suit inner conductor open or incomplete','Suit conductor','NO BACKUP','Every drain and the rail','R19'),
('First jolt over 1.0 mA','Foam-lined cup','NO BACKUP. Same spark in every cup and wand','Design common to all units','R01'),
('Early spark to the side of the cup','Centering guide','NO BACKUP. The second cup has the same risk','Design common to both cups','R16'),
('Whole-wand flashover','Long resistor string','NO BACKUP after the event','Design common to all wands','R02'),
('Dusty mouth flashover','147 mm path, petals','Second cup, if it is cleaner','Same dust exposure on both','R03'),
('Bare lander metal touched first','Procedure and rail covers','NO BACKUP','All crew','R05'),
('Glove insulates','Rail holds suit drained','NO BACKUP for the climb (the rail does nothing)','All crew','R14'),
('Charge on insulating fabric enters cabin','None','NO BACKUP','All suits','R18'),
('Charged wand near crewmate','Tip resistance, guard disc, procedure','NO BACKUP','All wands','R17'),
('Cold lead stiff or cracked','Silicone lead','No proven backup: second wand has the same lead','Both wands','R11'),
('No drain anywhere','Wands and cups','Treat suit as charged, touch no metal, call the lander team. No approved way left to drain: open point','This is a safe-state procedure, not a drain','R19, R04'),
('Two crew touch before both have drained','Procedure: one at a time, no touching','NO BACKUP. The drained suit goes back to its cup and drains again','Both crew','R22'),
('Lander cannot shed the drained charge','Bare metal in sunlight on the lander','For people: touch the lander only through a wand. For the drain: NO BACKUP','Lander, both cups','R23'),
]
assert {x for m in M for x in m[4].split(', ')}=={r[0] for r in R}
sheet(wb.create_sheet(),'Failure to backup','Each failure mode, what it defeats, what takes over, and what the two share. "NO BACKUP" is stated where none exists. The rail is never a backup for a charged suit. No backup has been tested.',
 ['Failure mode','Primary path','Backup or redundant path','Shared with primary','Risk IDs'],M,[44,30,58,38,14])

J,P,Lt='First (bench; nothing ordered)','Proposed for Phase 2; no laboratory arranged','Later'
TR=[
('Whole system',2,'Build the 5 kV bench wand, post and cup','Discharge curve and lamp behaviour match the circuit model (TRL 3)',J,'5 kV supply, electrostatic voltmeter, bench resistors'),
('Resistive path (wand and post)',2,'Bench drain and single-fault check','Time to 100 V and currents as predicted',J,'Bench parts; bench post resistors are used at 5 kV only'),
('Resistive path at full voltage and cold',2,'100 kV shot in vacuum, cold resistance check','Surface and parts hold; resistance within the 5.5 gigaohm drift allowance (TRL 4)',P,'Outside vacuum high-voltage laboratory. Flight post resistors have a listed 12 week lead, so they may miss Phase 2: the shot would use a substitute string, not yet selected'),
('Foam-lined cup (first jolt)',2,'Measure spark rise time and current; outgassing test ASTM E595','Measured current under 1.0 mA, 1 ns average; foam or a substitute passes',P,'Laboratory, fast current probe, foam samples'),
('Cup mouth with dust',2,'110 kV across dusty petals and flare in vacuum','No flashover with LHS-1D simulant (TRL 4)',P,'Vacuum chamber, LHS-1D, printed or PEEK mouth parts'),
('Latch fingers and black band',2,'Bench click and pull force; band seen in low light and glare','Clicks on straight push, releases near 24 N (17 to 35)',J,'Printed guide, force gauge, pressurized glove trial later'),
('Lead and suit clip',2,'Bend the lead in liquid nitrogen, then high-voltage hold; design the clip','No cracking after 32 bends at 77 K (55 K still open)',P,'Lead sample, liquid nitrogen, high-voltage test'),
('Carry clips and human factors',2,'Mock-up reach and stow trial','Carry position works; times replace estimates',J,'Backpack mock-up, gloves'),
('Full-size system, TRL 5',2,'Full-size wand and cup at 110 kV in thermal vacuum with dust, no people','Peak current, drain, latch and surfaces pass at 55 K wand and 233 K cup with LHS-1D',Lt,'Flight-like unit, thermal vacuum high-voltage facility'),
('Full-size system, TRL 6',2,'Same unit with suited operators and a lander mock-up, end to end','32 insertions, whole job timed, every verification row closed',Lt,'Pressurized gloves or suits, trained subjects, lander ladder mock-up'),
]
sheet(wb.create_sheet(),'TRL plan','TRL (technology readiness level) today is 2: a concept worked out on paper. Per-element levels are our own judgement and none is above 2, because nothing is built. No outside laboratory result is in hand.',
 ['Element','TRL now','Next step','Evidence that raises it','When','What is needed'],TR,[34,9,48,52,24,52])

A,Te,I,D='Analysis','Test','Inspection','Demonstration'
C='Calculated, not tested'; NS='Not started'
V=[
('V01','Drain to 100 V within 30 s at 110 kV, 200 pF',Te,'100 V or less within 30 s with no plasma, worst lamp and path drift. In strong plasma a shaded suit settles above 100 V','Bench (5 kV scaled), then Phase 2',C),
('V02','Peak current in normal use, first jolt included: 1.0 mA limit, 0.2 mA target',Te,'1 ns average under 1.0 mA; spark rise measured','Phase 2 at 100 kV or more','Calculated, under the limit for our assumed spark only. Into the palm: 0.12 to 0.24 mA at a 0.3 ns spark, 0.32 to 0.56 at 0.17 ns, 1.4 to 2.5 at 0.085 ns (over). Over the suit: 0.05 to 0.16 mA at 0.3 ns, 0.16 to 0.63 mA at 0.17 ns. With a published spark law: at most 0.10 mA into the palm, 0.06 mA over the suit'),
('V03','No single shorted or open part raises steady current above 0.1 mA; a cracked lead or an arc at the mouth stays at 0.18 mA or less',Te,'Each section bridged in turn, under 0.1 mA scaled to 110 kV; clip sleeve alone 0.18 mA or less','Bench',C),
('V04','Suit voltage when green comes on (we propose 500 V, 25 microjoules)',Te,'500 V or less at the green light with no part failed and the path at 2.4 gigaohm; 1,000 V or less with one part failed','Bench',C),
('V05','An arc never contacts suit or astronaut',Te,'High-speed or camera record of every shot; all sparks inside the cup','Phase 2','Not shown'),
('V06','Field at suit and glove under 1 MV/m',A,'Field model with dust and full geometry under 1 MV/m at suit and glove (not met inside the cup by design)','Phase 2',C),
('V07','Neon lamp and gas tube arcs stay in sealed cells',I,'Intact sealed envelopes before and after test; box closed','Bench',NS),
('V08','Cup mouth holds with dust',Te,'No flashover at 110 kV with LHS-1D','Phase 2','Calculated margin 1.3 to 0.3 with assumed dust: not shown'),
('V09','Rod and post surfaces hold at contact',Te,'No flashover over repeated 100 kV contacts; else add an insulating sleeve over the first 200 mm of the rod behind the tip (not designed or modeled)','Phase 2',C),
('V10','Resistors survive the contact pulse',Te,'Resistance unchanged after 32 drains','Phase 2',C),
('V11','Signals work without lander power and in glare',D,'Crew identify flash, light, tone and meter correctly; count of six followed','Bench, later suited',NS),
('V12','Whole job time and reach with gloves',D,'Reach and stow work; measured time recorded against 30 s','Mock-up, later suited',NS),
('V13','Latch clicks, holds, releases; black band readable',Te,'Click on push, release at 17 to 35 N with the pad (26 to 44 N without), band readable in glare and shade','Bench',NS),
('V14','Path continuity from suit eyelet to tip',I,'Meter reading in range before every walk; suit eyelet design reviewed','Bench, later suit',NS),
('V15','Worn parts work cold (55 to 238 K)',Te,'Lead bends at 77 K without cracks; data or test down to 55 K','Phase 2, later',NS),
('V16','Foam outgassing and shedding',Te,'ASTM E595: total mass loss at most 1.0 percent, condensables at most 0.10 percent; no loose carbon','Phase 2',NS),
('V17','Lander parts held at 233 K; power within 40 W, heaters included',A,'Thermal model and test hold 233 K; 40 W or less at any time (36 W expected with one cup in use), 96 W of strips installed','Phase 2, later',C),
('V18','Crew cannot easily touch bare lander metal first',D,'Suited approach trials with no bare-metal contact','Later',NS),
('V19','Suit stays drained on the climb',Te,'Glove palm to suit conductor 1e5 to 4e7 ohm; suit 110 V or less on rail (107 V at 155 nA with the cover at its upper 0.65 gigaohm and the glove at 4e7)','Phase 2, later','Calculated, only with the glove condition; not tested'),
('V20','Charged wand touching a second person',A,'1 ns average under 1.0 mA in the field model','Phase 2',NS),
('V21','No ignition hazard from charge on fabric at cabin entry',A,'Stored charge on fabric bounded below an agreed ignition limit','Later, needs suit data',NS),
('V22','Dust on tip and pad does not stop the drain or fake contact',Te,'Drain and check correct with dusted parts','Phase 2',NS),
('V23','Total mass under 20 kg',I,'Weighed hardware under 20 kg','Later',C),
('V24','Four EVAs over 10 days: 32 insertions and abrasion',Te,'No damage or function loss after 32 dusty insertions','Phase 2, later',NS),
('V25','Contact bounce does not raise current',Te,'Openings of 1 to 300 ms: current not above the peak of an unbroken contact','Bench',C),
('V26','Green light comes only on a drained, connected suit',Te,'Green only after path current has stayed under 0.2 microamp for 1 s and the pulse finds the suit; never with the lead open, the sense resistor shorted, the wand out or the suit above 1,100 V (drifted path at 155 nA of plasma; up to 1,500 V if the lamp circuit has failed too)','Phase 2',NS),
('V27','The failure rule never sends a charged suit up the ladder after one fault','Analysis','Program walks the rule and its backup table for every single fault, pair and triple, from 110 kV. Pass: no single fault ends in a climb above 1,100 V','Software only','Checked in software, not with people. With a voltmeter in the grip that shares no parts with the light: 30 single faults, none; 408 pairs, none; 3,328 triples, 16 do. Without the meter: none of 24, 6 of 255 and 123 of 1,582. One single fault still leaves a person outside: an open hip eyelet. It assumes that both circuits, simulated but not built, work as described, and that a broken end holds under 120 pF'),
('V29','The lander sheds the drained charge',A,'At least 2.1 m2 of bare metal facing the Sun and joined to the cup at 20 microamps per m2, 11 m2 at 4, or a lander shift under 100 V shown by its maker','Later','Calculated need; no real lander checked'),
('V28','Two crew, one drained and one charged, never touch',D,'Suited trials of a paired return with no contact before both have drained; later, a link between suits with no arc on either','Later',NS),
]
assert {r[-1] for r in R} <= {v[0] for v in V}
sheet(wb.create_sheet(),'Verification','How each requirement will be checked. No hardware has passed anything: status is calculated (on paper or in a model), checked in software, not shown or not started.',
 ['ID','Requirement','Method','Pass line','Stage','Status'],V,[6,62,14,76,28,22])
wb.save(E+'/risk-matrix.xlsx')

S={i:byid[i][5]*byid[i][6] for i in byid}
top=[('R05','Bare lander metal touched first','Start 0.3 m back, free hand down, rail covers.','No backup.'),
('R18','Charged fabric or item enters oxygen-rich cabin','Cups 2 m or more from a closed hatch. Charge stays.','Open: no fabric data.'),
('R01','First jolt over 1.0 mA if the spark is fast','Foam, 200 mm hollow tip. Next: 0.3 to 0.4 S/m foam.','2.5 mA if fast, 8.6 if also wide. No backup.'),
('R10','Post resistors over rating','Pulse tests. Next: a longer post.','2.3 to 3.6 times, not tested.'),
('R03','Dusty cup mouth flashes over','147 mm surface, petals, down-tilt. Second cup.','Margin 1.3 to 0.3 (assumed dust).'),
('R11','Cold lead will not bend or cracks','0.6 gigaohm at the suit end. Cold bend test.','No lead selected yet.'),
('R09','Foam sheds or outgasses in vacuum','Behind the guide; outgassing test; other foam, not chosen.','No vacuum data.'),
('R14','Insulating glove: recharge on the climb','Glove resistance is a suit requirement.','No backup.'),
('R02','Whole-wand flashover','Long resistor string; inspection.','1.4 to 3.6 A, 1 ns.')]
assert [S[t[0]] for t in top]==[15,15,12,12,12,12,12,12,10]
tr=''.join(f'<tr><th scope="row">{i} {n}</th><td class="n">{S[i]}</td><td>{a}</td><td>{b}</td></tr>' for i,n,a,b in top)
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Risk Assessment Overview</title><link rel="stylesheet" href="style.css">
<style>h2{{margin-top:4pt}}p{{margin-bottom:3pt}}li{{margin-bottom:1pt}}td,th{{padding-top:1pt;padding-bottom:1pt}}</style></head><body>
<h1>Risk Assessment Overview</h1>
<p class="sub">Resistive Wand and Shielded Cup: Draining a Charged Spacesuit Before the Ladder</p>
<p><strong>The top two risks have no backup: touching bare lander metal first, and carrying charge on fabric into the cabin.</strong> Next is the first pulse: 0.24 mA into the palm, under the 1.0 mA limit but over the 0.2 mA target, and only for the spark we assumed. Nothing has been built or tested. Scores are our judgement: likelihood times consequence, 1 to 5 each.</p>
<table><thead><tr><th scope="col" style="width:34%">Top risks, in order</th><th scope="col" class="n" style="width:8%">Score</th><th scope="col" style="width:38%">What we do</th><th scope="col" style="width:20%">What is left</th></tr></thead><tbody>{tr}</tbody></table>
<p>Also 10: two crew touching (R22), a lander that cannot shed the charge (R23).</p>
<h2>Backups, and where there are none</h2>
<p>A second cup or push repeats the 4 s drain. A whole second try takes 45 to 54 s, over the 30. A voltmeter in the grip backs up the green light. No backup is shown to keep arcs off the suit or stay under 1.0 mA. Nothing backs up an open suit eyelet (shared by every wand), a cold-cracked lead, foam loss, a fast spark, a spark to the side of the cup, a whole-wand flashover, bare metal touched first, two crew touching before both drain, or charge on fabric.</p>
<p>One bridged resistor section keeps the steady current under 0.1 mA at 110 kV. A cracked lead, a mouth arc, or two bridged sections can reach 0.18 mA steady. The workbook maps every listed risk to its backup.</p>
<h2>Proposed plan from readiness level 2 (nothing ordered, no lab arranged)</h2>
<table><thead><tr><th scope="col" style="width:31%">When</th><th scope="col" style="width:61%">Work</th><th scope="col">Level</th></tr></thead><tbody>
<tr><th scope="row">First</th><td>5 kV bench: drain, faults, latch, carry mock-up.</td><td>3</td></tr>
<tr><th scope="row">Phase 2, if selected</th><td>Cold, dusty parts; 100 kV vacuum shot.</td><td>4</td></tr>
<tr><th scope="row">Later</th><td>Full size, thermal vacuum, dust; then suited operators.</td><td>5, 6</td></tr>
</tbody></table>
<h2>Three tests that would change our minds</h2>
<ol>
<li><strong>Spark speed and width in vacuum at 100 kV or more.</strong> Pass: under 1.0 mA over suit and into palm, 1 ns average. Fail: stronger foam, longer tip.</li>
<li><strong>Dusty mouth at 110 kV in vacuum.</strong> Pass: no flashover with lunar dust simulant. Fail: a longer or better protected surface.</li>
<li><strong>Cold lead.</strong> Pass: 32 bends at 77 K, then holds 110 kV. Fail: a different lead.</li>
</ol>
</body></html>'''
open(E+'/risk.html','w').write(html)
