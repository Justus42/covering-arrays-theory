#!/usr/bin/env python3
"""R1-VIER-SPALTEN, Stufe 1: (L) fuer Einblock-Zeugen im Klassenmodell.

Zeilentyp L (Symbol a, Block B). Erlaubte Vergleichszeilen s zu r: gleiches
Symbol, Blockschnitt t = |B n B'| >= 3, keine Uebereinstimmung ausserhalb
der Bloecke (sonst laege s in einer Faser eines Einheitstripels von r).
n = k - L - L' + t = Zahl der Stellen ausserhalb beider Bloecke.

Variable z(a,b,t) = y(a,b,t) * C(t,3) / (N*M), y = Paarmasse der Klasse
(Typ a, Typ b, Schnitt t), symmetrisch. Mit pi_a = p_a * C(L_a,3):
  (F_a)   sum_{b,t} z(a,b,t)               = pi_a
  (L_a,X) sum_{b,t} z(a,b,t) * chat_X      >= p_a * RHS_X(L_a) / M
  (B)     z(a,b,t) <= C * cap(a,b,t),
          cap = N p_a p_b /(q M) * C(t,3) * hyp(t) * P0(n; q-1).
Klassen X (Spalte j, Symbol sigma != r_j), chat_X = c_X / C(t,3):
  i   j in B, sigma im Wort r      RHS C_q - M/2
  ii  j in B, sigma fehlt in r     RHS C_q                 (L >= 4)
  iii j nicht in B, sigma = a      RHS C_q - M L/2 + (q+1)/(2q) M C(L,2)
  iv  j nicht in B, sigma im Wort  RHS C_q - M/2           (k - L >= 2)
  v   j nicht in B, sigma fehlt    RHS C_q                 (L >= 4)
Das Klassenmodell (g konstant auf jeder Klasse) ist hinreichend: jede
exakt bestaetigte Loesung ist ein gueltiges g. Notwendig fuer jedes g sind
die Summenbedingungen O1, O2 (outer), die ohne P0 auskommen.

Gleitkomma (scipy/HiGHS) dient nur der Kandidatensuche. Bestaetigt wird
exakt rational mit unteren Schranken der Koeffizienten.
"""
from fractions import Fraction as F
from math import comb

from einblock import p0, fall, dec

CLS = ('i', 'ii', 'iii', 'iv', 'v')


def Cq(q):
    return F(q * q - 1, 4 * q)


def rhs(q, M, L):
    k = q + 2
    c = Cq(q)
    M = F(M)
    d = {}
    if L < k:
        d['i'] = c - M / 2
        d['iii'] = c - M * L / 2 + F(q + 1, 2 * q) * M * comb(L, 2)
        if k - L >= 2:
            d['iv'] = c - M / 2
        if L >= 4:
            d['v'] = c
    if L >= 4:
        d['ii'] = c
    return d


def chat(q, L, L2, t):
    """Untere Schranken von chat_X(L; L2, t) (exakt bis auf die P0-Einschl.)."""
    k = q + 2
    n = k - L - L2 + t
    assert n >= 0 and 3 <= t <= min(L, L2)
    den = (q - 1) * p0(n, q - 1)[1]
    d = {}
    if L < k:
        d['iii'] = F(L2 - t, k - L)
        a = F(0)
        if L2 - t > 0:
            a += (L2 - t) * p0(n, q - 2)[0]
        if n > 0:
            a += n * p0(n - 1, q - 2)[0]
        d['i'] = F(L - t, L) * a / ((k - L) * den)
        if k - L >= 2:
            a = F(0)
            if n > 0:
                if L2 - t > 0:
                    a += (L2 - t) * p0(n - 1, q - 2)[0]
                if n > 1:
                    a += (n - 1) * p0(n - 2, q - 2)[0]
            d['iv'] = F(n, k - L) * a / ((k - L - 1) * den)
        if L >= 4:
            d['v'] = (F(n, k - L) * p0(n - 1, q - 2)[0] / den) if n > 0 else F(0)
    if L >= 4:
        d['ii'] = F(L - t, L) * p0(n, q - 2)[0] / den
    return d


def cap_lo(q, M, N, pa, pb, L, L2, t):
    """Untere Schranke der Dominanzkappe fuer z(a,b,t) bei C = 1."""
    k = q + 2
    n = k - L - L2 + t
    hyp = F(comb(L, t) * comb(k - L, L2 - t), comb(k, L2))
    return F(N) * pa * pb / (q * F(M)) * comb(t, 3) * hyp * p0(n, q - 1)[0]


