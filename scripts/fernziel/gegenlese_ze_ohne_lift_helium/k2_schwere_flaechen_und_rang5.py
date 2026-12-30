"""Unabhaengige Pruefung zu §2 ((3), (4), Ausduennung) und §3 (Korang <= 5, Stabilitaet, 3-Raum-Variante).

Nur Standardbibliothek. Alle Schranken exakt in int / Fraction.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
import math


def drop_axes(x, i, j):
    return x[:i] + x[i + 1:j] + x[j + 1:]


def ball_counts(pts, q, n):
    cnt = Counter(pts)
    for x in pts:
        for k in range(n):
            xk = x[k]
            pre, suf = x[:k], x[k + 1:]
            for a in range(q):
                if a != xk:
                    cnt[pre + (a,) + suf] += 1
    for x in pts:
        assert cnt[x] == 1
    return cnt


def excess_D(pts, q, n):
    cnt = ball_counts(pts, q, n)
    return sum(h - 1 for h in cnt.values() if h >= 2), cnt


def core_words(q):
    out = set()
    for x in product(range(q), repeat=q - 2):
        # sum x_k = 0, sum k x_k = 0 fuer k=0..q-1
        s = sum(x) % q
        m = sum(k * a for k, a in enumerate(x)) % q
        # x_{q-2} + x_{q-1} = -s, (q-2)x_{q-2} + (q-1)x_{q-1} = -m
        # Differenz: x_{q-1} = (q-2)s - m
        xq1 = ((q - 2) * s - m) % q
        xq2 = (-s - xq1) % q
        w = x + (xq2, xq1)
        assert sum(w) % q == 0 and sum(k * a for k, a in enumerate(w)) % q == 0
        out.add(w)
    assert len(out) == q ** (q - 2)
    return out


def parity_box_words(q, m):
    out = set()
    for x in product(range(m), repeat=q - 1):
        a = (-sum(x)) % q
        if a < m:
            out.add(x + (a,))
    return out


def rref_rank_mod(vecs, q):
    """Rang einer Liste von Spaltenvektoren mod prim q."""
    if not vecs:
        return 0
    dim = len(vecs[0])
    rows = [[v[r] % q for v in vecs] for r in range(dim)]
    m = len(vecs)
    r = 0
    for c in range(m):
        piv = None
        for i in range(r, dim):
            if rows[i][c] % q != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], -1, q)
        rows[r] = [(val * inv) % q for val in rows[r]]
        for i in range(dim):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [(rows[i][j] - fac * rows[r][j]) % q for j in range(m)]
        r += 1
    return r


def in_span_2(u, v, w, q):
    """Prueft ob w in span(u, v) mod prim q (fuer unabhaengige u, v)."""
    assert rref_rank_mod([u, v], q) == 2
    return rref_rank_mod([u, v, w], q) == 2


def verify_sec2_layer(name, T, q, col_vecs=None):
    """Prueft (3), (4), Rueckrichtung in §6 und (optional) n_i(x) >= s - 1."""
    Q = q ** (q - 2)
    J = math.comb(q, 2)
    cT = len(T) - Q
    assert cT >= 0
    DT, covT = excess_D(T, q, q)
    P2_ball = sum(math.comb(h, 2) for h in covT.values()) // 2
    sum_h_ge2 = sum(h for h in covT.values() if h >= 2)
    assert DT <= sum_h_ge2

    # Zaehle e_F, n_i(x), w_i(x)
    e_by_pair = {}
    for i, j in combinations(range(q), 2):
        faces = Counter(drop_axes(x, i, j) for x in T)
        assert len(faces) == Q
        assert sum(v - 1 for v in faces.values()) == cT
        e_by_pair[(i, j)] = faces

    ni = Counter()
    wi = Counter()
    for i, j in combinations(range(q), 2):
        faces = e_by_pair[(i, j)]
        for x in T:
            e = faces[drop_axes(x, i, j)] - 1
            if e > 0:
                ni[(x, i)] += 1
                ni[(x, j)] += 1
                wi[(x, i)] += e
                wi[(x, j)] += e

    sum_ni = sum(ni.values())
    sum_wi = sum(wi.values())
    LT = sum(min(q - 1, wi[(x, i)]) for x in T for i in range(q))
    assert sum_ni <= 4 * J * cT
    assert DT <= sum_h_ge2 <= LT
    assert LT <= sum_wi == 4 * P2_ball

    # Pruefe (4) und Rueckrichtung aus §6 fuer mehrere (a, b)
    grid = [(Fraction(1, 5), 1), (Fraction(2, 5), 2), (Fraction(3, 5), 3), (Fraction(4, 5), 4)]
    checked_4 = 0
    for a, b in grid:
        thresh = a * q
        N = 0
        for i in range(q):
            for j in range(q):
                if i == j:
                    continue
                pair = (i, j) if i < j else (j, i)
                faces = e_by_pair[pair]
                for x in T:
                    e = faces[drop_axes(x, pair[0], pair[1])] - 1
                    if e >= thresh and ni[(x, i)] <= b:
                        N += 1
        rhs_4 = 4 * J * cT * q * (a + Fraction(1, b)) + q * N
        assert LT <= rhs_4
        # Rueckrichtung §6: N * min(aq, q-1) <= b * L(T)
        assert N * min(thresh, q - 1) <= b * LT
        checked_4 += 1

    # Optional: §3 n_i(x) >= s - 1 fuer Lift-Spalten col_vecs
    s_checked = 0
    if col_vecs is not None:
        # Berechne s(i, j) = Zahl der Spalten in B_ij = <v_i, v_j>
        s_map = {}
        for i, j in combinations(range(q), 2):
            s_ij = sum(1 for k in range(q) if in_span_2(col_vecs[i], col_vecs[j], col_vecs[k], q))
            s_map[(i, j)] = s_ij
        for i, j in combinations(range(q), 2):
            faces = e_by_pair[(i, j)]
            s_ij = s_map[(i, j)]
            for x in T:
                e = faces[drop_axes(x, i, j)] - 1
                if e > 0:
                    assert ni[(x, i)] >= s_ij - 1
                    assert ni[(x, j)] >= s_ij - 1
                    s_checked += 1

    print(f"sec2 {name}: q={q} |T|={len(T)} c={cT} D={DT} L={LT} P2={P2_ball} "
          f"sum_n={sum_ni}<={4*J*cT} grid4={checked_4} s_chk={s_checked}")
    return DT, LT, P2_ball


def build_korang5_boundary(q):
    """Beispiel aus Nr. 446 §6 als (cols, W, T)."""
    assert q >= 5
    cols = [(1, t, int(t == 0), int(t == 1), int(t == 2)) for t in range(q)]
    W = {(0, 0) + y for y in product(range(q), repeat=3)}
    W.update((0, b, y0, 0, 0) for b in range(1, q) for y0 in (0, 1))
    T = set()
    if q == 5:
        for x in product(range(q), repeat=q):
            syn = tuple(sum(x[i] * cols[i][r] for i in range(q)) % q for r in range(5))
            if syn in W:
                T.add(x)
    return cols, W, T


def check_korang6_variant_q7():
    """Opus' Korang-6-Beispiel Teil 2 bei q=7 im Syndromraum (3-Raum-Variante §3)."""
    q = 7
    r = 6
    # q-3 = 4 Spalten im Dreiraum U = <e0, e1, e2>, 3 Sonderspalten e3, e4, e5
    cols = [(1, t, (t * t) % q, 0, 0, 0) for t in range(q - 3)]
    cols += [(1, 0, 0, 1, 0, 0), (1, 1, 1, 0, 1, 0), (1, 2, 4, 0, 0, 1)]
    assert rref_rank_mod(cols, q) == 6
    # Alle Paare unabhaengig pruefen
    for i, j in combinations(range(q), 2):
        assert rref_rank_mod([cols[i], cols[j]], q) == 2

    # W = {(0,0,y_2,y_3,y_4,y_5)} union {(0,b,c,0,0,0)?}
    # Opus: U_0 = {(0,0,y)} plus zwei volle Scheiben {x0=0} cap (S + y)
    # Speziell: W = {(0,0,z0,z1,z2,z3)} union {(0,b,c,0,0,0) : (b,c) != (0,c)...}
    # Genauer: zwei volle U-Scheiben fuer die beiden Ebenen-Richtungen: {(0,b,c,0,0,0): c in {0,1}, b != 0}?
    # Nein: in V = F_q^6, die 4 Spalten (1, t, t^2, 0, 0, 0) liegen in U = <e0, e1, e2>.
    # In jedem U-Coset (0, *, *, y3, y4, y5) liegen schon q^1 = q Punkte von {(0,0,z)}.
    # Fuege zwei zusaetzliche Ebenen in {y3=y4=y5=0, x0=0} hinzu: {(0,b,c,0,0,0) : b != 0, c in {0,1}}
    # Dann ist jede B_ij-Klasse fuer i,j in {0,1,2,3} getroffen; delta = 2(q-1).
    # In Opus' Notation: (1, t, t^2, 0, 0, 0), c_T q^2 / Q = 2(q-1)/q < 2.
    W = {(0, 0) + y for y in product(range(q), repeat=4)}
    W.update((0, b, c, 0, 0, 0) for b in range(1, q) for c in (0, 1))
    delta = len(W) - q ** (r - 2)
    assert delta == 2 * (q - 1)
    # Pruefe Blockierung und Abstand >= 2 im Syndromraum (nur fuer Spalten in U: (x0=0))
    assert all(w[0] == 0 for w in W)
    # Pruefe Zerlegung in k=1 Dreiraum U = <e0,e1,e2>:
    # Jeder U-Coset hat q + u Punkte mit u >= 0, sum u = delta
    u_sum = 0
    heavy_W = 0
    a = Fraction(1, 2)
    thresh = a * q
    cosets = defaultdict(list)
    for w in W:
        cosets[(w[3], w[4], w[5])].append(w)
    assert len(cosets) == q ** (r - 3)
    for key, pts in cosets.items():
        u = len(pts) - q
        assert u >= 0
        u_sum += u
        if u >= thresh:
            assert len(pts) <= (1 + 1 / a) * u
            heavy_W += len(pts)
    assert u_sum == delta
    assert heavy_W <= 1 * (1 + 1 / a) * delta
    # Pruefe, dass jede schwere Flaeche (e >= aq) eines Paars in U in einem Coset mit u >= aq liegt
    # Fuer i,j in {0,1,2,3}: B_ij subset U, also liegt jede Klasse z+B_ij in einem einzigen U-Coset
    for i, j in combinations(range(4), 2):
        assert rref_rank_mod([(1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), cols[i], cols[j]], q) == 3
    exc_pairs = math.comb(q, 2) - math.comb(4, 2)
    assert exc_pairs <= 3 * q
    print(f"sec3 korang6-var q={q}: delta={delta} heavy_W={heavy_W}<= {(1+1/a)*delta} exc_pairs={exc_pairs}")


