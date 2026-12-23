"""Einzelschritte der Ausreisserfassung an kleinen Instanzen (R3_TQ_ZT_AUSREISSER_CODEX.md §§1-3,
R3_TQ_ZT_RANG8_CODEX.md §§2-5 als Fall u = 0). Eigener Code, braucht numpy.

V = F_p ⊕ H, H = F_p^d, Spalten (1, c_i), W = W_0 ∪ O zulaessig (trifft jede Nebenklasse jeder
Paarebene). Geprueft werden, exakt bzw. bis 1e-6 bei Fourierbetraegen:
 (i)   Parseval: sum_f X = p^d[(1-1/p)A + (1-2/p)(delta-u)]
 (ii)  je Richtung: E^- in {0,1}, sum E^- <= u, 0 <= E^+ <= p-1, sum E^+ <= delta, sum G = delta-u,
       T_v = A sum G^2 <= A((p-1)delta + u)
 (iii) sum_f N(f) X(f) = sum_{i<j} T_{v_ij}, N(f) >= 1
 (iv)  Kappung: |F^| > 2 sum E^+  ==>  X <= 4|E^-^|^2; Klassenform Y' <= 4 Y^- bei Y^+ < Y'/4
 (v)   Klassenidentitaet Y^+ + mu^2 = p sum_a (h_a^+)^2
 (vi)  Projektion M_i laengs Spalte i: Masse |W|, M_i >= 1_{W_0}, M_i(l) >= 1 auf allen Geraden
       der Richtungen c_j - c_i
 (vii) (M_i - 1/p) >= 0 auf allen Nebenklassen von T (Kodim. 2, v_ij in T), Summe delta,
       Nebenklasse von B_v traegt >= F(B_v)
 (viii) fuer B = x + U (Kodim. 3, v in U) und jede Sekantenrichtung w:
       E_w^+((B+w)/w) >= F(B+w) >= F(B) - #leere v-Geraden in (B+w)\\B; bei u = 0: F(B+w) >= F(B)
 (ix)  Hilfsrechnung (§4) an Zufallsdaten
"""
import itertools
import numpy as np

rng = np.random.default_rng(20261223)


def rank_mod(m, p):
    m = np.array(m, dtype=np.int64) % p
    r = 0
    rows, cols = m.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if m[i, c]), None)
        if piv is None:
            continue
        m[[r, piv]] = m[[piv, r]]
        m[r] = (m[r] * pow(int(m[r, c]), p - 2, p)) % p
        for i in range(rows):
            if i != r and m[i, c]:
                m[i] = (m[i] - m[i, c] * m[r]) % p
        r += 1
    return r


