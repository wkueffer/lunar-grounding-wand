"""Plant and detector shared by the two simulations. Nothing here is measured.
Plant (suit voltage taken as positive): suit Cs -- clip sleeve Rc -- lead node Cn -- [meter emf um] -- rod+post Rr -- pad node
-- cup network (0.94 nF, 2 G bleed, 10 M, lamp node 4.7 nF, 2 G, neon, 300 V and 1000 V tubes) -- sense point -- [cup emf u] -- shell.
The series current i_rod is what both circuits measure. Lamp strike/out as in analysis/drain_split.py."""
import numpy as np
from scipy.linalg import expm
DT = 0.005          # one detector sample, s
BLANK = 0.060       # samples dropped after each own switching edge (lead node settles with about 27 ms)
TAU_MAX, LEAK_RATIO = 2.4, 2.0      # longest decay a suit can give; how much worse a never-decaying fit must be

def draws(N, rg, **o):
    U = lambda a, b: rg.uniform(a, b, N)
    p = dict(V0=U(100e3, 120e3), Cs=U(180e-12, 260e-12), Rc=0.6e9*U(.99, 1.01), Rr=1.8e9*U(.99, 1.01), Cn=U(10e-12, 60e-12),
             Cp=0.94e-9*U(.95, 1.05), CL=4.7e-9*U(.95, 1.05), RP=10e6*U(.95, 1.05), Gb=1/(2e9*U(.99, 1.01)), Gl=1/(2e9*U(.99, 1.01)),
             strike=U(80, 95), Ip=np.zeros(N), lamp=np.ones(N, bool))
    p['out'] = p['strike']*U(.6, .72)
    for k, v in o.items():
        p[k] = np.broadcast_to(v(rg, N) if callable(v) else v, (N,)).copy()
    return p

def matrices(p, rod_open=None, clip_open=None):
    "exact step matrices for states Vs, Vn, wb, wl and inputs u, um, Ip"
    N = len(p['V0']); M = np.empty((N, 7, 7))
    ro = np.zeros(N, bool) if rod_open is None else rod_open
    co = np.zeros(N, bool) if clip_open is None else clip_open
    for n in range(N):
        A = np.zeros((7, 7)); gc = 0 if co[n] else 1/p['Rc'][n]; gr = 0 if ro[n] else 1/p['Rr'][n]
        # i_rod = gr*(Vn + um - wb + u)
        ir = np.array([0, gr, -gr, 0, gr, gr, 0]); ic = np.array([gc, -gc, 0, 0, 0, 0, 0])
        gP = 1/p['RP'][n]
        A[0] = -ic/p['Cs'][n]; A[0, 6] += 1/p['Cs'][n]
        A[1] = (ic-ir)/p['Cn'][n]
        A[2] = (ir - np.array([0, 0, p['Gb'][n]+gP, -gP, 0, 0, 0]))/p['Cp'][n]
        A[3] = np.array([0, 0, gP, -gP-p['Gl'][n], 0, 0, 0])/p['CL'][n]
        M[n] = expm(A*DT)
    return M

class OU:
    def __init__(s, rg, rms, tau, N):
        s.a = np.exp(-DT/tau); s.b = rms*np.sqrt(1-s.a**2); s.x = rms*rg.standard_normal(N); s.rg = rg
    def __call__(s):
        s.x = s.a*s.x + s.b*s.rg.standard_normal(len(s.x)); return s.x

