#!/usr/bin/env python3
"""Independent rebuild of the shielded-cup question.

Axisymmetric (r, z) FDTD (Ez, Er, Hphi) on a graded grid, plus a waveguide mode
solver, an RC ladder for the slow drain, and static field solves for arcing.

Geometry assumption: body cylinder stands g above a floor plane, the rod leaves
the body top on the common axis, the contact is the floor of an inverted cup that
hangs from a grounded plane (lander). Outer radius ends in an absorbing sponge.

The transient is solved as a scattered field: E = E_static + E_t, E_t(0) = 0, and
every time-varying conductance sees (E_static + E_t).

Usage: cup_rebuild.py {main|sens|extra|reconcile|modes|drain|fields|probe} [--out DIR] [--procs N]
Needs numpy, scipy and clang. main/sens/extra take roughly 10-25 min each on 10 cores.
"""
import argparse, ctypes, json, math, os, subprocess, sys, tempfile, time
from multiprocessing import Pool
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.special import jv, yv

EPS0 = 8.8541878128e-12
MU0 = 4e-7 * math.pi
C0 = 1 / math.sqrt(EPS0 * MU0)

V0 = -110e3
BODY_R, BODY_H, BODY_GAP = 0.35, 1.9, 0.044
ROD_A, ROD_L, ROD_R, ROD_EPS = 0.008, 1.0, 4e9, 4.0
GAP = 0.004
CUP_A, CUP_D, CUP_WALL = 0.08, 0.32, 0.003
ROD_SIG = 1.0 / (ROD_R / ROD_L * math.pi * ROD_A ** 2)

DEFAULT = dict(
    cup="none",          # none | plain | lined
    tau=1e-9,
    flash=False,         # front 5 cm surface flashover
    flash_len=0.05,
    flash_r=50.0,        # ohm/m final
    flash_start="scaled",  # scaled: 50*(1+1e5 e^-t/tau); rod: 50+(rod R')e^-t/tau
    lining_sig=0.1,
    lining_eps=1.0,
    h=1.0e-3,            # finest cell
    scale=1.0,           # multiplies every other cell-size limit
    Rs=1.6, Rmax=2.6,    # sponge
    onset="smooth",      # literal: R jumps on at 100k; smooth: same exponential begun 12 tau earlier
    spark=True,
    r_ch=0.5e-3,
    cap=False,           # metal-capped end face
    lid=False,           # null test: metal lid across the cup mouth
    support="plane",     # plane | post
    tip_k=1.0,           # conductivity multiplier on last 1 cm
    insert=None,         # tip depth inside cup; None = full (tip 4 mm off floor)
    arc="tip",           # tip | mouth
    gap_cm=BODY_GAP,
    t_end=None,
    cup_d=CUP_D,
)


# ---------------------------------------------------------------- grid
def graded(breaks, hfun):
    """Nodes hitting every breakpoint, spacing following hfun(x)."""
    breaks = sorted(set(round(b, 6) for b in breaks))
    nodes = [breaks[0]]
    for a, b in zip(breaks[:-1], breaks[1:]):
        xs = np.linspace(a, b, 2001)
        inv = 1.0 / hfun(xs)
        cum = np.concatenate([[0], np.cumsum(0.5 * (inv[1:] + inv[:-1]) * np.diff(xs))])
        n = max(1, int(math.ceil(cum[-1] - 1e-6)))
        nodes.extend(np.interp(np.linspace(0, cum[-1], n + 1)[1:], cum, xs))
    return np.array(nodes)


