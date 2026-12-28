"""Reload every exported STEP and STL, compare volumes with the model, and list the part names in the assemblies."""
import json, glob, os, re, struct, sys, cadquery as cq
from collections import Counter
O = os.path.dirname(os.path.abspath(__file__))+'/out/'; V = json.load(open(O+'volumes.json')); bad = n = k = 0
for f in sorted(glob.glob(O+'*.step')):
    name = os.path.basename(f)[:-5]; s = cq.importers.importStep(f); sols = s.solids().vals(); vol = sum(x.Volume() for x in sols); n += 1
    if vol <= 0: bad += 1; print('EMPTY', name)
    if name in V:
        k += 1
        if abs(vol/(V[name]['cm3']*1000)-1) > .005: bad += 1; print('MISMATCH', name, vol)
    else:
        names = re.findall(r"PRODUCT\s*\(\s*'([^']*)'", open(f).read()); print('assembly', name, 'solids', len(sols), 'named products', len(names))
        print('  ', ', '.join(names))
for f in sorted(glob.glob(O+'*.stl')):
    d = open(f, 'rb').read()
    if d[:5] == b'solid':
        t = re.findall(rb'vertex\s+(\S+)\s+(\S+)\s+(\S+)', d); T = [tuple(round(float(x), 4) for x in v) for v in t]; tri = [T[i:i+3] for i in range(0, len(T), 3)]
    else:
        m = struct.unpack('<I', d[80:84])[0]; tri = [[tuple(round(x, 4) for x in struct.unpack('<3f', d[84+50*i+12+12*j:84+50*i+24+12*j])) for j in range(3)] for i in range(m)]
    e = Counter(frozenset(p) for a, b, c in tri for p in ((a, b), (b, c), (c, a))); c = all(v % 2 == 0 for q, v in e.items() if len(q) == 2)
    print('stl', os.path.basename(f), 'closed' if c else 'OPEN', len(tri)); bad += not c
print('step files', n, 'compared by volume', k, 'problems', bad); sys.exit(1 if bad else 0)