def outer(q, M, L):
    """Notwendige Summenbedingungen fuer (F)+(L) am Typ L, jedes g >= 0.
    b = M C(L,3) ist die Masse von rho_r, gewichtet mit C(t,3).

    O1 (festes j nicht in B, Summe ueber sigma):
        R_iii^+ + (k-L-1)(C_q-M/2)^+ + (L-3) C_q <= b
    O2 (j in B, Mittel ueber j, Summe ueber sigma; t >= 3):
        (k-L)(C_q-M/2)^+ + (L-3) C_q <= b (L-3)/L
    O3 (festes in r fehlendes sigma, Summe ueber alle j; sigma steht in
        jeder Vergleichszeile hoechstens einmal), nur L >= 4:
        k C_q <= b
    O4 (festes sigma = r_i0, Summe ueber j != i0), nur L < k:
        (k-1)(C_q-M/2)^+ <= b
    Rueckgabe Liste der Quotienten linke/rechte Seite (None = entfaellt);
    erfuellt, wenn alle <= 1.
    """
    k = q + 2
    M = F(M)
    c = Cq(q)
    pos = lambda x: x if x > 0 else F(0)
    b = M * comb(L, 3)
    if b == 0:                             # M = 0: linke Seiten positiv
        return [F(2), F(2), F(2), F(2)]
    out = [None, None, None, None]
    o2l = (k - L) * pos(c - M / 2) + (L - 3) * c
    if L > 3:
        out[1] = o2l / (b * F(L - 3, L))
        out[2] = k * c / b
    elif o2l > 0:
        out[1] = F(2)                      # rechte Seite 0, linke positiv
    if L < k:
        r3 = c - M * L / 2 + F(q + 1, 2 * q) * M * comb(L, 2)
        out[0] = (pos(r3) + (k - L - 1) * pos(c - M / 2) + (L - 3) * c) / b
        out[3] = (k - 1) * pos(c - M / 2) / b
    return out


def outer_ok(q, M, L):
    return all(x is None or x <= 1 for x in outer(q, M, L))


