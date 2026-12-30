"""Solver 2 (cup_rebuild.py) extended: reuses its kernel, graded(), static(), edge_avg(), pec_edges(), nodes().
New geometry class and run wrapper; kernel copy edited for the spark law, a switching tip and an energy tally.
usage: jolt_solver2.py h_mm lined(0/1) arm(0/1) spark tip(fixed|switch) [r_ch_mm] [after_ns]
spark: tau_ns (exponential fall), snap (one step), or law:point:3e6:2 / law:flat:3e6:2 (published spark law:
cathode shape, plasma speed in cm/s, gap in mm; the current then follows the voltage left across the gap).
GAP = modeled gap in mm (4). WAND = wand ahead of the grip in m (0.7), DEPTH = rim to pad in m (0.42), POSTL = pad face to lander in mm (188). HAND=1 adds a gloved hand on the grip and records what lands on it."""
import sys, math, json, ctypes, os, subprocess, tempfile, time
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np, cup_rebuild as cr
from cup_rebuild import EPS0, MU0, C0, V0
E_=lambda k,d: float(os.getenv(k,d))
TL=E_("TIPLEN",10)*1e-3
A = 0.008; RB = 0.35; HB = 1.9; CR = 0.060325; WA = E_('WAND',.7); L = 1.1 + WA + E_('POSTL',188)*1e-3

# ---- kernel copy with edits
src = cr.C_SRC
def sub(a, b):
    global src
    assert src.count(a) == 1, a
    src = src.replace(a, b)
sub("#include <stdlib.h>", "#include <stdlib.h>\n#include <string.h>")
sub("double bin_dt, int nb, double *acc, double *Isp, double *cnt, double *raw)",
    "double bin_dt, int nb, double *acc, double *Isp, double *cnt, double *raw,\n"
    " const double *vz, const double *vr, const double *vh, const double *sz, const double *sr,\n"
    " const double *esz, const double *esr, const double *epz, const double *epr, const double *am, double *W, double *Ezo, double *Ero, double law, int law_flat)")
sub("double Rsp = 1.0 + (1e5-1.0)*fall;", """double Rsp = rod_rpm*fall;   /* rod_rpm carries R0 */
        if (law > 0) {      /* published spark law, x = share of the gap filled by plasma, U = voltage left across the gap */
            double U = 0, x = law*t; for (int m = 0; m < ns; m++) if (skind[m] == 0 && six[m] < nz) U += (sE0[m]+old[m])/idz[six[m]];
            U = fabs(U); if (U < 1) U = 1;
            if (law_flat) { if (x > 1) x = 1; Rsp = 1/(44e-6*sqrt(U)*x*x); }
            else { if (x > .99) x = .99; Rsp = (1-x)/(37e-6*sqrt(U)*x); } }
        if (Rsp < 1) Rsp = 1;""")
sub("double Rfl = flash_mode == 0 ? flash_r*(1+1e5*fall) : flash_r + rod_rpm*(fall < 1 ? fall : 1);",
    "double trr = tau*log(rod_rpm); double Rfl = tt < trr ? rod_rpm*exp(-tt/trr*log(rod_rpm/flash_r)) : flash_r;")
sub("for (long n = 0; n < nsteps; n++) {", "double wj = 0, wsp = 0, wtip = 0;\n    double *Ho = malloc(sizeof(double)*(size_t)nr*nz);\n    for (long n = 0; n < nsteps; n++) {\n        if (n % 4 == 0) memcpy(Ho, H, sizeof(double)*(size_t)nr*nz);")
sub("if (skind[m] == 0) isp += sg*(sE0[m]+nw)*sw[m];",
    "if (skind[m] == 0) isp += sg*(sE0[m]+nw)*sw[m];\n"
    "            { double et = sE0[m]+nw; long q = sarr[m] ? ix : ix; double pw_ = sg*et*et*(sarr[m] ? vr[q] : vz[q])*dt;\n"
    "              if (skind[m] == 0) wsp += pw_; else wtip += pw_; }")
sub("Isp[j] += isp; cnt[j] += 1; raw[n] = isp;",
    """Isp[j] += isp; cnt[j] += 1; raw[n] = isp;
        if (n % 4 == 0) { double s = 0;
          for (long q = 0; q < (long)(nr+1)*nz; q++) s += sz[q]*Ez[q]*(Ez[q]+esz[q])*vz[q];
          for (long q = 0; q < (long)nr*(nz+1); q++) s += sr[q]*Er[q]*(Er[q]+esr[q])*vr[q];
          for (long q = 0; q < (long)nr*nz; q++) { double hm = 0.5*(H[q]+Ho[q]); s += 2*am[q]/dt*MU0_*hm*hm*vh[q]; }
          wj += 4*s*dt; }""")
