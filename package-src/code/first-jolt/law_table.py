"""Table of the published spark law runs (package-src/code/first-jolt/runs_law.sh), both programs, in mA over 0.3 ns and 1 ns.
Usage: python3 law_table.py [folder]     default: ../results/spark-law, the saved runs
Net = everything that reaches the suit. Palm = into the gloved hand at the grip. Wrist = through the arm just behind the hand."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, '../results/spark-law')
N = r'([\d.e+-]+)/([\d.e+-]+)'


def read(f):
    s = open(f).read()
    if os.path.basename(f)[0] == 'B':
        m = re.findall(r'^\{.*\}$', s, re.M)
        if not m: return None
        o = json.loads(m[-1]); return dict(A=o['spark_pk_A'], net=(o['out03'], o['out1']), palm=(o.get('palm03'), o.get('palm1')), wrist=(o.get('hand03'), o.get('hand1')), ok=o['balance'])
    m = re.search(r'rise ([\d.e+-]+) ns peak ([\d.e+-]+) A \| (.*)', s)
    if not m: return None
    h = re.search(f'hand run.*net {N} palm {N} hand {N}', s); w = [float(x.split('/')[1]) for x in m[3].split(' | ')[:2]]
    g = [float(x) for x in h.groups()] if h else [*w, None, None, None, None]
    return dict(A=float(m[2]), net=g[:2], palm=g[2:4], wrist=g[4:6], ok=None)


if __name__ == '__main__':
    p = lambda v: '      -      ' if v[0] is None else f'{v[0]:6.2f}/{v[1]:5.2f} '
    print('run                      A peak   net .3/1 ns   palm .3/1 ns   wrist .3/1 ns   energy error'); key = lambda f: (re.sub(r'^.h\d+', '', f), f[0], f)
    for f in sorted((x for x in os.listdir(D) if x.endswith('.txt')), key=key):
        r = read(os.path.join(D, f))
        print(f"{f[:-4]:22s}", 'not finished' if r is None else f"{r['A']:8.0f}  {p(r['net'])} {p(r['palm'])} {p(r['wrist'])}  {'' if r['ok'] is None else format(100*r['ok'], '.1f')+'%'}")
