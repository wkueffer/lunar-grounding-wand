"""Two workbooks: the entry bill of materials and the bench buy list (with one CSV per seller).
Prices as seen or assumed 2026-12-27. Nothing bought. Formulas get cached values from check_workbooks.cache_values."""
import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import sys; sys.dont_write_bytecode=True
sys.path.insert(0,ROOT_+'/cad')
import csv, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from params import LGC
from check_workbooks import cache_values
OUT=ROOT_+'/cad/out/'
BOM=ROOT_+'/entry-src/entry/bill-of-materials.xlsx'
H=PatternFill('solid',fgColor='1F3A5F'); th=Side(style='thin',color='BBBBBB'); B=Border(left=th,right=th,top=th,bottom=th); WR=Alignment(wrap_text=True,vertical='top')

def put(w,r,c,v,fmt=None):
    x=w.cell(r,c,v); x.border=B; x.alignment=WR
    if fmt: x.number_format=fmt
    return x
def table(w,row,head,rows,widths):
    for j,h in enumerate(head,1): x=put(w,row,j,h); x.font=Font(bold=True,color='FFFFFF'); x.fill=H
    for i,r in enumerate(rows,row+1):
        for j,v in enumerate(r,1): put(w,i,j,v)
    for j,n in enumerate(widths,1): w.column_dimensions[L(j)].width=n
def title(w,t,*notes):
    w['A1']=t; w['A1'].font=Font(bold=True,size=14)
    for i,n in enumerate(notes,2): w.cell(i,1,n)
def page(w):
    w.page_setup.orientation='landscape'; w.page_setup.fitToWidth=1; w.page_setup.fitToHeight=0; w.sheet_properties.pageSetUpPr=openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)