sub("free(Ez); free(Er); free(H); free(old);",
    """{ double we = 0, wm = 0;
      for (long q = 0; q < (long)(nr+1)*nz; q++) { double e = Ez[q]+esz[q]; we += 0.5*epz[q]*e*e*vz[q]; }
      for (long q = 0; q < (long)nr*(nz+1); q++) { double e = Er[q]+esr[q]; we += 0.5*epr[q]*e*e*vr[q]; }
      for (long q = 0; q < (long)nr*nz; q++) wm += 0.5*MU0_*H[q]*H[q]*vh[q];
      W[0] = wj; W[1] = wsp; W[2] = wtip; W[3] = we; W[4] = wm; }
    memcpy(Ezo, Ez, sizeof(double)*(size_t)(nr+1)*nz); memcpy(Ero, Er, sizeof(double)*(size_t)nr*(nz+1));
    free(Ez); free(Er); free(H); free(old); free(Ho);""")
src = "#define MU0_ 1.25663706212e-6\n" + src   # the energy tally runs every 4th step to save time; it only checks the run and does not touch the fields

def kernel():
    d = tempfile.mkdtemp(prefix="k_"); c = d + "/k.c"; open(c, "w").write(src)
    subprocess.check_call(["clang", "-O3", "-ffast-math", "-shared", "-fPIC", c, "-o", d + "/k.so"])
    return ctypes.CDLL(d + "/k.so").fdtd

