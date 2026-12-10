"""SDP-RESTMENGE: Geometrie, Symmetriegruppe, Variablenklassen (Claude Code, 10.12.2026).

V = F_q^4 als Indizes 0..q^4-1 (x = sum c_i q^i), Lage Lambda (q+2 Spalten, L = J),
K = Vereinigung der Sekantenebenen U_ij, A = {0} u (V \\ K).
G = linearer Stabilisator von Lambda (als Menge projektiver Punkte) inkl. Skalare F_q^*.
Körper wie im Repo (scripts/fernziel/ideen/abnahme_k4l_bau_check.py): F_p; F_9 = F_3[x]/(x^2+1).
"""
import importlib.util
import itertools
import os

import numpy as np

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "k4l", os.path.join(_here, "..", "ideen", "abnahme_k4l_bau_check.py"))
_k4l = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_k4l)

# Lagen und Zeugen aus docs/fernziel/R3_TQ_RESTMENGE_CHATGPT.md §1.3 (unverändert übernommen)
LAGEN = {
    (5, "FC"): [(1,0,0,0),(1,1,1,1),(1,2,4,3),(1,3,4,2),(1,4,1,4),(0,0,0,1),(0,1,0,0)],
    (5, "FD"): [(1,2,1,3),(1,0,1,3),(1,0,0,4),(1,3,2,1),(1,1,2,1),(1,0,3,2),(1,4,1,2)],
    (5, "random"): [(1,2,3,1),(0,1,2,2),(1,3,2,0),(1,3,4,2),(1,3,3,2),(1,4,2,1),(1,0,1,1)],
    (7, "FC"): [(1,0,0,0),(1,1,1,1),(1,2,4,1),(1,3,2,6),(1,4,2,1),(1,5,4,6),(1,6,1,6),(0,0,0,1),(0,1,0,0)],
    (9, "FC"): [(1,0,0,0),(1,1,1,1),(1,2,1,2),(1,3,2,6),(1,4,6,7),(1,5,3,8),(1,6,2,3),(1,7,3,4),(1,8,6,5),(0,0,0,1),(0,1,0,0)],
    # SDP-RESTMENGE-2 (10.12.2026): q = 4 FC wie in der Abnahme (Kubik + (0,0,0,1), (0,1,0,0));
    # q = 8 FC und q = 11 FC aus R3_TQ_RESTMENGE_CHATGPT.md §1.3 (unverändert übernommen).
    (4, "FC"): [(1,0,0,0),(1,1,1,1),(1,2,3,1),(1,3,2,1),(0,0,0,1),(0,1,0,0)],
    (8, "FC"): [(1,0,0,0),(1,1,1,1),(1,2,4,3),(1,3,5,4),(1,4,6,5),(1,5,7,6),(1,6,2,7),(1,7,3,2),(0,0,0,1),(0,1,0,0)],
    (11, "FC"): [(1,0,0,0),(1,1,1,1),(1,2,4,8),(1,3,9,5),(1,4,5,9),(1,5,3,4),(1,6,3,7),(1,7,5,2),(1,8,9,6),(1,9,4,3),(1,10,1,10),(0,0,0,1),(0,1,0,0)],
}
ZEUGEN = {
    (5, "FC"): [(0,0,0,0),(1,4,3,4),(4,4,2,3),(4,4,1,0),(4,1,3,3),(2,3,0,3),(0,4,4,3),(4,2,4,0),(0,3,1,3)],
    (5, "FD"): [(0,0,0,0),(0,0,2,0),(0,3,0,2),(3,1,4,3),(3,1,2,3),(0,0,2,1),(3,3,4,1),(3,1,2,2),(4,3,2,4)],
    (5, "random"): [(0,0,0,0),(0,2,1,4),(1,2,4,2),(1,4,3,0),(1,1,4,0),(0,4,2,3),(3,4,2,0),(2,4,1,3),(1,3,0,0)],
    (7, "FC"): [(0,0,0,0),(3,6,0,3),(4,4,5,2),(0,6,1,1),(2,1,2,0),(6,2,5,5),(1,5,1,0),(3,0,2,6),(2,2,4,3),(3,6,3,0),(0,0,3,4),(1,4,6,4),(5,3,5,0)],
    (8, "FC"): [(0,0,0,0),(6,3,2,4),(6,5,7,0),(6,6,3,3),(0,3,4,3),(0,5,1,7),(0,0,2,7),(0,5,3,0),(0,6,5,4),(6,5,5,7),(6,0,6,7),(6,0,4,0),(0,6,6,5),(6,6,0,2),(6,3,1,5),(0,3,7,2)],
    (11, "FC"): [(0,0,0,0),(5,0,7,0),(8,7,8,0),(8,7,4,10),(3,3,9,2),(6,1,5,1),(10,7,2,0),(10,4,4,0),(2,3,3,0),(2,6,1,0),(5,3,5,0),(6,9,9,0),(0,6,5,3),(2,6,8,4),(0,9,3,4),(4,6,6,0)],
    (9, "FC"): [(0,0,0,0),(1,6,0,7),(8,0,3,6),(4,0,6,3),(7,0,8,4),(3,6,4,3),(6,0,1,2),(7,6,1,6),(0,3,7,7),(0,6,5,5),(6,3,8,6),(5,3,2,3),(6,6,3,4),(4,6,2,8),(2,0,5,7),(2,3,0,5),(3,3,6,8),(8,6,8,2),(3,0,2,1),(8,3,1,4),(5,6,6,1),(2,6,7,0),(4,3,4,1),(1,0,7,5),(7,3,3,2),(5,0,4,8),(1,3,5,0)],
}


