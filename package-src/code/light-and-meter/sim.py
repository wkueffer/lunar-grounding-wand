"""Monte Carlo of the cup light (circuit 1) and the grip meter (circuit 2) together, on one plant.
python3 sim.py [case ...]        no case: every case, one process each (./run.sh splits them so each run stays near a minute)
Each draw runs both circuits at once, so their pulses meet as they would. Nothing has been built."""
import sys, zlib, numpy as np
from multiprocessing import Pool
from common import *

U = lambda a, b: (lambda rg, N: rg.uniform(a, b, N))
CUP_PAT = [((.15, .40), (.62, .87), 1.0), ((.30, .80), (1.20, 1.70), 2.0)]
MET_PAT = [((.20, .55), (.90, 1.25), 1.5), ((.30, 1.0), (1.50, 2.20), 2.6)]
CUP_LINE, MET_LINE = 200e-9, 170e-9      # current under which each may say drained
CUP_REST = 3.0                           # s: after two failed checks in a row the cup stops pulsing for this long

def simulate(name, N=1000, T=22.0, over={}, fault=None, fluct=(0, .02), motion=0.3e-9, stray=(5, 60), emf_m=12.5, emf_c=40.0,
             cup_off=False, meter_off=False, polite=0.7, pickup=True, listen=True, quiet_s=1.2, own_wait=0.6, seed=1, emf_real=None):
    rg = np.random.default_rng([seed, zlib.crc32(name.encode())])
    p = draws(N, rg, **over)
    clip_open = np.zeros(N, bool); rod_open = np.zeros(N, bool); t_open = np.full(N, 1e9); t_close = np.full(N, 1e9)
    short_rs = dead = False; leakR = None
    if fault == 'eyelet':   clip_open[:] = True; p['Cn'] = rg.uniform(*stray, N)*1e-12
    if fault in ('rod', 'pad'): rod_open[:] = True
    if fault == 'short_rs': short_rs = True
    if fault == 'dead':     dead = True
    if fault == 'leak':     rod_open[:] = True; leakR = rg.uniform(1e9, 20e9, N)
    if fault in ('lift1', 'lift2', 'lift3'): t_open[:] = int(fault[-1]) + rg.uniform(-.05, .05, N)
    if fault in ('break', 'eyebreak'): t_open[:] = rg.uniform(.5, 2.5, N)
    if fault == 'eyebreak': p['Cn'] = rg.uniform(*stray, N)*1e-12
    if fault == 'bounce':   t_open[:] = rg.uniform(.2, 5, N); t_close = t_open + np.exp(rg.uniform(np.log(.005), np.log(.3), N))
    M = matrices(p, rod_open=rod_open, clip_open=clip_open)
    later = fault in ('lift1', 'lift2', 'lift3', 'break', 'eyebreak', 'bounce')
    if later: M2 = matrices(p, clip_open=np.ones(N, bool)) if fault == 'eyebreak' else matrices(p, rod_open=np.ones(N, bool))
    x = np.zeros((N, 7)); x[:, 0] = p['V0']
    Rx = rg.uniform(.6e9, 2.4e9, N); Cx = rg.uniform(*stray, N)*1e-12      # what is left joined to a sense point past a break
    if fault == 'pad': Cx = rg.uniform(2e-12, 20e-12, N)
    stub_c = np.zeros(N); stub_m = np.zeros(N); prev_u = np.zeros(N); prev_um = np.zeros(N)
    plas = OU(rg, rg.uniform(*fluct, N)*p['Ip'], np.exp(rg.uniform(np.log(.1), np.log(3), N)), N)
    mot = OU(rg, motion*np.ones(N), rg.uniform(.2, 1.5, N), N)
    gain_c = 1+rg.uniform(-.003, .003, N); gain_m = 1+rg.uniform(-.005, .005, N)
    off_c = rg.uniform(-.3e-9, .3e-9, N); off_m = rg.uniform(-.3e-9, .3e-9, N)
    E_c = (emf_real or emf_c)*rg.uniform(.98, 1.02, N); E_m = emf_m*rg.uniform(.95, 1.03, N)
    cup = Detector(N, emf_c, CUP_PAT); met = Detector(N, emf_m, MET_PAT)

    green_t = np.full(N, np.nan); green_V = np.zeros(N); green_false = np.zeros(N, bool)
    armed = np.zeros(N, bool); fails = np.zeros(N, int); rest_to = np.zeros(N); nb_c = np.zeros(N, int)
    low_t = np.full(N, np.nan); low_V = np.zeros(N); low_false = np.zeros(N, bool); proof = np.zeros(N, bool); nb_m = np.zeros(N, int)
    last_m = np.zeros(N); hist = np.zeros((20, N)); foreign_t = np.full(N, -9.0); ready_t = np.full(N, np.nan); saw_high = np.zeros(N, bool)
    seen_fall = np.zeros(N, bool)
    ring = np.zeros((380, N)); due = np.full(N, -1)        # the meter's last 1.9 s
    for k in range(int(T/DT)):
        t = k*DT
        opened = (t >= t_open) & (t < t_close)
        own_c = cup.drive()*(0 if (dead or cup_off) else 1); own_m = met.drive()*(0 if meter_off else 1)
        u = own_c*E_c/emf_c; um = own_m*E_m/emf_m
        x[:, 4] = u; x[:, 5] = um; x[:, 6] = p['Ip']+plas()
        x2 = np.einsum('nij,nj->ni', M, x)
        if later and opened.any(): x2[opened] = np.einsum('nij,nj->ni', M2[opened], x[opened])
        x = x2
        flash = p['lamp'] & (x[:, 3] >= p['strike']); x[flash, 3] = p['out'][flash]
        s = x[:, 3] >= 300; x[s, 3] = 150
        s = x[:, 2] >= 1000; x[s, 2] = 500
        broken = clip_open | rod_open | opened
        pad_open = rod_open | (opened & (fault != 'eyebreak'))
        ir = np.where(pad_open, 0.0, (x[:, 1]+um-x[:, 2]+u)/p['Rr'])
        stub_c = stub_c*np.exp(-DT/(Rx*Cx)) + (u-prev_u)/Rx; stub_m = stub_m*np.exp(-DT/(Rx*Cx)) + (um-prev_um)/Rx
        prev_u = u; prev_um = um
        common = mot() + (rg.random(N) < 0.2*DT)*rg.uniform(-.2e-9, .2e-9, N)/DT      # motion and lander potential steps
        ic = ir + np.where(pad_open, stub_c, 0) + common + (u/leakR if leakR is not None else 0)
        im = ir + np.where(pad_open, stub_m, 0) + common
        ic = ic*gain_c + off_c + 0.085e-9*rg.standard_normal(N)
        im = im*gain_m + off_m + 0.03e-9*rg.standard_normal(N)
        if short_rs: ic = 0.02e-9*rg.standard_normal(N); im = 0.02e-9*rg.standard_normal(N)
        V = x[:, 0].copy()

        # ---- circuit 1
        if not cup_off:
            nb_c = np.where(np.abs(ic) < CUP_LINE + np.where(own_c > 0, 22e-9, 0), nb_c+1, 0)
            was = cup.k >= 0
            allow = np.isnan(green_t) & (nb_c >= 2) & (t > 0.05) & (t >= rest_to)
            done = cup.step(i=ic, allow=allow, restart_ok=np.abs(ic) < CUP_LINE + np.where(own_c > 0, 25e-9, 3e-9), flash=flash if pickup else None)
            ended = was & (cup.k < 0)
            need = done & cup.was_foreign & ~armed                 # someone else was driving: ask for a second pass
            new = done & ~need & np.isnan(green_t)
            armed = np.where(ended, need, armed)
            fails = np.where(ended, np.where(done, 0, fails+1), fails)
            r = fails >= 2; rest_to[r] = t + CUP_REST; fails[r] = 0
            green_t[new] = t; green_V[new] = V[new]; green_false[new] = (V[new] > 1100) | (broken[new] & (fault != 'bounce'))

        # ---- circuit 2: LOW needs its own check of the path to the suit, passed since the current was last high
        if not meter_off:
            old = hist[k % 20].copy(); hist[k % 20] = im
            abrupt = ((last_m > 120e-9) & (im < 0.7*last_m - 3e-9)) | ((old > 250e-9) & (im < 0.68*old))
            hearing = listen & (t - foreign_t < 1.0)           # the other box's step sits on the current: allow for it
            high = np.abs(im) > MET_LINE + np.where((own_m > 0) | hearing, 25e-9, 0)
            saw_high |= high
            proof &= ~(high | abrupt)
            nb_m = np.where(np.abs(im) < MET_LINE + np.where((own_m > 0) | hearing, 22e-9, 0), nb_m+1, 0)
            # a step bigger than its own, not at its own edges: the cup is pulsing
            tk = np.where(met.k >= 0, met.k*DT, -9)
            mine = np.zeros(N, bool)
            for m, pat in enumerate(met.pat):
                sel = (met.k >= 0) & (met.mode == m); mine[sel] = pat['own'][np.minimum(met.k[sel], pat['L']-1)]
            step_in = (np.abs(im-last_m) > (4e-9 if listen else 10e-9)) & (np.abs(im) < 250e-9) & ~mine & (k > 4)
            foreign_t[step_in & ((im < last_m) | (not listen))] = t      # listening: only falls count, a lamp flash only rises
            ring[k % 380] = im
            low_now = nb_m >= 2
            ready_t = np.where(low_now & ~proof, np.where(np.isnan(ready_t), t, ready_t), np.nan)
            if listen:
                # hears someone else: never pulses over it, and reads their steps instead (judged 0.12 s after each fall)
                fell = step_in & (im < last_m) & ~proof
                due[fell & (due < 0)] = k + 24
                for n in np.where(due == k)[0]:
                    due[n] = -1
                    if low_now[n] and not high[n] and heard(ring[(np.arange(k-379, k+1)) % 380, n][max(0, 379-k):]): proof[n] = True
                silent = t - foreign_t >= quiet_s
                low_now = nb_m >= 2
                met.k[(met.k >= 0) & (t - foreign_t < 0.01)] = -1        # drop an own check the moment the other starts
                allow = ~proof & low_now & silent & (t - ready_t >= own_wait) & (t > 0.05)
            else:
                allow = ~proof & low_now & ((t - foreign_t >= polite) | (t - ready_t > 6.0)) & (t > 0.05)
            done = met.step(i=im, allow=allow, restart_ok=np.abs(im) < MET_LINE + np.where(own_m > 0, 25e-9, 3e-9))
            proof |= done & ~high & ~abrupt
            show = proof & low_now
            new = show & np.isnan(low_t)
            low_t[new] = t; low_V[new] = V[new]; seen_fall |= show & saw_high
            low_false |= show & (V > 1100)
            last_m = im
    g = ~np.isnan(green_t); lo = ~np.isnan(low_t)
    both = np.maximum(green_t, low_t)          # nan unless the crew gets both
    return dict(n=N, green=(g.sum(), green_false.sum(), green_t[g], green_V[g], (green_t <= 6).sum(), (green_t <= 10).sum(), (green_t <= 15).sum(), (green_t <= 20).sum()),
                low=(lo.sum(), low_false.sum(), low_t[lo], low_V[lo], (low_t <= 6).sum(), (low_t <= 10).sum(), (low_t <= 15).sum(), (low_t <= 20).sum()),
                both=(both[g & lo], (both <= 6).sum(), (both <= 10).sum(), (both <= 15).sum(), (green_false & low_false).sum(), (both <= 20).sum()), fall=seen_fall.sum())