# ---------------------------------------------------------------- detector
TAUS = np.append(np.geomspace(0.10, 3.0, 40), 1e6)      # the last one is a plain leak: it never decays
class Detector:
    """One per circuit. Every draw has its own window. A window is two pulses; at its end the record is fitted to
    a + s t + b exp(-t/tau) + c1 P1 + c2 P2 + (jumps that are not ours), tau taken from a grid.
    P = response of a resistor and capacitor in series to the step. A plain leak fits best with endless tau and fails on charge.
    The first pattern is short. After a failed check the same draw uses the second, slower one (for a drifted path)."""
    def __init__(s, N, emf, patterns, cmin=150e-12, cmax=650e-12):
        s.N, s.emf, s.cmin, s.cmax = N, emf, cmin, cmax
        s.pat = []
        for on1, on2, length in patterns:
            L = int(round(length/DT)); t = np.arange(L)*DT
            edges = [(on1[0], 1, 0), (on1[1], -1, 0), (on2[0], 1, 1), (on2[1], -1, 1)]
            u = np.zeros(L)
            for a, b in (on1, on2): u[(t >= a-1e-9) & (t < b-1e-9)] = emf
            good = np.ones(L, bool)
            for te, sg, k in edges: good &= ~((t >= te-1e-9) & (t < te+BLANK))
            P = np.zeros((len(TAUS), L, 2))
            for j, tau in enumerate(TAUS):
                for te, sg, k in edges:
                    m = t >= te-1e-9; P[j, m, k] += sg*np.exp(-(t[m]-te)/tau)
            own = np.zeros(L, bool)
            for te, sg, k in edges: own |= (t >= te-0.015) & (t < te+BLANK)
            s.pat.append(dict(own=own, L=L, t=t, edges=edges, u=u, good=good, P=P, sq=(u > 0).astype(float)))
        s.Ls = np.array([p['L'] for p in s.pat]); s.U = np.zeros((len(s.pat), s.Ls.max()))
        for m, p in enumerate(s.pat): s.U[m, :p['L']] = p['u']
        s.buf = np.zeros((N, s.Ls.max())); s.k = np.full(N, -1)        # -1: not in a window
        s.mode = np.zeros(N, int)
        s.was_foreign = np.zeros(N, bool)
        s.fl = np.zeros((N, s.Ls.max()), bool)      # the lamp box's own flash pickup, where fitted

    def drive(s):
        return np.where(s.k >= 0, s.U[s.mode, np.clip(s.k, 0, s.U.shape[1]-1)], 0.0)

    def fit(s, y, mode, fl=None):
        "y in amperes, one record. returns dict of the best tau"
        p = s.pat[mode]; L, t = p['L'], p['t']; g = p['good'].copy(); y = y[:L]
        d = np.diff(y)
        # single-sample spikes (lander potential steps): replace by neighbours
        spk = np.where((d[:-1]*d[1:] < 0) & (np.minimum(np.abs(d[:-1]), np.abs(d[1:])) > 1.5e-9))[0]+1
        g[spk] = False
        y = y.copy(); y[spk] = (y[spk-1]+y[np.minimum(spk+1, L-1)])/2; d = np.diff(y)
        # steps that are not ours (a lamp flash, the other box pulsing): a difference that stands out from its neighbours
        w = np.lib.stride_tricks.sliding_window_view(np.pad(d, 3, mode='edge'), 7)
        ex = d - np.median(w, 1)
        J = [i for i in np.where(np.abs(ex) > 1.8e-9)[0]+1 if not p['own'][i] and i not in spk]
        jumps = []
        for i in J:
            if not jumps or i-jumps[-1] > 8: jumps.append(i)
        jumps = jumps[:12]
        F = [] if fl is None else list(np.where(fl[:L])[0])
        jumps = [i for i in jumps if all(abs(i-f) > 6 for f in F)]
        s.foreign = len(jumps) > 0             # a step that is neither our own nor a lamp flash: someone else is driving
        jumps = jumps + F
        for i in jumps: g[max(i-2, 0):i+7] = False
        yy = y[g]/1e-9
        base = np.stack([np.ones(L), t-0.5], 1)
        best = None; rss_leak = None
        for j, tau in enumerate(TAUS):
            cols = [base, np.exp(-t/tau)[:, None], p['P'][j]]
            for i in jumps:
                lag = t - t[i]; cols.append(np.where(lag >= 0, np.exp(-np.maximum(lag, 0)/tau), 0)[:, None])
            X = np.concatenate(cols, 1)[g]
            co = np.linalg.lstsq(X, yy, rcond=None)[0]
            r = np.sqrt(np.mean((X@co-yy)**2))
            if best is None or r < best[0]: best = (r, tau, co, jumps)
            if tau > 1e5: rss_leak = r
        lost = bool(np.any(d[~p['own'][1:]] < -25e-9))             # the current fell away in one step: a break
        return best + (rss_leak, lost)

    def judge(s, y, mode, fl=None):
        r, tau, co, jumps, r_leak, lost = s.fit(y, mode, fl)
        # it must decay: a plain leak (endless tau) has to fit clearly worse, and tau must be one a suit can give
        if lost or tau > TAU_MAX or r_leak < LEAK_RATIO*r: return False
        c1, c2 = co[3]*1e-9, co[4]*1e-9
        c = (c1+c2)/2
        lo, hi = s.emf/7.5e9, s.emf/1.7e9                      # path 1.7 to 7.5 gigaohm
        if not (lo < c1 < hi and lo < c2 < hi): return False
        if abs(c1-c2) > 0.3*c: return False
        C = tau*c/s.emf                                         # charge taken per volt
        if not (s.cmin <= C <= s.cmax): return False
        if r > max(1.0, 0.12*c/1e-9): return False
        return True

    def step(s, i, allow, restart_ok, flash=None):
        """i: measured current this sample. allow: draws where a window may start now. restart_ok(i): sample acceptable inside a window.
        Returns mask of draws whose check passed at this sample."""
        done = np.zeros(s.N, bool)
        start = (s.k < 0) & allow
        s.k[start] = 0
        run = s.k >= 0
        s.buf[run, s.k[run]] = i[run]
        s.fl[run, s.k[run]] = False if flash is None else flash[run]
        over = run & ~restart_ok
        s.k[over] = -1; run &= ~over
        s.k[run] += 1
        for n in np.where(run & (s.k >= s.Ls[s.mode]))[0]:
            s.foreign = False
            done[n] = s.judge(s.buf[n], s.mode[n], s.fl[n]); s.k[n] = -1
            s.was_foreign[n] = s.foreign
            if not done[n]: s.mode[n] = len(s.pat)-1
        return done

