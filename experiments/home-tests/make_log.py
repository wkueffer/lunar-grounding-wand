"""Writes data-log.xlsx: type into the yellow cells, the rest is worked out. Then fills copies with made-up good and bad readings and checks the verdicts."""
import os, sys; sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../../cad']
import openpyxl, shutil, tempfile
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
IN, HEAD, OUT = (PatternFill('solid', fgColor=c) for c in ('FFF2B3', 'F8CFD5', 'EFEFEF')); LINE = Border(*[Side(style='thin', color='BBBBBB')]*4)
W = openpyxl.Workbook(); W.remove(W.active)
def sheet(name, title, heads, rows, first=22):
    """None = type here. A string that starts with = is worked out; # is its row"""
    s = W.create_sheet(name); s['A1'] = title; s['A1'].font = Font(bold=True, size=13)
    for c, h in enumerate(heads, 1): x = s.cell(3, c, h); x.fill = HEAD; x.font = Font(bold=True); x.alignment = Alignment(wrap_text=True, vertical='top'); x.border = LINE
    for r, row in enumerate(rows, 4):
        for c, v in enumerate(row, 1):
            x = s.cell(r, c, v.replace('#', str(r)) if isinstance(v, str) else v); x.border = LINE; f = isinstance(v, str) and v.startswith('='); x.fill = IN if v is None else OUT if f else PatternFill()
            if f: x.number_format = '0.0##'
    for c in range(1, len(heads)+1): s.column_dimensions[L(c)].width = first if c == 1 else 13
    s.freeze_panes = 'B4'; s.page_setup.orientation = 'landscape'; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0; s.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True); return s
num = lambda need, f: f'=IF(COUNT({need})<{need.count(",")+1},"",{f})'
def total(s, r, name, f): s.cell(r, 1, name).font = Font(bold=True); x = s.cell(r, 2, f); x.fill = OUT; x.border = LINE; x.number_format = '0.0##'
MARKS = ['Hand on flap or grip, s', 'Wand level, s', 'Tip at mouth, s', 'Click, s', 'Hand on rail, s', 'Wand out, s', 'Covered again, s']
rows = [[f'Person {p}, {l} {k}, {("slit", "flap")[k % 2]}', *[None]*7, None, None, num('B#,H#', 'H#-B#'), num('D#,E#', 'E#-D#'), num('B#,H#', 'IF(H#-B#<=30,1,0)'), '=K#' if k % 2 else '', '' if k % 2 else '=K#'] for l in ('light', 'dark') for p in (1, 2, 3) for k in range(1, 11)]
s = sheet('1 Runs', 'Test 1. Timed runs. Times are seconds on the video', ['Run', *MARKS, 'Seated first try? 1 or 0', 'Bare metal touched first? 1 or 0', 'Whole job, s', 'Mouth to click, s', 'Within 30 s', 'Flap, s', 'Slit, s'], rows, 26)
R = lambda c: f'{c}4:{c}63'
for i, (n, f) in enumerate((('Runs filled in', f'=COUNT({R("K")})'), ('Average whole job, s', f'=IF(COUNT({R("K")})=0,"",SUM({R("K")})/COUNT({R("K")}))'), ('Shortest, s', f'=IF(COUNT({R("K")})=0,"",MIN({R("K")}))'), ('Longest, s', f'=IF(COUNT({R("K")})=0,"",MAX({R("K")}))'),
    ('Share within 30 s', f'=IF(COUNT({R("M")})=0,"",SUM({R("M")})/COUNT({R("M")}))'), ('Seated first try', f'=IF(COUNT({R("I")})=0,"",SUM({R("I")}))'), ('57 of 60 seated', f'=IF(COUNT({R("I")})<60,"",IF(SUM({R("I")})>=57,"PASS","FAIL"))'), ('No metal touched first', f'=IF(COUNT({R("J")})<60,"",IF(SUM({R("J")})=0,"PASS","FAIL"))'),
    ('Average with the flap, s', f'=IF(COUNT({R("N")})=0,"",SUM({R("N")})/COUNT({R("N")}))'), ('Average with the slit cover, s', f'=IF(COUNT({R("O")})=0,"",SUM({R("O")})/COUNT({R("O")}))')), 66): total(s, i, n, f)
