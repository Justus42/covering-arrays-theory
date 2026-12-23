"""Lemma Z und Nelsons Mittelungsargument. Exakte Kontrollen zu LEMMA_Z_NELSON_FABLE.md.

Teil A  Nelsons Seite (Staerke 2, k = v+2): Identitaeten (1) und (2) aus divergence/Proof.md
        (cbnnexus/covering-array-excess, Commit d7887e2) an kleinen Covering Arrays, in ganzen Zahlen.
Teil B  Lineares Woerterbuch (Satz N1): fuer G in F_q^(2 x n) ist m_rs der Zeilen lambda*G gleich der
        Kugelzahl u(w) des Kerns S = ker G am Syndrom R(lambda - mu); (2) geht in (N2) ueber.
Teil C  Duale Identitaet (N2) punktweise an den vorhandenen Arrays:  A u = 2J + 2 alpha - 2u.
Teil D  Farbgemittelte Identitaet (Satz N3) je Ankerpaar, Faserdefekt K (exakt rational),
        Ganzzahligkeitsschranke (Lemma N4), Energieaufteilung.
Teil E  Zwei Zentren: Symmetriedefekt der punktierten Profilmatrix R(s,s') = u(x_s, sigma_s') je Ankerpaar
        (im dualen Netz waere R(s,s') = R(s',s), das ist Nelsons P_rs = P_sr).
Teil F  Gebrochene Loesung: f = 1/q^2 erfuellt (N2) mit alpha = 0.
Teil G  Netzrueckzuege (Satz N6): S_W ueberdeckt alle Flaechen genau dann, wenn das duale Array A_W die
        Staerke 2 hat; d = Q*E; Flaechengroessen = Q-fache Zellgroessen. Konstruierte Beispiele (q = 3, 5),
        Negativkontrolle, und CA(4250; 5, 7, 5) als Rueckzug einer CA(34; 2, 7, 5).
Nur ganze und rationale Zahlen, ausser den als Gleitkomma gekennzeichneten Quotienten. Keine Suche.
"""
import sys
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
FZ = ROOT / "scripts" / "fernziel"
MOD = FZ / "kriterium_b_naben/modelle"
INPUTS = [
    (3, MOD / "CA_33_3_5_3_s1.txt"),
    (3, MOD / "CA_34_3_5_3_s1.txt"),
    (3, FZ / "streifen_reparatur_dot/CA35.txt"),
    (3, MOD / "CA_36_3_5_3_s1.txt"),
    (3, MOD / "CA_40_3_5_3_s1.txt"),
    (3, FZ / "streifen_reparatur_dot/CA45-plus.txt"),
    (3, FZ / "streifen_reparatur_dot/CA45-minus.txt"),
    (4, MOD / "CA_380_4_6_4_s1.txt"),
    (4, MOD / "CA_420_4_6_4_s1.txt"),
    (5, ROOT / "results/phase7/CA_4250_5_7_5.txt"),
]


# ---------------------------------------------------------------- Teil A: Nelsons Seite
def greedy_ca2(v, k):
    """Deterministisches Covering Array der Staerke 2 (gieriges Auffuellen, keine Minimalitaet)."""
    need = {(i, j, a, b) for i, j in combinations(range(k), 2) for a in range(v) for b in range(v)}
    rows = []
    while need:
        i, j, a, b = min(need)
        row = [None] * k
        row[i], row[j] = a, b
        for c in range(k):
            if row[c] is None:
                best = max(range(v), key=lambda s: (sum(
                    1 for c2 in range(k) if row[c2] is not None and
                    ((min(c, c2), max(c, c2), s, row[c2]) if c < c2 else (c2, c, row[c2], s)) in need), -s))
                row[c] = best
        rows.append(tuple(row))
        for i2, j2 in combinations(range(k), 2):
            need.discard((i2, j2, row[i2], row[j2]))
    return rows