class Geo:
    def __init__(s, p):
        s.p = p
        h, sc = p["h"], p["scale"]
        g = p["gap_cm"]
        zb0, zb1 = g, g + BODY_H
        zt = zb1 + ROD_L
        if p["insert"] is None:
            zc = zt + GAP
        else:
            zc = zt - p["insert"] + p["cup_d"]
        zm = zc - p["cup_d"]
        ztop = zc + (1.0 if p["support"] == "post" else 0.0)
        s.zb0, s.zb1, s.zt, s.zc, s.zm, s.ztop = zb0, zb1, zt, zc, zm, ztop
        A, t = CUP_A, CUP_WALL
        s.lin_in = 0.6 * A

        def hr(x):
            lim = np.minimum(h + 0.2 * sc * np.maximum(0, x - 0.010), 0.004 * sc)
            out = np.minimum(0.004 * sc + 0.15 * np.maximum(0, x - 0.09), 0.04 * sc)
            return np.where(x < 0.09, lim, out)

        rb = [0, ROD_A, s.lin_in, A, A + t, BODY_R, p["Rs"], p["Rmax"]]
        if p["support"] == "post":
            rb.append(0.02)
        s.r = graded(rb, hr)

        fine = [(zt, h, 0.15), (zc, h, 0.15), (zm, 0.004 * sc, 0.08),
                (zb1, 0.005 * sc, 0.08), (zb0, 0.006 * sc, 0.1), (0.0, 0.008 * sc, 0.1)]

        def hz(x):
            v = np.full_like(x, 0.03 * sc)
            for z0, h0, gr in fine:
                v = np.minimum(v, h0 + gr * np.abs(x - z0))
            v = np.where((x > zm) & (x < zc), np.minimum(v, 0.006 * sc), v)
            v = np.where(x > zb1, np.minimum(v, 0.015 * sc), v)
            return v

        zbk = [0, zb0, zb1, zt - 0.05, zt - 0.01, zt, zc, zm, ztop]
        if p["support"] == "post":
            zbk.append(zc + t)
        if p["arc"] == "mouth":
            zbk += [zm - 0.025, zm + 0.025]
        zbk = [z for z in zbk if 0 <= z <= ztop + 1e-9]
        s.z = graded(zbk, hz)

        r, z = s.r, s.z
        s.nr, s.nz = len(r) - 1, len(z) - 1
        s.dr, s.dz = np.diff(r), np.diff(z)
        s.rc = 0.5 * (r[1:] + r[:-1])
        s.zmid = 0.5 * (z[1:] + z[:-1])
        s.dzd = np.zeros(s.nz + 1)
        s.dzd[1:-1] = 0.5 * (s.dz[1:] + s.dz[:-1])
        s.dzd[0], s.dzd[-1] = 0.5 * s.dz[0], 0.5 * s.dz[-1]
        ro = np.concatenate([s.rc, [r[-1]]])
        ri = np.concatenate([[0], s.rc])
        s.ro, s.ri = ro, ri
        s.area = math.pi * (ro ** 2 - ri ** 2)  # dual annulus of node i

        R, Z = np.meshgrid(s.rc, s.zmid, indexing="ij")
        body = (R < BODY_R) & (Z > zb0) & (Z < zb1)
        rod = (R < ROD_A) & (Z > zb1) & (Z < zt)
        metal = body.copy()
        lining = np.zeros_like(body)
        if p["cup"] != "none" and p["arc"] != "nocup":
            metal |= (R > A) & (R < A + t) & (Z > zm) & (Z < zc)
            if p["cup"] == "lined":
                lining = (R > s.lin_in) & (R < A) & (Z > zm) & (Z < zc)
        if p["support"] == "post":
            metal |= (R < A + t) & (Z > zc) & (Z < zc + t)
            metal |= (R < 0.02) & (Z > zc)
        s.body, s.rod, s.metal, s.lining = body, rod, metal, lining

        eps = np.full(R.shape, EPS0)
        sig = np.zeros(R.shape)
        eps[rod] = ROD_EPS * EPS0
        sig[rod] = ROD_SIG
        tip = rod & (Z > zt - 0.01)
        sig[tip] = ROD_SIG * p["tip_k"]
        eps[lining] = p["lining_eps"] * EPS0
        sig[lining] = p["lining_sig"]
        xs = np.clip((R - p["Rs"]) / (p["Rmax"] - p["Rs"]), 0, 1)
        s.sponge = 0.03 * xs ** 3
        sig = sig + s.sponge
        s.epsc, s.sigc = eps, sig

    def edge_avg(s, q):
        """Area-weighted cell quantity onto Ez edges (nr+1, nz) and Er edges (nr, nz+1)."""
        nr, nz = s.nr, s.nz
        ain = math.pi * (s.r ** 2 - s.ri ** 2)
        aout = math.pi * (s.ro ** 2 - s.r ** 2)
        qz = np.zeros((nr + 1, nz))
        qz[1:, :] += ain[1:, None] * q
        qz[:-1, :] += aout[:-1, None] * q
        qz /= s.area[:, None]
        qr = np.zeros((nr, nz + 1))
        qr[:, 1:] += 0.5 * s.dz * q
        qr[:, :-1] += 0.5 * s.dz * q
        qr /= s.dzd[None, :]
        return qz, qr

    def pec_edges(s, mask):
        nr, nz = s.nr, s.nz
        z = np.zeros((nr + 1, nz), bool)
        z[1:, :] |= mask
        z[:-1, :] |= mask
        rr = np.zeros((nr, nz + 1), bool)
        rr[:, 1:] |= mask
        rr[:, :-1] |= mask
        return z, rr

    def nodes(s, mask):
        n = np.zeros((s.nr + 1, s.nz + 1), bool)
        for di in (0, 1):
            for dk in (0, 1):
                n[di:di + s.nr, dk:dk + s.nz] |= mask
        return n

    def static(s):
        """Electrostatic potential; body and rod at V0, everything else grounded."""
        nr, nz = s.nr, s.nz
        epsz, epsr = s.edge_avg(s.epsc)
        hot = s.nodes(s.body | s.rod)
        gnd = s.nodes((s.metal & ~s.body) | s.lining)
        gnd[:, 0] = gnd[:, -1] = True
        gnd[-1, :] = True
        fixed = hot | gnd
        val = np.where(hot, V0, 0.0).ravel()
        idx = np.arange((nr + 1) * (nz + 1)).reshape(nr + 1, nz + 1)
        gz = (epsz * s.area[:, None] / s.dz[None, :]).ravel()
        az, bz = idx[:, :-1].ravel(), idx[:, 1:].ravel()
        gr = (epsr * (2 * math.pi * s.rc)[:, None] * s.dzd[None, :] / s.dr[:, None]).ravel()
        ar, br = idx[:-1, :].ravel(), idx[1:, :].ravel()
        a = np.concatenate([az, ar]); b = np.concatenate([bz, br])
        gg = np.concatenate([gz, gr])
        n = idx.size
        L = sp.coo_matrix((np.concatenate([gg, gg, -gg, -gg]),
                           (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))),
                          shape=(n, n)).tocsr()
        fx = fixed.ravel(); fr = ~fx
        phi = val.copy()
        phi[fr] = spl.spsolve(L[fr][:, fr].tocsc(), -(L[fr][:, fx] @ val[fx]))
        q = L @ phi
        s.phi = phi.reshape(nr + 1, nz + 1)
        bn = s.nodes(s.body).ravel()
        rn = hot.ravel() & ~bn
        s.q_body, s.q_rod = q[bn].sum(), q[rn].sum()
        Ez = -(s.phi[:, 1:] - s.phi[:, :-1]) / s.dz[None, :]
        Er = -(s.phi[1:, :] - s.phi[:-1, :]) / s.dr[:, None]
        return Ez, Er


