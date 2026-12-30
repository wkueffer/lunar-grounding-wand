"""Recompute the headline numbers of the entry and compare them with what the entry says.
  python3 reproduce.py          circuit, green light, failure table, heaters, margins, sums (under a minute)
  python3 reproduce.py --slow   also reruns two of the ten declared first-jolt runs, one in each field program (a few minutes, needs clang)
Needs Python 3 with numpy and scipy. Nothing here is a measurement."""
import contextlib, io, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); bad = 0
for d in ('circuit', 'thermal', 'fields'): sys.path.insert(0, os.path.join(H, d))
def check(name, got, said, tol):
    global bad
    ok = abs(got-said) <= tol; bad += not ok
    print(f"{'ok  ' if ok else 'DIFF'} {name:66s} computed {got:<10.4g} entry says {said:g}")
from drain_split import sim
import numpy as np
print('Slow drain (circuit model)')
check('steady current at 110 kV, mA', 110e3/2.4e9*1e3, .046, .0005)
check('energy, J', .5*200e-12*110e3**2, 1.21, .005)
n = sim(T=8.); check('time to 100 V, s', n['t100'], 4.0, .05); check('last lamp blink, s', n['last'], 2.4, .05)
check('suit at last blink, V', sim(T=n['last'])['end'], 820, 15)
for t, v in ((1, 13900), (2, 1800), (3, 290)): check(f'suit if contact is lost at {t} s, V', sim(T=float(t))['end'], v, .03*v)
for nm, k, v in (('path at 5.5 gigaohm', dict(RW=5.5e9), 8.8), ('lamp never lights', dict(lamp=False), 8.7), ('10 megohm part or lamp wire open', dict(RP=None), 8.5),
                 ('dead lamp, 5.5 gigaohm and one bleed open', dict(lamp=False, RW=5.5e9, RBb=None), 18.6), ('a constant 28 nA of plasma current (upper value, no longer quoted)', dict(Ip=28e-9), 19)):
    check(f'time to 100 V, {nm}, s', sim(T=30., **k)['t100'], v, .5 if v == 19 else .06)
check('settled voltage, 28 nA, V', sim(T=40., Ip=28e-9)['end'], 95, 3); check('settled voltage, 155 nA, V', sim(T=40., Ip=155e-9)['end'], 450, 10)
for i, v in ((70, 240), (137, 410)): check(f'settled voltage, {i} nA, V (lamp blinks ripple it by a few volts)', sim(T=40., Ip=i*1e-9)['end'], v, 10)
print('Green light rule')
def green(**k):
    R = np.array(sim(T=12., keep=True, **k)['rows']); I = (R[:, 1]-R[:, 2])/k.get('RW', 2.4e9); run = 0
    for i, x in enumerate(I):
        run = run+1 if x < 200e-9 else 0
        if run >= 1000: return R[i, 0], R[i, 1]
for nm, k, t, v in (('design case', {}, 3.62, 135), ('155 nA', dict(Ip=155e-9), 4.32, 464), ('5.5 gigaohm with 155 nA', dict(RW=5.5e9, Ip=155e-9), 7.74, 1031)):
    a, b = green(**k); check(f'green light on, {nm}, s', a, t, .03); check(f'suit voltage then, {nm}, V', b, v, .02*v)
print('Faults'); check('rod bridged, mA', 110e3/1.2e9*1e3, .092, .0005); check('clip or post bridged, mA', 110e3/1.8e9*1e3, .061, .0005); check('clip sleeve alone in the path, mA', 110e3/.6e9*1e3, .18, .005)
def out(*a, cwd=None, env=None): return subprocess.run([sys.executable, *a], cwd=cwd, env={**os.environ, **(env or {})}, capture_output=True, text=True).stdout
o = out('meter_backup.py', cwd='circuit')   # the crew rule and its backup table; the first block of output is a suit at 110 kV
for nm, row, said in (('with the voltmeter in the grip', r'wand current \+ check', (0, 30, 0, 408, 16, 3328)), ('without a voltmeter', 'none', (0, 24, 6, 255, 123, 1582))):
    m = re.search(row + r' +no battery climb (\d+)/(\d+) (\d+)/(\d+) (\d+)/(\d+)', o)
    for i, k in enumerate(('one fault', 'two faults', 'three faults')): check(f'crew rule {nm}, {k}: cases', int(m[2*i+2]), said[2*i+1], 0); check('  of these, climbs while charged', int(m[2*i+1]), said[2*i], 0)