# ---------------------------------------------------------------- 1. bill of materials
S,M,T='sourced','made to drawing','to select'
CUT,TURN,PRN='cut +/-0.5','turned +/-0.1','+/-0.3'
def n(k): return LGC[k]
# name, part number, maker or source, qty, material (flight), size and tolerance, assembly, status, bench stand-in / note, material set, tolerance set, source set, catalogued source set
E=[]
def row(name,pn,src,qty,mat,size,asm,status,note,m=1,t=1,s=1,c=None): E.append([name,pn,src,qty,mat,size,asm,status,note,m,t,s,int(status==S) if c is None else c])
# cup
row('cup-shell',n('cup-shell'),'McMaster-Carr 9056K97 tube, then drilled to drawing',2,'6061-T6 aluminum','127 OD x 120.65 ID x 609.6, uncut 24 in tube; holes turned +/-0.1','3 x M4 to the angle clips',M,'Bench: same tube.',c=1)
row('angle-clip',n('angle-clip'),'made to drawing from 6061 angle; stock seller to select',6,'6061-T6 aluminum','20 x 20 x 3 x 25 long; '+CUT,'one M4 through the shell into a tapped hole, one M4 with nut to the end plate',M,'Bench: aluminum angle.',c=0)
row('end-plate',n('end-plate'),'made to drawing from plate; metal supplier to select',2,'6061-T651 aluminum','127 disc x 3.175; '+CUT,'M4 to angle clips, M3 to base board',M,'Bench: may be a 152 square.',c=0)
row('base-board',n('base-board'),'made to drawing; board stock to select',2,'G-10CR, copper on the front face','98 disc x 1.6, 3 notches; '+CUT,'3 x M3 to the end plate',M,'Bench: FR4 copper clad.',c=0)
row('post-tube',n('post-tube'),'McMaster-Carr 6394A21 (FR4, bench); G-10CR grade to select',2,'G-10CR','15.875 OD x 12.7 ID x 164; '+CUT,'glued in the socket',M,'Same length as before: the pad sleeve makes up the longer post.',c=0)
row('pad-sleeve',n('pad-sleeve'),'made to drawing; resistive coating to select',2,'PEEK, resistive skin on the front 50','hollow sleeve 50 long plus a bare 20 socket, 15.875 dia, 1 wall, 1e5 to 1e7 ohm end to end with the pad; '+PRN,'bonded over the front of the post tube, pad bonded to its front',M,'Puts the first resistor 77 behind the pad face, which lowers its voltage at first contact. Bench: thin print with a brushed carbon coat.',c=0)
row('post resistor, 200 megohm','SM108032006FE','Ohmite',6,'thick film on ceramic','200 megohm +/-1%, 20 kV, 52.8 long','three in series, joints crimped, inside the post tube; maker terminals carry 96 percent tin solder',S,'Bench: SM104032006FE (10 kV), 5 kV only. Listed lead time 12 weeks; one seller page showed none in stock and a 50 piece minimum.')
row('contact-pad',n('contact-pad'),'made to drawing; molding shop to select',2,'resistive silicone','hollow cap 16 dia x 24, 1 wall, 2 face, 1e5 to 1e7 ohm end to end; '+PRN,'bonded on the pad sleeve with resistive silicone',M,'Its own spring, no metal. Bench: thin flexible print with a brushed carbon coat, checked with an ohmmeter. Kept at 233 K.',c=0)
row('post wiring','LGC-202','to select',2,'copper','to select','crimped, behind the first resistor only',T,'',1,0,0)
row('post-socket',n('post-socket'),'made to drawing; PEEK stock to select',2,'PEEK','40 dia base, 12 high; '+PRN,'glued to the base board',M,'Bench: print.',c=0)
row('aiming-cone',n('aiming-cone'),'made to drawing; PEEK stock to select',2,'PEEK','50 dia x 38; '+PRN,'glued on the pad sleeve, 0.5 clear of the pad',M,'Bench: print.',c=0)
row('foam-lining','78192079 (LS-18, 0.75 x 24 x 24 in)','Laird Eccosorb LS-18',2,'carbon-loaded polyurethane foam','19.1 thick, rolled to 82.4 bore, 518 long; cut +/-1; 0.2 to 0.6 S/m, permittivity 2 or less at 2 to 6 GHz','rolled into the tube, 90 behind the rim to the base board',S,'One sheet per cup. Reject a sheet outside the conductivity and permittivity limits: the maker states no tolerance. Vacuum outgassing and a polyimide foam substitute still to be tested. Part number and grade read on the maker part page; no price or stock seen.')
row('collar (flare)',n('collar'),'made to drawing; PEEK stock or print service to select',2,'PEEK','180 ID mouth, 60 over the shell, 60 forward, 3.5 wall, bore 127.9; white pigment or white coat; '+PRN,'silicone bond and band clamp',M,'Bench: white print.',c=0)
row('centering-guide',n('centering-guide'),'made to drawing; PEEK stock or print service to select',2,'PEEK','118 mouth to 24 throat at 140 deep, 160 long in all, 3 wall, 80 or less where it enters the lining; '+PRN,'glued in the collar lip',M,'Bench: print.',c=0)
row('dust-petals',n('dust-petals'),'made to drawing; laminated polyimide sheet, seller to select (standard film stops near 0.125)',4,'polyimide sheet, laminated','187.4 dia x 0.5, 12 slits, 8 center hole; cut +/-0.5','two layers under the keeper',M,'Bench: PTFE sheet, ePlastics PTFENAT0.020X12. PTFE is brittle at 77 K.',c=0)
row('petal-keeper',n('petal-keeper'),'made to drawing; PEEK stock to select',2,'PEEK','ring, 176 ID, 3.5 thick; '+PRN,'bonded in the collar rim',M,'Bench: print.',c=0)
row('latch fingers','LGC-111 (part of the centering-guide)','made to drawing with the guide; PEEK stock or print service to select',2,'PEEK','6 spring fingers, last 40 of the guide thinned to 2, inward bump, 17 bore +0/-0.3, at 160 deep; other sizes '+PRN,'part of the guide, slit into its rear end',M,'Bench: print. Calculated at room temperature: push about 15 N clicks the fingers, 24 N with the pad; the latch holds about 33 N (26 to 44), about 24 N at the hand with the pad pushing (17 to 35). Not tested.',c=0)
row('white coat and black seat band','LGC-203','paint to select',4,'ceramic-filled paint, white and black','rod white; band 30 wide, 397 to 427 behind the tip face; final place set on the mock-up','painted on each wand',T,'Bench: black and white tape or paint. Black showing means not seated. The band hides about 2 mm before the click, so no black is not proof of seating.',1,0,0)
row('mount-standoff',n('mount-standoff'),'made to drawing from G-10 rod; seller to select',8,'G-10CR','11.3 dia x 30, one end coped to the shell; '+CUT,'bonded to shell and lander',M,'Bench: plywood V blocks.',c=0)
row('bond foil, shell to lander','LGC-204','to select',2,'copper foil','wide and thin; size not set','clamped at both ends',T,'Lander interface not given.',1,0,0)
row('heater strip, cup','LGC-205','to select',4,'film heater','20 W; two per cup','bonded to the shell',T,'Bench: none.',1,0,0)
row('heater, lamp box','LGC-206','to select',2,'film heater','8 W','bonded to the lamp box',T,'Bench: none.',1,0,0)
row('thermostat','LGC-207','to select',4,'to select','set to 233 K, one controller caps total power at 40 W','bonded and wired',T,'',0,0,0)
row('multilayer blanket','LGC-208','to select',2,'multilayer insulation','on the shell only','wrapped and tied',T,'Never on the collar or mouth.',1,0,0)
row('screw M4, with 6 nuts in all','ISO 7380 M4','to select',16,'A4 stainless steel','M4, ISO 7380 limits','screwed',T,'Standard item; seller not picked.',1,1,0)
row('screw M3','ISO 7380 M3','to select',14,'A4 stainless steel','M3, ISO 7380 limits','screwed',T,'Standard item; seller not picked. 6 for the base boards, 8 for the lamp box lids.',1,1,0)
row('silicone bond and band clamp','LGC-209','to select',2,'RTV silicone; polymer or stainless clamp','to select','bonded',T,'Cold rating to check.',0,0,0)
# lamp box
row('lamp-box',n('lamp-box'),'made to drawing; PEEK stock to select',2,'PEEK','110 x 70 x 45 with foot; '+PRN,'two M4 to the end plate',M,'Bench: print.',c=0)
row('lamp-hood',n('lamp-hood'),'made to drawing; PEEK stock to select',2,'PEEK, black','40 deep; '+PRN,'fitted to the box',M,'Bench: print in black.',c=0)
row('circuit board','LGC-210','to select',2,'G-10CR','fits 110 x 70 box; layout not drawn','screwed in the box',T,'Bench: perforated board.',1,0,0)
row('pad capacitor, 4.7 nF (five in series)','B32642H8472J000','TDK',10,'polypropylene film','4.7 nF +/-5%, 2 kV','soldered at the base board, 0.94 nF total',S,'Cold rating to check; box heated.')
row('lamp capacitor, 4.7 nF','B32642H8472J000','TDK',2,'polypropylene film','4.7 nF +/-5%, 2 kV','soldered',S,'')
row('resistor, 10 megohm','SM104031005JE','Ohmite',2,'thick film on ceramic','10 megohm +/-5%','soldered at the base board',S,'')
row('bleed resistor, 2 gigaohm','SM108032007FE','Ohmite',4,'thick film on ceramic','2 gigaohm +/-1%','soldered, one at the base board and one in the lamp box',S,'Split so that an open part or wire in the lamp box cannot stop the drain.')
row('gas tube, 1000 V, at the base board','CG21000L','Littelfuse',2,'ceramic gas tube','1000 V, maker limits','soldered from board copper to the sense point',S,'Fires if the lamp circuit is open or part of the path is bridged. Normal peak there is about 500 V.')
row('neon lamp','A1A','VCC',2,'glass, neon fill','breakdown 95 V DC or less by the maker sheet; model uses 90 V (sort each lamp)','soldered, facing the crew',S,'No cold rating; box heated. Neon lamps can start late in the dark: test cold and dark, or pick a type made for dark starting.')
row('resistor, 4.7 kilohm','MFR-25FTF52-4K7','Yageo',2,'metal film','4.7 kilohm +/-1%','soldered, in series with the lamp',S,'')
row('gas tube clamp, 300 V, in the lamp box','2035-30-B5LF','Bourns',2,'ceramic gas tube','300 V, maker limits','soldered',S,'')
row('amber and green light, tone and 40 V contact check','LGC-211','to design',2,'to select','0.5 W idle, 3 W active (estimate)','on the circuit board, lander power; sense resistor on the base board',T,'Designed on paper and simulated, not built: schematic and parts in the supplement, code/light-and-meter. Includes a 100 kilohm sense resistor with a diode pair across it, on the base board between the sense point and the shell. Logic stated in the electrical analysis.',0,0,0)
row('wiring, feedthroughs and ground lug','LGC-212','to select',2,'fluoropolymer insulated wire','to select','through board and end plate; two wires to each lamp box, feed and return to the sense point',T,'',0,0,0)
# wand
row('rod-tube',n('rod-tube'),'McMaster-Carr 6394A21 (FR4, bench); G-10CR grade to select',4,'G-10CR','15.875 OD x 12.7 ID x 510; '+CUT,'tip bonded in front, 60 held in the grip',M,'Bench: FR4 tube or CTS CPVC.',c=0)
row('rod resistor, 100 megohm','SM108031006FE','Ohmite',24,'thick film on ceramic','100 megohm +/-1%, 20 kV rated, 15.8 kV by its 2.5 W limit, 52.8 long','six per rod, in series with three of 200 megohm, joints crimped, in the rod tube',S,'Rated to 218 K. Maker terminals carry 96 percent tin solder: cold test needed. Stock reports differ between sellers.')
row('rod resistor, 200 megohm','SM108032006FE','Ohmite',12,'thick film on ceramic','200 megohm +/-1%, 20 kV, 52.8 long','three per rod, second to fourth from the grip, joints crimped',S,'Same part as the post. The longer tip leaves room for nine bodies, not twelve. Bench: SM104032006FE (10 kV), 5 kV only.')
row('resistive-tip',n('resistive-tip'),'made to drawing; resistive coating to select',4,'PEEK with a carbon-loaded skin','hollow cap 200 long plus a 25 stem, 15.875 dia, 1 wall, 1.5 face, 1e5 to 1e7 ohm end to end; '+PRN,'bonded in the rod end, no metal',T,'Bench: thin print with a brushed carbon coat, checked with an ohmmeter. Hollow so that little plastic sits near the spark.',1,1,0)
row('latch ridge',n('latch-ridge'),'made to drawing; PEEK stock to select',4,'PEEK','19.0 +0.3/-0 across (1.56 high), 208.5 to 214.5 behind the tip face; other sizes '+PRN,'bonded on the rod',M,'Bench: print. It must pass the petals and the throat.',c=0)
row('guard-disc',n('guard-disc'),'made to drawing; PEEK stock or print service to select',4,'PEEK','100 dia x 8 with rear plug; '+PRN,'glued to rod and grip',M,'Bench: print.',c=0)
row('grip',n('grip'),'made to drawing; G-10CR tube 38.1 x 31.75 seller to select',4,'G-10CR','38.1 OD x 31.75 ID x 200; '+CUT,'glued to the guard disc',M,'Bench: FR4 or CPVC.',c=0)
row('lead',n('lead'),'carbon-core high voltage lead; no supplier found yet',4,'silicone insulated, carbon core','17.5 OD, 1.1 m with clip sleeve, 10 to 20 kilohm per meter; '+CUT,'crimped at both ends, 140 inside the grip',T,'Bench: 8 mm carbon-core spark plug wire, 3,500 ohm per foot. The resistance damps the first jolt. Cold bend unproven.',1,1,0)
row('clip-sleeve',n('clip-sleeve'),'McMaster-Carr 6394A24 (FR4, bench); G-10CR grade to select',4,'G-10CR','19.05 OD x 15.875 ID x 350; '+CUT,'butted to the end of the lead, first resistor crimped to the lead core',M,'Bench: FR4 tube.',c=0)
row('clip sleeve resistor, 100 megohm','SM108031006FE','Ohmite',24,'thick film on ceramic','100 megohm +/-1%, 20 kV rated, 15.8 kV by its 2.5 W limit, 52.8 long','six in series, crimped, filled with epoxy',S,'Same part as the rod.')
row('cryogenic epoxy fill','LGC-213','to select',4,'cryogenic grade filled epoxy','about 50 cm3 per sleeve (estimate)','poured and cured',T,'Grade not chosen.',1,0,0)
row('conductive adhesive for the tip','LGC-219','to select',4,'carbon or silver filled epoxy','thin bond line','holds the tip stem in the rod bore',T,'',0,0,0)
row('crimp joints and end fittings','LGC-214','to select',4,'copper alloy','one set per wand','crimped; no tin-rich solder added (the resistor terminals already carry it)',T,'',1,0,0)
row('lead strain relief at the grip','LGC-215','to design',4,'to select','to design','to design',T,'',0,0,0)
row('suit clip','LGC-216','to design',4,'metal jaw, alloy to select','bare hip eyelet joint; size not given','spring jaw',T,'Bench: alligator clip.',0,0,0)
row('carry clips and flap','LGC-217','to design',4,'to select','to design; grip at the hip, one keeper for the lead loop','on the side of the backpack',T,'Position is a mock-up gate.',0,0,0)
row('voltmeter in the grip','LGC-220','to design',4,'to select','shows HIGH, LOW or NO PATH; own battery, own contact check','in the grip, behind the hand: 21 diameter, 90 to 100 long, about 80 g each (estimate)',T,'Designed on paper and simulated, not built: schematic and parts in the supplement, code/light-and-meter. Backs up the green light and shares no parts with it. Its mass is inside the 1.0 kg electronics allowance.',0,0,0)
# lander
row('rail and rung covers','LGC-218','to design',1,'bulk resistive polymer, grade to select','0.55 to 0.65 gigaohm to the lander; handhold at least 150 long','fitted up to the hatch',T,'2.0 kg allowance. Never a backup for a charged suit.',0,0,0)