class Instanz:
    def __init__(self, p, d, n, dichte, mit_ausreissern):
        self.p, self.d, self.n = p, d, n
        self.A = p ** (d - 1)
        self.pts = np.array(list(itertools.product(range(p), repeat=d)), dtype=np.int64)
        self.w = p ** np.arange(d - 1, -1, -1)
        # Spalten: affin aufspannend, alle Differenzen paarweise nicht parallel
        while True:
            c = rng.integers(0, p, size=(n, d))
            if rank_mod(c[1:] - c[0], p) < d:
                continue
            dirs = [self.norm(c[j] - c[i]) for i, j in itertools.combinations(range(n), 2)]
            if all(x is not None for x in dirs) and len(set(dirs)) == len(dirs):
                break
        self.c = c
        self.pairs = list(itertools.combinations(range(n), 2))
        self.dir_of = {pr: self.norm(c[pr[1]] - c[pr[0]]) for pr in self.pairs}
        self.dirs = sorted(set(self.dir_of.values()))
        self.lab = {v: self.line_labels(np.array(v)) for v in self.dirs}
        # W_0: Zufallsmenge, Ausreisser oder Auffuellen in H
        W0 = rng.random(p ** d) < dichte
        out = set()   # Ausreisser als (z, idx(x)) mit z != 0
        if not mit_ausreissern:
            for v in self.dirs:
                lab = self.lab[v]
                hit = np.zeros(p ** d, bool)
                np.logical_or.at(hit, lab, W0)
                for L in np.unique(lab[~hit[lab]]):
                    cand = np.flatnonzero(lab == L)
                    W0[rng.choice(cand)] = True
        else:
            for (i, j) in self.pairs:
                lab = self.lab[self.dir_of[(i, j)]]
                hit = np.zeros(p ** d, bool)
                np.logical_or.at(hit, lab, W0)
                for (z, xi) in out:          # Ausreisser in Nebenklasse: Projektion laengs Spalte i
                    y = self.idx(self.pts[xi] - z * c[i])
                    hit[lab[y]] = True
                for L in np.unique(lab[~hit[lab]]):
                    if hit[L]:
                        continue
                    y = rng.choice(np.flatnonzero(lab == L))
                    z = int(rng.integers(1, p))
                    out.add((z, int(self.idx(self.pts[y] + z * c[i]))))
                    hit[L] = True
        self.W0 = W0
        self.out = sorted(out)
        self.u = len(out)
        self.delta = int(W0.sum()) + self.u - self.A
        self.F = W0.astype(float) - 1.0 / p
        self.check_admissible()
        # Fourier: alle Formen f in H^*
        self.chi = np.exp(2j * np.pi * np.arange(p) / p)
        fx = (self.pts @ self.pts.T) % p            # Zeile f, Spalte x
        self.Fh = self.chi[fx] @ self.F
        self.X = np.abs(self.Fh) ** 2
        self.fx = fx

    def norm(self, v):
        v = np.asarray(v) % self.p
        nz = np.flatnonzero(v)
        if len(nz) == 0:
            return None
        return tuple(int(t) for t in (v * pow(int(v[nz[0]]), self.p - 2, self.p)) % self.p)

    def idx(self, x):
        return int((np.asarray(x) % self.p) @ self.w)

    def line_labels(self, v):
        p = self.p
        allidx = np.stack([((self.pts + t * v) % p) @ self.w for t in range(p)])
        return allidx.min(axis=0)

    def check_admissible(self):
        p, c = self.p, self.c
        for (i, j) in self.pairs:
            lab = self.lab[self.dir_of[(i, j)]]
            hit = np.zeros(p ** self.d, bool)
            np.logical_or.at(hit, lab, self.W0)
            for (z, xi) in self.out:
                hit[lab[self.idx(self.pts[xi] - z * c[i])]] = True
            assert hit[np.unique(lab)].all(), "nicht zulaessig"

    def G(self, v):
        lab = self.lab[v]
        cnt = np.bincount(lab, weights=self.W0.astype(float), minlength=self.p ** self.d)
        L = np.unique(lab)
        return L, cnt[L] - 1.0