# ---------------------------------------------------------------- C kernel
C_SRC = r"""
#include <math.h>
#include <stdlib.h>
/* one full run; arrays are C order: Ez[(nr+1)*nz], Er[nr*(nz+1)], H[nr*nz] */
void fdtd(int nr, int nz, long nsteps, double dt, double tau, double t_shift,
    const double *az, const double *bz, const double *ar, const double *br,
    const double *ha, const double *hb, const double *idr, const double *idz,
    const double *rc, const double *wz, const double *idzd,
    int ns, const long *six, const int *sarr, const int *skind, const double *scoef,
    const double *sE0, const double *sedt, const double *ss0, const double *sw,
    int flash_mode, double flash_r, double rod_rpm,
    int np, const long *pix, const double *pw,
    double bin_dt, int nb, double *acc, double *Isp, double *cnt, double *raw)
{
    double *Ez = calloc((size_t)(nr+1)*nz, sizeof(double));
    double *Er = calloc((size_t)nr*(nz+1), sizeof(double));
    double *H  = calloc((size_t)nr*nz, sizeof(double));
    double *old = malloc(sizeof(double)*(ns+1));
#if defined(__aarch64__)
    __builtin_arm_wsr64("fpcr", __builtin_arm_rsr64("fpcr") | (1ULL << 24)); /* flush denormals */
#endif
    for (long n = 0; n < nsteps; n++) {
        double t = (n+1)*dt;
        for (int i = 0; i < nr; i++) {
            double *restrict h = H + (size_t)i*nz;
            const double *restrict e0 = Ez + (size_t)i*nz, *restrict e1 = e0 + nz;
            const double *restrict er = Er + (size_t)i*(nz+1);
            const double *restrict a = ha + (size_t)i*nz, *restrict b = hb + (size_t)i*nz;
            double d = idr[i];
            for (int k = 0; k < nz; k++)
                h[k] = h[k]*a[k] + b[k]*((e1[k]-e0[k])*d - (er[k+1]-er[k])*idz[k]);
        }
        for (int m = 0; m < ns; m++) old[m] = sarr[m] ? Er[six[m]] : Ez[six[m]];
        for (int i = 0; i < nr; i++) {      /* Ez; i = nr stays zero (PEC) */
            double *restrict e = Ez + (size_t)i*nz;
            const double *restrict a = az + (size_t)i*nz, *restrict b = bz + (size_t)i*nz;
            const double *restrict h = H + (size_t)i*nz;
            double w = wz[i], ro = rc[i];
            if (i == 0) {
                for (int k = 0; k < nz; k++) e[k] = a[k]*e[k] + b[k]*(ro*h[k])*w;
            } else {
                const double *restrict hm = h - nz; double ri = rc[i-1];
                for (int k = 0; k < nz; k++) e[k] = a[k]*e[k] + b[k]*(ro*h[k]-ri*hm[k])*w;
            }
        }
        for (int i = 0; i < nr; i++) {
            double *restrict e = Er + (size_t)i*(nz+1);
            const double *restrict a = ar + (size_t)i*(nz+1), *restrict b = br + (size_t)i*(nz+1);
            const double *restrict h = H + (size_t)i*nz;
            for (int k = 1; k < nz; k++) e[k] = a[k]*e[k] - b[k]*(h[k]-h[k-1])*idzd[k];
        }
        double tt = t - t_shift, fall = exp(-tt/tau);
        double Rsp = 1.0 + (1e5-1.0)*fall;
        double Rfl = flash_mode == 0 ? flash_r*(1+1e5*fall) : flash_r + rod_rpm*(fall < 1 ? fall : 1);
        double isp = 0;
        for (int m = 0; m < ns; m++) {
            long ix = six[m];
            double sg = scoef[m] / (skind[m] == 0 ? Rsp : Rfl);
            double curl;
            if (sarr[m] == 0) {
                long i = ix / nz, k = ix % nz;
                curl = (i == 0) ? rc[0]*H[k]*wz[0]
                                : (rc[i]*H[i*nz+k] - rc[i-1]*H[(i-1)*nz+k])*wz[i];
            } else {
                long i = ix / (nz+1), k = ix % (nz+1);
                curl = -(H[i*nz+k] - H[i*nz+k-1])*idzd[k];
            }
            double nw = (sedt[m]*old[m] + curl - sg*sE0[m]) / (sedt[m] + ss0[m] + sg);
            if (sarr[m] == 0) Ez[ix] = nw; else Er[ix] = nw;
            if (skind[m] == 0) isp += sg*(sE0[m]+nw)*sw[m];
        }
        int j = (int)(t/bin_dt); if (j > nb-1) j = nb-1;
        double *row = acc + (size_t)j*np;
        for (int q = 0; q < np; q++) row[q] += pw[q]*H[pix[q]];
        Isp[j] += isp; cnt[j] += 1; raw[n] = isp;
    }
    free(Ez); free(Er); free(H); free(old);
}
"""

def kernel():
    d = tempfile.mkdtemp(prefix="cup_kernel_")   # private folder, built fresh each time
    c, so = os.path.join(d, "k.c"), os.path.join(d, "k.so")
    open(c, "w").write(C_SRC)
    subprocess.check_call(["clang", "-O3", "-ffast-math", "-shared", "-fPIC", c, "-o", so])
    return ctypes.CDLL(so).fdtd


