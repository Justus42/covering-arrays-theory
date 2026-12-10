"""SDP-RESTMENGE: Variablen (G-gemittelt), Matrizen M3 (über A) und M4 (über V \\ {0}), Zeugenpunkt.

Variablen x = (g_1..g_ng, T_1..T_nT):
  g_c   = g(a) für a in Klasse c (G-Bahn in A' = A \\ {0}),
  T_c   = T(a,b) für (a,b) in Klasse c (a, b, a-b in A', a != b; Bahnen unter G und
          den Symmetrien (a,b) -> (b,a), (a,b) -> (-a, b-a)).
Feste Werte: g(0) = 1, g = 0 auf K \\ {0}; T(a,0) = T(0,a) = T(a,a) = g(a); T = 0, falls a, b oder
a - b nicht in A.
M3[a,b] = T(a,b) über A (Zeile 0 = g, Eintrag (0,0) = 1): Bedingung 3 (die Zeile * fällt mit
der Zeile 0 zusammen). M4[a,b] = g(a-b) - T(a,b) über V \\ {0} (Zeile/Spalte 0 ist identisch 0).
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def _gens(P):
    from blockdiag import generators
    return generators(P)


class Model:
    def __init__(self, geo, P):
        self.geo, self.P = geo, P
        n = geo.n
        inA, A = geo.inA, geo.A
        Ap = A[A != 0]
        self.Ap = Ap
        # g-Klassen: G-Bahnen auf A'
        gid = -np.ones(n, dtype=np.int64)
        for x in Ap:
            if gid[x] < 0:
                orb = np.unique(P[:, x])
                gid[orb] = gid.max() + 1 if gid.max() >= 0 else 0
        # neu nummerieren
        _, gid_c = np.unique(gid[Ap], return_inverse=True)
        gid[Ap] = gid_c
        self.gid = gid
        self.ng = int(gid.max()) + 1
        self.gsize = np.bincount(gid[Ap], minlength=self.ng)
        # Differenztabelle auf A' x A'
        D = geo.sub(Ap[:, None], Ap[None, :])  # a - b
        ok = inA[D] & (D != 0)
        ia, ib = np.nonzero(ok)
        pa, pb = Ap[ia], Ap[ib]
        key = pa * n + pb
        order = np.argsort(key)
        key = key[order]
        pa, pb = pa[order], pb[order]
        npairs = len(key)
        idx = lambda a, b: np.searchsorted(key, a * n + b)
        rows, cols = [], []
        base = np.arange(npairs)
        Pg = P if P.shape[0] <= 64 else _gens(P)
        for k in range(Pg.shape[0]):
            rows.append(base)
            cols.append(idx(Pg[k, pa], Pg[k, pb]))
        rows.append(base); cols.append(idx(pb, pa))
        rows.append(base); cols.append(idx(geo.NEGV[pa], geo.sub(pb, pa)))
        r = np.concatenate(rows); c = np.concatenate(cols)
        assert (key[c] == np.concatenate([Pg[k, pa] * n + Pg[k, pb] for k in range(Pg.shape[0])]
                                          + [pb * n + pa, geo.NEGV[pa] * n + geo.sub(pb, pa)])).all()
        graph = coo_matrix((np.ones(len(r)), (r, c)), shape=(npairs, npairs))
        nT, lab = connected_components(graph, directed=True, connection="weak")
        self.nT = nT
        self.pkey, self.plab, self.pa, self.pb = key, lab, pa, pb
        self.tsize = np.bincount(lab, minlength=nT)
        self.nv = self.ng + nT
        # Repräsentanten je T-Klasse
        first = np.full(nT, -1)
        for i in range(npairs - 1, -1, -1):
            first[lab[i]] = i
        self.trep = (pa[first], pb[first])

    def tlabel(self, a, b):
        """T-Variablenindex (ng + c) für Paare (a,b), sonst -1 (Arrays)."""
        k = np.asarray(a) * self.geo.n + np.asarray(b)
        pos = np.searchsorted(self.pkey, k)
        pos = np.minimum(pos, len(self.pkey) - 1)
        hit = self.pkey[pos] == k
        return np.where(hit, self.ng + self.plab[pos], -1)

    def glabel(self, x):
        x = np.asarray(x)
        return np.where(self.gid[x] >= 0, self.gid[x], -1)

    # --- Matrizen als (const, label1, coef1, label2, coef2) ---
    def m3(self, X=None):
        """M3 über Indexliste X (Standard: A). Eintrag = const + sum coef*x[label]."""
        geo = self.geo
        X = geo.A if X is None else X
        a, b = X[:, None], X[None, :]
        N = len(X)
        const = np.zeros((N, N))
        L1 = -np.ones((N, N), dtype=np.int64)
        za, zb = (a == 0) & np.ones_like(b, bool), (b == 0) & np.ones_like(a, bool)
        diag = (a == b)
        const[za & zb] = 1.0
        # T(a,0), T(0,b), T(a,a) = g
        gl_a = np.broadcast_to(self.glabel(a), (N, N))
        gl_b = np.broadcast_to(self.glabel(b), (N, N))
        m = zb & ~za
        L1[m] = gl_a[m]
        m = za & ~zb
        L1[m] = gl_b[m]
        m = diag & ~za
        L1[m] = gl_a[m]
        rest = ~za & ~zb & ~diag
        tl = self.tlabel(np.broadcast_to(a, (N, N))[rest], np.broadcast_to(b, (N, N))[rest])
        L1[rest] = tl
        return dict(const=const, L=[(L1, 1.0)])

    def m4(self, X=None):
        geo = self.geo
        X = np.arange(1, geo.n) if X is None else X
        N = len(X)
        a, b = X[:, None], X[None, :]
        D = geo.sub(a, b)
        const = np.zeros((N, N))
        diag = np.eye(N, dtype=bool)
        const[diag] = 1.0
        Lg = self.glabel(D)
        Lg[diag] = self.glabel(X)  # Diagonale: 1 - g(a)
        cg = np.where(diag, -1.0, 1.0)
        Lt = -np.ones((N, N), dtype=np.int64)
        off = ~diag
        Lt[off] = self.tlabel(np.broadcast_to(a, (N, N))[off], np.broadcast_to(b, (N, N))[off])
        return dict(const=const, L=[(Lg, cg), (Lt, -1.0)])

    @staticmethod
    def evaluate(mat, x):
        M = mat["const"].copy()
        for L, c in mat["L"]:
            m = L >= 0
            M[m] += (np.broadcast_to(c, L.shape)[m]) * x[L[m]]
        return M

    # --- lineare Bedingungen  G x <= h ---
    def linear(self, lp_fourier=True, extra=False):
        rows, h = [], []
        ng = self.ng
        e = lambda i: (np.array([i]), np.array([1.0]))
        for c in range(ng):  # -g <= 0
            rows.append((np.array([c]), np.array([-1.0]))); h.append(0.0)
        pa, pb = self.trep
        for c in range(self.nT):
            v = ng + c
            rows.append((np.array([v]), np.array([-1.0]))); h.append(0.0)  # -T <= 0
            a, b = int(pa[c]), int(pb[c])
            d = int(self.geo.sub(a, b))
            for y in {int(self.gid[a]), int(self.gid[b]), int(self.gid[d])}:
                rows.append((np.array([v, y]), np.array([1.0, -1.0]))); h.append(0.0)  # T - g <= 0
            if extra:  # g(a) + g(b) - T(a,b) <= 1   (Satz E im Bericht)
                ga, gb = int(self.gid[a]), int(self.gid[b])
                if ga == gb:
                    rows.append((np.array([ga, v]), np.array([2.0, -1.0]))); h.append(1.0)
                else:
                    rows.append((np.array([ga, gb, v]), np.array([1.0, 1.0, -1.0]))); h.append(1.0)
        if lp_fourier:
            q = self.geo.q
            us, masks = self.geo.hyperplanes()
            Ap = self.Ap
            for msk in masks:
                inH = msk[Ap]
                coef = np.zeros(ng)
                np.add.at(coef, self.gid[Ap], np.where(inH, 1.0, -1.0 / (q - 1)))
                nz = np.nonzero(np.abs(coef) > 1e-15)[0]
                rows.append((nz, -coef[nz])); h.append(1.0)  # -(ghat - 1) <= 1
        return rows, np.array(h)

    def objective(self):
        """max 1 + sum_c |c| g_c  ->  min  c^T x mit c = -gsize."""
        c = np.zeros(self.nv)
        c[: self.ng] = -self.gsize
        return c

    # --- Zeuge ---
    def witness_point(self, R, sym=True):
        geo = self.geo
        Rs = np.array([geo.enc(r) for r in R])
        m = len(Rs)
        inR = np.zeros(geo.n, bool); inR[Rs] = True
        # g(a) = #{r: r+a in R}/m
        S = geo.addv(Rs[:, None], np.arange(geo.n)[None, :])  # r + a
        hit = inR[S]  # m x n
        graw = hit.sum(0) / m
        x = np.zeros(self.nv)
        if sym:
            np.add.at(x, self.gid[self.Ap], graw[self.Ap])
            x[: self.ng] /= self.gsize
            Traw = (hit[:, self.pa] & hit[:, self.pb]).sum(0) / m
            tl = self.plab
            tmp = np.zeros(self.nT)
            np.add.at(tmp, tl, Traw)
            x[self.ng:] = tmp / self.tsize
        return x, graw, hit