wb=openpyxl.Workbook(); w=wb.active; w.title='Bill of materials'
title(w,'The wand and the cup: bill of materials, flight intent','Nothing has been built or tested yet. All sizes are design values in mm. Quantity is per system: 2 cups, 2 lamp boxes, 4 wand sets, 1 set of covers.',
      'Tolerances for made parts: cut +/-0.5, turned +/-0.1, printed or milled plastic +/-0.3, as on the drawings. LGC numbers are our own part numbers.',
      'The last four columns mark with 1 what is defined; the Maturity sheet counts them.')
head=['Part name','Part number','Manufacturer or source','Qty per system','Material (flight)','Key size and tolerance','Assembly method','Status','Bench stand-in and note','Material defined','Tolerance defined','Source defined','Catalog source named']
table(w,6,head,E,[30,18,34,8,24,36,30,15,52,10,10,10,11]); w.freeze_panes='B7'; page(w); w.print_title_rows='6:6'
a,z=7,6+len(E); w.auto_filter.ref=f'A6:M{z}'
m=wb.create_sheet('Maturity'); title(m,'Maturity of the bill of materials','Counted by formula from the first sheet. One line is one part, material or made feature, whatever its quantity.')
R=lambda c:f"'Bill of materials'!{c}{a}:{c}{z}"
rows=[['Lines in total',f'=COUNTA({R("A")})',None],['Material defined',f'=SUM({R("J")})',None],['Tolerance defined',f'=SUM({R("K")})',None],['Source defined (catalog part, or drawing for a made part)',f'=SUM({R("L")})',None],
      ['All three defined',f'=SUMIFS({R("L")},{R("J")},1,{R("K")},1)',None],['All three, counting only a named catalog part or stock',f'=SUMIFS({R("M")},{R("J")},1,{R("K")},1)',None],
      ['Status: sourced',f'=COUNTIF({R("H")},"{S}")',None],['Status: made to drawing',f'=COUNTIF({R("H")},"{M}")',None],['Status: to select',f'=COUNTIF({R("H")},"{T}")',None]]