def nelson_side(v, rows):
    """Prueft (1) und (2) fuer ein Array mit k = v+2 Spalten. Zeilen duerfen sich wiederholen."""
    k = v + 2
    N = len(rows)
    E = N - v * v
    Bm = np.zeros((N, k * v), dtype=np.int64)
    for r, row in enumerate(rows):
        for i, a in enumerate(row):
            Bm[r, i * v + a] = 1
    gram = Bm.T @ Bm
    col = np.repeat(np.arange(k), v)
    cross = (col[:, None] != col[None, :]).astype(np.int64)
    D = gram - v * np.eye(k * v, dtype=np.int64) - cross          # D_xx = e_x, D_xy = d_xy, sonst 0
    assert (gram[cross == 1] >= 1).all(), "Deckung"
    same = (col[:, None] == col[None, :]) & (np.arange(k * v)[:, None] != np.arange(k * v)[None, :])
    assert (D[same] == 0).all()
    m = Bm @ Bm.T
    J = np.ones((N, N), dtype=np.int64)
    P = m - J - v * np.eye(N, dtype=np.int64)
    e = np.diag(D)
    h = Bm @ e
    Dx = D - np.diag(e)
    R = np.einsum("rx,xy,ry->r", Bm, Dx, Bm)
    assert (P.sum(axis=1) == v - E + h).all(), "(1) Zeilensumme"
    assert ((P * P).sum(axis=1) == R - v + 2 + E - h).all(), "(1) Quadratsumme"
    Y = Bm @ D
    rhs = Y @ Bm.T + (2 + E) * J - h[:, None] - h[None, :]
    assert (v * P + P @ P == rhs).all(), "(2)"
    pos = int(((P > 0) & (np.eye(N) == 0)).sum())
    neg = int((P < 0).sum())
    return dict(N=N, E=E, pos=pos, neg=neg, hmax=int(h.max()))


# ---------------------------------------------------------------- gemeinsame Groessen im Wuerfel
def field(q, rows):
    f = np.zeros((q,) * (q + 2), dtype=np.int64)
    f[tuple(np.asarray(rows).T)] = 1
    return f


def ball(f):
    """u = L f: Zahl der Zeilen auf den n Geraden durch w (eine Zeile w selbst zaehlt n-mal)."""
    return sum(f.sum(axis=i, keepdims=True) for i in range(f.ndim)) + 0 * f


def alpha(f):
    n = f.ndim
    return sum(f.sum(axis=p, keepdims=True) - 1 for p in combinations(range(n), 2)) + 0 * f


def nbr(g, axes=None):
    """Summe ueber die Hamming-Nachbarn (in den angegebenen Achsen)."""
    axes = range(g.ndim) if axes is None else axes
    return sum(g.sum(axis=i, keepdims=True) - g for i in axes)


def check_n2(q, f):
    n = q + 2
    u, al = ball(f), alpha(f)
    assert (nbr(u) == 2 * comb(n, 2) + 2 * al - 2 * u).all(), "(N2)"
    assert (nbr(u - 1) + 2 * (u - 1) == 2 * (q + 1) + 2 * al).all(), "(N2) in tau"
    return u, al