def heard(y, u_other=40.0, cmin=150e-12, cmax=650e-12, final=None):
    """The meter listening: judge a record of its own current while the OTHER box does the pulsing. It does not know the
    other's timing. Steps are found in the record, each given its own size; falls can only be the other source switching off,
    so they set the size c; C = tau c / 40 V. Needs two falls and a rise of that size."""
    big = np.where(np.abs(y) > 230e-9)[0]                  # only what came after the drain's fast part
    if len(big): y = y[big[-1]+1:]
    if len(y) < 80: return False
    y = y.copy(); d = np.diff(y)
    spk = np.where((d[:-1]*d[1:] < 0) & (np.minimum(np.abs(d[:-1]), np.abs(d[1:])) > 1.5e-9))[0]+1
    y[spk] = (y[spk-1]+y[np.minimum(spk+1, len(y)-1)])/2; d = np.diff(y)
    w = np.lib.stride_tricks.sliding_window_view(np.pad(d, 3, mode='edge'), 7); ex = d - np.median(w, 1)
    steps = []
    for i in np.where(np.abs(ex) > 3e-9)[0]+1:
        if not steps or i-steps[-1] > 12: steps.append(int(i))
    steps = steps[-12:]
    sg = np.array([np.sign(ex[i-1]) for i in steps])
    if (sg < 0).sum() < 2 or (sg > 0).sum() < 1: return False
    L = len(y); t = np.arange(L)*DT; g = np.ones(L, bool)
    for i in steps: g[max(i-2, 0):i+int(BLANK/DT)] = False
    yy = y[g]/1e-9; base = np.stack([np.ones(L), t-t.mean()], 1); best = None
    for tau in TAUS:
        S = np.stack([np.where(t >= t[i]-1e-9, np.exp(-np.maximum(t-t[i], 0)/tau), 0) for i in steps], 1)
        X = np.concatenate([base, np.exp(-t/tau)[:, None], S], 1)[g]
        co = np.linalg.lstsq(X, yy, rcond=None)[0]; r = np.sqrt(np.mean((X@co-yy)**2))
        if best is None or r < best[0]: best = (r, tau, co[3:])
        if tau > 1e5: r_leak = r
    r, tau, a = best
    off = -a[sg < 0]; c = np.median(off)
    if not 40/7.5 < c < 40/1.7: return False                                   # nA: path 1.7 to 7.5 gigaohm
    if (np.abs(off-c) < 0.3*c).sum() < 2 or (np.abs(a[sg > 0]-c) < 0.3*c).sum() < 1: return False   # a flash can sit on a rise
    C = tau*c*1e-9/u_other
    return bool(cmin <= C <= cmax and tau <= TAU_MAX and r_leak >= LEAK_RATIO*r and r <= max(1.0, 0.12*c))

def rate(k, n):
    if k == 0: return f"0/{n} (under {3/n*100:.2f}%)"
    p = k/n; h = 1.96*np.sqrt(p*(1-p)/n + 1/n**2)
    return f"{k}/{n} ({p*100:.2f}%, 95% {max(p-h,0)*100:.2f} to {min(p+h,1)*100:.2f})"