for i,r in enumerate(rows): r[2]=f'=B{5+i}/$B$5'
table(m,4,['Measure','Lines','Share of lines'],rows,[62,10,16])
for i in range(5,5+len(rows)): m.cell(i,3).number_format='0%'
m['A15']='"Made to drawing" counts as a defined source in the first figure because the drawing fixes the part. No shop or PEEK stock has been chosen for most of them; the second figure leaves those out.'
m['A15'].alignment=WR; m.merge_cells('A15:C15'); m.row_dimensions[15].height=48; page(m)
wb.save(BOM); cache_values(BOM)

# ---------------------------------------------------------------- 2. what to buy
READ,TXT,ALW='page read','search text','allowance'
T1,T2='1 first video','2 full wand and cup'
AT='Tue Dec 29 with overnight shipping (assumed)'
MC='Tue Dec 29 (calculated from the McMaster next-day claim)'
LOC='Mon Dec 28, walk in (assumed)'
DK='https://www.digikey.com/en/products/detail/'
ME='https://www.masterelectronics.com/en/ohmite/'
MCM='https://www.mcmaster.com/'
# seller, tier, part number, item, qty, unit USD, basis, link, arrival, note
P=[
('TRC Electronics',T1,'XP Power G50','5 kV 0.3 mA supply module',1,214.71,READ,'https://www.trcelectronics.com/products/xp-power-g50','Wed Dec 30 or Thu Dec 31, ground (assumed); ships Dec 28 if ordered by 3 PM ET','11 in stock. Needs a 0 to 12 V bench supply and a multimeter, assumed on hand.'),
('Master Electronics',T1,'SM104032006FE','Resistor 200 megohm 10 kV: lamp show source 2 in parallel, divider 5, output limiter 2 in parallel, cold test 2, spares 9',20,4.04,READ,ME+'sm104032006fe-12035822.html','Wed Dec 30 with 2-day shipping (assumed)','750 in stock, minimum 10. A tariff may apply.'),
('Master Electronics',T2,'SM104032006FE','Resistor 200 megohm 10 kV: post, three in series, and rod, three (5 kV bench only)',6,4.04,READ,ME+'sm104032006fe-12035822.html','Wed Dec 30 with 2-day shipping (assumed)','Add to the tier 1 line.'),
('DigiKey',T1,'SM108032007FE','Resistor 2 gigaohm: cup bleed 2, lamp show source bleed 1',3,9.56,TXT,DK+'ohmite/SM108032007FE/824216',AT,'148 shown. Price converted from a Canadian page read by an earlier pass; check the US cart.'),
('DigiKey',T1,'SM104031005JE','Resistor 10 megohm: lamp box, divider',3,5.58,TXT,DK+'ohmite/SM104031005JE/824187',AT,'1,999 shown. Converted price; check the US cart.'),
('DigiKey',T1,'B32642H8472J000','Capacitor 4.7 nF 2 kV: pad 5 in series, lamp 1, lamp show source 9 (3 by 3), spares 5',20,0.84,TXT,DK+'tdk/B32642H8472J000/26118787',AT,'3,869 shown. Converted price.'),
('DigiKey',T1,'A1A','Neon lamp, sort and keep the best',10,1.14,TXT,'https://www.digikey.com/en/products/result?keywords=A1A%20VCC',AT,'7,352 shown. Converted price.'),
('DigiKey',T1,'A2B','Neon lamp, second kind',10,1.57,TXT,DK+'visual-communications-company-vcc/A2B/3150378',AT,'Converted price; a search showed $0.99.'),
('DigiKey',T1,'2035-30-B5LF','Gas tube 300 V',5,1.45,TXT,DK+'bourns-inc/2035-30-B5LF/2533434',AT,'2,215 shown. Converted price.'),
('DigiKey',T2,'CG21000L','Gas tube 1000 V, base board',2,4.00,TXT,DK+'littelfuse-inc/CG21000L/950212',AT,'Converted from a Canadian page price; listed lead time 12 weeks, so check stock.'),
('Auto parts store',T2,'8 mm carbon-core spark plug wire','Lead, 1 m, 3,500 ohm per foot class',1,25.00,ALW,'https://pertronixbrands.com/products/taylor-cable-35092-8mm-pro-rc-100-ft-spool-black',LOC,'A cut length or one universal wire set. The 100 ft spool reads $150.95. Measure the resistance before use.'),
('DigiKey',T1,'MFR-25FTF52-4K7','Resistor 4.7 kilohm',10,0.12,TXT,DK+'yageo/MFR-25FTF52-4K7/9140940',AT,'Converted price.'),
('Mouser',T2,'SM108031006FE','Resistor 100 megohm: rod 6, clip sleeve 6',12,5.45,TXT,'https://www.mouser.com/ProductDetail/Ohmite/SM108031006FE','Tue Dec 29 or Wed Dec 30 if in stock (assumed); factory lead time 10 weeks','Mouser search text showed about 3,380 in stock; DigiKey text showed 0. Price is from another listing (seen $2.93 to $5.45), not from Mouser. Check before ordering.'),
('DigiKey',T2,'715C20KTT20','Capacitor 200 pF 20 kV, suit stand-in',1,60.67,TXT,DK+'vishay-beyschlag-draloric-bc-components/715C20KTT20/13279813',AT,'68 shown. Converted from a British page price.'),
('Foam seller, to pick',T2,'78192079','Eccosorb LS-18 foam, 3/4 in, 24 x 24 in, one cup',1,180.00,ALW,'https://www.laird.com/products/absorbers/microwave-absorbing-foams/single-layer-foams/eccosorb-ls/78192079','NOT CONFIRMED. Similar sheets list 5 to 8 weeks lead time (search text); may miss Jan 15','Part number and grade read on the maker part page, which lists Avnet, Mouser and Sager. No price or stock seen; another 3/4 in LS sheet showed EUR 144. Ask a distributor. Link is the maker page.'),
('McMaster-Carr',T2,'9056K97','Cup tube 5 OD x 4.75 ID, 6061-T6, 2 ft, do not cut',1,132.60,READ,MCM+'9056K97/',MC,'Price read by an earlier pass today.'),
('McMaster-Carr',T2,'6394A21','FR4 tube 5/8 x 1/2 in, 42 in: rod 510 and post 164 from one tube',1,80.50,READ,MCM+'6394A21/',MC,'674 of 1067 used (calculated).'),
('McMaster-Carr',T2,'6394A24','FR4 tube 3/4 x 5/8 in: clip sleeve',1,83.02,READ,MCM+'6394A24/',MC,'Price read by an earlier pass today.'),
('Art supply store',T2,'carbon ink and conductive paint','Coat for the printed tip and pad cap, brushed until 1e5 to 1e7 ohm',1,30.00,ALW,'',LOC,'Test strips first. Measure before use.'),
('ePlastics',T2,'PTFENAT0.020X12','PTFE film 0.020 in, 12 in wide, per foot: dust petals',2,7.96,READ,'https://www.eplastics.com/PTFENAT0-020X12','about Mon Jan 4 to Wed Jan 6, ground (assumed)','Price read by an earlier pass today.'),
('Local hardware store',T1,'CTS CPVC 1/2 in and 1-1/4 in, 5 ft','Handling mock-up rod and grip',1,20.00,ALW,'',LOC,''),
('Local hardware store',T1,'assorted','Poster board mock cup, black and white tape, thick gloves, luggage scale, clear lidded tote, pull stick, lid switch, ground stick parts',1,60.00,ALW,'',LOC,''),
('Local hardware store',T2,'assorted','Aluminum angle, screws, silicone RTV, conductive adhesive',1,60.00,ALW,'',LOC,''),
('Electronics surplus store',T1,'assorted','Perf board, 1 megohm and 100 kilohm resistors, standoffs, terminals, 20 kV test lead, 9 V batteries, copper clad board',1,80.00,ALW,'',LOC,'Stock not seen.'),
('Dry ice seller',T1,'dry ice 10 lb','Dry ice, insulated gloves, bags',1,40.00,ALW,'','Thu Dec 31, pickup (assumed)',''),
('Metal Supermarkets',T2,'cut to size','6061 1/8 in plate: end plate',1,29.22,ALW,'https://www.metalsupermarkets.com/','Mon Dec 28 to Thu Dec 31 (assumed); call first','Price not seen; a 12 x 12 plate read at $29.22 elsewhere.'),
('3D filament seller',T2,'PETG 2 kg, no carbon or metal fill','Collar, guide with latch fingers, keeper, guard disc, cone, socket, latch ridge, lamp box, hollow tip',1,50.00,ALW,'','Tue Dec 29 (assumed)','Printer access assumed.'),
('3D filament seller',T2,'flexible filament, small spool','Hollow contact pad cap',1,25.00,ALW,'','Tue Dec 29 (assumed)','Printer access assumed.'),
('Tube seller, to pick',T2,'FR4 1.5 x 1.25 in tube, or CPVC','Grip, 200 long',1,40.00,ALW,'','not known','No public price found. The CPVC mock-up grip can serve.'),
]
P.sort(key=lambda r:(r[0],r[1]))
sellers=list(dict.fromkeys(r[0] for r in P))
wb=openpyxl.Workbook(); s=wb.active; s.title='Totals'
b=wb.create_sheet('Buy'); title(b,'Parts to buy, grouped by seller','US dollars, before tax and shipping. Arrival assumes an order on Monday December 28. Nothing has been ordered.')
table(b,4,['Seller','Tier','Part number','Item','Qty','Unit price, USD','Line total, USD','Price basis','Link','Arrival estimate','Note'],
      [[r[0],r[1],r[2],r[3],r[4],r[5],f'=E{i}*F{i}',r[6],r[7],r[8],r[9]] for i,r in enumerate(P,5)],[24,18,22,46,6,12,12,12,40,32,52])
