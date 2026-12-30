"""Writes data-log.xlsx: type into the yellow cells, the rest is worked out. python3 make_log.py also fills a copy with the predicted readings and checks that every line passes, and with bad ones that they fail."""
import os, sys; sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../../cad']
import openpyxl, shutil, tempfile
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
IN, HEAD, OUT = PatternFill('solid', fgColor='FFF2B3'), PatternFill('solid', fgColor='F8CFD5'), PatternFill('solid', fgColor='EFEFEF'); LINE = Border(*[Side(style='thin', color='BBBBBB')]*4)
W = openpyxl.Workbook(); W.remove(W.active)
def sheet(name, title, heads, rows, widths=None):
    """rows: lists of values. None = type here. A string that starts with = is worked out"""
    s = W.create_sheet(name); s['A1'] = title; s['A1'].font = Font(bold=True, size=13)
    for c, h in enumerate(heads, 1): x = s.cell(3, c, h); x.fill = HEAD; x.font = Font(bold=True); x.alignment = Alignment(wrap_text=True, vertical='top'); x.border = LINE
    for r, row in enumerate(rows, 4):
        for c, v in enumerate(row, 1):
            x = s.cell(r, c, v.replace('#', str(r)) if isinstance(v, str) else v); x.border = LINE; f = isinstance(v, str) and v.startswith('='); x.fill = IN if v is None else OUT if f else PatternFill()
            if f: x.number_format = '0.00' if 'IF(' not in v or '/1000' in v else '0.##'
    for c in range(1, len(heads) + 1): s.column_dimensions[L(c)].width = (widths or {}).get(c, 15 if c > 1 else 34)
    s.freeze_panes = 'B4'; s.page_setup.orientation = 'landscape'; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0; s.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True); return s