s = sheet('1 Failed try', 'Test 1. Failed first try, then the second wand', ['Run', 'First hand on flap or grip, s', 'Second click, s', 'Second wand covered, s', 'To second click, s', 'Whole, s'], [[f'Person {p}, {k}', None, None, None, num('B#,C#', 'C#-B#'), num('B#,D#', 'D#-B#')] for p in (1, 2, 3) for k in range(1, 6)])
s = sheet('1 Force', 'Test 1. Highest reading on the scale', ['Try', 'Pull, pounds', 'Push, pounds', 'Pull, N', 'Push, N', 'Pull 17 to 44 N'], [[k, None, None, num('B#', 'B#*4.448'), num('C#', 'C#*4.448'), num('B#', 'IF(AND(D#>=17,D#<=44),"PASS","FAIL")')] for k in range(1, 11)], 8)
MAT = ['Aluminum 6061', 'PEEK', 'PTFE', 'Polyimide', 'Glass-epoxy']
s = sheet('2 Squares', 'Test 2A. Squares', ['Sample', 'Clean, g', 'Loaded, g', 'After the drops, g', 'Dust put on, mg', 'Dust left, mg', 'Share kept', 'Load 500 to 1,000 mg'], [[f'{m} {k}', None, None, None, num('B#,C#', '(C#-B#)*1000'), num('B#,D#', '(D#-B#)*1000'), num('B#,C#,D#', 'F#/E#'), num('B#,C#', 'IF(AND(E#>=500,E#<=1000),"ok","CHECK")')] for m in MAT for k in range(1, 6)])
for c, h in enumerate(('Material', 'Share kept, average', 'Lowest', 'Highest', 'Less than bare aluminum, percent'), 1): x = s.cell(31, c, h); x.fill = HEAD; x.font = Font(bold=True); x.alignment = Alignment(wrap_text=True); x.border = LINE
for i, m in enumerate(MAT):
    q = f'G{4+5*i}:G{8+5*i}'; r = 32+i; s.cell(r, 1, m).border = LINE
    for c, f in ((2, f'SUM({q})/5'), (3, f'MIN({q})'), (4, f'MAX({q})'), (5, f'(1-B{r}/B$32)*100')):
        x = s.cell(r, c, f'=IF(COUNT({q})<5,"",{f})' if c < 5 else f'=IF(OR(B{r}="",B$32=""),"",{f})'); x.fill = OUT; x.border = LINE; x.number_format = '0.0##'
def avg(s, q, n, name, f='SUM({q})/COUNT({q})'): total(s, n, name, f'=IF(COUNT({q})=0,"",{f.format(q=q)})')
s = sheet('2 Petals', 'Test 2B. Pipe pushed once through the petals', ['Pipe', 'Clean, g', 'Loaded, g', 'After, g', 'Share removed'], [[k, None, None, None, num('B#,C#,D#', '(C#-D#)/(C#-B#)')] for k in range(1, 11)], 24); avg(s, 'E4:E13', 15, 'Average share removed'); avg(s, 'E4:E13', 16, 'Lowest', 'MIN({q})'); avg(s, 'E4:E13', 17, 'Highest', 'MAX({q})')
s = sheet('2 Flap', 'Test 2C. Pipe under the flap against pipe in the open', ['Pair', 'Open, clean, g', 'Open, after, g', 'Covered, clean, g', 'Covered, after, g', 'Kept off, percent'], [[k, None, None, None, None, num('B#,C#,D#,E#', '(1-(E#-D#)/(C#-B#))*100')] for k in range(1, 6)], 24); avg(s, 'F4:F8', 10, 'Average kept off, percent')
s = sheet('2 Mouth', 'Test 2D. Dust that reaches the foil behind the mouth', ['Run', 'Foil before, g', 'Foil after, g', 'Dust, mg'], [[f'{w} petals {k}', None, None, num('B#,C#', '(C#-B#)*1000')] for w in ('With', 'Without') for k in range(1, 6)], 24); total(s, 15, 'Kept out by the petals, percent', '=IF(COUNT(D4:D13)<10,"",(1-SUM(D4:D8)/SUM(D9:D13))*100)')
C = [('Before', 'warm')] + [(f'Cycle {c}', t) for c in (1, 5, 10) for t in ('cold', 'warm')]
s = sheet('3 Resistors', 'Test 3A. 100 megohm resistors, 9 volts, meter input 10 megohms', ['Resistor', 'When', 'Battery, V', 'Loop, V', 'Resistance, megohms', 'Change from the first, percent', 'Check'],
    [[f'No. {n}', f'{a}, {t}', None, None, num('C#,D#', '10*(C#/D#-1)'), num('C#,D#', f'(E#/E{4+7*(n-1)}-1)*100') if i else '', num('C#,D#', f'IF(ABS(F#)<={7 if t == "cold" else 1},"PASS","FAIL")') if i else ''] for n in range(1, 6) for i, (a, t) in enumerate(C)], 10); s.column_dimensions['B'].width = 18