def pruefe(I, name):
    p, d, A, u, delta = I.p, I.d, I.A, I.u, I.delta
    tol = 1e-6 * max(1.0, A * A)
    # (i)
    lhs = I.X.sum()
    rhs = p ** d * ((1 - 1 / p) * A + (1 - 2 / p) * (delta - u))
    assert abs(lhs - rhs) < tol
    # (ii)
    T = {}
    fv = {}
    n_kapp = n_kl = 0
    for v in I.dirs:
        L, G = I.G(v)
        Ep, Em = np.maximum(G, 0), np.maximum(-G, 0)
        assert set(np.unique(Em)) <= {0.0, 1.0} and Em.sum() <= u
        assert Ep.max() <= p - 1 and Ep.sum() <= delta and abs(G.sum() - (delta - u)) < 1e-9
        perp = np.flatnonzero((I.pts @ np.array(v)) % p == 0)
        fv[v] = perp
        T[v] = I.X[perp].sum()
        assert abs(T[v] - A * (G ** 2).sum()) < tol
        assert T[v] <= A * ((p - 1) * delta + u) + tol
        # (iv), (v): f in v^perp; Werte f(l) = f(Aufpunkt l)
        fL = I.fx[np.ix_(perp, L)]
        Ehp = I.chi[fL] @ Ep
        Ehm = I.chi[fL] @ Em
        assert np.allclose(Ehp - Ehm, I.Fh[perp], atol=1e-6)
        mu = Ep.sum()
        big = np.abs(I.Fh[perp]) > 2 * mu + 1e-9
        assert (I.X[perp][big] <= 4 * np.abs(Ehm[big]) ** 2 + 1e-6).all()
        n_kapp += int(big.sum())
        cap = 4 * mu ** 2
        idx_of = {int(f): k for k, f in enumerate(perp)}
        seen = set()
        for k, f in enumerate(perp):
            if f == 0 or f in seen:
                continue
            cls = [int(I.idx(t * I.pts[f])) for t in range(1, p)]
            seen.update(cls)
            ks = [idx_of[g] for g in cls]
            Yp = float((np.abs(Ehp[ks]) ** 2).sum())
            Ym = float((np.abs(Ehm[ks]) ** 2).sum())
            Yc = float(np.minimum(I.X[perp][ks], cap).sum())
            if Yp < Yc / 4:
                assert Yc <= 4 * Ym + 1e-6
                n_kl += 1
            hp = np.bincount(fL[k], weights=Ep, minlength=p)
            assert abs(Yp + mu ** 2 - p * (hp ** 2).sum()) < tol
    # (iii)
    fc = (I.pts @ I.c.T) % p                   # f(c_i)
    N = np.zeros(p ** d, int)
    for (i, j) in I.pairs:
        N += fc[:, i] == fc[:, j]
    assert (N >= 1).all()
    assert abs((N * I.X).sum() - sum(T[I.dir_of[pr]] for pr in I.pairs)) < tol * len(I.pairs)
    # (vi), (vii)
    nT = nB = 0
    for i in range(I.n):
        M = I.W0.astype(float).copy()
        for (z, xi) in I.out:
            M[I.idx(I.pts[xi] - z * I.c[i])] += 1
        assert abs(M.sum() - (A + delta)) < 1e-9 and (M >= I.W0).all()
        for j in range(I.n):
            if j == i:
                continue
            v = I.dir_of[tuple(sorted((i, j)))]
            lab = I.lab[v]
            m_l = np.bincount(lab, weights=M, minlength=p ** d)[np.unique(lab)]
            assert (m_l >= 1 - 1e-9).all()
            # zufaellige Raeume T (Kodim. 2) und U (Kodim. 3) mit v in U in T
            for _ in range(4):
                while True:
                    B = rng.integers(0, p, size=(d - 3, d))
                    Ub = np.vstack([np.array(v), B])
                    if rank_mod(Ub, p) == d - 2:
                        break
                Tb = Ub                         # T = <v, B> hat Dimension d-2
                # Nebenklassen von T: Label = Bild in H/T
                perpT = [f for f in range(p ** d) if not ((Tb @ I.pts[f]) % p).any()]
                assert len(perpT) == p ** 2
                f1 = perpT[1]
                f2 = next(f for f in perpT[2:] if rank_mod(np.vstack([I.pts[f1], I.pts[f]]), p) == 2)
                key = ((I.pts @ I.pts[f1]) % p) * p + (I.pts @ I.pts[f2]) % p
                masses = {}
                for k_, m_ in zip(key, M - 1.0 / p):
                    masses[k_] = masses.get(k_, 0.0) + m_
                vals = np.array(list(masses.values()))
                assert len(vals) == p ** 2 and (vals >= -1e-9).all() and abs(vals.sum() - delta) < 1e-6
                nT += 1
                # B_v = x + U mit U = <v, B[0..d-5]> in T (Kodim. 3)
                Uu = np.vstack([np.array(v), B[:d - 4]])
                if rank_mod(Uu, p) != d - 3:
                    continue
                perpU = [f for f in range(p ** d) if f and not ((Uu @ I.pts[f]) % p).any()]
                x0 = rng.integers(0, p, size=d)
                inB = np.all([(I.pts @ I.pts[f]) % p == (I.pts[f] @ x0) % p for f in perpU], axis=0)
                FB = I.F[inB].sum()
                cosT = key[I.idx(x0)]
                assert masses[cosT] >= (M[inB] - 1.0 / p).sum() - 1e-9 >= FB - 1e-9
                nB += 1
    # (viii)
    nW = 0
    rueck = 0
    for v in I.dirs[:4]:
        Lv, Gv = I.G(v)
        empty_v = set(int(l) for l in Lv[Gv < -0.5])
        labv = I.lab[v]
        for _ in range(3):
            while True:
                Bm = rng.integers(0, p, size=(d - 4, d))
                Uu = np.vstack([np.array(v), Bm])
                if rank_mod(Uu, p) == d - 3:
                    break
            perpU = [f for f in range(p ** d) if f and not ((Uu @ I.pts[f]) % p).any()]
            x0 = rng.integers(0, p, size=d)
            for w in I.dirs:
                wv = np.array(w)
                inB = np.all([(I.pts @ I.pts[f]) % p == (I.pts[f] @ x0) % p for f in perpU], axis=0)
                inBw = np.zeros_like(inB)
                for t in range(p):
                    inBw[[I.idx(I.pts[k] + t * wv) for k in np.flatnonzero(inB)]] = True
                FB, FBw = I.F[inB].sum(), I.F[inBw].sum()
                Lw, Gw = I.G(w)
                Epw = dict(zip(Lw.tolist(), np.maximum(Gw, 0)))
                labw = I.lab[w]
                Eplus = sum(Epw[int(l)] for l in np.unique(labw[inBw]))
                diff_lines = set(int(l) for l in np.unique(labv[inBw & ~inB]))
                holes = len(diff_lines & empty_v)
                assert Eplus >= FBw - 1e-9 and FBw >= FB - holes - 1e-9, (Eplus, FBw, FB, holes, v, w)
                if I.u == 0:
                    assert FBw >= FB - 1e-9
                rueck += FBw < FB - 1e-9
                nW += 1
    print(f"  {name}: p = {p}, d = {d}, n = {I.n}, |D| = {len(I.dirs)}, delta = {delta}, u = {u}; "
          f"(i)-(v) ok [Kappung {n_kapp}x, Klassenfall {n_kl}x aktiv], (vi)/(vii) {nT} Raeume T, {nB} Flats B, (viii) {nW} Paare (B, w), "
          f"davon {rueck} mit F(B+w) < F(B) (Verlustterm noetig)")


