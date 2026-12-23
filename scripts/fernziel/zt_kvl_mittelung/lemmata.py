"""Exakte Kontrollen der Einzelschritte in R3_TQ_ZT_KVL_MITTELUNG_OPUS.md an kleinen Instanzen.

V = F_p (+) H, H = F_p^d, Spalten (1, c_i), i < n = p + 1, W = W_0 u O zulaessig (trifft jede
Nebenklasse jeder Paarebene P_ij = <(1,c_i), (1,c_j)>). Geprueft wird, ganzzahlig bzw. bis 1e-6:
 (Z)  Zaehlschranke: sum_v T_v >= sum_{f != 0} X (m >= 1), T_v <= A((p-1)delta + u),
      also (p-1)delta + u >= p S_0 / k                                         (§1, Satz 0)
 (L1) Verlust: F(B+w) - F(B) >= -h_v(l), h_v(l) = leere v-Geraden in (B+w)\\B, h <= (p-1)R/p,
      sum_l h_v(l) <= u; Mittelwert ueber alle geordneten Spaltenpaare = sum_l pi(l) h(l)
      <= Umordnungsschranke <= Cauchy-Schwarz-Schranke                            (§2, Lemma 1)
 (LK) Kappung: sum_{f in v^perp, f != 0} |E^-^|^2 = A*L - L^2 (L = leere Geraden),
      Y^+ <= (p-1) mu^2, und Y^+ < eps Y  ==>  Y <= (1 - sqrt eps)^-2 Y^-        (§3, Lemma K)
 (S)  Schattenmass S_i = proj_i(W): S_i >= W_0, |S_i| <= |W|, trifft jede Gerade jeder Richtung
      c_j - c_i; fuer v, w aus Gruppe i und B = x + U (v in U):
      e(B + w) >= e(B) >= E_v^+(B/v), e(X) = |S_i n X| - |X|/p                    (§5, Lemma S)
Eigener Code, numpy, Seed 20261223.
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


def span_mod(gens, p, d):
    """alle Vektoren des Spanns (als Indexmenge)"""
    gens = [np.asarray(g) % p for g in gens]
    vecs = {tuple([0] * d)}
    for g in gens:
        vecs = {tuple((np.array(x) + t * g) % p) for x in vecs for t in range(p)}
    return [np.array(x) for x in vecs]


class Instanz:
    def __init__(self, p, d, dichte, anteil_aus):
        self.p, self.d, self.n = p, d, p + 1
        self.A, self.R = p ** (d - 1), p ** (d - 3)
        self.pts = np.array(list(itertools.product(range(p), repeat=d)), dtype=np.int64)
        self.w = p ** np.arange(d - 1, -1, -1)
        while True:
            c = rng.integers(0, p, size=(self.n, d))
            if rank_mod(c[1:] - c[0], p) == d and len({tuple(x) for x in c}) == self.n:
                break
        self.c = c
        self.pairs = list(itertools.combinations(range(self.n), 2))
        self.dir_of = {pr: self.norm(c[pr[1]] - c[pr[0]]) for pr in self.pairs}
        self.dirs = sorted(set(self.dir_of.values()))
        self.lab = {v: self.line_labels(np.array(v)) for v in self.dirs}
        W0 = rng.random(p ** d) < dichte
        out = set()
        for (i, j) in self.pairs:
            lab = self.lab[self.dir_of[(i, j)]]
            hit = np.zeros(p ** d, bool)
            np.logical_or.at(hit, lab, W0)
            for (z, xi) in out:
                hit[lab[self.idx(self.pts[xi] - z * c[i])]] = True
            for L in np.unique(lab[~hit[lab]]):
                if hit[L]:
                    continue
                y = rng.choice(np.flatnonzero(lab == L))
                if rng.random() < anteil_aus:
                    z = int(rng.integers(1, p))
                    out.add((z, int(self.idx(self.pts[y] + z * c[i]))))
                else:
                    W0[y] = True
                hit[L] = True
        self.W0, self.out, self.u = W0, sorted(out), len(out)
        self.delta = int(W0.sum()) + self.u - self.A
        self.F = W0.astype(float) - 1.0 / p
        self.chi = np.exp(2j * np.pi * np.arange(p) / p)
        self.fx = (self.pts @ self.pts.T) % p
        self.Fh = self.chi[self.fx] @ self.F
        self.X = np.abs(self.Fh) ** 2
        self.pruefe_zulaessig()

    def norm(self, v):
        v = np.asarray(v) % self.p
        nz = np.flatnonzero(v)
        if len(nz) == 0:
            return None
        return tuple(int(t) for t in (v * pow(int(v[nz[0]]), self.p - 2, self.p)) % self.p)

    def idx(self, x):
        return int((np.asarray(x) % self.p) @ self.w)

    def line_labels(self, v):
        allidx = np.stack([((self.pts + t * v) % self.p) @ self.w for t in range(self.p)])
        return allidx.min(axis=0)

    def proj(self, i):
        """Schattenmenge S_i = Bild von W unter (z, x) -> x - z c_i (ohne Vielfachheit)"""
        S = self.W0.copy()
        for (z, xi) in self.out:
            S[self.idx(self.pts[xi] - z * self.c[i])] = True
        return S

    def pruefe_zulaessig(self):
        for (i, j) in self.pairs:
            lab = self.lab[self.dir_of[(i, j)]]
            hit = np.zeros(self.p ** self.d, bool)
            np.logical_or.at(hit, lab, self.proj(i))
            assert hit[np.unique(lab)].all()

    def G(self, v):
        lab = self.lab[v]
        cnt = np.bincount(lab, weights=self.W0.astype(float), minlength=self.p ** self.d)
        return lab, cnt


def zaehlschranke(I):
    p, A = I.p, I.A
    fc = (I.pts @ I.c.T) % p
    m = np.zeros(p ** I.d, int)
    for v in I.dirs:
        m += (I.pts @ np.array(v)) % p == 0
    assert (m[1:] >= 1).all()
    N0 = int(I.W0.sum())
    S0 = N0 - N0 * N0 / (p * A)
    assert abs(I.X[1:].sum() - p * A * S0) < 1e-6 * A * A
    tau = (p - 1) * I.delta + I.u
    Tsum = 0.0
    for v in I.dirs:
        perp = np.flatnonzero((I.pts @ np.array(v)) % p == 0)
        Tv = I.X[perp[perp != 0]].sum()
        assert Tv <= A * tau + 1e-6
        Tsum += Tv
    assert abs(Tsum - (m[1:] * I.X[1:]).sum()) < 1e-6 * A * A * len(I.dirs)
    assert Tsum >= I.X[1:].sum() - 1e-6
    k = len(I.dirs)
    assert tau >= p * S0 / k - 1e-9
    return tau, p * S0 / k, k


def kodim3_raeume(I, v, anzahl):
    """zufaellige lineare Unterraeume U der Kodimension 3 mit v in U (als Vektorliste)"""
    p, d = I.p, I.d
    res = []
    while len(res) < anzahl:
        gens = [np.array(v)] + [rng.integers(0, p, d) for _ in range(d - 4)]
        if rank_mod(np.array(gens), p) == d - 3:
            res.append(span_mod(gens, p, d))
    return res


def verlust(I, anzahl_U=4):
    """Lemma 1 an Zufallsraeumen"""
    p, d, R = I.p, I.d, I.R
    nn = I.n * (I.n - 1)
    zaehl = verl = abw = 0
    for v in I.dirs:
        lab, cnt = I.G(v)
        leer_lab = set(int(L) for L in np.unique(lab) if cnt[L] == 0)
        for U in kodim3_raeume(I, v, anzahl_U):
            x0 = I.pts[rng.integers(0, p ** d)]
            Uidx = np.array([I.idx(u) for u in U])
            B = np.array([I.idx(x0 + u) for u in U])
            FB = I.F[B].sum()
            # Quotientenabbildung H -> H/U: Formen, die auf U verschwinden
            ann = [f for f in I.pts if all((f @ u) % p == 0 for u in U)]
            basis = []
            for f in ann:
                if rank_mod(np.array(basis + [f]), p) > len(basis):
                    basis.append(f)
            assert len(basis) == 3
            Bm = np.array(basis)

            def bild(x):
                return tuple(int(t) for t in (Bm @ x) % p)

            def pnorm(y):
                y = np.array(y) % p
                nz = np.flatnonzero(y)
                return None if len(nz) == 0 else tuple(int(t) for t in (y * pow(int(y[nz[0]]), p - 2, p)) % p)

            # h_v(l) fuer alle Punkte l von P(H/U): leere v-Geraden ausserhalb B, nach Klasse
            h = {}
            for L in leer_lab:
                y = I.pts[L]
                cl = pnorm(np.array(bild(y - x0)))
                if cl is None:
                    continue        # Gerade in B
                h[cl] = h.get(cl, 0) + 1
            assert all(t <= (p - 1) * R // p for t in h.values())
            assert sum(h.values()) <= I.u
            # direkte Pruefung fuer jedes geordnete Spaltenpaar
            coll = {}
            erw = 0.0
            for a in range(I.n):
                for b in range(I.n):
                    if a == b:
                        continue
                    wv = I.c[a] - I.c[b]
                    cl = pnorm(np.array(bild(wv)))
                    if cl is None:
                        loss = 0
                    else:
                        coll[cl] = coll.get(cl, 0) + 1
                        loss = h.get(cl, 0)
                        w = np.array(I.norm(wv))
                        Bw = np.unique(np.array([I.idx(x0 + uu + t * w) for uu in U for t in range(p)]))
                        FBw = I.F[Bw].sum()
                        assert FBw - FB >= -loss - 1e-9
                        # Gleichheit: Differenz = Summe G ueber hinzukommende v-Geraden
                        neu = np.setdiff1d(Bw, B)
                        lines = np.unique(lab[neu])
                        assert abs((FBw - FB) - sum(cnt[L] - 1 for L in lines)) < 1e-9
                        assert sum(1 for L in lines if cnt[L] == 0) == loss
                        verl += loss > 0
                        abw += FBw < FB - 1e-9
                    erw += loss / nn
                    zaehl += 1
            pis = {cl: c / nn for cl, c in coll.items()}
            assert abs(erw - sum(pis[cl] * h.get(cl, 0) for cl in pis)) < 1e-9
            Hmax = (p - 1) * R / p
            s = int(np.ceil(I.u / Hmax)) if I.u else 0
            top = sorted(pis.values(), reverse=True)
            umordnung = Hmax * sum(top[:s])
            cs = Hmax * np.sqrt(s * sum(t * t for t in top))
            assert erw <= umordnung + 1e-9 <= cs + 2e-9
    return zaehl, verl, abw


def kappung(I, eps=0.25):
    p, A = I.p, I.A
    aktiv = 0
    for v in I.dirs:
        lab, cnt = I.G(v)
        L = np.unique(lab)
        Gv = cnt[L] - 1.0
        Ep, Em = np.maximum(Gv, 0), np.maximum(-Gv, 0)
        leer = int(Em.sum())
        mu = Ep.sum()
        assert mu <= I.delta + 1e-9 and leer <= I.u
        perp = np.flatnonzero((I.pts @ np.array(v)) % p == 0)
        fL = I.fx[np.ix_(perp, L)]
        Ehp = I.chi[fL] @ Ep
        Ehm = I.chi[fL] @ Em
        nz = perp != 0
        assert abs((np.abs(Ehm[nz]) ** 2).sum() - (A * leer - leer * leer)) < 1e-6 * A * A
        idx_of = {int(f): k for k, f in enumerate(perp)}
        seen = set()
        for k, f in enumerate(perp):
            if f == 0 or f in seen:
                continue
            cls = [I.idx(t * I.pts[f]) for t in range(1, p)]
            seen.update(cls)
            ks = [idx_of[g] for g in cls]
            Y = float(I.X[perp][ks].sum())
            Yp = float((np.abs(Ehp[ks]) ** 2).sum())
            Ym = float((np.abs(Ehm[ks]) ** 2).sum())
            assert Yp <= (p - 1) * mu * mu + 1e-6
            if Yp < eps * Y:
                assert Y <= Ym / (1 - np.sqrt(eps)) ** 2 + 1e-6
                aktiv += 1
    return aktiv


def schatten(I, anzahl_U=3):
    p, d = I.p, I.d
    geprueft = gerettet = 0
    for i in range(I.n):
        S = I.proj(i)
        assert (S >= I.W0).all() and S.sum() <= I.A + I.delta
        gruppe = [I.dir_of[tuple(sorted((i, j)))] for j in range(I.n) if j != i]
        for v in gruppe:
            lab = I.lab[v]
            hit = np.zeros(p ** d, bool)
            np.logical_or.at(hit, lab, S)
            assert hit[np.unique(lab)].all()
        for w in gruppe:
            lab = I.lab[w]
            exz = np.bincount(lab, weights=S.astype(float), minlength=p ** d)[np.unique(lab)] - 1
            assert exz.min() >= 0 and exz.max() <= p - 1 and exz.sum() <= I.delta + 1e-9
        for v in gruppe:
            labv, cntv = I.G(v)
            for U in kodim3_raeume(I, v, anzahl_U):
                x0 = I.pts[rng.integers(0, p ** d)]
                B = np.array([I.idx(x0 + u) for u in U])
                Ep = sum(max(cntv[L] - 1, 0) for L in np.unique(labv[B]))
                eB = S[B].sum() - len(B) / p
                assert eB >= Ep - 1e-9
                for w in gruppe:
                    Bw = np.unique(np.array([I.idx(x0 + uu + t * np.array(w)) for uu in U for t in range(p)]))
                    eBw = S[Bw].sum() - len(Bw) / p
                    assert eBw >= eB - 1e-9
                    geprueft += 1
                    gerettet += I.F[Bw].sum() < I.F[B].sum() - 1e-9
    return geprueft, gerettet


def main():
    faelle = [(5, 5, 0.17, 0.5), (5, 5, 0.12, 0.8), (7, 4, 0.12, 0.5), (7, 4, 0.10, 0.9), (5, 4, 0.15, 0.0)]
    for (p, d, dichte, aa) in faelle:
        I = Instanz(p, d, dichte, aa)
        tau, schr, k = zaehlschranke(I)
        z1, verl, abw = verlust(I)
        ka = kappung(I)
        zs, ger = schatten(I)
        print(f"p={p} d={d} n={I.n} k={k}: A={I.A} delta={I.delta} u={I.u}; "
              f"(p-1)delta+u = {tau} >= p S0/k = {schr:.2f}; "
              f"Lemma 1: {z1} Paarwahlen ({verl} mit Verlust, {abw} mit F(B+w) < F(B)); "
              f"Lemma K: {ka} Klassen mit Y+ < Y/4; Lemma S: {zs} Paare (B, w), davon {ger} mit F(B+w) < F(B) - alles haelt")


if __name__ == "__main__":
    main()