s = sheet('3 Lamps', 'Test 3B. Neon lamps', ['Lamp', 'Lights, warm and light, V', 'Goes out, V', 'Lights, warm and dark, V', 'Goes out, V', 'Lights, cold and dark, V', 'Goes out, V', 'Lights under 105 V'], [[k, *[None]*6, num('B#,D#,F#', 'IF(MAX(B#,D#,F#)<105,"PASS","FAIL")')] for k in range(1, 6)], 8)
s = sheet('3 Bending', 'Test 3C. 32 bends in the cold', ['Sample', 'Cracked? yes / no', 'Warm before, ohms', 'Cold, ohms', 'Warm after, ohms', 'Check'], [['PTFE film', None, '', '', '', '=IF(B#="","",IF(B#="no","PASS","FAIL"))'], ['Polyimide film', None, '', '', '', '=IF(B#="","",IF(B#="no","PASS","FAIL"))'], ['Spark plug wire', None, None, None, None, '=IF(OR(B#="",COUNT(C#,E#)<2),"",IF(AND(B#="no",ABS(E#/C#-1)<=0.1),"PASS","FAIL"))']])
from predict import table, BANDS, SETUPS
P = table(); keep = [i for i, b in enumerate(BANDS) if b in ((2, 2.5), (2.5, 3), (3, 4), (4, 5))]
rows = [[n, f'{BANDS[i][0]:g} to {BANDS[i][1]:g}', None, None, None, None, num('D#,E#,F#', '(D#+E#+F#)/3'), round(P[k][i], 1), num('C#,D#,E#,F#', 'IF(G#<C#+6,"at least",IF(ABS(G#-H#)<=' + ('10' if k in ('wall', 'off', 'offnowand') else '6') + ',"PASS","FAIL"))')] for k, n in SETUPS for i in keep]
s = sheet('4 Radio', 'Test 4. Signal at the arm, dB. Average of each band, as negative numbers', ['Set-up', 'Band, GHz', 'Floor, dB', 'Trace 1', 'Trace 2', 'Trace 3', 'Average', 'Expected', 'Within 6 dB (10 for 11 to 13)'], rows, 30)
at = lambda k, b: 4 + [q for q, _ in SETUPS].index(k)*len(keep) + b      # the row of set-up k, band b, on sheet 4 Radio
s = sheet('4 Stage A', 'Test 4. How much more the thin sheet takes away when it is held off the metal', ['Band, GHz', 'Set-up 11, dB', 'Set-up 12, dB', 'Difference, dB', 'At least 12 dB'],
          [[f'{BANDS[keep[b]][0]:g} to {BANDS[keep[b]][1]:g}', f"='4 Radio'!G{at('wall', b)}", f"='4 Radio'!G{at('off', b)}", num('B#,C#', 'B#-C#'), num('B#,C#', 'IF(D#>=12,"PASS","FAIL")')] for b in (0, 1)], 16)