print("Instanzen")
pruefe(Instanz(5, 4, 6, 0.22, True), "Z-T-artig mit Ausreissern")
pruefe(Instanz(5, 4, 6, 0.22, False), "W in H (u = 0)")
pruefe(Instanz(3, 4, 5, 0.40, True), "lang (q+2) mit Ausreissern")
pruefe(Instanz(5, 5, 6, 0.21, True), "Z-T-artig, d = 5")
pruefe(Instanz(5, 4, 6, 0.04, True), "duenn, viele Loecher")

print("(ix) Hilfsrechnung: n <= 2 M0/a0 bei M0 b0 <= a0^2/2")
cnt = 0
for _ in range(30000):
    S = int(rng.integers(5, 40))
    mu = rng.random(S) * rng.integers(1, 5)
    k = int(rng.integers(2, 12))
    sets = [rng.random(S) < rng.uniform(0.05, 0.6) for _ in range(k)]
    a0 = min(mu[s].sum() for s in sets)
    b0 = max(mu[s & t].sum() for s, t in itertools.combinations(sets, 2))
    M0 = mu.sum()
    if a0 <= 0 or M0 * b0 > a0 ** 2 / 2:
        continue
    assert k <= 2 * M0 / a0 + 1e-9
    cnt += 1
print(f"  {cnt} Zufallsfaelle mit erfuellter Voraussetzung, Schluss stets richtig")
print("Ende identitaeten.py")