for i,r in enumerate(P,5):
    b.cell(i,6).number_format=b.cell(i,7).number_format='#,##0.00'
    if r[7]: b.cell(i,9).hyperlink=r[7]; b.cell(i,9).font=Font(color='0563C1',underline='single')
b.freeze_panes='C5'; page(b); z=4+len(P); b.auto_filter.ref=f'A4:K{z}'
R=lambda c:f'Buy!${c}$5:${c}${z}'
title(s,'Bench buy list: what it costs','Nothing has been bought, reserved or quoted. Nothing has been built. Tax and shipping are not included.',
      'Basis: "page read" = seller page opened 2026-12-27. "search text" = seen only in search results or converted from a foreign page. "allowance" = our guess.',
      'Tier 1: lamp show, dry ice test, handling mock-up. Tier 2: what the full wand and cup add, on top of tier 1.')
table(s,6,['Tier','USD','of which page read','of which search text','of which allowance'],
      [[t,f'=SUMIF({R("B")},A{i},{R("G")})']+[f'=SUMIFS({R("G")},{R("B")},A{i},{R("H")},"{k}")' for k in (READ,TXT,ALW)] for i,t in ((7,T1),(8,T2))]
      +[['Both tiers together','=B7+B8','=C7+C8','=D7+D8','=E7+E8']],[36,14,20,22,20])