class Geo:
    def __init__(self, q, lage):
        self.q, self.lage = q, lage
        if q in _k4l.MODS or q in (2, 3, 5, 7):
            add, mul = _k4l.field(q)
        else:  # SDP-RESTMENGE-2: Primkörper F_q (z. B. q = 11), Z/qZ
            assert all(q % p for p in range(2, q)), "nur Primzahl oder Körper aus abnahme_k4l_bau_check.py"
            add, mul = (lambda a, b: (a + b) % q), (lambda a, b: (a * b) % q)
        self.ADD = np.array([[add(a, b) for b in range(q)] for a in range(q)], dtype=np.int64)
        self.MUL = np.array([[mul(a, b) for b in range(q)] for a in range(q)], dtype=np.int64)
        self.NEG = np.array([int(np.where(self.ADD[a] == 0)[0][0]) for a in range(q)])
        self.INV = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.INV[a] = int(np.where(self.MUL[a] == 1)[0][0])
        self.n = q ** 4
        self.pw = q ** np.arange(4)
        self.C = np.array(list(itertools.product(range(q), repeat=4)))[:, ::-1].copy()  # C[x] Koordinaten
        assert all(self.enc(self.C[x]) == x for x in range(self.n))
        self.lam = [tuple(v) for v in LAGEN[(q, lage)]]
        # Differenz-/Summentabellen
        self.NEGV = self.enc(self.NEG[self.C])
        # Sekantenebenen
        planes = []
        for a, b in itertools.combinations(self.lam, 2):
            P = set()
            for s in range(q):
                for t in range(q):
                    P.add(self.enc(self.ADD[self.MUL[s, np.array(a)], self.MUL[t, np.array(b)]]))
            planes.append(frozenset(P))
        J = len(self.lam) * (len(self.lam) - 1) // 2
        assert len(set(planes)) == J and all(len(P) == q * q for P in planes), "L != J"
        self.inK = np.zeros(self.n, dtype=bool)
        for P in planes:
            self.inK[list(P)] = True
        self.inA = ~self.inK
        self.inA[0] = True
        self.A = np.where(self.inA)[0]

    def enc(self, c):
        c = np.asarray(c)
        return (c * self.pw).sum(axis=-1)

    def sub(self, x, y):
        return self.enc(self.ADD[self.C[x], self.NEG[self.C[y]]])

    def addv(self, x, y):
        return self.enc(self.ADD[self.C[x], self.C[y]])

    # --- lineare Algebra über F_q ---
    def matvec(self, M, v):
        r = []
        for i in range(4):
            s = 0
            for j in range(4):
                s = self.ADD[s, self.MUL[M[i][j], v[j]]]
            r.append(int(s))
        return tuple(r)

    def solve(self, X, y):
        """Löse X c = y (X: Liste von 4 Spaltenvektoren). None, falls singulär."""
        q = self.q
        M = [[X[j][i] for j in range(4)] + [y[i]] for i in range(4)]
        for col in range(4):
            piv = next((r for r in range(col, 4) if M[r][col]), None)
            if piv is None:
                return None
            M[col], M[piv] = M[piv], M[col]
            iv = self.INV[M[col][col]]
            M[col] = [int(self.MUL[iv, e]) for e in M[col]]
            for r in range(4):
                if r != col and M[r][col]:
                    f = M[r][col]
                    M[r] = [int(self.ADD[e, self.NEG[self.MUL[f, p]]]) for e, p in zip(M[r], M[col])]
        return [M[i][4] for i in range(4)]

    def inverse(self, X):
        cols = []
        for e in range(4):
            ev = [1 if i == e else 0 for i in range(4)]
            c = self.solve(X, ev)
            if c is None:
                return None
            cols.append(c)
        return [[cols[j][i] for j in range(4)] for i in range(4)]  # Zeilenform

    def mat_from_cols(self, cols):
        return [[cols[j][i] for j in range(4)] for i in range(4)]

    def matmul(self, A, B):
        return [[self._dot([A[i][k] for k in range(4)], [B[k][j] for k in range(4)])
                 for j in range(4)] for i in range(4)]

    def _dot(self, u, v):
        s = 0
        for a, b in zip(u, v):
            s = self.ADD[s, self.MUL[a, b]]
        return int(s)

    def projnorm(self, v):
        v = tuple(int(x) for x in v)
        f = next(x for x in v if x)
        iv = self.INV[f]
        return tuple(int(self.MUL[iv, x]) for x in v)

    def projnorm_mat(self, M):
        flat = [x for row in M for x in row]
        f = next(x for x in flat if x)
        iv = self.INV[f]
        return tuple(int(self.MUL[iv, x]) for x in flat)

    def stabilizer(self):
        """Projektiver Stabilisator von Lambda (Punktmenge) über Rahmen-Abbildungen; dann x Skalare."""
        lam = [self.projnorm(v) for v in self.lam]
        lamset = set(lam)

        def frame(pts):
            X = list(pts[:4])
            if self.inverse(X) is None:
                return None
            a = self.solve(X, pts[4])
            if a is None or any(x == 0 for x in a):
                return None
            return a
        src = None
        for pts in itertools.permutations(lam, 5):
            a = frame(pts)
            if a is not None:
                src, alpha = pts, a
                break
        Xinv = self.inverse(list(src[:4]))
        found = {}
        for img in itertools.permutations(lam, 5):
            b = frame(img)
            if b is None:
                continue
            mu = [int(self.MUL[b[i], self.INV[alpha[i]]]) for i in range(4)]
            Y = [tuple(int(self.MUL[mu[i], c]) for c in img[i]) for i in range(4)]
            M = self.matmul(self.mat_from_cols(Y), Xinv)
            if all(self.projnorm(self.matvec(M, v)) in lamset for v in lam):
                found[self.projnorm_mat(M)] = M
        P = list(found.values())
        G = []
        for M in P:
            for c in range(1, self.q):
                G.append([[int(self.MUL[c, x]) for x in row] for row in M])
        return len(P), G

    def perms(self, G):
        """Permutationen von V für jedes g in G."""
        out = np.zeros((len(G), self.n), dtype=np.int64)
        for k, M in enumerate(G):
            Mn = np.array(M)
            # (M x)_i = sum_j M_ij x_j
            acc = np.zeros((self.n, 4), dtype=np.int64)
            for j in range(4):
                prod = self.MUL[Mn[:, j][None, :], self.C[:, j][:, None]]  # n x 4
                acc = self.ADD[acc, prod]
            out[k] = self.enc(acc)
        return out

    def frobenius_perms(self):
        """SDP-RESTMENGE-2: Permutationen x -> sigma^k(x) (koordinatenweise Frobenius c -> c^p), k = 0..e-1.

        Nur zulässig, wenn sigma die projektive Punktmenge von Lambda erhält (geprüft); sigma ist additiv
        und bildet F_q-Unterräume auf Unterräume ab, erhält also K, die Hyperebenen und die Packungen.
        """
        q = self.q
        p = next(r for r in range(2, q + 1) if q % r == 0)
        e = round(np.log(q) / np.log(p))
        assert p ** e == q
        frob = np.arange(q)
        for _ in range(p - 1):
            frob = self.MUL[frob, np.arange(q)]
        assert sorted(frob.tolist()) == list(range(q)) and frob[0] == 0 and frob[1] == 1
        lamset = {self.projnorm(v) for v in self.lam}
        assert {self.projnorm(tuple(int(frob[c]) for c in v)) for v in self.lam} == lamset, \
            "Frobenius erhält Lambda nicht"
        phi = self.enc(frob[self.C])
        out = [np.arange(self.n)]
        for _ in range(e - 1):
            out.append(phi[out[-1]])
        return np.array(out)

    def hyperplanes(self):
        """Projektive Normalen u; Rückgabe: Liste Boolean-Masken {x: u.x = 0}."""
        us = sorted({self.projnorm(self.C[x]) for x in range(1, self.n)})
        masks = []
        for u in us:
            acc = np.zeros(self.n, dtype=np.int64)
            for j in range(4):
                acc = self.ADD[acc, self.MUL[u[j], self.C[:, j]]]
            masks.append(acc == 0)
        return us, masks