band = lambda lo, hi: f'=IF(B#="","",IF(AND(B#>={lo},B#<={hi}),"ok","CHECK"))'
M = [('Module 1, clip, megohms', 570, 630), ('Wand pipe (modules 2 and 3), megohms', 1140, 1260), ('Module 4, post, megohms', 570, 630)] + [(f'Module {n}, megohms', 570, 630) for n in (5, 6, 7, 8, 9)]
S = M + [('Dummy 1, picofarads', 180, 250), ('Dummy 2, picofarads (test 6)', 180, 250), ('Charge meter 1 capacitor, microfarads', 45, 55), ('Charge meter 2 capacitor, microfarads', 4.2, 5.2), ('Multimeter 1 input, megohms', 9, 12), ('Multimeter 2 input, megohms', 9, 12), ('Multimeter 3 input, megohms', 9, 12), ('Lamp lights at, volts', 65, 95), ('Lamp goes out at, volts', 45, 85), ('Humidity, percent', 0, 50), ('Most modules allowed (from test 1)', 1, 4), ('Middle setting, modules (from test 1)', 1, 4)]
sheet('Setup', 'Measured values. Fill this in first: every other sheet uses it', ['Item', 'Before', 'Good from', 'to', 'Check', 'After all tests', 'Changed by, percent'], [[n, None, a, b, band(a, b), None, '=IF(OR(B#="",F#=""),"",(F#/B#-1)*100)'] for n, a, b in S], {1: 42})
C = {n: f'Setup!$B${i}' for i, (n, *_) in enumerate(S, 4)}; m = lambda k: next(v for n, v in C.items() if n.startswith(k))
RW = f"({m('Module 1')}+{m('Wand')}+{m('Module 4')})"; STR = lambda n: '(' + '+'.join(m(f'Module {k}') for k in range(5, 5 + n)) + ')'
string = lambda c: f"IF({c}=1,{STR(1)},IF({c}=2,{STR(2)},IF({c}=3,{STR(3)},{STR(4)})))"
KV = lambda n, v: f'{v}*(10+1/{m("Multimeter 1")})*{string(n)}/1000'                   # 100 kilohms with the meter across it: volts x 10.1 = microamps
PF, C1, C2, STRIKE, OUTV = m('Dummy 1'), m('Charge meter 1'), m('Charge meter 2'), m('Lamp lights'), m('Lamp goes'); TAU = f'({RW}*{PF}/1000000)'; LEFT = lambda c: f'{c}*{C2}*1000/{PF}'
num = lambda need, f: f'=IF(COUNT({need})<{need.count(",") + 1},"",{f})'; ok = lambda need, t: num(need, f'IF({t},"PASS","FAIL")')
sheet('Test 1', 'Test 1. Generator current', ['Modules in the string', 'Voltage meter, V', 'Belt current, microamps', 'Dome, kV', 'Sign', 'Stop reading, V', 'Within 10 percent of the first'], [[n, None, num('B#', f'B#*(10+1/{m("Multimeter 1")})'), num('B#', KV('A#', 'B#')), None, f'=IF(COUNT({m("Module 5")})=0,"",26000/{string("A#")}/(10+1/{m("Multimeter 1")}))', ok('B#,B$4', 'ABS(B#/B$4-1)<=0.1')] for n in (1, 2, 3, 4)], {1: 22})
r2 = [(s, w, k) for s, w in (('Middle', 0), ('Middle', 5), ('Middle', 20), ('Most', 0), ('Most', 5)) for k in (1, 2, 3)]
sheet('Test 2', 'Test 2. Holding charge', ['Setting', 'Wait, s', 'Run', 'Start, voltage meter, V', 'Meter 2, highest, mV', 'Charge, microcoulombs', 'Start, kV', 'Charge per kV'], [[s, w, k, None, None, num('E#', f'E#*{C2}/1000'), num('D#', KV(m('Middle' if s == 'Middle' else 'Most'), 'D#')), num('D#,E#', 'F#/G#')] for s, w, k in r2], {1: 14})
s = W['Test 2']; A = lambda a, b: f'SUM(H{a}:H{b})/COUNT(H{a}:H{b})'
for r, (n, f) in enumerate((('Share left after 5 s, middle', f'=IF(COUNT(H4:H9)<6,"",({A(7,9)})/({A(4,6)}))'), ('Share left after 20 s, middle', f'=IF(COUNT(H4:H6,H10:H12)<6,"",({A(10,12)})/({A(4,6)}))'), ('Share left after 5 s, most', f'=IF(COUNT(H13:H18)<6,"",({A(16,18)})/({A(13,15)}))'), ('Pass: at least 0.80 after 5 s', '=IF(COUNT(B21,B23)<2,"",IF(AND(B21>=0.8,B23>=0.8),"PASS","FAIL"))'), ('Charge per kV, no wait, middle', f'=IF(COUNT(H4:H6)<3,"",{A(4,6)})'), ('Charge per kV, no wait, most', f'=IF(COUNT(H13:H15)<3,"",{A(13,15)})')), 21): s.cell(r, 1, n).font = Font(bold=True); s.cell(r, 2, f).fill = OUT; s.cell(r, 2).number_format = '0.000'
s.column_dimensions['A'].width = 32
sheet('Test 3', 'Test 3. Current through the wand, most modules', ['Run', 'Voltage meter with the wand in, V', 'Meter 1 at the start, V', 'Meter 1 at the end, V', 'Seconds between', 'Flashes counted', 'Dome, kV', 'Wand current, microamps', 'Current by Ohm\'s law', 'Within 5 percent', 'Charge per flash, microcoulombs'], [[k, None, None, None, None, None, num('B#', KV(m('Most'), 'B#')), num('C#,D#,E#', f'(D#-C#)*{C1}/E#'), num('B#', f'G#*1000/{RW}'), ok('B#,C#,D#,E#', 'ABS(H#/I#-1)<=0.05'), num('C#,D#,F#', f'(D#-C#)*{C1}/F#')] for k in (1, 2, 3)], {1: 8})
s = W['Test 3']; s['A9'] = 'Mean charge per flash'; s['K9'] = '=IF(COUNT(K4:K6)<3,"",SUM(K4:K6)/3)'; s['K9'].fill = OUT; s['K9'].number_format = '0.000'; QF = "'Test 3'!$K$9"
SHARE = lambda n, w: f"IF({n}={m('Middle')},'Test 2'!$B$21,'Test 2'!$B$23)^(({w}+0.5)/5)"; QKV = lambda n: f"IF({n}={m('Middle')},'Test 2'!$B$25,'Test 2'!$B$26)"
H4 = ['Run', 'Modules', 'Voltage meter, V', 'Link up to contact, s', 'Seconds in contact', 'Meter 1, mV', 'Flashes', 'Meter 2, highest, mV', 'Start, kV', 'Charge through wand, microcoulombs', 'Charge expected', 'Charge within 10 percent', 'Flashes expected', 'Flashes within 10 percent or 2', 'Volts left', 'Volts left near the lamp\'s range']
def r4(name, n, last=False):
    base = 'C#,F#,H#'; return [name, n, None, None, None, None, None, None, num('C#', KV('B#', 'C#')), num('F#', f'F#*{C1}/1000'), num("C#,D#,'Test 2'!$B$25", f"I#*{QKV('B#')}*{SHARE('B#', 'D#')}"), ok("C#,D#,F#,'Test 2'!$B$25", 'ABS(J#/K#-1)<=0.1'), num(f'F#,{QF}', f'(J#-{C2}*0+0-0.0047*{STRIKE})/{QF}+1'.replace(f'-{C2}*0+0', '')), ok(f'F#,G#,{QF}', 'OR(ABS(G#-M#)<=2.5,ABS(G#/M#-1)<=0.1)'), num('H#', LEFT('H#')), '=IF(H#="","","record only")' if last else ok('H#', f'AND(O#>={OUTV}*0.8,O#<={STRIKE}*1.2)')]
