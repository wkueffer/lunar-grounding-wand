import os as _os; ROOT_=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))   # the repository folder
import json,re,collections
from pathlib import Path
import openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
S=Path(ROOT_+'/package-src')
A=[]
names={'concept':'Whole design','electrical':'Drain, plasma, faults','jolt':'First pulse','operations':'Crew, hardware, mass','risk':'Risk and tests'}
O={ # corrections after the last text fixes: (group,index): {field:value}
('concept',5):dict(claim='A published spark lit up within 0.2 ns, so fast sparks are possible',attack='The source times when light appears, not a current rise, on another gap and plastic.'),
('concept',9):dict(claim='The foam lining cuts the current over the suit 8 to 15 times',attack='The declared case gives 10.6. Foam data start at 2 GHz, above much of the spark.'),
('concept',37):dict(claim='Peak field: suit 0.3, glove 0.7 to 0.9, tip 19 MV/m'),
('concept',41):dict(attack='Weak plasma stretches it to 19 s. Above about 30 nA the suit never reaches 100 V.'),
('concept',42):dict(claim='No blink and no green: treat the suit as not connected and do not count',attack='A suit under about 3 kV gives no blink, so a drained crew can be held if there is no lander power.'),
('concept',52):dict(claim='8 drains and 16 insertions for two crew in four walks, counting outbound checks, 32 with margin; no consumables'),
('electrical',18):dict(claim='First jolt at 100 and 150 kV: 0.68 and 1.03 mA at 0.3 ns, 1.2 and 1.8 at 0.17 ns',attack='At 150 kV both are over the 1.0 mA limit. Scaling assumes the same spark speed.'),
('electrical',56):dict(claim='137 and 155 nA: floors 410 and 450 V, green at 4.2 and 4.3 s with 425 and 460 V',status='supported',attack='Rests on 2 square meters of collecting area. With 12, green never comes.'),
('electrical',64):dict(claim='Peak fields, tip 20 to 300 mm from the pad: suit 0.28 to 0.30, glove 0.74 to 0.89, rim 2.8 to 2.9, tip 19 MV/m',attack='The rod at the mouth sees 6. Clean parts only. The glove is only 1.1 to 1.4 times under 1 MV/m.'),
('jolt',6):dict(claim='A published spark lit up within 0.2 ns, so fast sparks are possible',attack='Light onset is not current rise. The source gap and plastic differ from ours.'),
('jolt',23):dict(claim='First jolt at 100, 110, 150 kV: 0.68, 0.75, 1.03 mA (0.3 ns); 1.2, 1.3, 1.8 (0.17 ns)',attack='At 150 kV it is over the limit even at 0.3 ns. Assumes the same spark speed.'),
('jolt',24):dict(claim='The foam lining cuts the current over the suit 8 to 15 times'),
('jolt',42):dict(claim='The model reads 0.7 to 1.3 mA at a 0.17 ns spark',status='supported',attack='The runs straddle the limit, so the crossing point is not known.'),
('operations',4):dict(claim='Discharge meets 30 s: 4 s with no plasma, 19 s in wake plasma, 18.6 s in the slowest fault modeled',attack='Above about 30 nA the suit never reaches 100 V. The fault cases leave plasma out.'),
('operations',20):dict(claim='A second try takes 45 to 62 s plus the step between cups, which misses 30 s',evidence='27 + 18 = 45 s with no click; 13 + 15 + 2 + 4 + 28 = 62 s after an amber wait; 06 crew table',attack='The contest wants backups inside 30 s.'),
('operations',70):dict(claim='The maker lists 0.6 pF per resistor',status='supported',attack='The field models used about 0.67 pF. No run was made at exactly 0.6.'),
('operations',71):dict(attack='With the pad fitted expect 19 to 37 N at the hand. 11 V13 gives both.'),
('risk',16):dict(claim='Foam may shed or outgas; the plan is a test, then another foam, none chosen',attack='No vacuum data, and no replacement foam is named.'),
('risk',17):dict(claim='Without foam the first jolt is 2.1 to 4.6 mA (0.3 ns) and 5 to 14 mA (0.17 ns), 8 to 15 times higher'),
}
for k in names:
    for i,r in enumerate(json.load(open(S/f'reg/register-{k}.json'))):
        r.update(O.get((k,i),{})); r['group']=names[k]; r['k']=k; r['i']=i; A.append(r)