o = out('overvoltage_time.py', cwd='fields'); check('longest time a rod part is over its rating, ms', max(map(float, re.findall(r'rod ([\d.]+) ms', o))), .18, .01); check('longest time a post part is over its rating, ms', max(map(float, re.findall(r'post ([\d.]+) ms', o))), 4, .3)
print('Glove and spark speed')
from glove_current import run, BOUND; from spark_rise import rise
check('slow current, glove, clip and suit surface together, at most, mA', BOUND, .065, .0005)
g = [run(h, l) for h in (5e-12, 30e-12) for l in (0, 1e-10)]; check('smallest glove peak over the cases tried, mA', min(a[0] for a in g), .005, .0005); check('largest glove peak over the cases tried, mA', max(a[0] for a in g), .049, .0005)
check('fastest rise by the published law, 2 mm gap, hand estimate (not in the entry), ns', rise(2, 3e6, 0, .04e-12)[0], .26, .01); check('slowest rise by the published law, 10 mm gap, hand estimate (not in the entry), ns', rise(10, 1e6, 0, .055e-12)[0], 1.2, .05)
print('Published spark law and gloved hand: the saved field model runs against the entry (this does not rerun them)')
sys.path.insert(0, os.path.join(H, 'first-jolt')); import law_table as lt; LD = os.path.join(H, 'results/spark-law'); q = {f[:-4]: lt.read(os.path.join(LD, f)) for f in os.listdir(LD) if f.endswith('.txt')}
P1 = [v for k, v in q.items() if re.fullmatch(r'[AB]h\d+_P1', k)]; S3 = [v for k, v in q.items() if re.fullmatch(r'(A|B)h\d+_s3', k) and k not in ('Ah350_s3', 'Ah500_s3')]   # those two model a wider spark
T40 = [v for k, v in q.items() if k.endswith('t40_s3')]   # a 40 mm tip on the same wand
for nm, R, k, v in (('law, 1 mm gap, over the suit', P1, 'net', .057), ('law, 1 mm gap, into the palm', P1, 'palm', .100), ('0.3 ns spark with a hand, over the suit', S3, 'net', .162), ('0.3 ns spark with a hand, into the palm (the declared peak)', S3, 'palm', .244), ('same with a 40 mm tip, into the palm', T40, 'palm', 1.96), ('same with a 40 mm tip, over the suit', T40, 'net', 1.05)):
    check(f'{nm}, highest of {len(R)} runs, mA', max(x[k][1] for x in R), v, .006)