G = lambda nA: dict(Ip=nA*1e-9)
R55 = dict(Rc=1.375e9, Rr=4.125e9)
LOWV = dict(V0=U(0, 500))
CASES = {
 'normal': {}, 'plasma 28': dict(over=G(28)), 'plasma 70': dict(over=G(70)), 'plasma 137': dict(over=G(137)), 'plasma 155': dict(over=G(155)),
 'path 5.5 G': dict(over=R55), 'path 5.5 G, plasma 155': dict(over=dict(R55, **G(155))),
 'lamp dead': dict(over=dict(lamp=False)), 'lamp dead, plasma 155': dict(over=dict(lamp=False, **G(155))),
 'suit 100 pF': dict(over=dict(Cs=100e-12)), 'suit 150 pF': dict(over=dict(Cs=150e-12)), 'suit 400 pF, plasma 28': dict(over=dict(Cs=400e-12, **G(28))),
 'suit back at 0-500 V': dict(over=LOWV), 'suit back at 0-500 V, plasma 155': dict(over=dict(LOWV, **G(155))),
 'suit back at 0-500 V, path 5.5 G': dict(over=dict(LOWV, **R55)),
 'plasma 180': dict(over=G(180)), 'plasma 190': dict(over=G(190)), 'plasma 200': dict(over=G(200)), 'plasma 210': dict(over=G(210)), 'plasma 250': dict(over=G(250)),
 'fluct 2%, plasma 155': dict(over=G(155), fluct=(.02, .02)), 'fluct 5%, plasma 155': dict(over=G(155), fluct=(.05, .05)), 'fluct 10%, plasma 155': dict(over=G(155), fluct=(.10, .10)),
 'motion 1 nA rms': dict(motion=1e-9), 'motion 3 nA rms': dict(motion=3e-9),
 'cup pulses all the time (source ok, never green)': dict(over=LOWV, pickup=True),
 'cup box dead': dict(cup_off=True), 'cup box dead, suit back low': dict(cup_off=True, over=LOWV), 'cup pulse source dead': dict(fault='dead'),
 'meter dead': dict(meter_off=True),
 'cup pulses all the time, suit full': dict(stuck=True),
 'meter check voltage 11 V': dict(emf_m=11.0), 'meter check voltage 11 V, cup dead, path 5.5 G': dict(emf_m=11.0, cup_off=True, over=R55),
 'OPEN eyelet, stray 5-60 pF': dict(fault='eyelet', N=2000), 'OPEN eyelet, stray 60-120 pF': dict(fault='eyelet', stray=(60, 120), N=2000),
 'OPEN eyelet, stray 120-150 pF': dict(fault='eyelet', stray=(120, 150)), 'OPEN eyelet, stray 150-200 pF': dict(fault='eyelet', stray=(150, 200)),
 'OPEN eyelet 60-120 pF, plasma 155': dict(fault='eyelet', stray=(60, 120), over=G(155)),
 'OPEN rod': dict(fault='rod', N=2000), 'OPEN at pad': dict(fault='pad'), 'open path + leak to shell 1-20 G': dict(fault='leak', N=2000),
 'sense resistors shorted': dict(fault='short_rs'),
 'wand lifted at 1 s': dict(fault='lift1'), 'wand lifted at 2 s': dict(fault='lift2'), 'wand lifted at 3 s': dict(fault='lift3'),
 'rod or cup breaks 0.5-2.5 s': dict(fault='break'), 'eyelet breaks 0.5-2.5 s, stray 5-60 pF': dict(fault='eyebreak'),
 'eyelet breaks 0.5-2.5 s, stray 60-120 pF': dict(fault='eyebreak', stray=(60, 120)),
 'eyelet breaks 0.5-2.5 s, stray 150-200 pF': dict(fault='eyebreak', stray=(150, 200)),
 'contact bounce 5-300 ms': dict(fault='bounce'),
 'TWO FAULTS: cup source gives 60 V, OPEN eyelet 60-120 pF': dict(fault='eyelet', stray=(60, 120), emf_real=60.0),
}
CASES['cup pulses all the time (source ok, never green)'] = dict(over=LOWV, stuck=True)

