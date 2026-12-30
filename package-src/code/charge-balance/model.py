"""Current-voltage model for a suit in the DSNE lunar surface plasma. Calculated only.
Potentials are relative to the local plasma. Currents are positive when they add positive charge to the body.
V = suit potential minus lander potential."""
import os, sys, numpy as np
from scipy.optimize import brentq
from math import gamma
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../circuit'))
from drain_split import sim   # the entry's circuit model, read only
e, me, mp, eps0 = 1.602e-19, 9.109e-31, 1.6726e-27, 8.854e-12

# DSNE SLS-SPEC-159 Rev I, Table 3.4.3-1, page 263 (read from the source PDF)
# ne (m-3), Te (eV), ion flow (km/s, 0 = not listed), ni, Ti (eV)
def rows(*v): return dict(zip(('mean', '95%', '99.7%', 'max'), v))
DSNE = {
 'lobes':       rows((2.0e5,48,170,2.0e5,290),(1.5e5,160,440,1.5e5,1000),(8.0e4,440,540,1.0e5,1700),(6.2e4,980,650,8.9e4,3400)),
 'sheet':       rows((2.2e5,150,110,2.0e5,780),(1.1e5,440,360,1.2e5,2000),(6.9e4,970,591,9.1e4,3100),(5.0e4,3700,1100,6.9e4,4800)),
 'sheath-day':  rows((9.5e6,18,350,8.0e6,94),(9.4e6,28,510,7.5e6,220),(1.3e5,180,640,1.3e5,1100),(7.6e4,1400,930,9.9e4,3000)),
 'sheath-wake': rows((1.9e5,50,0,1.9e5,330),(5.0e4,97,0,6.9e4,880),(4.3e4,520,0,5.0e4,2000),(4.3e4,840,0,5.0e4,3600)),
 'sw-day':      rows((6.0e6,11,420,6.0e6,7),(1.5e7,17,610,1.6e7,20),(4.4e7,28,620,4.3e7,40),(6.6e7,126,730,7.0e7,121)),
 'sw-term':     rows((6.0e5,11,420,6.0e5,7),(1.5e6,17,610,1.6e6,20),(4.4e6,28,620,4.3e6,40),(6.6e6,126,730,7.0e6,121)),
 'sw-wake':     rows((7.3e4,60,0,8.1e4,320),(3.4e4,110,0,4.4e4,820),(4.6e4,220,0,5.7e4,1500),(2.3e4,430,0,3.6e4,2300)),
}
DAY = ('lobes', 'sheet', 'sheath-day', 'sw-day')      # rows with a photoelectron population listed
NPE, TPE = 1.0e8, 2.2                                  # near-surface photoelectrons, DSNE pages 261 and 263
DM, EM = 1.5, 500.0                                    # lunar regolith secondary yield, DSNE page 264 (assumed for suit fabric)
R_FLOOR_PATH = 3.4e9
CS = 200e-12

def jth(n, T, m=me): return e*n*np.sqrt(T*e/(2*np.pi*m))

def see_yield(Te):
    """Flux-averaged secondary yield, Sternglass form (assumed form), Maxwellian arrivals."""
    E = np.linspace(1e-3, 30*Te, 4000); w = E*np.exp(-E/Te)
    d = 7.4*DM*(E/EM)*np.exp(-2*np.sqrt(E/EM))
    return float(np.sum(w*d)/np.sum(w))
_see = {}

def currents(phi, row, A, see=False, oml=True, depl=1.0, sunlit=False, jph=0.0, kappa=False, aproj=None):
    ne, Te, v, ni, Ti = row
    # ambient electrons
    j0 = jth(ne*depl, Te)*A
    if kappa:
        k = 3.5; j0 *= np.sqrt(k-1.5)*gamma(k-1)/gamma(k-0.5)
    if phi <= 0:
        fe = (1 + (-phi)/((3.5-1.5)*Te))**(1-3.5) if kappa else np.exp(phi/Te)
    else:
        fe = 1 + phi/Te if oml else 1.0
    d = 0.0
    if see:
        if Te not in _see: _see[Te] = see_yield(Te)
        d = _see[Te]*(np.exp(-phi/3.0) if phi > 0 else 1.0)
    Ie = j0*fe*(1-d)
    # ions: thermal flux on all of A, ram flux on A/4
    vi = v*1e3
    jt = jth(ni*depl, Ti, mp)*A; jr = e*ni*depl*vi*A/4
    Ii0 = np.hypot(jt, jr); Ed = 0.5*mp*vi*vi/e + Ti
    if phi < 0: Ii = Ii0*(1 + (-phi)/Ed) if oml else Ii0
    else:       Ii = Ii0*max(0.0, 1 - phi/Ed)
    I = Ii - Ie
    if sunlit:
        jp = jth(NPE, TPE)*A
        I -= jp*(np.exp(phi/TPE) if phi <= 0 else (1 + phi/TPE if oml else 1.0))
    if jph:
        ap = A/4 if aproj is None else aproj     # sunlit projected area of a sphere of surface A
        I += jph*ap*(1.0 if phi <= 0 else np.exp(-phi/TPE)*(1 + phi/TPE))
    return I

# settled suit voltage against a constant collected current, from the entry's own circuit model
_I = np.array([0,10,28,50,70,105,137,155,190,200,250,320,500,800,1200,2000])*1e-9
_V = np.array([0.0 if i == 0 else abs(sim(T=60., Ip=i)['end']) for i in _I])
def F(I):
    """|V| held against a collected electron current I (A)."""
    if I <= 0: return I*R_FLOOR_PATH
    if I > _I[-1]: return _V[-1] + (I-_I[-1])*2.4e9
    return float(np.interp(I, _I, _V))

def floor(row, A, phiL, **kw):
    """Settled V (negative = suit below lander) with the wand seated."""
    g = lambda V: V + F(-currents(phiL+V, row, A, **kw))
    hi = 2000.0
    while g(hi) < 0: hi *= 4
    lo = -2000.0
    while g(lo) > 0: lo *= 4
    return brentq(g, lo, hi, xtol=1e-3)

def floating(row, A=2.0, **kw):
    g = lambda p: currents(p, row, A, **kw)
    lo, hi = -10.0, 10.0
    while g(lo) < 0 and lo > -1e6: lo *= 2
    while g(hi) > 0 and hi < 1e5: hi *= 2
    return brentq(g, lo, hi, xtol=1e-3)

def const_current(row, A=2.0):
    """The entry's method: thermal electrons minus ions at zero potential, times A."""
    ne, Te, v, ni, Ti = row
    return jth(ne, Te)*A - np.hypot(jth(ni, Ti, mp), e*ni*v*1e3/4)*A