# ---------------------------------------------------------------- Teil B: lineares Woerterbuch
def linear_dictionary(q, G):
    """G: 2 x n ueber F_q (q prim), Spalten ungleich 0. Array = {lambda G}, S = ker G."""
    n = len(G[0])
    lam = list(product(range(q), repeat=2))
    rows = [tuple((l0 * G[0][i] + l1 * G[1][i]) % q for i in range(n)) for l0, l1 in lam]
    f = np.zeros((q,) * n, dtype=np.int64)
    idx = np.indices((q,) * n)
    s0 = sum(G[0][i] * idx[i] for i in range(n)) % q
    s1 = sum(G[1][i] * idx[i] for i in range(n)) % q
    f[(s0 == 0) & (s1 == 0)] = 1
    u = ball(f)
    al = sum(f.sum(axis=p, keepdims=True) - 1 for p in combinations(range(n), 2)) + 0 * f
    assert (nbr(u) == n * (n - 1) + 2 * al - 2 * u).all(), "(N2) allgemein"
    # Vertreter je Syndrom: erster Punkt in lexikographischer Reihenfolge
    rep = {}
    for w in product(range(q), repeat=n):
        key = (int(s0[w]), int(s1[w]))
        if key not in rep:
            rep[key] = w
    v, N = q, q * q
    Bm = np.zeros((N, n * v), dtype=np.int64)
    for r, row in enumerate(rows):
        for i, a in enumerate(row):
            Bm[r, i * v + a] = 1
    m = Bm @ Bm.T
    gram = Bm.T @ Bm
    col = np.repeat(np.arange(n), v)
    cross = (col[:, None] != col[None, :]).astype(np.int64)
    D = gram - v * np.eye(n * v, dtype=np.int64) - cross
    BDB = Bm @ D @ Bm.T
    checked = 0
    for a, (l0, l1) in enumerate(lam):
        for b, (m0, m1) in enumerate(lam):
            if a == b:
                continue
            d0, d1 = (l0 - m0) % q, (l1 - m1) % q
            w = rep[((-d1) % q, d0)]                       # Syndrom R(lambda - mu)
            assert m[a, b] == u[w], "m_rs = u(w)"
            assert BDB[a, b] == 2 * al[w], "B D B^t = 2 alpha"
            checked += 1
    simple = all(int(f.sum(axis=i).max()) <= 1 for i in range(n))
    return checked, simple, int(al.max())