s = sheet('4 Foam', 'Test 4. Foam strips, 50 mm wide', ['Strip pair', 'Thickness, mm', '100 mm strip, ohms', '50 mm strip, ohms', 'Conductivity, S/m'], [[k, None, None, None, num('B#,C#,D#', '1000/(B#*(C#-D#))')] for k in (1, 2, 3)], 12)
W.save(HERE + '/data-log.xlsx')
if __name__ == '__main__':
    import check_workbooks as cw; cw.cache_values(HERE + '/data-log.xlsx')
    def fill(bad):
        t = tempfile.mkdtemp() + '/t.xlsx'; shutil.copy(HERE + '/data-log.xlsx', t); w = openpyxl.load_workbook(t)
        def put(n, r, v):
            for c, q in v.items(): w[n][f'{c}{r}'] = q
        for r in range(4, 64): put('1 Runs', r, dict(zip('BCDEFGHIJ', (3, 10, 14, 16, 24, 26, 40 if bad else 30-3*(r % 2), 0 if bad and r < 9 else 1, 1 if bad and r == 9 else 0))))
        for r in range(4, 19): put('1 Failed try', r, dict(B=2, C=40, D=60))
        for r in range(4, 14): put('1 Force', r, dict(B=12 if bad else 6, C=6))
        for i, m in enumerate(MAT):
            for r in range(4+5*i, 9+5*i): put('2 Squares', r, dict(B=20., C=20.2 if bad else 20.8, D=20.+(.2 if bad else .8)*(.4 if i == 0 else .1)))
        for r in range(4, 14): put('2 Petals', r, dict(B=27., C=27.4, D=27.1)); put('2 Mouth', r, dict(B=1., C=1.02 if r < 9 else 1.2))
        for r in range(4, 9): put('2 Flap', r, dict(B=27., C=27.5, D=27., E=27.01)); put('3 Lamps', r, dict(zip('BCDEFG', (70, 55, 80, 55, 110 if bad else 90, 55))))
        for r in range(4, 39): cold = w['3 Resistors'][f'B{r}'].value.endswith('cold'); put('3 Resistors', r, dict(C=9., D=9*10/(10+100*((1.2 if bad else 1.03) if cold else 1.03 if bad and (r-4) % 7 else 1))))
        for r in (4, 5, 6): put('3 Bending', r, dict(B='yes' if bad else 'no'))
        put('3 Bending', 6, dict(C=15000, D=14000, E=15100))
        for r in range(4, 4+len(rows)): e = w['4 Radio'][f'H{r}'].value+((12 if '12.' in w['4 Radio'][f'A{r}'].value else -12) if bad else 2); put('4 Radio', r, dict(C=-120, D=e, E=e, F=e))
        put('4 Foam', 4, dict(B=19.1, C=524, D=262)); w.save(t); r = cw.Book(t).all(); return {k: v for k, v in r.items() if v in ('PASS', 'FAIL', 'CHECK')}, r
    good, v = fill(False); poor, _ = fill(True); empty = cw.Book(HERE + '/data-log.xlsx').all()
    print('good readings:', len(good), 'verdicts, not PASS:', {k: q for k, q in good.items() if q != 'PASS'}); print('bad readings: PASS left:', [k for k, q in poor.items() if q == 'PASS']); print('blank log shows a verdict:', [k for k, q in empty.items() if q in ('PASS', 'FAIL', 'CHECK')])
    print({k: round(v[k], 3) for k in (('1 Runs', 'B67'), ('1 Runs', 'B70'), ('1 Runs', 'B74'), ('1 Runs', 'B75'), ('2 Squares', 'B32'), ('2 Squares', 'E33'), ('2 Petals', 'B15'), ('2 Flap', 'B10'), ('2 Mouth', 'B15'), ('3 Resistors', 'E5'), ('3 Resistors', 'F5'), ('4 Foam', 'E4'))})
