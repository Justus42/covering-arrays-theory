"""Pruefungen an einer Laguerre-Ebene in Tabellenform (numpy).

- axioms: Index-1-OA der Staerke 3 mit q+1 Spalten (alle Erzeugertripel).
- miquel: Miquel-Konfigurationen (8 Punkte) erschoepfend ueber einen Startkreis-
  Ausschnitt; zaehlt definierte Konfigurationen und Verletzungen.
- lemmas_at(P): (F1), (F2), (F3), (Q) Qvist in der Ableitung, Lemma V (a)-(d)
  aus T4_X_EBENE_FABLE.md, direkt (nicht ueber Momente).
"""
import itertools
import numpy as np


class Plane:
    def __init__(self, T):
        self.T = T
        self.nc, self.ng = T.shape
        self.q = q = self.ng - 1
        # One-hot: Spalte g*q + v
        X = np.zeros((self.nc, self.ng * q), dtype=np.int32)
        for g in range(self.ng):
            X[np.arange(self.nc), g * q + T[:, g]] = 1
        self.X = X
        self.M = X @ X.T  # gemeinsame Punkte
        # Kreis durch drei Punkte auf den Erzeugern 0,1,2 ... allgemein ueber Index
        self.lookup = {}

    def axioms(self):
        q, T = self.q, self.T
        if self.nc != q ** 3:
            return False, "falsche Kreiszahl"
        for g1, g2, g3 in itertools.combinations(range(self.ng), 3):
            code = T[:, g1] * q * q + T[:, g2] * q + T[:, g3]
            if len(np.unique(code)) != q ** 3:
                return False, f"Tripel {(g1, g2, g3)}"
        return True, f"alle {len(list(itertools.combinations(range(self.ng), 3)))} Erzeugertripel bijektiv"

    def circle_through(self, pts):
        """pts: drei Punkte (g,v) auf verschiedenen Erzeugern -> Kreisindex."""
        key = tuple(sorted(pts))
        if key not in self.lookup:
            m = np.ones(self.nc, dtype=bool)
            for g, v in pts:
                m &= self.T[:, g] == v
            idx = np.flatnonzero(m)
            assert len(idx) == 1
            self.lookup[key] = int(idx[0])
        return self.lookup[key]

    def points_of(self, c):
        return [(g, int(self.T[c, g])) for g in range(self.ng)]

    def miquel(self, rng, trials):
        """Zufaellige Miquel-Konfigurationen. Rueckgabe (definiert, Verletzungen)."""
        defined = bad = 0
        for _ in range(trials):
            K1 = int(rng.integers(self.nc))
            gens = rng.choice(self.ng, 4, replace=False)
            A, B, C, D = [(int(g), int(self.T[K1, g])) for g in gens]
            # K2 durch A, B, verschieden von K1
            cand = np.flatnonzero((self.T[:, A[0]] == A[1]) & (self.T[:, B[0]] == B[1]))
            K2 = int(rng.choice(cand))
            if K2 == K1:
                continue
            rest = [p for p in self.points_of(K2) if p[0] not in (A[0], B[0])]
            E, Fp = [rest[i] for i in rng.choice(len(rest), 2, replace=False)]
            if len({B[0], C[0], Fp[0]}) < 3:
                continue
            K3 = self.circle_through([B, C, Fp])
            rest = [p for p in self.points_of(K3) if p[0] not in (B[0], C[0], Fp[0])]
            G = rest[int(rng.integers(len(rest)))]
            if len({C[0], D[0], G[0]}) < 3 or len({A[0], D[0], E[0]}) < 3:
                continue
            K4 = self.circle_through([C, D, G])
            K5 = self.circle_through([A, D, E])
            common = [p for p in self.points_of(K4) if self.T[K5, p[0]] == p[1] and p != D]
            if len(common) != 1:
                continue
            H = common[0]
            pts = [A, B, C, D, E, Fp, G, H]
            if len(set(pts)) < 8 or len({E[0], Fp[0], G[0], H[0]}) < 4:
                continue
            defined += 1
            K6 = self.circle_through([E, Fp, G])
            if self.T[K6, H[0]] != H[1]:
                bad += 1
        return defined, bad

    def lemmas_at(self, P, full_c=True):
        """Prueft die bogenfreien Lemmata am Punkt P=(g,a). Rueckgabe: dict Name -> (ok, Info)."""
        q, T, M = self.q, self.T, self.M
        g, a = P
        res = {}
        Z = np.flatnonzero(T[:, g] == a)            # Kreise durch P
        E = np.flatnonzero(T[:, g] != a)            # uebrige Kreise
        tang = (M == 1)
        # (F1) an P: Beruehrung in P ist Aequivalenz, Klassen der Groesse q, ueberdecken
        R = tang[np.ix_(Z, Z)] | np.eye(len(Z), dtype=bool)
        R2 = (R.astype(np.int32) @ R.astype(np.int32)) > 0
        trans = bool(np.all(R2 <= R))
        classes = {tuple(np.flatnonzero(R[i])) for i in range(len(Z))}
        sizes = {len(c) for c in classes}
        cover = True
        notg = [p for p in range(self.ng * q) if p // q != g]
        for c in classes:
            s = self.X[Z[list(c)]].sum(axis=0)
            if not np.all(s[notg] == 1):
                cover = False
        res["F1"] = (trans and sizes == {q} and len(classes) == q and cover,
                     f"{len(classes)} Klassen, Groessen {sorted(sizes)}")
        B = np.zeros((q, len(Z)), dtype=np.int32)
        for k, c in enumerate(sorted(classes)):
            B[k, list(c)] = 1
        Tz = tang[np.ix_(Z, E)].astype(np.int32)    # q^2 x (q^3-q^2)
        # (F2): jedes Bueschel in P enthaelt genau einen Beruehrer jedes E
        BT = B @ Tz
        res["F2"] = (bool(np.all(BT == 1)), f"Werte {sorted(set(BT.ravel().tolist()))}")
        # (F3): je zwei E != E' hoechstens zwei gemeinsame Beruehrer durch P
        G = Tz.T @ Tz
        np.fill_diagonal(G, 0)
        vals = np.bincount(G.ravel())
        res["F3"] = (G.max() <= 2, "Verteilung " + str({i: int(v) for i, v in enumerate(vals) if v}))
        # (Q) Qvist in der Ableitung: Punkt w (nicht auf g), E durch nicht w: Kreise durch P,w beruehrend E: 0 oder 2
        XZ = self.X[Z]                               # q^2 x Punkte
        W = XZ.T @ Tz                                # Punkte x E: Kreise durch P und w, die E beruehren
        onE = self.X[E].T.astype(bool)               # Punkte x E
        mask = np.ones(W.shape, dtype=bool)
        mask[[p for p in range(self.ng * q) if p // q == g]] = False
        offE = mask & ~onE
        vq = sorted(set(W[offE].tolist()))
        res["Q"] = (set(vq) <= {0, 2}, f"Werte {vq}")
        # V(a)
        ra = Tz.sum(axis=1)
        res["Va"] = (bool(np.all(ra == q * (q - 1))), f"Werte {sorted(set(ra.tolist()))}")
        # V(b): C != C' in Z mit zweitem gemeinsamen Punkt: genau q-1 gemeinsame Beruehrer in E
        H = Tz @ Tz.T
        Mz = M[np.ix_(Z, Z)]
        sel = (Mz == 2)
        vb = sorted(set(H[sel].tolist()))
        res["Vb"] = (vb == [q - 1], f"Werte {vb}, Paare {int(sel.sum() // 2)}")
        # V(c): Tripel paarweise mit zweitem Punkt, kein gemeinsamer zweiter Punkt: genau ein Beruehrer aller drei
        vc = set()
        ntrip = 0
        Zl = list(Z)
        TzB = Tz.astype(bool)
        pairs = np.argwhere(np.triu(sel, 1))
        for i, j in pairs:
            # zweiter Punkt w von Z[i] ∩ Z[j]
            ci, cj = Z[i], Z[j]
            w = [(h, int(T[ci, h])) for h in range(self.ng) if h != g and T[ci, h] == T[cj, h]]
            assert len(w) == 1
            hw, vw = w[0]
            ks = np.flatnonzero(sel[i] & sel[j])
            ks = ks[ks > j]
            ks = ks[T[Z[ks], hw] != vw]
            if len(ks) == 0:
                continue
            Wv = TzB[i] & TzB[j]
            cnt = TzB[ks] @ Wv.astype(np.int32)
            ntrip += len(ks)
            vc.update(cnt.tolist())
            if not full_c and ntrip > 20000:
                break
        res["Vc"] = (sorted(vc) == [1], f"Werte {sorted(vc)}, Tripel {ntrip}")
        # V(d): C in Z, u nicht auf g: genau q-1 Kreise aus E durch u beruehren C
        D = Tz @ self.X[E]                           # q^2 x Punkte
        vd = sorted(set(D[:, notg].ravel().tolist()))
        res["Vd"] = (vd == [q - 1], f"Werte {vd}")
        return res