class G:
    static, edge_avg, pec_edges, nodes = cr.Geo.static, cr.Geo.edge_avg, cr.Geo.pec_edges, cr.Geo.nodes
    def __init__(s, h, d, lined, arm, tip, bare=False, lin_sig=E_('FOAMSIG', 0.2)):   # foam conductivity, S/m
        sc = {0.5: 1.0, 0.35: 0.8, 0.25: 0.65, 0.18: 0.55, 0.125: 0.45}[round(h * 1e3, 3)]
        zt = d + HB; z1 = zt + .37; z2 = zt + 1.1; c = z2 + WA; e = c - E_('GAP',4)*1e-3; Z = zt + L
        zm = c - E_('DEPTH',.42); zl = zm + E_('FOAM0',.09)
        s.zb0, s.zt, s.e, s.c, s.Z, s.zm = d, zt, e, c, Z, zm
        def hr(x):
            near = np.minimum(h + 0.2 * sc * np.maximum(0, x - 0.010), 0.004 * sc)
            out = np.minimum(0.004 * sc + 0.1 * np.maximum(0, x - 0.08), 0.05 * sc)
            out = np.minimum(out, 0.008 * sc + 0.1 * np.abs(x - RB))
            return np.minimum(np.where(x < 0.08, near, out), E_('OUTMAX', 1e3) * 1e-3)   # OUTMAX = largest cell, mm
        off, th = E_('FOAMOFF', 0) * 1e-3, E_('FOAMTH', 19.1) * 1e-3      # foam held off the cup wall, foam thickness, mm
        rb = ([CR - off, CR - off - th] if (off, th) != (0, .0191) else []) + [0, A] + ([.019] if E_('HAND',0) else []) + [.03, .05, CR - .0191, CR, CR + .004, RB, 1.8+E_("WX",0), 3.0+E_("WX",0)]
        fine = [(e, h, .15), (c, h, .15), (e - TL, h, .15), (z2, 2 * h, .15), (z1, 2 * h, .15), (zt, 2 * h, .15),
                (zm, .002 * sc, .08), (zl, .002 * sc, .08), (Z, .004 * sc, .08), (d, .006 * sc, .1), (0, .008 * sc, .1), (zt + 1.0, 2 * h, .15)]
        def hz(x):
            v = np.full_like(x, .03 * sc)
            v = np.where((x > zt) & (x < Z), .006 * sc, v)
            for z0, h0, g in fine: v = np.minimum(v, h0 + g * np.abs(x - z0))
            return np.minimum(v, E_('OUTMAX', 1e3) * 1e-3)
        zbk = [0, d, zt, z1, z2, e - TL, e, c, zm, zl, zt + 1.0, Z] + ([zt + .97, zt + 1.08] if E_('HAND',0) else [])
        s.r = cr.graded(rb, hr); zbk=sorted(zbk+([c+max(E_('POSTN',0),E_('PADM',0))*1e-3] if max(E_('POSTN',0),E_('PADM',0)) else [])); s.z = cr.graded(zbk, hz)
        r, z = s.r, s.z
        s.nr, s.nz = len(r) - 1, len(z) - 1; s.dr, s.dz = np.diff(r), np.diff(z)
        s.rc = .5 * (r[1:] + r[:-1]); s.zmid = .5 * (z[1:] + z[:-1])
        s.dzd = np.zeros(s.nz + 1); s.dzd[1:-1] = .5 * (s.dz[1:] + s.dz[:-1]); s.dzd[0], s.dzd[-1] = .5 * s.dz[0], .5 * s.dz[-1]
        s.ro = np.concatenate([s.rc, [r[-1]]]); s.ri = np.concatenate([[0], s.rc]); s.area = math.pi * (s.ro ** 2 - s.ri ** 2)
        R, Zc = np.meshgrid(s.rc, s.zmid, indexing="ij")
        span = lambda a, b: (Zc > a) & (Zc < b)
        ax = R < A
        s.body = (R < RB) & span(d, zt)
        eps = np.full(R.shape, EPS0); sig = np.zeros(R.shape)
        metal = s.body.copy(); hot = np.zeros(R.shape, bool); gnd = np.zeros(R.shape, bool)
        if not bare:
            def res(a, b, ohm, er):
                m = ax & span(a, b); eps[m] = er * EPS0; sig[m] = (b - a) / (ohm * math.pi * A * A); return m
            hot |= res(zt, z1, .6e9, E_("CLIPER",4))
            lead = ax & span(z1, z2); hot |= lead
            if E_('LEADR',0): eps[lead] = 4*EPS0; sig[lead] = 1/(E_('LEADR',0)*math.pi*A*A)
            else: metal |= lead
            hot |= res(z2, e - TL, 1.2e9 * (e - TL - z2) / (e - z2), E_('RODER',10))
            tm = res(e - TL, e, E_('TIPOHM',1e6), E_('TIPER',4)); hot |= tm
            if tip == "switch": sig[tm] = 0
            gnd |= res(c, Z, .6e9, E_('POSTER',10))
            pn=E_('POSTN',0)*1e-3
            if pn: gnd |= res(c, c+pn, 1e6, E_('POSTNER',1.7)); res(c+pn, Z, .6e9, E_('POSTER',10))
            if E_('PADM',0): pm = ax & span(c, c+E_('PADM',0)*1e-3); sig[pm] = 20.
            metal |= (R > CR) & (R < CR + .004) & span(zm, Z)
            if arm:
                am_ = (R > .03) & (R < .05) & span(zt, zt + 1.0); metal |= am_; hot |= am_
                if E_('HAND',0): hm = (R > .019) & (R < .05) & span(zt + .97, zt + 1.08); metal |= hm; hot |= hm; eps[hm] = EPS0; sig[hm] = 0   # gloved hand, 110 mm wide, closed on the 38 mm grip
            if lined:
                lm = (R > CR - off - th) & (R < CR - off) & span(zl, Z); eps[lm] = E_('FOAMER', 1.55) * EPS0; sig[lm] = lin_sig; gnd |= lm
        s.metal, s.rod, s.lining = metal, hot, gnd
        xs = np.clip((R - 1.8-E_("WX",0)) / 1.2, 0, 1); s.sponge = 0.03 * xs ** 3
        s.epsc, s.sigc = eps, sig + s.sponge

def find_d():
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "d200.txt")
    if os.path.exists(f): return float(open(f).read())
    def C(d):
        g = G(0.5e-3, d, False, False, "fixed", bare=True); g.static(); return g.q_body / V0
    from scipy.optimize import brentq
    for x in (.008, .02, .05, .1, .2): print("d", x, "C_pF", C(x) * 1e12, file=sys.stderr)
    b = brentq(lambda d: C(d) - 200e-12, .006, .3, xtol=1e-4); fb = C(b) - 200e-12
    open(f, "w").write(repr(float(b))); print("d", b, "C_pF", (fb + 200e-12) * 1e12); return float(b)