s['A11']='By seller'; s['A11'].font=Font(bold=True)
table(s,12,['Seller','Tier 1, USD','Tier 2 adds, USD','Total, USD'],[[x,f'=SUMIFS({R("G")},{R("A")},A{i},{R("B")},"{T1}")',f'=SUMIFS({R("G")},{R("A")},A{i},{R("B")},"{T2}")',f'=B{i}+C{i}'] for i,x in enumerate(sellers,13)],[36,14,20,22,20])
for row_ in s.iter_rows(min_row=7,max_row=12+len(sellers),min_col=2,max_col=5):
    for c in row_: c.number_format='#,##0'
page(s)
q=wb.create_sheet('Not priced'); title(q,'Also needed, not priced','Not in the totals. Borrow first.')
table(q,4,['Item','Test sheet','Note'],[
['A second person and someone who knows high voltage','all powered tests','Needed before any powered test.'],
['10 megohm multimeter and a 0 to 12 V, 0.5 A supply','1b, 2a, 2b','Assumed on hand.'],
['Oscilloscope','2a','Borrow.'],['Phone that records 240 frames per second','2b, handling','Assumed on hand.'],
['Gigaohm meter or insulation tester, 500 to 1,000 V','3a, build checks','Borrow or rent.'],
['Current-limited source, 0 to 350 V, under 1 mA','lamp sorting, gas tube','Never use the 5 kV supply for this.'],
['Capacitance meter, 0.01 pF steps, guarded three-wire fixture','1c','Only if one can be borrowed.'],
['Push gauge or spring scale, 0 to 100 N','1a latch',''],
['Field meter','2a','Optional.']],[62,22,50]); page(q)
wb.save(OUT+'parts-list.xlsx'); cache_values(OUT+'parts-list.xlsx')
_os.makedirs(OUT+'orders',exist_ok=True)
for f in _os.listdir(OUT+'orders'): _os.remove(OUT+'orders/'+f)   # these are all rewritten below, so a renamed seller leaves no old file
for x in sellers:
    name=''.join(c if c.isalnum() else '-' for c in x.lower()).strip('-').replace('--','-')
    with open(OUT+f'orders/order-{name}.csv','w',newline='') as f:
        o=csv.writer(f); o.writerow(['seller','tier','part number','item','quantity','unit price USD','line total USD','basis','link','arrival','note'])
        o.writerows([*r[:6],f'{r[4]*r[5]:.2f}',*r[6:]] for r in P if r[0]==x)
t={k:sum(r[4]*r[5] for r in P if r[1]==k) for k in (T1,T2)}
ok=[r for r in E if r[9] and r[10] and r[11]]
print('totals',{k:round(v,2) for k,v in t.items()},'both',round(sum(t.values()),2))
print('bom lines',len(E),'material',sum(r[9] for r in E),'tol',sum(r[10] for r in E),'source',sum(r[11] for r in E),'all3',len(ok),'all3 catalog',sum(r[12] for r in ok))