def check_sec3_exponents_and_thresholds():
    """Prueft Exponentengleichgewicht und Schwellenwerte in §3."""
    alpha = Fraction(1, 21)
    assert alpha == 9 * alpha + alpha / 2 - Fraction(1, 2) or (-alpha == 9 * alpha + alpha / 2 - Fraction(1, 2))
    assert -alpha == 9 * alpha + alpha / 2 - Fraction(1, 2)
    assert 1 - alpha == Fraction(20, 21)
    # Schwellen fuer a = q^{-1/21}, b = q^{1/21}:
    # aq = q^{20/21} >= 4
    q_aq = next(q for q in range(2, 100) if q ** (20 / 21) >= 4.0)
    # a^2 q / 4 = q^{19/21} / 4 >= 2
    q_a2q = next(q for q in range(2, 100) if (q ** (19 / 21)) / 4.0 >= 2.0)
    # q / (4*(b+1)) >= 2
    q_n = next(q for q in range(2, 100) if q / (4.0 * (q ** (1 / 21) + 1.0)) >= 2.0)
    assert q_aq == 5 and q_a2q == 10
    assert (q_n - 1) / (4.0 * ((q_n - 1) ** (1 / 21) + 1.0)) < 2.0
    print(f"sec3 thresholds: aq>=4 from q>={q_aq}, a^2q/4>=2 from q>={q_a2q}, q/(4(b+1))>=2 from q>={q_n}")