CHUNKS = 4
def chunk(a):
    "a quarter of one case, its own random stream: keeps every worker short"
    global CUP_REST
    name, j = a; kw = dict(CASES[name]); stuck = kw.pop('stuck', False)
    N = kw.pop('N', 1000)
    real, rest = Detector.judge, CUP_REST
    if stuck:                                    # a cup that keeps checking and never passes, and never rests
        CUP_REST = 0.0
        Detector.judge = lambda s, y, m, fl=None: False if s.emf > 30 else real(s, y, m, fl)
    r = simulate(name, N=N//CHUNKS, seed=1+j, **kw)
    Detector.judge, CUP_REST = real, rest
    return r

def report(name, R):
    add = lambda key, i: sum(int(r[key][i]) for r in R)
    cat = lambda key, i: np.concatenate([r[key][i] for r in R])
    n = sum(r['n'] for r in R); out = [name]
    for word, key in (('green', 'green'), ('LOW', 'low')):
        c, tt, V = add(key, 0), cat(key, 2), cat(key, 3)
        ts = f"t med {np.median(tt):.2f} p99 {np.percentile(tt, 99):.2f} s, suit then max {V.max():.0f} V" if c else 'never shown'
        out.append(f"   {word:5s} {c}/{n} | by 6 s {add(key, 4)}, 10 s {add(key, 5)}, 15 s {add(key, 6)}, 20 s {add(key, 7)} | FALSE {rate(add(key, 1), n)} | {ts}")
    bt = cat('both', 0)
    out.append(f"   BOTH  by 6 s {add('both', 1)}, 10 s {add('both', 2)}, 15 s {add('both', 3)}, 20 s {add('both', 5)} | FALSE {rate(add('both', 4), n)}" + (f" | t med {np.median(bt):.2f} p99 {np.percentile(bt, 99):.2f} s" if len(bt) else ''))
    return '\n'.join(out)

if __name__ == '__main__':
    names = sys.argv[1:] or list(CASES)
    with Pool(10) as P:
        it = P.imap(chunk, [(n, j) for n in names for j in range(CHUNKS)])
        for name in names: print(report(name, [next(it) for j in range(CHUNKS)]), flush=True)