def run(h, lined, arm, spark, tip, r_ch=0.5e-3, after=25e-9):
    t0 = time.time()
    d = find_d(); s = G(h, d, lined, arm, tip)
    Esz, Esr = s.static()
    r, z, nr, nz = s.r, s.z, s.nr, s.nz
    epsz, epsr = s.edge_avg(s.epsc); sigz, sigr = s.edge_avg(s.sigc)
    pz, pr = s.pec_edges(s.metal); pr[:, 0] = pr[:, -1] = True; pz[-1, :] = True
    law, flat = 0.0, 0
    if spark.startswith("law"):
        _, shape, v, gap = spark.split(":"); law = float(v) * 1e-2 / (float(gap) * 1e-3); flat = int(shape == "flat")   # law = plasma speed / gap, 1/s
    R0, tau = (1.0, 1e-9) if law else (E_("SNAPR0",1e5), 1e-9) if spark == "snap" else (1e11, float(spark) * 1e-9)
    dt = 0.97 / (C0 * math.sqrt(1 / s.dr.min() ** 2 + 1 / s.dz.min() ** 2))
    t_end = tau * math.log(R0) + after; nsteps = int(t_end / dt) + 1
    kzt = int(np.argmin(abs(z - s.zt))); k0 = int(np.argmin(abs(z - s.zb0)))
    ke = int(np.argmin(abs(z - s.e))); kc = int(np.argmin(abs(z - s.c)))
    ia = int(np.argmin(abs(r - A))); iR = int(np.argmin(abs(r - RB)))
    idz = np.arange((nr + 1) * nz).reshape(nr + 1, nz)
    six, coef, kind = [], [], []
    def add(rad, ka, kb, length, k):
        frac = np.clip((rad ** 2 - s.ri ** 2) / (s.ro ** 2 - s.ri ** 2), 0, 1); ii = np.nonzero(frac > 0)[0]; ks = np.arange(ka, kb)
        six.append(idz[np.ix_(ii, ks)].ravel()); coef.append(np.repeat(frac[ii][:, None], len(ks), 1).ravel() * length / (math.pi * rad ** 2)); kind.append(np.full(len(ii) * len(ks), k))
    add(r_ch, ke, kc, s.c - s.e, 0)
    if tip == "switch": add(A, int(np.argmin(abs(z - (s.e - TL)))), ke, .01, 1)
    six = np.concatenate(six).astype(np.int64); coef = np.concatenate(coef); kind = np.concatenate(kind).astype(np.int32)
    sarr = np.zeros(len(six), np.int32)
    cz_e = epsz / dt; cr_e = epsr / dt
    az = np.where(pz, 0, cz_e / (cz_e + sigz)); bz = np.where(pz, 0, 1 / (cz_e + sigz))
    ar = np.where(pr, 0, cr_e / (cr_e + sigr)); br = np.where(pr, 0, 1 / (cr_e + sigr))
    am = s.sponge * dt / (2 * EPS0); ha = (1 - am) / (1 + am); hb = dt / MU0 / (1 + am)
    sE0 = Esz.ravel()[six]; sedt = cz_e.ravel()[six]; ss0 = sigz.ravel()[six]
    swt = s.area[six // nz] / (kc - ke)
    kg = int(np.argmin(abs(z - (s.e + E_('GAP',4)*.25e-3))))
    pix = [(ia, kzt), (iR, k0), (ia, kg)]
    if E_('HAND',0):   # loops just inside the palm at the back and front of the hand, and just outside the hand at its back
        ip, io = int(np.argmin(abs(r - .019))) - 1, int(np.argmin(abs(r - .05))); kb, kf = int(np.argmin(abs(z - (s.zt + .97)))) - 1, int(np.argmin(abs(z - (s.zt + 1.08))))
        pix += [(ip, kb), (ip, kf), (io, kb), (int(np.argmin(abs(r - .03))) - 1, kb)]
    pw = 2 * math.pi * s.rc[[i for i, _ in pix]]; pix = np.array([i * nz + k for i, k in pix], np.int64)
    bin_dt = 0.01e-9; nb = int(t_end / bin_dt) + 1
    acc = np.zeros((nb, len(pix))); Isp = np.zeros(nb); cnt = np.zeros(nb); Raw = np.zeros(nsteps); W = np.zeros(5)
    Ezo = np.zeros((nr + 1, nz)); Ero = np.zeros((nr, nz + 1))
    vz = s.area[:, None] * s.dz[None, :]; vr = (2 * math.pi * s.rc * s.dr)[:, None] * s.dzd[None, :]; vh = (2 * math.pi * s.rc * s.dr)[:, None] * s.dz[None, :]
    keep = []
    def P(x, ty=float):
        x = np.ascontiguousarray(x, dtype=ty); keep.append(x); return x.ctypes.data_as(ctypes.c_void_p)
    def O(x): return x.ctypes.data_as(ctypes.c_void_p)
    D, I, Lg = ctypes.c_double, ctypes.c_int, ctypes.c_long
    kernel()(I(nr), I(nz), Lg(nsteps), D(dt), D(tau), D(0.0),
        *[P(x) for x in (az, bz, ar, br, ha, hb, 1 / s.dr, 1 / s.dz, s.rc, 2 * math.pi / s.area, np.concatenate([[0], 1 / s.dzd[1:-1], [0]]))],
        I(len(six)), P(six, np.int64), P(sarr, np.int32), P(kind, np.int32), P(coef), P(sE0), P(sedt), P(ss0), P(swt),
        I(0), D(1e6), D(R0), I(len(pix)), P(pix, np.int64), P(pw), D(bin_dt), I(nb), O(acc), O(Isp), O(cnt), O(Raw),
        P(vz), P(vr), P(vh), P(sigz), P(sigr), P(Esz), P(Esr), P(epsz), P(epsr), P(am), O(W), O(Ezo), O(Ero), D(law), I(flat))
    Qint = dt * (acc[:, 1] - acc[:, 0]).sum(); good = cnt > 0; acc = acc[good] / cnt[good, None]; Isp = Isp[good] / cnt[good]
    if os.getenv("SAVE"): np.savez(os.getenv("SAVE"), t=np.arange(len(acc))*bin_dt, lead=acc[:,0], out=acc[:,1]-acc[:,0], gap=acc[:,2], isp=Isp, **(dict(palm=acc[:,3]-acc[:,4], hand=acc[:,5]-acc[:,6]) if E_('HAND',0) else {}))
    lead = acc[:, 0]; outs = acc[:, 1] - acc[:, 0]
    def pk(x, w):
        n = int(round(w / bin_dt)); c = np.cumsum(np.concatenate([np.zeros(n), x])); m = (c[n:] - c[:-n]) / n
        i = int(np.argmax(abs(m))); return float(abs(m[i])), float(i * bin_dt)
    o = dict(tag=os.getenv("TAG",""), h=h * 1e3, lined=lined, arm=arm, spark=spark, tip=tip, r_ch=r_ch * 1e3, after=after * 1e9)
    for w, t in ((.3e-9, "03"), (1e-9, "1")):
        for nm, x in (("lead", lead), ("out", outs)):
            v, tm = pk(x, w); o[nm + t] = 1e3 * v; o[nm + t + "_t"] = round((tm - tau * math.log(R0)) * 1e9, 2)
    if E_('HAND',0):
        for w, t in ((.3e-9, '03'), (1e-9, '1')): o['palm' + t] = 1e3 * pk(acc[:, 3] - acc[:, 4], w)[0]; o['hand' + t] = 1e3 * pk(acc[:, 5] - acc[:, 6], w)[0]
    o["spark_pk_A"] = float(np.abs(Raw).max())
    W0 = float(.5 * np.sum(epsz * Esz ** 2 * vz) + .5 * np.sum(epsr * Esr ** 2 * vr))
    o.update(W0=W0, W_bulk=W[0], W_spark=W[1], W_tip=W[2], We=W[3], Wm=W[4], balance=float((W.sum() - W0) / (W0 - W[3])))
    # charge check: change of flux through top plus side surface against time integral of (side loop - lead loop)
    if not arm:
        dQ = EPS0 * (np.sum(Ezo[ia + 1:iR + 1, kzt] * s.area[ia + 1:iR + 1]) + np.sum(Ero[iR, k0 + 1:kzt + 1] * 2 * math.pi * s.rc[iR] * s.dzd[k0 + 1:kzt + 1]))
        o["dQ_flux_nC"] = 1e9 * float(dQ); o["dQ_int_nC"] = 1e9 * float(Qint); o["Q_peak_nC"] = 1e9 * float(np.abs(np.cumsum(outs)).max() * bin_dt)
    o["cells"] = nr * nz; o["steps"] = nsteps; o["wall"] = round(time.time() - t0, 1)
    return o

if __name__ == "__main__":
    a = sys.argv[1:]
    o = run(float(a[0]) * 1e-3, int(a[1]), int(a[2]), a[3], a[4], float(a[5]) * 1e-3 if len(a) > 5 else 0.5e-3, float(a[6]) * 1e-9 if len(a) > 6 else 25e-9)
    print(json.dumps(o), flush=True)