class Modell:
    """Klassenmodell zu einem Mitglied (q, M, Ls, p)."""

    def __init__(self, q, M, Ls, p, tsel=None):
        self.q, self.M, self.Ls, self.p = q, F(M), list(Ls), list(p)
        k = self.k = q + 2
        self.N = q ** 3 + q * self.M
        m = self.m = len(Ls)
        self.pi = [p[a] * comb(Ls[a], 3) for a in range(m)]
        self.var = []
        for a in range(m):
            for b in range(a, m):
                lo = max(3, Ls[a] + Ls[b] - k)
                hi = min(Ls[a], Ls[b])
                ts = range(lo, hi + 1)
                if tsel is not None:
                    ts = tsel(Ls[a], Ls[b], lo, hi)
                for t in ts:
                    self.var.append((a, b, t))
        self.rows = []                    # (a, X, rechte Seite p_a RHS / M)
        for a in range(m):
            for X, r in rhs(q, self.M, Ls[a]).items():
                self.rows.append((a, X, p[a] * r / self.M))
        self._co = {}

    def co(self, v):
        """(chat fuer Zeile a, chat fuer Zeile b, Kappe) zur Variablen v."""
        if v not in self._co:
            a, b, t = v
            La, Lb = self.Ls[a], self.Ls[b]
            ca = chat(self.q, La, Lb, t)
            cb = ca if a == b else chat(self.q, Lb, La, t)
            cp = cap_lo(self.q, self.M, self.N, self.p[a], self.p[b],
                        La, Lb, t)
            self._co[v] = (ca, cb, cp)
        return self._co[v]

    # ------------------------------------------------ Gleitkomma (Suche)
    def lp(self, mode, C=None):
        """mode 'minC': kleinstes C; mode 'slack': groesste gemeinsame
        relative Reserve s der (L)-Zeilen (bei Kappen C, falls gegeben).
        Rueckgabe (status, wert, z als Liste float)."""
        import numpy as np
        from scipy.optimize import linprog
        from scipy.sparse import coo_matrix
        nv = len(self.var)
        m = self.m
        rows = [(a, X, r) for (a, X, r) in self.rows if r > 0]
        rowidx = {(a, X): i for i, (a, X, _) in enumerate(rows)}
        rsc = {(a, X): float(r) for (a, X, r) in rows}
        ri, ci, va = [], [], []          # Ungleichungen  A x <= b
        ei, ej, ev = [], [], []          # Gleichungen
        nub = len(rows)
        capf = [0.0] * nv
        for j, v in enumerate(self.var):
            a, b, t = v
            ca, cb, cp = self.co(v)
            capf[j] = float(cp)
            for (x, cx) in ((a, ca),) + (((b, cb),) if b != a else ()):
                sc = float(self.pi[x])
                ei.append(x); ej.append(j); ev.append(1.0 / sc)
                for X, c in cx.items():
                    if c != 0 and (x, X) in rowidx:
                        ri.append(rowidx[(x, X)]); ci.append(j)
                        va.append(-float(c) / rsc[(x, X)])
        bub = [-1.0] * nub
        beq = [1.0] * m
        extra = nv                       # Zusatzvariable (C oder s)
        cost = np.zeros(nv + 1)
        bounds = [(0, None)] * nv
        if mode == 'minC':
            cost[extra] = 1.0
            for j in range(nv):          # z_j - C cap_j <= 0
                ri.append(nub + j); ci.append(j); va.append(1.0)
                ri.append(nub + j); ci.append(extra); va.append(-capf[j])
            bub = bub + [0.0] * nv
            nrow = nub + nv
            bounds = bounds + [(0, None)]
        else:
            cost[extra] = -1.0
            for i in range(nub):         # -T + s <= -rhs
                ri.append(i); ci.append(extra); va.append(1.0)
            nrow = nub
            if C is not None:
                bounds = [(0, float(C) * capf[j]) for j in range(nv)]
            bounds = bounds + [(None, 1.0)]
        A = coo_matrix((va, (ri, ci)), shape=(nrow, nv + 1)).tocsr()
        Ae = coo_matrix((ev, (ei, ej)), shape=(m, nv + 1)).tocsr()
        res = linprog(cost, A_ub=A, b_ub=bub, A_eq=Ae, b_eq=beq,
                      bounds=bounds, method='highs')
        if res.status != 0:
            return res.status, None, None
        return 0, float(res.x[extra]), [float(x) for x in res.x[:nv]]

    # ------------------------------------------------ exakte Bestaetigung
    def exact(self, zf, C=None, drop=1e-13):
        """Aus der Gleitkommaloesung zf eine rationale Loesung bauen und
        exakt pruefen. Rueckgabe (ok, kleinste relative (L)-Reserve,
        Zahl der Traegervariablen, Text)."""
        m = self.m
        z = {}
        for j, v in enumerate(self.var):
            x = zf[j]
            a, b, t = v
            if x > drop * float(max(self.pi[a], self.pi[b])):
                z[v] = F(x)
        if C is not None:
            C = F(C)
            for v in z:
                z[v] = min(z[v], C * self.co(v)[2] * F(9999, 10000))
        # (F) exakt herstellen: je Typ a eine Reparaturspalte
        res = []
        for a in range(m):
            s = sum(x for v, x in z.items() if a in (v[0], v[1]))
            res.append(self.pi[a] - s)
        chosen = []
        for a in range(m):
            cand = sorted((v for v in z if a in (v[0], v[1])
                           and v not in chosen),
                          key=lambda v: (v[0] != v[1], -z[v]))
            if not cand:
                return False, None, len(z), 'keine Reparaturspalte'
            chosen.append(cand[0])
        # exaktes m x m System  Inz * delta = res
        A = [[F(1 if x in (v[0], v[1]) else 0) for v in chosen] + [res[x]]
             for x in range(m)]
        for c in range(m):
            pr = next((r for r in range(c, m) if A[r][c] != 0), None)
            if pr is None:
                return False, None, len(z), 'Reparatursystem singulaer'
            A[c], A[pr] = A[pr], A[c]
            A[c] = [x / A[c][c] for x in A[c]]
            for r in range(m):
                if r != c and A[r][c] != 0:
                    A[r] = [x - A[r][c] * y for x, y in zip(A[r], A[c])]
        for c in range(m):
            z[chosen[c]] += A[c][m]
        for v, x in z.items():
            if x < 0:
                return False, None, len(z), 'negativ nach Reparatur'
            if C is not None and x > C * self.co(v)[2]:
                return False, None, len(z), 'Kappe verletzt nach Reparatur'
        for a in range(m):
            assert sum(x for v, x in z.items() if a in (v[0], v[1])) == self.pi[a]
        T = {(a, X): F(0) for (a, X, _) in self.rows}
        for v, x in z.items():
            a, b, t = v
            ca, cb, _ = self.co(v)
            for X, c in ca.items():
                T[(a, X)] += x * c
            if b != a:
                for X, c in cb.items():
                    T[(b, X)] += x * c
        worst = None
        ok = True
        for (a, X, r) in self.rows:
            sl = (T[(a, X)] - r) / self.pi[a]
            if worst is None or sl < worst[0]:
                worst = (sl, a, X)
            if sl < 0:
                ok = False
        return ok, worst, len(z), 'ok' if ok else '(L) verletzt'