# ---------------------------------------------------------------- Teil D: Ankerfarben
def frac_basis(Dm):
    """Pivotspalten der exakten Zeilenstufenform: unabhaengige Spalten von Psi (Kern D = Kern Psi)."""
    k = len(Dm)
    a = [[Fraction(int(x)) for x in row] for row in Dm]
    piv, r = [], 0
    for c in range(k):
        p = next((i for i in range(r, k) if a[i][c] != 0), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        inv = 1 / a[r][c]
        a[r] = [x * inv for x in a[r]]
        for i in range(k):
            if i != r and a[i][c] != 0:
                fac = a[i][c]
                a[i] = [x - fac * y for x, y in zip(a[i], a[r])]
        piv.append(c)
        r += 1
    return piv


def frac_solve(Dm, Mm):
    """Loest Dm * Z = Mm exakt (Dm quadratisch, regulaer). Rueckgabe: Liste von Zeilen (Fraction)."""
    k = len(Dm)
    a = [[Fraction(int(x)) for x in Dm[i]] + [Fraction(int(x)) for x in Mm[i]] for i in range(k)]
    for c in range(k):
        p = next(r for r in range(c, k) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        inv = 1 / a[c][c]
        a[c] = [x * inv for x in a[c]]
        for r in range(k):
            if r != c and a[r][c] != 0:
                fac = a[r][c]
                a[r] = [x - fac * y for x, y in zip(a[r], a[c])]
    return [row[k:] for row in a]


def anchor(q, f, I0):
    """Farbgemittelte Groessen zum Ankerpaar I0. Rueckgabe exakter Kennzahlen."""
    n = q + 2
    rest = [i for i in range(n) if i not in I0]
    psi = np.transpose(f, rest + list(I0))                 # Form (q,)*q + (q, q)
    ax = range(q)
    Bq, c2 = q**q, q * q
    g = nbr(psi, ax)                                       # g_sigma(x) = Nachbarn von x mit Farbe sigma
    eps = sum(psi.sum(axis=p, keepdims=True) - 1 for p in combinations(ax, 2)) + 0 * psi
    Ps, Gs, Es = psi.reshape(Bq, c2), g.reshape(Bq, c2), eps.reshape(Bq, c2)
    Dm, M, W, EE = Ps.T @ Ps, Ps.T @ Gs, Gs.T @ Gs, Ps.T @ Es
    Tsz = Ps.sum(axis=0)
    assert (M == M.T).all()
    assert (W == q * (q - 1) * Tsz[:, None] - q * M + 2 * EE).all(), "(N3a)"
    bas = frac_basis(Dm.tolist())                          # Projektor auf span(Psi) ueber eine Basis
    Db, Mb = Dm[np.ix_(bas, bas)], M[bas, :]
    Z = frac_solve(Db.tolist(), Mb.tolist())               # D_bb^{-1} M_b
    Mbl = Mb.tolist()
    trK = Fraction(int(np.trace(W))) - sum(Fraction(Mbl[i][j]) * Z[i][j]
                                           for i in range(len(bas)) for j in range(c2))
    # Kontrolle der Zerlegung in Gleitkomma: K = Rest^t Rest mit Rest = g - Psi_b D_bb^{-1} M_b
    Zf = np.array([[float(x) for x in row] for row in Z])
    rest_g = Gs - Ps[:, bas] @ Zf
    Kf = rest_g.T @ rest_g
    assert abs(float(trK) - np.trace(Kf)) <= 1e-6 * max(1.0, float(trK))
    eigmin = float(np.linalg.eigvalsh(Kf).min())
    # Gesamtstreuung der g_sigma um ihr Mittel
    colsum = Gs.sum(axis=0)
    var_tot = Fraction(int(np.trace(W))) - Fraction(int((colsum * colsum).sum()), Bq)
    # Ganzzahligkeitsschranke: Klassen = Punkte mit gleicher Farbmenge
    key = (Ps * (1 << np.arange(c2, dtype=object))[None, :]).sum(axis=1)
    lb = Fraction(0)
    classes = {}
    for x, kx in enumerate(key):
        classes.setdefault(int(kx), []).append(x)
    frac_pairs = tot_pairs = 0
    for members in classes.values():
        s = Gs[members].sum(axis=0)
        size = len(members)
        for val in s.tolist():
            fr = Fraction(val % size, size)
            lb += size * fr * (1 - fr)
            tot_pairs += 1
            frac_pairs += fr != 0
    assert lb <= trK, "Lemma N4"
    multi = int((Ps.sum(axis=1) > 1).sum())
    return dict(trK=trK, trW=int(np.trace(W)), var=var_tot, lb=lb, eigmin=eigmin, multi=multi, rank=len(bas),
                frac_pairs=frac_pairs, tot_pairs=tot_pairs, classes=len(classes), trE=int(np.trace(EE)),
                trM=int(np.trace(M)))


# ---------------------------------------------------------------- Teil E: zwei Zentren
def two_centres(q, rows, f, u):
    """Symmetriedefekt von R(s,s') = u(x_s, sigma_s') ueber alle Ankerpaare.

    Gezaehlt werden geordnete Zeilenpaare mit verschiedenen Ankerfarben, bei denen beide Punkte
    (x_s, sigma_s') und (x_s', sigma_s) keine Zeilen sind."""
    n = q + 2
    R_ = np.asarray(rows)
    out = []
    for I0 in combinations(range(n), 2):
        rest = [i for i in range(n) if i not in I0]
        ut = np.transpose(u, rest + list(I0))
        ft = np.transpose(f, rest + list(I0))
        idx = tuple(R_[:, c][:, None] for c in rest) + tuple(R_[:, c][None, :] for c in I0)
        Rm = ut[idx].astype(np.int32)                       # Rm[s, s'] = u(x_s, sigma_s')
        free = ft[idx] == 0
        ok = free & free.T
        tot = int(ok.sum())
        asym = int((ok & (Rm != Rm.T)).sum())
        pos = ok & (Rm >= 2)
        lost = int((pos & (Rm.T <= 1)).sum())
        out.append((asym / max(tot, 1), lost / max(int(pos.sum()), 1), tot))
    return out


# ---------------------------------------------------------------- Teil G: Netzrueckzuege
def is_ca2(rows, v):
    k = len(rows[0])
    return all(len({(r[i], r[j]) for r in rows}) == v * v for i, j in combinations(range(k), 2))


def cell_sizes(rows, i, j, v):
    c = {}
    for r in rows:
        c[(r[i], r[j])] = c.get((r[i], r[j]), 0) + 1
    return sorted(c.get((a, b), 0) for a in range(v) for b in range(v))


def flat_sizes(f, p):
    return sorted(f.sum(axis=p).ravel().tolist())


def pullback(q, lam, W):
    """Netz der q Klassen a -> det(lam_i, a) auf F_q^2 (q prim), Lambda0(x) = sum x_i lam_i.

    W: Menge von (a0, a1, s1, s2). Rueckgabe: Feld von S_W und die Zeilen des dualen Arrays."""
    n = q + 2
    idx = np.indices((q,) * n)
    a0 = sum(lam[i][0] * idx[i] for i in range(q)) % q
    a1 = sum(lam[i][1] * idx[i] for i in range(q)) % q
    key = ((a0 * q + a1) * q + idx[q]) * q + idx[q + 1]
    f = np.isin(key, [((w[0] * q + w[1]) * q + w[2]) * q + w[3] for w in W]).astype(np.int64)
    dual = [tuple((lam[i][0] * w[1] - lam[i][1] * w[0]) % q for i in range(q)) + (w[2], w[3]) for w in sorted(W)]
    return f, dual


def greedy_W(q, lam):
    """Gierige Ueberdeckung: kleines W, dessen duales Array die Staerke 2 hat (keine Minimalitaet)."""
    cand = list(product(range(q), repeat=4))

    def cells(w):
        r = tuple((lam[i][0] * w[1] - lam[i][1] * w[0]) % q for i in range(q)) + (w[2], w[3])
        return {(i, j, r[i], r[j]) for i, j in combinations(range(q + 2), 2)}
    cs = {w: cells(w) for w in cand}
    need = set().union(*cs.values())
    W = []
    while need:
        w = max(cand, key=lambda c: (len(cs[c] & need), tuple(-t for t in c)))
        W.append(w)
        need -= cs[w]
    return W


def check_pullback(q, f, dual, label):
    n = q + 2
    Q = q**(q - 2)
    ca_s = all(int(f.sum(axis=p).min()) >= 1 for p in combinations(range(n), 2))
    ca_d = is_ca2(dual, q)
    assert ca_s == ca_d, "Satz N6: Deckung"
    assert int(f.sum()) == Q * len(dual)
    for i, j in combinations(range(n), 2):               # Richtungspaar -> Spaltenpaare des dualen Arrays
        if j < q:
            cols = [(q, q + 1)]
        elif i < q:
            cols = [(i, 2 * q + 1 - j)]
        else:
            cols = list(combinations(range(q), 2))
        for c in cols:
            assert flat_sizes(f, (i, j)) == sorted(Q * cell_sizes(dual, c[0], c[1], q)), "Flaechen = Q-fache Zellen"
    E = len(dual) - q * q
    print(f"{label}: duales Array {len(dual)} x {n}, Staerke 2: {'ja' if ca_d else 'nein'}; S_W: N={int(f.sum())}, "
          f"alle 2-Flaechen: {'ja' if ca_s else 'nein'}; d = Q*E = {Q}*{E}; Flaechengroessen = Q-fache "
          f"Zellgroessen fuer alle {comb(n, 2)} Paare")
    return ca_d


def part_g():
    print("== Teil G: Netzrueckzuege (Satz N6)")
    for q in (3, 5):
        lam = [(1, 0), (0, 1)] + [(1, c) for c in range(1, q - 1)]
        W = greedy_W(q, lam)
        f, dual = pullback(q, lam, W)
        assert check_pullback(q, f, dual, f"q={q}, gieriges W")
        r = nelson_side(q, dual)
        print(f"    Nelsons (1), (2) am dualen Array exakt: E={r['E']}, positive Paare={r['pos']}, "
              f"negative Paare={r['neg']}")
        f2, dual2 = pullback(q, lam, W[:-1])
        assert not check_pullback(q, f2, dual2, f"q={q}, eine Zeile von W gestrichen (Negativkontrolle)")
    # CA(4250; 5, 7, 5): Perioden in den Spalten 0..4, Quotient, duales Array
    q, n = 5, 7
    rows = load(q, INPUTS[-1][1])
    f = field(q, rows)
    S = set(rows)
    per = [v for v in product(range(q), repeat=q)
           if all(tuple((r[i] + v[i]) % q for i in range(q)) + r[q:] in S for r in rows)]
    perset = set(per)
    rep = {}
    for x in product(range(q), repeat=q):
        if x not in rep:
            for v in per:
                rep[tuple((x[i] + v[i]) % q for i in range(q))] = x
    pts = sorted(set(rep.values()))
    num = {p: k for k, p in enumerate(pts)}
    lab = np.zeros((q,) * q, dtype=np.int64)
    for x, r0 in rep.items():
        lab[x] = num[r0]
    blocks = []
    for i in range(q):
        lines = np.moveaxis(lab, i, -1).reshape(-1, q)
        cls = sorted({tuple(sorted(l)) for l in lines.tolist()})
        assert all(len(set(c)) == q for c in cls) and len(cls) == q
        assert sorted(x for c in cls for x in c) == list(range(q * q)), "Klasse i zerlegt die Punkte"
        blocks.append({x: k for k, c in enumerate(cls) for x in c})
    for i, j in combinations(range(q), 2):
        flats = np.moveaxis(lab, (i, j), (-2, -1)).reshape(-1, q * q)
        assert all(len(set(fl)) == q * q for fl in flats.tolist()), "2-Flaeche bijektiv auf die Punkte"
    W = sorted({(int(lab[r[:q]]), r[q], r[q + 1]) for r in rows})
    dual = [tuple(blocks[i][w[0]] for i in range(q)) + (w[1], w[2]) for w in W]
    print(f"CA(4250; 5, 7, 5): Periodengruppe in den Spalten 0..4 hat {len(per)} Elemente (Q = {q**(q - 2)}), "
          f"Quotient {len(pts)} Punkte, je Richtung {q} Bloecke zu {q} Punkten, jede 2-Flaeche bijektiv")
    assert len(per) == q**(q - 2) and len(pts) == q * q and len(W) * len(per) == len(rows)
    check_pullback(q, f, dual, "CA(4250; 5, 7, 5), Anker (5, 6)")
    r = nelson_side(q, dual)
    sizes = cell_sizes(dual, q, q + 1, q)
    # Symmetrie von R(s,s') = u(x_s, sigma_s') auf Zeilen, deren Ankerzelle und deren Netzpunkt im dualen
    # Array nur eine Zeile tragen; dort ist R(s,s') die Zahl m_rr' gemeinsamer Symbole der dualen Zeilen
    u = ball(f)
    cnt = {}
    for w in W:
        cnt[w[1:]] = cnt.get(w[1:], 0) + 1
    pcnt = {}
    for w in W:
        pcnt[w[0]] = pcnt.get(w[0], 0) + 1
    single = np.array([cnt[r_[q:]] == 1 and pcnt[int(lab[r_[:q]])] == 1 for r_ in rows])
    R_ = np.asarray(rows)
    Rm = u[tuple(R_[:, c][:, None] for c in range(q)) + (R_[:, q][None, :], R_[:, q + 1][None, :])]
    sub = Rm[np.ix_(single, single)]
    diffcol = (R_[single][:, q][:, None] != R_[single][:, q][None, :]) | \
              (R_[single][:, q + 1][:, None] != R_[single][:, q + 1][None, :])
    assert (sub[diffcol] == sub.T[diffcol]).all(), "R symmetrisch ueber einfachen Zellen"
    dnum = {w: k for k, w in enumerate(W)}
    didx = np.array([dnum[(int(lab[r_[:q]]), r_[q], r_[q + 1])] for r_ in rows])[single]
    D_ = np.asarray(dual)
    mdual = (D_[didx][:, None, :] == D_[didx][None, :, :]).sum(axis=2)
    assert (sub[diffcol] == mdual[diffcol]).all(), "R = m des dualen Arrays"
    print(f"    R(s,s') = u(x_s, sigma_s') ist symmetrisch und gleich m_rr' des dualen Arrays auf den "
          f"{int(single.sum())} Zeilen mit einfacher Ankerzelle und einfachem Netzpunkt "
          f"({int(diffcol.sum())} geordnete Paare verschiedener Farbe)")
    print(f"    duales Array: CA({len(dual)}; 2, 7, 5), E={r['E']} = d/Q = {(len(rows) - q**q)}/{q**(q - 2)}; "
          f"Nelsons (1), (2) exakt; positive Paare={r['pos']}, negative Paare={r['neg']}, max h={r['hmax']}; "
          f"Zellgroessen der Ankerspalten: {sorted(set(sizes))}")


def load(q, path):
    return sorted({tuple(map(int, line.split())) for line in path.read_text().splitlines() if line.strip()})


def report_array(name, q, rows, anchors="alle"):
    n = q + 2
    f = field(q, rows)
    N, B = len(rows), q**q
    d = N - B
    J = comb(n, 2)
    covered = all(int(f.sum(axis=p).min()) >= 1 for p in combinations(range(n), 2))
    simple = all(int(f.sum(axis=i).max()) <= 1 for i in range(n))
    u, al = check_n2(q, f)
    out = f == 0
    tau = (u - 1)[out]
    posm = tau > 0
    a_out = al[out]
    print(f"{name}: q={q} N={N} d={d} d/Q={d * q * q / B:.4f} Deckung={'ja' if covered else 'NEIN'} "
          f"geradeneinfach={'ja' if simple else 'nein'}  (N2) an allen {q**n} Punkten exakt")
    D1 = sum(int((lam * (lam - 1)).sum()) for lam in (f.sum(axis=i) for i in range(n)))   # geordnete Paare, Abstand 1
    soll = (q - 1) * B + (q * q + q - 1) * d - D1
    assert int(tau.sum()) == soll
    print(f"    aussen: sum tau={int(tau.sum())} = (q-1)B+(q^2+q-1)d-D1 mit D1={D1}; Punkte tau>0: {int(posm.sum())}, "
          f"tau=-1: {int((tau < 0).sum())}; Mittel von alpha/(q+1): alle {a_out.mean() / (q + 1):.4f}, "
          f"auf tau>0 {a_out[posm].mean() / (q + 1):.4f}")
    if not covered:
        return
    pairs = list(combinations(range(n), 2))
    res = [anchor(q, f, p) for p in pairs]
    shares = [float(r["trK"] / r["var"]) for r in res]
    lbs = [float(r["lb"] / r["trK"]) if r["trK"] else 1.0 for r in res]
    fr = sum(r["frac_pairs"] for r in res) / sum(r["tot_pairs"] for r in res)
    print(f"    (N3) fuer alle {len(pairs)} Ankerpaare exakt; Faserdefekt Spur K / Streuung: "
          f"min {min(shares):.4f} Mittel {sum(shares) / len(shares):.4f} max {max(shares):.4f}; "
          f"kleinster Eigenwert von K (Gleitkomma): {min(r['eigmin'] for r in res):.2e}")
    print(f"    Ganzzahligkeitsschranke (N4) / Spur K: min {min(lbs):.4f} max {max(lbs):.4f}; "
          f"Anteil nicht ganzzahliger Klassenmittel: {fr:.4f}; Punkte mit mehreren Farben je Anker: "
          f"{min(r['multi'] for r in res)} bis {max(r['multi'] for r in res)}; kleinster Rang von Psi: "
          f"{min(r['rank'] for r in res)} von {q * q}")
    zero = [p for p, r in zip(pairs, res) if r["trK"] == 0]
    if zero:
        print(f"    Ankerpaare mit K = 0 (exakt): {zero}")
    tc = two_centres(q, rows, f, u)
    print(f"    zwei Zentren, je Ankerpaar: Anteil unsymmetrischer Zeilenpaare min {min(t[0] for t in tc):.4f} "
          f"Mittel {sum(t[0] for t in tc) / len(tc):.4f} max {max(t[0] for t in tc):.4f}; positive Seite mit "
          f"nicht positiver Gegenseite: min {min(t[1] for t in tc):.4f} Mittel {sum(t[1] for t in tc) / len(tc):.4f} "
          f"max {max(t[1] for t in tc):.4f}")


def main():
    print("== Teil A: Nelsons Identitaeten (1), (2) an Covering Arrays der Staerke 2 mit k = v+2")
    for v in (3, 4, 5, 7):
        rows = greedy_ca2(v, v + 2)
        r = nelson_side(v, rows)
        r2 = nelson_side(v, rows + rows[:2])                 # mit zwei wiederholten Zeilen
        print(f"v={v} k={v + 2}: N={r['N']} E={r['E']} positive Paare={r['pos']} negative Paare={r['neg']} "
              f"max h={r['hmax']}  (1), (2) exakt; mit zwei Wiederholungen (E={r2['E']}) exakt")

    print("== Teil B: lineares Woerterbuch, m_rs = u(w) und B D B^t = 2 alpha am Syndrom R(lambda-mu)")
    cases = [
        (3, [[1, 0, 1, 1, 1], [0, 1, 1, 2, 0]]),
        (3, [[1, 0, 1, 1, 2], [0, 1, 1, 2, 2]]),
        (5, [[1, 0, 1, 1, 1, 1, 1], [0, 1, 1, 2, 3, 4, 1]]),
        (5, [[1, 0, 1, 1, 1, 1, 2], [0, 1, 1, 2, 3, 4, 0]]),
    ]
    for q, G in cases:
        cnt, simple, amax = linear_dictionary(q, G)
        print(f"q={q} G={G}: {cnt} geordnete Zeilenpaare geprueft, Kern geradeneinfach={'ja' if simple else 'nein'}, "
              f"max alpha={amax}  exakt")

    print("== Teil C bis E: vorhandene Arrays (Zeilen ohne Duplikate)")
    for q, path in INPUTS:
        rows = load(q, path)
        report_array(path.name, q, rows)

    print("== Kontrolle: lineare Kerne (keine Covering Arrays), Faserdefekt und Zwei-Zentren-Abweichung")
    for q, G in cases[:3]:
        n = q + 2
        idx = np.indices((q,) * n)
        s0 = sum(G[0][i] * idx[i] for i in range(n)) % q
        s1 = sum(G[1][i] * idx[i] for i in range(n)) % q
        f = ((s0 == 0) & (s1 == 0)).astype(np.int64)
        rows = [tuple(int(x) for x in w) for w in np.argwhere(f == 1)]
        u, _ = check_n2(q, f)
        good = []
        for p in combinations(range(n), 2):
            det = (G[0][p[0]] * G[1][p[1]] - G[0][p[1]] * G[1][p[0]]) % q
            if det:
                rest = [i for i in range(n) if i not in p]
                psi = np.transpose(f, rest + list(p)).reshape(q**q, q * q)
                g = nbr(np.transpose(f, rest + list(p)), range(q)).reshape(q**q, q * q)
                M, Dm, W = psi.T @ g, psi.T @ psi, g.T @ g
                assert (Dm == np.diag(np.diag(Dm))).all()
                K = W * int(Dm[0, 0]) - M @ M                # alle Klassen gleich gross
                good.append(int(np.abs(K).max()))
        tc = two_centres(q, rows, f, u)
        print(f"q={q} G={G}: {len(good)} Ankerpaare mit unabhaengigen Spalten, max |K| = {max(good)}; "
              f"zwei Zentren: groesster Anteil unsymmetrischer Zeilenpaare {max(t[0] for t in tc):.4f}")

    part_g()

    print("== Teil F: gebrochene Loesung f = 1/q^2 (alle Flaechen Gewicht 1, d = 0)")
    for q in range(2, 12):
        n = q + 2
        uu = Fraction(n * q, q * q)                          # L f = n q / q^2
        assert n * (q - 1) * uu == n * (n - 1) - 2 * uu      # (N2) mit alpha = 0
    print("q = 2..11: (N2) gilt mit u = n/q, alpha = 0, tau = u - 1 = 2/q an jedem Punkt")


if __name__ == "__main__":
    main()