# ---------------------------------------------------------------- transient
def run(cfg):
    p = dict(DEFAULT); p.update(cfg)
    t0wall = time.time()
    tau = p["tau"]
    s = Geo(p)
    Esz, Esr = s.static()
    r, z, nr, nz = s.r, s.z, s.nr, s.nz
    epsz, epsr = s.edge_avg(s.epsc)
    sigz, sigr = s.edge_avg(s.sigc)
    mz = s.metal.copy()
    pz, pr = s.pec_edges(mz)
    if p["lid"]:
        k = int(np.argmin(abs(z - s.zm)))
        pr[r[1:] <= CUP_A + 1e-9, k] = True
    pr[:, 0] = pr[:, -1] = True
    pz[-1, :] = True

    dt = 0.97 / (C0 * math.sqrt(1 / s.dr.min() ** 2 + 1 / s.dz.min() ** 2))
    t_shift = 12 * tau if p["onset"] == "smooth" else 0.0
    t_end = p["t_end"] or ((60e-9 if tau <= 2e-9 else 20 * tau) + t_shift)
    nsteps = int(t_end / dt) + 1

    # spark edges
    kz0 = int(np.argmin(abs(z - s.zt)))
    kzc = int(np.argmin(abs(z - s.zc)))
    ia = int(np.argmin(abs(r - ROD_A)))
    sw = []  # (array 'z'/'r', flat indices, shape coefficient, kind)
    idz = np.arange((nr + 1) * nz).reshape(nr + 1, nz)
    idr = np.arange(nr * (nz + 1)).reshape(nr, nz + 1)
    if p["spark"] and p["arc"] == "tip":
        frac = np.clip((p["r_ch"] ** 2 - s.ri ** 2) / (s.ro ** 2 - s.ri ** 2), 0, 1)
        ii = np.nonzero(frac > 0)[0]
        ks = np.arange(kz0, kzc)
        coef = np.repeat(frac[ii][:, None], len(ks), 1) * (s.zc - s.zt) / (math.pi * p["r_ch"] ** 2)
        sw.append(("z", idz[np.ix_(ii, ks)].ravel(), coef.ravel(), "spark"))
    if p["spark"] and p["arc"] == "mouth":
        km = int(np.argmin(abs(z - s.zm)))
        ic = int(np.argmin(abs(r - CUP_A)))
        ii = np.arange(ia, ic)
        coef = math.log(CUP_A / ROD_A) / (2 * math.pi * s.dzd[km] * s.rc[ii])
        sw.append(("r", idr[ii, km], coef, "spark"))
    if p["flash"]:
        if p["arc"] == "tip":
            lo, hi = s.zt - p["flash_len"], s.zt
        else:
            lo, hi = s.zm - p["flash_len"] / 2, s.zm + p["flash_len"] / 2
        ks = np.nonzero((s.zmid > lo) & (s.zmid < hi))[0]
        sw.append(("z", idz[ia, ks], np.full(len(ks), 1.0 / s.area[ia]), "flash"))
        if p["arc"] == "tip":
            # end face sheet, sheet resistance = R' * circumference
            coef = np.full(ia, 1.0 / (2 * math.pi * ROD_A * s.dzd[kz0]))
            sw.append(("r", idr[:ia, kz0], coef, "flash"))
    if p["cap"]:
        pr[:ia, kz0] = True

    cz_e = epsz / dt; cr_e = epsr / dt
    den_z = cz_e + sigz; den_r = cr_e + sigr
    az = np.where(pz, 0, cz_e / den_z); bz = np.where(pz, 0, 1 / den_z)
    ar = np.where(pr, 0, cr_e / den_r); br = np.where(pr, 0, 1 / den_r)

    # magnetic-loss match in the sponge
    am = s.sponge * dt / (2 * EPS0)
    ha = (1 - am) / (1 + am); hb = dt / MU0 / (1 + am)

    # switched edges
    six, sarr, skind, scoef, sE0, sedt, ss0, swt = [], [], [], [], [], [], [], []
    for arr, ix, coef, kind in sw:
        isr = 0 if arr == "z" else 1
        pec = (pz if arr == "z" else pr).ravel()[ix]
        ix, coef = ix[~pec], coef[~pec]
        six.append(ix); scoef.append(coef)
        sarr.append(np.full(len(ix), isr)); skind.append(np.full(len(ix), 0 if kind == "spark" else 1))
        sE0.append((Esz if arr == "z" else Esr).ravel()[ix])
        sedt.append((cz_e if arr == "z" else cr_e).ravel()[ix])
        ss0.append((sigz if arr == "z" else sigr).ravel()[ix])
        if arr == "z":
            swt.append(s.area[ix // nz] / (kzc - kz0))
        else:
            swt.append(2 * math.pi * s.rc[ix // (nz + 1)] * s.dzd[ix % (nz + 1)] / max(1, len(ix)))
    def cat(x, ty=float):
        return np.ascontiguousarray(np.concatenate(x) if x else np.zeros(0), dtype=ty)
    six = cat(six, np.int64); sarr = cat(sarr, np.int32); skind = cat(skind, np.int32)
    scoef, sE0, sedt, ss0, swt = map(cat, (scoef, sE0, sedt, ss0, swt))

    # probes
    kb = int(np.argmin(abs(z - s.zb1)))        # first H cell above top face
    kg = int(np.argmin(abs(z - s.zb0))) - 1    # H cell below bottom face
    iR = int(np.argmin(abs(r - BODY_R)))       # first H cell outside side
    itop = np.arange(ia, iR)                   # H radii on top face
    kside = np.arange(kg + 1, kb)
    ibot = np.arange(0, iR)
    two_pi_r = 2 * math.pi * s.rc
    ntop, nside, nbot = len(itop), len(kside), len(ibot)
    pix = np.concatenate([itop * nz + kb, iR * nz + kside, ibot * nz + kg]).astype(np.int64)
    pw = np.concatenate([two_pi_r[itop], np.full(nside, two_pi_r[iR]), two_pi_r[ibot]]).astype(float)

    bin_dt = 0.05e-9
    nb = int(t_end / bin_dt) + 1
    acc = np.zeros((nb, len(pix))); Isp = np.zeros(nb); cnt = np.zeros(nb)
    Raw = np.zeros(nsteps)

    def P_(x):
        x = np.ascontiguousarray(x)
        keep.append(x)
        return x.ctypes.data_as(ctypes.c_void_p)
    keep = []
    f = kernel()
    D, I, L = ctypes.c_double, ctypes.c_int, ctypes.c_long
    f(I(nr), I(nz), L(nsteps), D(dt), D(tau), D(t_shift),
      *[P_(np.array(x, float)) for x in (az, bz, ar, br, ha, hb, 1 / s.dr, 1 / s.dz, s.rc,
                                          2 * math.pi / s.area, np.concatenate([[0], 1 / s.dzd[1:-1], [0]]))],
      I(len(six)), P_(six), P_(sarr), P_(skind), P_(scoef), P_(sE0), P_(sedt), P_(ss0), P_(swt),
      I(0 if p["flash_start"] == "scaled" else 1), D(p["flash_r"]), D(ROD_R / ROD_L),
      I(len(pix)), P_(pix), P_(pw), D(bin_dt), I(nb),
      acc.ctypes.data_as(ctypes.c_void_p), Isp.ctypes.data_as(ctypes.c_void_p),
      cnt.ctypes.data_as(ctypes.c_void_p), Raw.ctypes.data_as(ctypes.c_void_p))

    good = cnt > 0
    acc = acc[good] / cnt[good, None]
    Isp = Isp[good] / cnt[good]

    def pk(x, w):
        n = max(1, int(round(w / bin_dt)))
        c = np.cumsum(np.concatenate([np.zeros((n,) + x.shape[1:]), x,
                                      np.zeros((n,) + x.shape[1:])]), 0)
        m = (c[n:] - c[:-n]) / n
        # only windows that lie inside the run (zero before t=0 is physical)
        m = m[:len(x)]
        return np.abs(m).max(0)

    out = dict(cfg=p, dt=dt, cells=nr * nz, steps=nsteps,
               C_body=float(s.q_body / V0), C_rod=float(s.q_rod / V0))
    for w, tag in ((1e-9, "1ns"), (10e-9, "10ns")):
        prof = pk(acc, w)
        out["bond_" + tag] = float(prof[0])
        out["surf_" + tag] = float(prof.max())
        jm = int(prof.argmax())
        if jm < ntop:
            out["surf_at_" + tag] = "top r=%.3f" % r[itop[jm]]
        elif jm < ntop + nside:
            out["surf_at_" + tag] = "side z=%.3f" % s.zmid[kside[jm - ntop]]
        else:
            out["surf_at_" + tag] = "bottom r=%.3f" % r[ibot[jm - ntop - nside]]
        out["topface_" + tag] = float(pk(acc[:, ntop - 1:ntop] - acc[:, 0:1], w)[0])
        out["spark_" + tag] = float(pk(Isp[:, None], w)[0])
        # net current onto top face plus side (the flux metric of note 14)
        out["faces_" + tag] = float(pk(acc[:, ntop:ntop + 1] - acc[:, 0:1], w)[0])
    late = np.arange(len(acc)) * bin_dt > 100e-9
    if late.any():
        out["surf_late_1ns"] = float(np.abs(acc[late]).max())
        out["bond_late"] = float(np.abs(acc[late, 0]).max())
        out["spark_late"] = float(np.abs(Isp[late]).max())
    out["spark_peak_raw"] = float(np.abs(Raw).max())
    out["spark_charge"] = float(np.sum(Raw) * dt)
    if len(Raw) > 10 and np.abs(Raw).max() > 0:
        N = 1 << int(math.ceil(math.log2(len(Raw) * 8)))
        dI = np.diff(Raw, prepend=0.0, append=0.0)  # spectrum of dI/dt and of I
        f = np.fft.rfftfreq(N, dt)
        P = np.abs(np.fft.rfft(Raw * np.concatenate([np.ones(len(Raw) - len(Raw) // 5),
                   0.5 * (1 + np.cos(np.linspace(0, math.pi, len(Raw) // 5)))]), N)) ** 2
        for fc, tg in ((1.098e9, "frac_above_1.1GHz"), (1.434e9, "frac_above_1.43GHz")):
            out[tg] = float(P[f > fc].sum() / P.sum())
    out["wall_s"] = round(time.time() - t0wall, 1)
    out["name"] = cfg.get("name", "")
    if cfg.get("save"):
        np.savez_compressed(cfg["save"], bond=acc[:, 0], side=acc, spark=Isp, bin_dt=bin_dt)
    return out


def run_many(cfgs, outpath, procs=8):
    res = []
    with Pool(procs) as pool:
        for o in pool.imap_unordered(run, cfgs):
            res.append(o)
            print(f"{o['name']:38s} bond {o['bond_1ns']:.3e}/{o['bond_10ns']:.3e} "
                  f"surf {o['surf_1ns']:.3e}/{o['surf_10ns']:.3e} spark {o['spark_1ns']:.3e} "
                  f"C {o['C_body']*1e12:.1f}pF cells {o['cells']} {o['wall_s']}s", flush=True)
            json.dump(res, open(outpath, "w"), indent=1)
    return res


GEOMS = (("none", 0.1), ("plain", 0.1), ("lined", 0.05), ("lined", 0.1), ("lined", 0.2))


def cases_main():
    """Matrix: geometry x spark time constant x flashover, for each numerical variant."""
    out = []
    variants = {"base": {}, "literal": {"onset": "literal"},
                "fine": {"h": 0.5e-3, "scale": 0.6}, "vfine": {"h": 0.25e-3, "scale": 0.4}}
    for v, kw in variants.items():
        for tau in (1e-9, 10e-9):
            for fl in (False, True):
                for cup, sig in GEOMS:
                    if v in ("fine", "vfine") and sig != 0.1:
                        continue
                    if v == "vfine" and tau > 2e-9:
                        continue   # 0.6 M steps each; convergence shown by base/fine
                    name = (f"{v}|tau{tau*1e9:.0f}|{'flash' if fl else 'noflash'}|{cup}"
                            + (f"{sig}" if cup == "lined" else ""))
                    out.append(dict(name=name, tau=tau, flash=fl, cup=cup, lining_sig=sig, **kw))
    return out


def cases_sens():
    out = []

    def add(name, **kw):
        out.append(dict(name=name, **kw))

    for tau in (1e-9, 10e-9):
        T = f"tau{tau*1e9:.0f}"
        for cup in ("none", "plain", "lined"):
            for fl in (False, True):
                F = "flash" if fl else "noflash"
                add(f"bigdom|{T}|{F}|{cup}", tau=tau, flash=fl, cup=cup, Rs=3.0, Rmax=4.5)
                add(f"post|{T}|{F}|{cup}", tau=tau, flash=fl, cup=cup, support="post")
                add(f"tip100|{T}|{F}|{cup}", tau=tau, flash=fl, cup=cup, tip_k=100.0)
            add(f"capped|{T}|{cup}", tau=tau, cup=cup, cap=True)
        add(f"null_nospark|{T}", tau=tau, cup="plain", spark=False)
        add(f"null_lid|{T}", tau=tau, cup="plain", flash=True, lid=True)
        add(f"rodstart|{T}|plain", tau=tau, cup="plain", flash=True, flash_start="rod")
        add(f"liningeps4|{T}", tau=tau, cup="lined", flash=True, lining_eps=4.0)
        for cup in ("none", "plain", "lined"):
            add(f"fulllen|{T}|{cup}", tau=tau, cup=cup, flash=True, flash_len=1.0)
        for cup in ("plain", "lined"):
            add(f"mouth|{T}|flash|{cup}", tau=tau, cup=cup, flash=True, arc="mouth", insert=0.05)
            add(f"mouth|{T}|noflash|{cup}", tau=tau, cup=cup, arc="mouth", insert=0.05)
        for d in (8, 16, 24):
            add(f"depth{d}|{T}", tau=tau, flash=True, cup="plain", cup_d=d / 100)
    for tau, T in ((0.3e-9, "tau0.3"), (0.1e-9, "tau0.1"), (0.03e-9, "tau0.03")):
        for cup in ("none", "plain", "lined"):
            add(f"faster|{T}|{cup}", tau=tau, flash=True, cup=cup)
            add(f"fasterfine|{T}|{cup}", tau=tau, flash=True, cup=cup, h=0.25e-3, scale=0.4)
    return out


# ---------------------------------------------------------------- waveguide modes
def tm0_residual(beta, f, sig_l, eps_l=1.0):
    """Ez at the metal wall for TM0n: rod / vacuum / lining layers, exp(-j beta z)."""
    w = 2 * math.pi * f
    k0 = w / C0
    layers = [(ROD_A, ROD_EPS - 1j * ROD_SIG / (w * EPS0))]
    if sig_l is None:
        layers.append((CUP_A, 1.0))
    else:
        layers.append((0.6 * CUP_A, 1.0))
        layers.append((CUP_A, eps_l - 1j * sig_l / (w * EPS0)))
    E = D = None
    r0 = 0.0
    for r1, er in layers:
        kc = np.sqrt(complex(k0 ** 2 * er - beta ** 2))
        if abs(kc) < 1e-6:
            kc = 1e-6 + 0j
        if E is None:
            E, D = jv(0, kc * r1), -er / kc * jv(1, kc * r1)
        else:
            x0, x1 = kc * r0, kc * r1
            q = er / kc
            # solve [J0 Y0; -qJ1 -qY1] [A B] = [E D] at r0
            det = -q * (jv(0, x0) * yv(1, x0) - yv(0, x0) * jv(1, x0))
            A = (E * (-q * yv(1, x0)) - yv(0, x0) * D) / det
            B = (jv(0, x0) * D + q * jv(1, x0) * E) / det
            E = A * jv(0, x1) + B * yv(0, x1)
            D = -q * (A * jv(1, x1) + B * yv(1, x1))
        r0 = r1
    return E


def secant(fun, x0, x1, n=60):
    f0, f1 = fun(x0), fun(x1)
    for _ in range(n):
        if f1 == f0 or not np.isfinite(f1):
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0, x1, f1 = x1, f1, x2, fun(x2)
        if abs(x1 - x0) < 1e-10 * (1 + abs(x1)):
            break
    return x1


def tm_beta(f, sig_l, eps_l=1.0):
    """Least attenuated TM0 root, from a spread of starting guesses."""
    k0 = 2 * math.pi * f / C0
    roots = []
    for rad in (CUP_A, 0.85 * CUP_A, 0.7 * CUP_A, 0.6 * CUP_A, 1.1 * CUP_A):
        g = np.sqrt(complex(k0 ** 2 - (2.405 / rad) ** 2))
        g = complex(abs(g.real), -abs(g.imag))
        for off in (0.3 - 0.3j, 1 - 5j):
            b = secant(lambda q: tm0_residual(q, f, sig_l, eps_l), g + off, g + off * 1.3 + 0.2)
            v = tm0_residual(b, f, sig_l, eps_l)
            if np.isfinite(b) and np.isfinite(v) and abs(v) < 1e-7:
                # TM0 roots come in +/- pairs; keep the decaying member
                if b.imag > 0 or (abs(b.imag) < 1e-9 and b.real < 0):
                    b = -b
                roots.append(complex(b))
    return min(roots, key=lambda b: abs(b.imag)) if roots else complex("nan")


def modes():
    out = {}
    out["TM01_empty_GHz"] = 2.404826 * C0 / (2 * math.pi * CUP_A) / 1e9
    out["TE11_empty_GHz"] = 1.841184 * C0 / (2 * math.pi * CUP_A) / 1e9
    fc = secant(lambda f: tm0_residual(0j, f, None).real, 1.3e9, 1.4e9)
    out["TM01_with_rod_GHz"] = float(np.real(fc)) / 1e9
    depth = 0.30
    rows = []
    for f in (16e6, 50e6, 160e6, 500e6, 1.0e9, 1.6e9, 2.0e9, 3.0e9):
        row = dict(f_MHz=f / 1e6)
        for tag, sl, el in (("plain", None, 1), ("lined0.05", 0.05, 1), ("lined0.1", 0.1, 1),
                            ("lined0.2", 0.2, 1), ("lined0.1_eps4", 0.1, 4)):
            b = tm_beta(f, sl, el)
            alpha = abs(b.imag)
            row[tag] = dict(alpha_per_m=round(float(alpha), 2),
                            dB_over_30cm=round(float(8.686 * alpha * depth), 1))
        rows.append(row)
    out["rows"] = rows
    return out


# ---------------------------------------------------------------- slow drain
def drain(C_body, C_rod):
    """RC ladder: body capacitor, rod as series resistors with shunt C, contact resistor."""
    from scipy.linalg import eigh_tridiagonal
    rho = ROD_R / ROD_L * math.pi * ROD_A ** 2
    out = dict(rho_ohm_m=rho, sigma=1 / rho, relax_s=ROD_EPS * EPS0 * rho,
               rod_rc_s=ROD_R * C_rod, C_body=C_body, C_rod=C_rod, ln1100=math.log(1100))
    cases = [("ideal", None, 1.0)]
    for a, tag in ((10e-6, "radius10um"), (100e-6, "radius100um"),
                   (5e-6, "diam10um"), (50e-6, "diam100um")):
        cases.append((tag, a, 1.0))
        cases.append((tag + "_tip100", a, 100.0))
    N = 500
    res = []
    for tag, a, k in cases:
        Rs = np.full(N, ROD_R / N)
        Rs[-N // 100:] /= k
        Rc = 0.0 if a is None else rho / k / (4 * a)
        C = np.full(N + 1, C_rod / N)
        C[0] = C_body + C_rod / (2 * N)
        C[N] = C_rod / (2 * N)
        g = 1 / Rs
        d = np.zeros(N + 1)
        d[:-1] += g; d[1:] += g
        d[N] += 1 / max(Rc, ROD_R / N * 1e-2)
        si = 1 / np.sqrt(C)
        lam, V = eigh_tridiagonal(d * si ** 2, -g * si[:-1] * si[1:])
        coef = V.T @ (np.sqrt(C) * np.ones(N + 1))

        def vbody(t):
            return 110e3 * si[0] * float(V[0] @ (np.exp(-lam * t) * coef))
        lo, hi = 0.0, 1.0
        while vbody(hi) > 100 and hi < 1e5:
            hi *= 2
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if vbody(mid) > 100 else (lo, mid)
        R_rod = Rs.sum()
        res.append(dict(case=tag, spot_radius_um=None if a is None else a * 1e6, tip_k=k,
                        R_contact_GOhm=Rc / 1e9, R_total_GOhm=(R_rod + Rc) / 1e9,
                        t_100V_ladder_s=hi,
                        t_100V_lumped_s=(R_rod + Rc) * (C_body + C_rod) * math.log(1100),
                        V_frac_on_spot=Rc / (Rc + R_rod),
                        P_spot_W=(110e3 / (Rc + R_rod)) ** 2 * Rc))
    out["cases"] = res
    return out


# ---------------------------------------------------------------- static fields
def eccentric(a, b, d, V=110e3):
    """Max surface field on the inner cylinder (radius a) offset d inside radius b."""
    if d < 1e-9:
        return V / (a * math.log(b / a))
    cap = math.acosh((a * a + b * b - d * d) / (2 * a * b))
    xa = (b * b - a * a - d * d) / (2 * d)     # inner centre to the radical axis
    c = math.sqrt(xa * xa - a * a)
    return V / cap * c / (a * (xa - a))


def fields():
    out = dict(coax=[], eccentric=[], rim=[])
    for tag, b in (("plain", CUP_A), ("lined", 0.6 * CUP_A)):
        out["coax"].append(dict(cup=tag, wall_radius=b, E_rod_MVm=110e3 / (ROD_A * math.log(b / ROD_A)) / 1e6,
                                gap_cm=(b - ROD_A) * 100))
        for d in (0, 0.02, 0.03, 0.035, 0.04, 0.05, 0.06, 0.065, 0.07):
            if d + ROD_A < b - 1e-4:
                out["eccentric"].append(dict(cup=tag, offset_cm=d * 100, gap_cm=(b - d - ROD_A) * 100,
                                             E_rod_max_MVm=eccentric(ROD_A, b, d) / 1e6))
    for tag in ("plain", "lined"):
        for depth in (-0.05, 0.0, 0.02, 0.05, 0.10, 0.20, 0.316):
            for h in (1e-3, 0.5e-3):
                p = dict(DEFAULT)
                p.update(cup=tag, insert=depth, h=h, scale=0.5 if h == 1e-3 else 0.3, arc="mouth")
                g = Geo(p)
                Ez, Er = g.static()
                R_z, Z_z = np.meshgrid(g.r, g.zmid, indexing="ij")
                R_r, Z_r = np.meshgrid(g.rc, g.z, indexing="ij")

                def peak(r0, r1, z0, z1):
                    a = np.abs(Ez)[(R_z >= r0) & (R_z <= r1) & (Z_z >= z0) & (Z_z <= z1)]
                    b = np.abs(Er)[(R_r >= r0) & (R_r <= r1) & (Z_r >= z0) & (Z_r <= z1)]
                    return float(max(a.max(initial=0), b.max(initial=0)))
                zm = g.zm
                inner = 0.6 * CUP_A if tag == "lined" else CUP_A
                out["rim"].append(dict(
                    cup=tag, tip_depth_cm=depth * 100, h_mm=h * 1e3,
                    E_rim_MVm=peak(inner - 0.006, CUP_A + 0.008, zm - 0.006, zm + 0.006) / 1e6,
                    E_rod_at_mouth_MVm=peak(ROD_A - 1e-6, ROD_A + 2 * h, zm - 0.004, zm + 0.004) / 1e6,
                    E_tip_MVm=peak(0, ROD_A + 0.004, g.zt - 0.004, g.zt + 0.004) / 1e6,
                    C_total_pF=float((g.q_body + g.q_rod) / V0 * 1e12)))
    return out


def cases_extra():
    """Literal-onset convergence, metal-liner control, long window for the soft tip."""
    out = []
    for tau in (1e-9, 10e-9):
        T = f"tau{tau*1e9:.0f}"
        for fl in (False, True):
            F = "flash" if fl else "noflash"
            for cup in ("none", "plain", "lined"):
                out.append(dict(name=f"litfine|{T}|{F}|{cup}", tau=tau, flash=fl, cup=cup,
                                onset="literal", h=0.5e-3, scale=0.6))
            for onset in ("smooth", "literal"):
                out.append(dict(name=f"metalliner|{onset}|{T}|{F}", tau=tau, flash=fl, cup="lined",
                                lining_sig=1e5, onset=onset))
    for tau, T in ((0.3e-9, "tau0.3"), (0.1e-9, "tau0.1"), (0.03e-9, "tau0.03")):
        out.append(dict(name=f"metalliner|smooth|{T}|flash", tau=tau, flash=True, cup="lined",
                        lining_sig=1e5, h=0.25e-3, scale=0.4))
    for fl in (False, True):
        for cup in ("none", "plain"):
            for k in (1.0, 100.0):
                out.append(dict(name=f"long|{'flash' if fl else 'noflash'}|{cup}|k{k:.0f}", tau=1e-9,
                                flash=fl, cup=cup, tip_k=k, t_end=1.5e-6))
    # close the hard-start grid sequence, point channel
    for fl in (False, True):
        for cup, sig in (("none", 0.1), ("plain", 0.1), ("lined", 0.05), ("lined", 0.1)):
            out.append(dict(name=f"litvfine|{'flash' if fl else 'noflash'}|{cup}{sig if cup == 'lined' else ''}",
                            tau=1e-9, flash=fl, cup=cup, lining_sig=sig, onset="literal",
                            h=0.25e-3, scale=0.4, t_end=60e-9))
    # middle grid for the 0.087 ns ramp of note 14
    for cup, sig in (("none", 0.1), ("plain", 0.1), ("lined", 0.05)):
        out.append(dict(name=f"note14mid|{cup}", tau=1e-9 / math.log(1e5), flash=True, cup=cup,
                        lining_sig=sig, onset="literal", r_ch=ROD_A, h=0.5e-3, scale=0.6, t_end=60e-9))
    return out


def cases_reconcile():
    """Note 14 ramp: 100 kohm to 1 ohm in tr total (tau = tr / ln 1e5), step at t = 0,
    spark column over the whole 8 mm end face."""
    out = []
    for tr in (1e-9, 10e-9):
        tau = tr / math.log(1e5)
        for fl in (False, True):
            for cup, sig in (("none", 0.1), ("plain", 0.1), ("lined", 0.05)):
                for h, sc, g in ((1e-3, 1.0, "h1"), (0.25e-3, 0.4, "h025")):
                    for on in ("literal", "smooth"):   # smooth: same ramp, no step
                        out.append(dict(name=f"note14|tr{tr*1e9:.0f}|{'flash' if fl else 'noflash'}|{cup}|{g}|{on}",
                                        tau=tau, flash=fl, cup=cup, lining_sig=sig, onset=on,
                                        r_ch=ROD_A, h=h, scale=sc, t_end=60e-9))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["main", "sens", "extra", "reconcile", "probe", "modes", "drain", "fields"])
    ap.add_argument("--out", default=".")
    ap.add_argument("--procs", type=int, default=8)
    a = ap.parse_args()
    if a.what == "probe":
        o = run(dict(name="probe", cup="plain", flash=True, t_end=8e-9))
        print(json.dumps({k: v for k, v in o.items() if k != "cfg"}, indent=1))
    elif a.what in ("main", "sens", "extra", "reconcile"):
        cfgs = dict(main=cases_main, sens=cases_sens, extra=cases_extra,
                    reconcile=cases_reconcile)[a.what]()
        run_many(cfgs, os.path.join(a.out, a.what + ".json"), a.procs)
    else:
        if a.what == "modes":
            res = modes()
        elif a.what == "fields":
            res = fields()
        else:
            g = Geo(dict(DEFAULT)); g.static()
            res = drain(g.q_body / V0, g.q_rod / V0)
        json.dump(res, open(os.path.join(a.out, a.what + ".json"), "w"), indent=1)
        print(json.dumps(res, indent=1))
