"""Foam table: current into the palm, 1 ns average, mA, from ../results/foam. python3 foam_table.py [folder]"""
import glob, json, os, re, sys
def table(d=os.path.join(os.path.dirname(os.path.abspath(__file__)), '../results/foam')):
    o = {}
    for f in glob.glob(d+'/[AB]_*.txt'):
        p, s, g, e = os.path.basename(f)[:-4].split('_'); t = open(f).read()
        o[p, s, float(g), float(e)] = 1e0*json.loads(t.splitlines()[-1])['palm1'] if p == 'B' else float(re.search(r'palm [\d.e+-]+/([\d.e+-]+)', t)[1])
    return o
if __name__ == '__main__':
    o = table(*sys.argv[1:]); rise = {'.1': '0.3 ns', '.06': '0.17 ns', '.03': '0.085 ns'}
    print('spark rise | foam S/m | permittivity | palm mA, B | palm mA, A')
    for s, g, e in sorted({k[1:] for k in o}, key=lambda k: (-float(k[0]), k[2], k[1])):
        v = [o.get((p, s, g, e)) for p in 'BA']; print(f"{rise[s]:10s} | {g:8g} | {e:12g} | " + ' | '.join('' if x is None else f'{x:.3f}' for x in v))
