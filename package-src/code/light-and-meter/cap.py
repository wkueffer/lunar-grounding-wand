"""What the meter adds in capacitance at the grip: a static axisymmetric finite-difference solution. Calculated; nothing built.
z runs from the guard disc (0) back to the rear of the grip (200), r from the axis. Grip 31.75 / 38.1 G-10 (er 4.8).
The node is the lead core (radius 2) from the rod joint at z = 60 rearwards, in silicone (er 3, radius 8.75), plus the meter.
The hand is a grounded ring on the grip, z = 0 to 100. Prints total node capacitance and the share that ends on the hand."""
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import spsolve
E0 = 8.854e-12
def solve(h, meter=None, R=150.0, z0=-150.0, z1=420.0):
    nr, nz = int(R/h), int((z1-z0)/h); r = (np.arange(nr)+.5)*h; z = z0+(np.arange(nz)+.5)*h
    Rm, Zm = np.meshgrid(r, z, indexing='ij')
    eps = np.ones((nr, nz))
    eps[(Rm >= 15.875) & (Rm < 19.05) & (Zm >= 0) & (Zm < 200)] = 4.8
    eps[(Rm >= 2) & (Rm < 8.75) & (Zm >= 60)] = 3.0
    node = (Rm < 2) & (Zm >= 60)
    if meter:
        rm, za, zb = meter
        node |= (Rm < rm) & (Zm >= za) & (Zm < zb)
    hand = (Rm >= 19.05) & (Rm < 21.0) & (Zm >= 0) & (Zm < 100)
    idx = np.arange(nr*nz).reshape(nr, nz); known = node | hand
    rows, cols, vals = [], [], []; diag = np.zeros((nr, nz))
    def link(a, b, g):                                   # conductance-like coupling between neighbouring cells
        rows.extend((a, b)); cols.extend((b, a)); vals.extend((-g, -g))
    hm = lambda a, b: 2*a*b/(a+b)
    gr = hm(eps[:-1], eps[1:])*2*np.pi*((np.arange(1, nr))*h)[:, None]        # face at r = i h
    gz = hm(eps[:, :-1], eps[:, 1:])*2*np.pi*r[:, None]
    link(idx[:-1].ravel(), idx[1:].ravel(), gr.ravel()); link(idx[:, :-1].ravel(), idx[:, 1:].ravel(), gz.ravel())
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nr*nz,)*2)
    d = -np.asarray(A.sum(1)).ravel()
    edge = np.zeros((nr, nz)); edge[-1, :] += 2*np.pi*R; edge[:, 0] += 2*np.pi*r; edge[:, -1] += 2*np.pi*r   # far boundary at 0 V
    A = A + sp.diags(d + edge.ravel())
    v = node.ravel().astype(float); free = ~known.ravel()
    v[free] = spsolve(A[free][:, free].tocsc(), -A[free][:, known.ravel()] @ v[known.ravel()])
    q = (A @ v)*E0*1e-3                                  # coulombs per volt
    return q[node.ravel()].sum()*1e12, -q[hand.ravel()].sum()*1e12
if __name__ == '__main__':
    for h in (1.0, 0.625):
        base = solve(h)
        print(f'cell {h} mm: lead and joint alone: node {base[0]:.1f} pF, to hand {base[1]:.2f} pF')
        for name, m in (('meter behind the hand, 21 dia, z 105 to 195', (10.5, 105, 195)),
                        ('meter 29 dia, z 105 to 195', (14.5, 105, 195)),
                        ('meter under the hand, 21 dia, z 20 to 110', (10.5, 20, 110)),
                        ('meter 21 dia, z 110 to 190 (short)', (10.5, 110, 190))):
            a = solve(h, m)
            print(f'  {name:46s} node {a[0]:.1f} pF (+{a[0]-base[0]:.1f}), to hand {a[1]:.2f} pF (+{a[1]-base[1]:.2f})')