# ------------------------------------------------------------ Feinklassen
# Fuer C = unendlich (K_2) darf g von der vollen Bahn des Zeilenpaars
# abhaengen. Massgeblich sind neben t:
#   u  = #{j in B ohne B' : s_j kommt in r vor},
#   e  = #{j ausserhalb   : s_j fehlt in r},
#   u', e' entsprechend mit vertauschten Rollen;  d = u - e = u' - e'.
# Beitraege je Vergleichszeile (geteilt durch C(t,3)), exakt rational:
#   i: u/(L(k-L))  ii: (L-t-u)/(L(L-3))  iii: (L'-t)/(k-L)
#   iv: (n-e)/((k-L)(k-L-1))  v: e/((k-L)(L-3)).
# Zulaessig (Lemma, per Aufzaehlung fuer q = 5 geprueft):
#   0<=u<=L-t, 0<=u'<=L'-t, 0<=e,e'<=n, d>=3-t, nicht (n=1, d=e=e'=0).

def fzul(q, L, L2, t, d, e, f):
    k = q + 2
    n = k - L - L2 + t
    if not (3 <= t <= min(L, L2) and n >= 0):
        return False
    if not (0 <= e <= n and 0 <= f <= n and d >= 3 - t):
        return False
    if not (0 <= d + e <= L - t and 0 <= d + f <= L2 - t):
        return False
    if n == 1 and d == 0 and e == 0 and f == 0:
        return False
    return True


def fcoef(q, L, L2, t, u, e):
    k = q + 2
    n = k - L - L2 + t
    c = {}
    if L < k:
        c['i'] = F(u, L * (k - L))
        c['iii'] = F(L2 - t, k - L)
        if k - L >= 2:
            c['iv'] = F(n - e, (k - L) * (k - L - 1))
        if L >= 4:
            c['v'] = F(e, (k - L) * (L - 3))
    if L >= 4:
        c['ii'] = F(L - t - u, L * (L - 3))
    return c