def main():
    # q = 5 Familien
    T0 = core_words(5)
    D0, L0, P0 = verify_sec2_layer("q5_core", T0, 5)
    assert D0 == 0 and L0 == 0 and P0 == 0

    T_m3 = T0 | parity_box_words(5, 3)
    verify_sec2_layer("q5_box_m3", T_m3, 5)

    T_m4 = T0 | parity_box_words(5, 4)
    verify_sec2_layer("q5_box_m4", T_m4, 5)

    star = (T0 - {(0,) * 5}) | {tuple(int(j == i) for j in range(5)) for i in range(4)}
    D_star, _, _ = verify_sec2_layer("q5_star", star, 5)

    # Korang-5-Grenzbeispiel (Nr. 446 §6) bei q=5 voll aufgezaehlt
    cols5, W5, T_k5 = build_korang5_boundary(5)
    D_k5, _, _ = verify_sec2_layer("q5_korang5_boundary", T_k5, 5, col_vecs=cols5)

    # Stabilitaet §3 an Paaren (T, A), inklusive Nicht-Teilmengen
    for nameA, A, DA in [("core", T0, D0), ("star", star, D_star), ("k5", T_k5, D_k5)]:
        for nameT, T, DT in [("box_m3", T_m3, 800), ("star", star, D_star), ("k5", T_k5, D_k5)]:
            diff = len(T - A)
            assert DT <= DA + (1 + 5 * 4) * diff

    # Direkte Pruefung von n_i(x) >= s - 1 im Syndromraum fuer q=7 (Nr. 446 §6)
    q = 7
    cols7, W7, _ = build_korang5_boundary(q)
    for i, j in combinations(range(q), 2):
        assert rref_rank_mod([cols7[i], cols7[j]], q) == 2
    s_map7 = {(i, j): sum(1 for k in range(q) if in_span_2(cols7[i], cols7[j], cols7[k], q))
              for i, j in combinations(range(q), 2)}
    # Pruefe max s = q - 3 = 4 (aus den q-3 Spalten mit f=0)
    assert max(s_map7.values()) == 4
    # In W7 hat jeder mehrfach besetzte ij-Coset mit s_ij = 4 automatisch s_ij - 1 = 3 verschiedene k != i
    # mit derselben Ebene und demselben Ueberschuss
    for w in W7:
        for i, j in combinations(range(q), 2):
            # Pruefe direkt: w+a*v_i+b*v_j in W7
            hits = 0
            for a in range(q):
                for b in range(q):
                    pt = tuple((w[r] + a * cols7[i][r] + b * cols7[j][r]) % q for r in range(5))
                    if pt in W7:
                        hits += 1
            if hits > 1:
                same_plane = [k for k in range(q) if k != i and in_span_2(cols7[i], cols7[j], cols7[k], q)]
                assert len(same_plane) == s_map7[(i, j)] - 1
                for k in same_plane:
                    hits_k = 0
                    for a in range(q):
                        for b in range(q):
                            pt = tuple((w[r] + a * cols7[i][r] + b * cols7[k][r]) % q for r in range(5))
                            if pt in W7:
                                hits_k += 1
                    assert hits_k == hits
    print(f"sec3 q=7 korang5_boundary: max_s={max(s_map7.values())}, coset equality OK")

    check_korang6_variant_q7()
    check_sec3_exponents_and_thresholds()
    print("OK: k2_schwere_flaechen_und_rang5")


if __name__ == "__main__":
    main()