sheet('Test 4', 'Test 4. Drain, 5 seconds in contact. Leave out rows with more modules than test 1 allows', H4, [r4(f'{n} modules, run {k}', n) for n in (1, 2, 3, 4) for k in (1, 2, 3)] + [r4('Most modules, out when the lamp goes dark', f"={m('Most')}", True)], {1: 40})
H5 = ['Aim, s', 'Voltage meter, V', 'Link up to contact, s', 'Seconds in contact, from the video', 'Meter 2, highest, mV', 'Start, kV', 'Volts left', 'Expected if the rate is 10 percent fast', 'Expected if 10 percent slow', 'Between the two (100 V allowed for the lamp)']
E5 = lambda k: f"F#*1000*{SHARE(m('Most'), 'C#')}*2.718282^(-{k}*D#/{TAU})"
sheet('Test 5', 'Test 5. Contact cut short, most modules', H5, [[a, None, None, None, None, num('B#', KV(m('Most'), 'B#')), num('E#', LEFT('E#')), num("B#,C#,D#,'Test 2'!$B$23", E5(1.1)), num("B#,C#,D#,'Test 2'!$B$23", E5(.9)), ok("B#,C#,D#,E#,'Test 2'!$B$23", 'AND(G#>=H#-100,G#<=I#+100)')] for a in (.5, .5, 1, 1, 1.5, 1.5)], {1: 10})
sheet('Test 5 blind', 'Test 5. Blind trial. F = full 5 seconds, C = cut off at 1 second', ['Trial', 'Truth', 'Call', 'Right'], [[k, None, None, '=IF(OR(B#="",C#=""),"",IF(B#=C#,1,0))'] for k in range(1, 11)], {1: 14})
s = W['Test 5 blind']; s['A15'] = 'Pass: 9 of 10'; s['D15'] = '=IF(COUNT(D4:D13)<10,"",IF(SUM(D4:D13)>=9,"PASS","FAIL"))'; s['D15'].fill = OUT
sheet('Test 6', 'Test 6. Two dummies, middle setting', ['Joined by', 'Voltage meter, V', 'After the first dump, mV', 'Just before the second, mV', 'After the second dump, mV', 'Start, kV', 'Dummy 1, microcoulombs', 'Dummy 2, microcoulombs', 'Two agree within 10 percent', 'Sum within 10 percent of the start'], [[n, None, None, None, None, num('B#', KV(m('Middle'), 'B#')), num('C#', f'C#*{C2}/1000'), num('D#,E#', f'(E#-D#)*{C2}/1000'), ok('C#,D#,E#', 'ABS(G#-H#)<=0.05*(G#+H#)'), ok("B#,C#,D#,E#,'Test 2'!$B$25", "ABS((G#+H#)/(F#*'Test 2'!$B$25)-1)<=0.1")] for n in ('Wire, 1', 'Wire, 2', 'Wand, 1', 'Wand, 2')], {1: 14})
sheet('Test 7', 'Test 7. Cloth, no generator', ['Run', 'Before lifting, mV', 'After lifting, mV', 'Rise, mV', 'Charge, microcoulombs'], [[k, None, None, num('B#,C#', 'C#-B#'), num('B#,C#', f'D#*{C2}/1000')] for k in (1, 2, 3)], {1: 8})
r8 = [('Good path, middle', k) for k in (1, 2, 3)] + [('Good path, most', k) for k in (1, 2, 3)] + [('Pulled early', k) for k in (1, 2, 3)] + [('Broken path', k) for k in (1, 2, 3)]
def g8(n):
    if n.startswith('Good'): return ok('F#,I#', 'AND(E#="yes",F#<=7,K#<=200)')
    if n == 'Pulled early': return '=IF(OR(E#="",G#="",H#="",I#=""),"",IF(AND(E#="no",OR(K#>=G#-50*J#,K#>=H#-50*J#),OR(K#<=G#+50*J#,K#<=H#+50*J#)),"PASS","FAIL"))'
    return '=IF(E#="","",IF(E#="no","PASS","FAIL"))'