print('Foam: the saved field model runs against the entry (this does not rerun them)')
import foam_table as ft; o = ft.table()
for p, g, v in (('B', .1, .97), ('B', .2, .24), ('B', .4, .08), ('B', 1., .40), ('A', .1, .73), ('A', .2, .16), ('A', .4, .09), ('A', 1., .52)): check(f'program {p}, foam of {g:g} S/m, 0.3 ns spark, into the palm, mA', o[p, '.1', g, 1.55], v, .006)
print('Green light and grip meter, rerun together, 1,000 draws a case')
o = out('sim.py', 'normal', 'plasma 190', 'eyelet breaks 0.5-2.5 s, stray 60-120 pF', cwd='light-and-meter'); r = re.findall(r'(green|LOW) +(\d+)/1000 .*?10 s (\d+).*?FALSE (\d+)', o)
for i, nm, v in ((0, 'no plasma, green by 10 s', 1000), (1, 'no plasma, LOW by 10 s', 995), (2, '190 nA of plasma current, green by 10 s', 994)): check(nm, int(r[i][2]), v, 5)
check('eyelet breaks during the drain, 60 to 120 pF left: wrong green or LOW', int(r[4][3]) + int(r[5][3]), 0, 0)
print('Lander')
for j, v in ((20, 2.3), (4, 11.5)): check(f'bare metal facing the Sun for the 46 microamp peak at {j} microamps per m2, m2 (the charge balance gives {"2.1" if j == 20 else "10.7"}), hand estimate', 46/j, v, .05)
print('Hardware')
o = out('heater_cap.py', cwd='thermal'); check('heaters, average, W', float(re.search(r'233 K: petals ([\d.]+)', o)[1]), 33, .5); check('warm-up from 55 K, h', float(re.search(r'233 K:.*?warm up.*?: ([\d.]+) h', o, re.S)[1]), 11, .5)
for L, f, v in ((147, 1, 2.5), (147, .5, 1.3), (147, 1/3, .84)): check(f'mouth flashover margin, best published sample, dust factor {f:.2g}', 125*(L/30)**.5*f/110, v, .06)
check('mass, kg', 2*2.932+2*.216+4*.954+1+.5+2+.6+.5, 14.71, .02)
T = ((2,4,10),(1,3,6),(2,4,12),(1,2,4),(6,7,11),(1,1,3),(1,2,4),(2,4,20),(1,2,5))
for i, v in enumerate((17, 29, 75)): check(f"crew time, {('low','likely','high')[i]}, s", sum(r[i] for r in T), v, 0)
for nm, m in (('beta (PERT) curves', lambda a,b,c: (a+4*b+c)/6), ('triangular curves', lambda a,b,c: (a+b+c)/3)):
    w = [m(*r) for r in T]; hold = m(6,7,11); v = {'b': (35, 50), 't': (40, 58)}[nm[0]]
    check(f'crew time, average, {nm}, s', sum(w), v[0], .5); check('  same, all but the hold 1.55 times longer (middle of the Apollo range), s', hold + 1.55*(sum(w)-hold), v[1], .5)
if '--slow' in sys.argv:
    print('First jolt, declared case: 0.3 ns spark, resistors near catalog capacitance, 1 ns average.\nThese two runs have no hand on the grip and give the current over the suit, 0.05 to 0.16 mA in 10 runs. The declared peak, 0.24 mA into the palm, is checked above from the saved runs with a hand.')
    e = {**os.environ, 'OMP_NUM_THREADS': '1'}; J = os.path.join(H, 'first-jolt')
    b = subprocess.Popen([sys.executable, 'jolt_solver2.py', '0.5', '1', '1', '.1', 'fixed', '0.5', '70'], cwd=J, stdout=subprocess.PIPE, text=True, env={**e, 'LEADR': '16e3', 'TIPER': '1.7', 'WAND': '.65', 'DEPTH': '.37', 'POSTL': '238', 'TIPLEN': '200', 'POSTN': '74', 'POSTNER': '1.7', 'RODER': '20', 'POSTER': '20', 'WX': '1.5'})
    a = subprocess.Popen([sys.executable, 'jolt_solver1.py', '.25', '0', '1.2e9', '.6e9', '.37', '238', '.1'], cwd=J, stdout=subprocess.PIPE, text=True, env={**e, 'WAND': '0.65', 'AFTER': '7e-8', 'LEAD': '1.1', 'TIPR': '1e6', 'ARCI': '1', 'GRADE': '20,420,20', 'TIP': '.2', 'TIPER': '1.7', 'POSTN': '74', 'LEADRES': '16e3', 'POST': '.6e9', 'LOSSY': '.2,19.1,90,-238,1.55', 'ARM': '1.0'})
    import json
    check('program B, 0.5 mm grid, wider space, over the suit, mA', json.loads(b.communicate()[0].strip().split('\n')[-1])['out1'], .141, .002)
    check('program A at its 0.25 setting, over the suit, mA', float(a.communicate()[0].strip().split('\n')[-1].split('|')[2].split('/')[1]), .0726, .001)
print('\nAll match.' if not bad else f'\n{bad} DIFFERENT'); sys.exit(bool(bad))
