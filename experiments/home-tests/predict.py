"""Expected radio readings. python3 predict.py runs radio_model.py for every set-up, three at a time (about 5 minutes), and writes predictions.txt. Add sig=0.12 and so on to use your own foam reading."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); F = H + '/predictions.txt'
BANDS = ((1, 1.5), (1.5, 2), (2, 2.5), (2.5, 3), (3, 4), (4, 5), (5, 6))
SETUPS = (('bare', '1. 5 inch, no foam'), ('foam70', '2. 5 inch, 1 ring'), ('foam140', '3. 5 inch, 2 rings'), ('foam210', '4. 5 inch, 3 rings'), ('foam280', '5. 5 inch, 4 rings'), ('duct4', '6. 4 inch, no foam'), ('duct3', '7. 3 inch, no foam'), ('nowand', '8. 5 inch, 4 rings, no wand'), ('sleeve', '9. Set-up 5 with the sleeve'), ('squeezed', '10. Set-up 9, foam squeezed'), ('wall', '11. Thin strong sheet on the wall'), ('off', '12. Same sheet, 16 mm off the wall'), ('offnowand', '13. Set-up 12, no wand'))
ARGS = dict(bare='foam=0 ns=60', foam70='bare=300 ns=40', foam140='bare=230', foam210='bare=160', foam280='bare=90', duct4='foam=0 bore=101.6 ns=60', duct3='foam=0 bore=76.2 ns=60', nowand='bare=90 pipe=0', sleeve='bare=90 sleeve=5.5', squeezed='bare=90 sleeve=5.5 sig=0.267 er=1.73', wall='bare=90 foam=3.2 sig=2.3 er=7.9', off='bare=90 foam=3.2 sig=2.3 er=7.9 spacer=15.9', offnowand='bare=90 foam=3.2 sig=2.3 er=7.9 spacer=15.9 pipe=0')
def table():
    return {l.split('|')[0].strip(): [float(x) for x in l.split('|')[2].split()] for l in open(F) if l.count('|') == 2 and l.split('|')[0].strip() in ARGS}
def write(res):
    with open(F, 'w') as f:
        f.write('Expected signal at the arm for 1 unit sent into the cup, dB, averaged over each band. Calculated, not measured. Foam 19.1 mm, 0.2 S/m, permittivity 1.55; squeezed to 3/4 of its thickness, 0.267 S/m and 1.73 (assumed to follow the density). Thin sheet 3.2 mm, 2.3 S/m and 7.9, worked back from the maker\'s printed table for LS-24 at 3 GHz (11 dB/cm, relative impedance 0.25).\n')
        f.write('Bands, GHz: ' + '  '.join(f'{a:g}-{b:g}' for a, b in BANDS) + '\n'); [f.write(f'{k:9s} | {n:34s} | ' + ' '.join(f'{x:7.1f}' for x in res[k]) + '\n') for k, n in SETUPS]
if __name__ == '__main__':
    def go(k): return k, json.loads(subprocess.run([sys.executable, H + '/radio_model.py', 'cell=3', 'ns=20', *ARGS[k].split(), *sys.argv[1:]], capture_output=True, text=True, check=True).stdout)['s21_dB']
    with ThreadPoolExecutor(3) as p: write(dict(p.map(go, ARGS)))
    print(open(F).read())