fix=json.load(open(S/'reg/patch.json')) if (S/'reg/patch.json').exists() else {}
for r in A:
    p=fix.get(f"{r['k']}:{r['i']}"); 
    if p: r.update(p)
    r['evidence']=re.sub(r'(?i)failure to backup row (\d+)',lambda m:f"Failure to backup row {int(m[1])+(1 if int(m[1])>=INS else 0)}",r['evidence']) if (INS:=6) else 0
    r['evidence']=r['evidence'].replace('submission/','')
if __name__=='__main__':
    # ---- write the workbook
    ORDER={'not shown':0,'assumption stated as such':1,'supported with a caveat':2,'supported':3}
    wb=openpyxl.Workbook(); a=wb.active; a.title='Read first'
    thin=Side(style='thin',color='C3CDD7'); H=PatternFill('solid',fgColor='14202E'); wrap=Alignment(wrap_text=True,vertical='top')
    C=collections.Counter(r['status'] for r in A); G=collections.Counter((r['group'],r['status']) for r in A)
    def put(ws,rows,widths):
        for r in rows: ws.append(r)
        for i,w in enumerate(widths): ws.column_dimensions['ABCDEFGHIJ'[i]].width=w
        for row in ws.iter_rows():
            for c in row: c.alignment=wrap; c.font=c.font.copy(name='Arial',size=10)
    T=[['Evidence register'],['Each main claim of the entry, how we know it, where to check it, and its weak point. Nothing has been built or measured: "supported" means a calculation, a run or a source backs the words, not that hardware did it.'],[],
       ['Status','Claims','Meaning'],
       ['not shown',C['not shown'],'The entry says it, or needs it, and nothing here proves it'],
       ['assumption stated as such',C['assumption stated as such'],'We chose or assumed it, and the entry says so'],
       ['supported with a caveat',C['supported with a caveat'],'Backed by a calculation, run or source, with a real gap'],
       ['supported',C['supported'],'Backed as worded'],
       ['Total',len(A),''],[],
       ['Reading a row'],
       ['Where','Document number and section. 01 to 11 are the upload slots: 01 concept, 04 drawings, 05 bill of materials, 06 operations, 07 physical properties, 08 electrical analysis, 09 electrical data, 10 risk overview, 11 risk matrix.'],
       ['Evidence','"09 sheet faults row 2" is a sheet and row in slot 09. Paths starting supplement/ are files in this folder. Short sums can be checked by hand.'],
       ['Reference','R numbers are in references.md'],
       ['Weak point','The best objection we know of']]
    put(a,T,[28,34,90]); a['A1'].font=Font(name='Arial',size=14,bold=True); a.merge_cells('A2:C2'); a.row_dimensions[2].height=32
    for r in (4,11): 
        for c in a[r]: c.font=Font(name='Arial',size=10,bold=True)
    for r in range(12,16): a.merge_cells(start_row=r,start_column=2,end_row=r,end_column=3); a.row_dimensions[r].height=30 if r in(12,13) else 15
    w=wb.create_sheet('Register'); w.append(['ID','Topic','Where','Claim','Basis','Status','Evidence','Reference','Weak point'])
    n=0
    for g in ('jolt','electrical','concept','operations','risk'):
        for r in [r for r in A if r['k']==g]:
            n+=1; r['id']=f'E{n:03d}'; w.append([r['id'],r['group'],r['where'],r['claim'],r['basis'],r['status'],r['evidence'],r['reference'],r['attack']])
    for i,x in enumerate((7,18,24,48,14,18,48,14,48)): w.column_dimensions['ABCDEFGHI'[i]].width=x
    for row in w.iter_rows(min_row=2):
        for c in row: c.alignment=wrap; c.font=Font(name='Arial',size=10); c.border=Border(bottom=thin)
    for c in w[1]: c.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); c.fill=H; c.alignment=wrap
    w.freeze_panes='E2'; w.auto_filter.ref=f'A1:I{n+1}'
    for ws in wb: ws.page_setup.orientation='landscape'; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr=openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    w.print_title_rows='1:1'
    wb.save(S/'pkgsrc/supplement/evidence-register.xlsx'); json.dump(dict(rows=n,status=C),open(S/'reg/counts.json','w')); print(n,C)
    bad=[(r['id'],m) for r in A for m in re.findall(r'(supplement/[\w./-]+|review/[\w./-]+)',r['evidence']) if not (S/'pkg'/m.rstrip('.')).exists()]
    print('missing',bad)
    txt=' '.join(' '.join(str(v) for v in r.values()) for r in A); print('dash',re.findall('[\u2013\u2014]',txt)[:3], 'words',re.findall(r'(?i)\b(?:claude|AI judge|agent|scratchpad|/Users|/private)\b',txt)[:5])