sheet('Test 8', 'Test 8. Light box', ['Run', 'No.', 'Voltage meter, V', 'Seconds in contact', 'Did green show? yes / no', 'Contact to green, s', 'Display, last voltage but one, V', 'Display, last voltage, V', 'Meter 2, highest, mV', 'Start, kV', 'Volts left', 'Result'], [[n, k, None, None, None, None if n.startswith('Good') else '', None, None, None, num('C#', KV(m('Most' if 'most' in n else 'Middle'), 'C#')), num('I#', LEFT('I#')), g8(n)] for n, k in r8], {1: 22})
W.save(HERE + '/data-log.xlsx')

if __name__ == '__main__':
    import check_workbooks as cw; from predict import drain, C as CD
    cw.cache_values(HERE + '/data-log.xlsx')
    def fill(bad):
        t = tempfile.mkdtemp() + '/t.xlsx'; shutil.copy(HERE + '/data-log.xlsx', t); w = openpyxl.load_workbook(t); g = 1.3 if bad else 1
        for i, v in enumerate([600, 1200] + [600]*6 + [206, 206, 50, 4.7, 10, 10, 10, 90, 60, 40, 4, 2], 4): w['Setup'][f'B{i}'] = v; w['Setup'][f'F{i}'] = v
        V = lambda kv, n: kv*1e3/(.6e9*n)*1e6/10.1; q = lambda kv: CD*kv*1e3/4.7e-6*1e3
        for n in (1, 2, 3, 4): w['Test 1'][f'B{3+n}'] = V(6*n, n)*(g if n == 3 else 1)
        for i, (s_, wt, k) in enumerate(r2, 4): kv, n = ((12, 2), (24, 4))[s_ == 'Most']; w['Test 2'][f'D{i}'] = V(kv, n); w['Test 2'][f'E{i}'] = q(kv)*(.9 if not bad else .7)**(wt/5)
        for i in (4, 5, 6): 
            for c, v in zip('BCDEF', (V(12, 4), 0, 1.0*g, 10, 355)): w['Test 3'][f'{c}{i}'] = v
        for i in range(4, 17):
            n = (i - 4)//3 + 1 if i < 16 else 4; d = drain(6e3*n*.9**.5); x = w['Test 4']
            for c, v in zip('CDEFGH', (V(6*n, n), 2, 5, d['q']/50e-6*1e3*g, len(d['f'])*g, CD*75/4.7e-6*1e3*(3 if bad else 1))): x[f'{c}{i}'] = v
        for i, a in enumerate((.5, .5, 1, 1, 1.5, 1.5), 4):
            for c, v in zip('BCDE', (V(24, 4), 2, a, CD*drain(24e3*.9**.5)['V'][a]/4.7e-6*1e3*(1.4 if bad else 1))): w['Test 5'][f'{c}{i}'] = v
        for i in range(4, 14): w['Test 5 blind'][f'B{i}'] = 'F'; w['Test 5 blind'][f'C{i}'] = 'C' if bad and i < 7 else 'F'
        for i in (4, 5, 6, 7):
            for c, v in zip('BCDE', (V(12, 2), q(6), q(6)*.95, q(6)*.95 + q(6)*(.6 if bad else 1))): w['Test 6'][f'{c}{i}'] = v
        for i, (n, k) in enumerate(r8, 4):
            gd, x = n.startswith('Good'), w['Test 8']; left = 60 if gd else 1650 if n == 'Pulled early' else 11000
            for c, v in zip('CDEGHI', (V(12, 2), 6, ('no' if gd else 'yes') if bad else ('yes' if gd else 'no'), left*1.2, left*.9, CD*left/4.7e-6*1e3)): x[f'{c}{i}'] = v
            if gd: x[f'F{i}'] = 5.5
        w.save(t); r = cw.Book(t).all(); return {k: v for k, v in r.items() if v in ('PASS', 'FAIL', 'CHECK')}, r
    good, allv = fill(False); poor, _ = fill(True); empty = cw.Book(HERE + '/data-log.xlsx').all()
    print('predicted readings:', len(good), 'verdicts, not PASS:', {k: v for k, v in good.items() if v != 'PASS'}); print('bad readings: PASS left:', [k for k, v in poor.items() if v == 'PASS']); print('blank log shows a verdict:', [k for k, v in empty.items() if v in ('PASS', 'FAIL')])
    print({k: round(v, 3) for k, v in allv.items() if k in ((('Test 1', 'D7')), ('Test 3', 'K9'), ('Test 4', 'M13'), ('Test 4', 'O13'), ('Test 5', 'H6'), ('Test 5', 'I6'))})