def _pick(lo, hi, extra=()):
    s = {lo, hi, (lo + hi) // 2, lo + 1, hi - 1} | set(extra)
    return sorted(x for x in s if lo <= x <= hi)


def fklassen(q, L, L2):
    """Auswahl zulaessiger Feinklassen (t, d, e, e') zum Typenpaar."""
    k = q + 2
    tlo, thi = max(3, L + L2 - k), min(L, L2)
    out = []
    for t in _pick(tlo, thi, (tlo + 2, tlo + 5, thi - 3)):
        n = k - L - L2 + t
        dlo, dhi = max(3 - t, -n), min(L - t, L2 - t)
        for d in _pick(dlo, dhi, (0,)):
            elo = max(0, -d)
            for e in _pick(elo, min(n, L - t - d)):
                for f in _pick(elo, min(n, L2 - t - d)):
                    if L == L2 and f < e:
                        continue
                    if fzul(q, L, L2, t, d, e, f):
                        out.append((t, d, e, f))
    return out


def k2_system(q, M, Ls, p=None):
    """Lineares System fuer (F)+(L) mit Feinklassen. p fest (Liste) oder
    frei (None: p_L sind Variablen, Momentgleichungen kommen hinzu).
    Rueckgabe (Spaltenbeschreibung, A_eq, b_eq, A_ge, b_ge) exakt, als
    duenne Zeilen {Spalte: Wert}.  Ungleichungen: A_ge x >= b_ge."""
    k = q + 2
    M = F(M)
    m = len(Ls)
    cols = []
    if p is None:
        cols = [('p', a) for a in range(m)]
    zc = []
    for a in range(m):
        for b in range(a, m):
            for cl in fklassen(q, Ls[a], Ls[b]):
                zc.append((a, b) + cl)
    off = len(cols)
    cols = cols + [('z',) + c for c in zc]
    Aeq, beq, Age, bge = [], [], [], []
    if p is None:
        A2 = F(fall(k, 2) * (q + M), q * q + M)
        A3 = F(fall(k, 3) * (1 + M), q * q + M)
        Aeq.append({a: F(1) for a in range(m)}); beq.append(F(1))
        Aeq.append({a: F(fall(Ls[a], 2)) for a in range(m)}); beq.append(A2)
        Aeq.append({a: F(fall(Ls[a], 3)) for a in range(m)}); beq.append(A3)
    R = [rhs(q, M, L) for L in Ls]
    Frow = [dict() for _ in range(m)]
    Lrow = {(a, X): dict() for a in range(m) for X in R[a] if R[a][X] > 0}
    for j, c in enumerate(zc):
        a, b, t, d, e, f = c
        col = off + j
        ca = fcoef(q, Ls[a], Ls[b], t, d + e, e)
        cb = fcoef(q, Ls[b], Ls[a], t, d + f, f)
        if a == b:
            ks = set(ca) | set(cb)
            ca = {X: (ca.get(X, 0) + cb.get(X, 0)) / 2 for X in ks}
            parts = ((a, ca),)
        else:
            parts = ((a, ca), (b, cb))
        for x, cx in parts:
            Frow[x][col] = F(1)
            for X, v in cx.items():
                if v != 0 and (x, X) in Lrow:
                    Lrow[(x, X)][col] = F(v)
    for a in range(m):
        if p is None:
            Frow[a][a] = -F(comb(Ls[a], 3))
            Aeq.append(Frow[a]); beq.append(F(0))
        else:
            Aeq.append(Frow[a]); beq.append(p[a] * comb(Ls[a], 3))
    for (a, X), row in Lrow.items():
        r = R[a][X] / M
        if p is None:
            row[a] = -r
            Age.append(row); bge.append(F(0))
        else:
            Age.append(row); bge.append(p[a] * r)
    return cols, Aeq, beq, Age, bge


def k2_float(cols, Aeq, beq, Age, bge):
    """Kandidat per HiGHS (Spalten und Zeilen skaliert). Rueckgabe x oder
    None. Nur Suche; Ergebnis wird mit k2_exakt bestaetigt."""
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    n = len(cols)
    cs = np.ones(n)
    for row in Aeq + Age:
        for j, v in row.items():
            cs[j] = max(cs[j], 0.0)
    # Spaltenskalierung: groesster Betrag je Spalte auf 1
    mx = np.zeros(n)
    rows = [(r, b, 0) for r, b in zip(Aeq, beq)] + \
           [(r, b, 1) for r, b in zip(Age, bge)]
    rs = []
    for r, b, _ in rows:
        s = max([abs(float(v)) for v in r.values()] + [abs(float(b))])
        rs.append(s if s > 0 else 1.0)
    for i, (r, b, _) in enumerate(rows):
        for j, v in r.items():
            mx[j] = max(mx[j], abs(float(v)) / rs[i])
    mx[mx == 0] = 1.0
    def mat(sel, sign):
        ri, ci, va, bb = [], [], [], []
        i2 = 0
        for i, (r, b, kind) in enumerate(rows):
            if kind != sel:
                continue
            for j, v in r.items():
                ri.append(i2); ci.append(j)
                va.append(sign * float(v) / rs[i] / mx[j])
            bb.append(sign * float(b) / rs[i])
            i2 += 1
        return coo_matrix((va, (ri, ci)), shape=(i2, n)).tocsr(), bb
    Ae, be = mat(0, 1.0)
    Au, bu = mat(1, -1.0)
    res = linprog(np.zeros(n), A_ub=Au, b_ub=bu, A_eq=Ae, b_eq=be,
                  bounds=[(0, None)] * n, method='highs')
    if res.status != 0:
        return None
    return [float(x) / mx[j] for j, x in enumerate(res.x)]


def k2_exakt(cols, Aeq, beq, Age, bge, keep):
    """Exaktes Simplexverfahren auf den Spalten keep. Rueckgabe x (dict
    Spalte -> Fraction) oder None. Die Loesung wird nachgerechnet."""
    from einblock import simplex
    keep = sorted(keep)
    pos = {j: i for i, j in enumerate(keep)}
    def dense(row):
        d = [F(0)] * len(keep)
        for j, v in row.items():
            if j in pos:
                d[pos[j]] = v
        return d
    A1 = [dense(r) for r in Aeq]
    A2 = [[-v for v in dense(r)] for r in Age]
    st, val, x = simplex([F(0)] * len(keep), A1, beq, A2, [-b for b in bge])
    if st != 'opt':
        return None
    sol = {j: x[pos[j]] for j in keep if x[pos[j]] != 0}
    assert all(v > 0 for v in sol.values())
    for r, b in zip(Aeq, beq):
        assert sum(v * sol.get(j, 0) for j, v in r.items()) == b
    for r, b in zip(Age, bge):
        assert sum(v * sol.get(j, 0) for j, v in r.items()) >= b
    return sol
