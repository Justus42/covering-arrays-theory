#!/usr/bin/env python3
"""T4-X-EBENE: Pruefer zur Kreuzregel und zum Bogen-Ausschluss.

Nur Standardbibliothek. Deterministisch, kein Seed.

Teil A  q = 3, echter Code {x in Z_3^5 : sum x = 0}: alle Schichten, alle
        Aussenwoerter K, alle Fixpunkte P auf K. Geprueft werden die
        Schritte (i)-(vi) des Beweises von Satz K und die gemeinsame
        Verteilung von (k, t).
Teil B  miquelsche Laguerre-Ebenen, q prim: die Lemmata, die nur ein Oval
        K_O in der Ableitung brauchen (Paritaet, B1, B2, B3, Kovarianz),
        dazu das Viereck, die Antiregularitaet aller Punkte von x_inf^perp
        und X = pi(p_i, p_j).
Teil C  reine Arithmetik: Momente, f-Identitaet, kleinste moegliche
        Summe t*k gegen den erzwungenen Wert, fuer ungerade q <= 99.
Teil D  Achtpunkt-Bedingung (keine drei konkurrenten Sehnen disjunkter
        Paare) auf Kegelschnitten von PG(2,q), q = 7, 11, 13.
"""
import sys
from itertools import combinations, product
from collections import Counter


# ---------------------------------------------------------------- Teil A
def part_a():
    q = 3
    code = [w for w in product(range(q), repeat=5) if sum(w) % q == 0]
    assert len(code) == q ** 4
    tot = Counter()
    joint_types = Counter()
    for s in range(5):                      # Schichtspalte
        gens = [c for c in range(5) if c != s]
        for b in range(q):
            layer = [tuple(w[c] for c in gens) for w in code if w[s] == b]
            assert len(layer) == q ** 3
            outer = [tuple(w[c] for c in gens) for w in code if w[s] != b]
            for K in outer:
                assert max(sum(x == y for x, y in zip(K, w)) for w in layer) <= 3
                for g in range(q + 1):      # Fixpunkt P = (g, K[g])
                    res = one_arc(q, layer, K, g)
                    joint_types[res] += 1
                    tot['faelle'] += 1
    print('A q=3 Code: Faelle (Schicht, K, P) =', tot['faelle'])
    for jt, n in sorted(joint_types.items()):
        print('A   gemeinsame Verteilung (k,t)->Anzahl:', dict(jt), 'in', n, 'Faellen')


def one_arc(q, layer, K, g):
    """Alle Schritte von Satz K fuer Ebene `layer`, Bogen K, Punkt auf Erzeuger g."""
    n = q + 1
    O = [c for c in range(n) if c != g]
    Zc = [w for w in layer if w[g] == K[g]]
    Ec = [w for w in layer if w[g] != K[g]]
    assert len(Zc) == q * q and len(Ec) == q ** 3 - q * q

    def agr(u, v, cols):
        return sum(u[c] == v[c] for c in cols)
    T = [C for C in Zc if agr(C, K, O) == 1]
    assert len(T) == q
    assert all(agr(C, K, O) <= 2 for C in Zc)
    joint = Counter()
    s_t = s_k = s_tt = s_kk = s_tk = b3 = odd = 0
    for E in Ec:
        k = agr(E, K, O)
        t = sum(1 for C in T if agr(C, E, range(n)) == 1)
        assert k <= 3 and t <= 3 and (t - k) % 2 == 0
        joint[(k, t)] += 1
        s_t += t; s_k += k; s_tt += t * t; s_kk += k * k; s_tk += t * k
        b3 += t * (t - 1) * (t - 2) // 6
        odd += k % 2
    assert s_t == s_k == q * q * (q - 1)
    assert s_tt == s_kk == q * (q - 1) * (2 * q - 1)
    assert s_tk == q * q * (q - 1)
    assert b3 == q * (q - 1) * (q - 2) // 6
    assert odd == q * (q - 1) * (2 * q - 1) // 3
    ne = sum(v for (k, t), v in joint.items() if k != t)
    assert 2 * ne == q * (q - 1) ** 2
    return tuple(sorted(joint.items()))


# ---------------------------------------------------------------- Teil B
def miquel(q):
    """Kreise (a,b,c) -> Wort der Laenge q+1: Stellen x in F_q, dann 'inf' mit Wert a."""
    return {(a, b, c): tuple((a * x * x + b * x + c) % q for x in range(q)) + (a,)
            for a in range(q) for b in range(q) for c in range(q)}


def part_b(q, full):
    L = miquel(q)
    words = list(L.values())
    n = q + 1
    g = q                                   # Erzeuger 'inf', P = (inf, 0)
    O = list(range(q))
    Zc = [w for w in words if w[g] == 0]    # Geraden y = bx + c
    Ec = [w for w in words if w[g] != 0]

    def agr(u, v):
        return sum(x == y for x, y in zip(u, v))
    # Vorberechnung: Beruehrung Z x E
    touch = {C: {E for E in Ec if agr(C, E) == 1} for C in Zc}
    for C in Zc:
        assert len(touch[C]) == q * (q - 1)             # B1 je Kreis
    # Ovale K_O: Parabeln (alle V-Ovale der desarguesschen Ebene, Segre)
    ovals = [(1, 0, 0), (2, 1, 3 % q), ((q - 1), 2 % q, 1)]
    for (a, b, c) in ovals:
        KO = tuple((a * x * x + b * x + c) % q for x in range(q))
        T = [C for C in Zc if sum(C[x] == KO[x] for x in O) == 1]
        assert len(T) == q
        assert all(sum(C[x] == KO[x] for x in O) <= 2 for C in Zc)
        # ein Kreis je Buendel (Steigung), keine drei konkurrent
        assert len({(C[1] - C[0]) % q for C in T}) == q
        s_t = s_tt = s_tk = b3 = 0
        for E in Ec:
            k = sum(E[x] == KO[x] for x in O)
            t = sum(1 for C in T if E in touch[C])
            assert (t - k) % 2 == 0                      # (i) Paritaet
            s_t += t; s_tt += t * t; s_tk += t * k
            b3 += t * (t - 1) * (t - 2) // 6
        assert s_t == q * q * (q - 1)                    # B1
        assert s_tt - s_t == q * (q - 1) ** 2            # 2*B2
        assert b3 == q * (q - 1) * (q - 2) // 6          # B3
        assert s_tk == q * q * (q - 1)                   # (v) Kovarianz
    # B2/B3 fuer beliebige Geraden: zwei nicht parallele -> q-1 gemeinsame
    # Beruehrkreise ausserhalb P; drei paarweise nicht parallele, nicht
    # konkurrente -> genau einer (Antiregularitaet von P)
    lines = Zc if full else Zc[::3]
    for C1, C2 in combinations(lines, 2):
        par = agr(C1, C2) == 1
        com = touch[C1] & touch[C2]
        assert len(com) == (0 if par else q - 1)
    cnt3 = 0
    trip = combinations(lines, 3) if full else combinations(Zc[::5], 3)
    for C1, C2, C3 in trip:
        if agr(C1, C2) == 1 or agr(C1, C3) == 1 or agr(C2, C3) == 1:
            continue
        conc = any(C1[x] == C2[x] == C3[x] for x in O)
        com = touch[C1] & touch[C2] & touch[C3]
        assert len(com) == (0 if conc else 1)
        cnt3 += 1
    # Viereck und Antiregularitaet (nur klein): Punkte x_inf, Laguerre-Punkte,
    # Kreise; Geraden: Erzeuger und Beruehrbueschel.
    info = ''
    if full:
        info = gq_check(q, words)
    print(f'B q={q}: Paritaet, B1, B2, B3, Kovarianz an {len(ovals)} Ovalen OK; '
          f'Paare/Tripel von Geraden OK ({cnt3} Tripel){info}')


def gq_check(q, words):
    n = q + 1
    pts = [('p', c, s) for c in range(n) for s in range(q)]
    cir = [('c',) + w for w in words]
    X = ('x',)
    V = [X] + pts + cir
    idx = {v: i for i, v in enumerate(V)}

    def col(u, v):
        if u == v:
            return False
        if u == X:
            return v[0] == 'p'
        if v == X:
            return u[0] == 'p'
        if u[0] == 'p' and v[0] == 'p':
            return u[1] == v[1]
        if u[0] == 'p':
            return v[1 + u[1]] == u[2]
        if v[0] == 'p':
            return u[1 + v[1]] == v[2]
        return sum(a == b for a, b in zip(u[1:], v[1:])) == 1
    nb = [set() for _ in V]
    for i, u in enumerate(V):
        for j in range(i + 1, len(V)):
            if col(u, V[j]):
                nb[i].add(j); nb[j].add(i)
    assert len(V) == (q + 1) * (q * q + 1)
    assert all(len(s) == q * (q + 1) for s in nb)
    # Viereck: nicht kollineare Paare haben q+1 gemeinsame Nachbarn,
    # kollineare q-1 (keine Dreiecke ausserhalb der Geraden)
    for i in range(len(V)):
        for j in range(i + 1, len(V)):
            c = len(nb[i] & nb[j])
            assert c == (q - 1 if j in nb[i] else q + 1)
    # Antiregularitaet aller Punkte: Triaden haben 0 oder 2 Zentren
    cent = Counter()
    for i in range(len(V)):
        non = [j for j in range(len(V)) if j != i and j not in nb[i]]
        for a in range(len(non)):
            ja = non[a]
            base = nb[i] & nb[ja]
            for b_ in range(a + 1, len(non)):
                jb = non[b_]
                if jb in nb[ja]:
                    continue
                c = len(base & nb[jb])
                assert c in (0, 2)
                cent[c] += 1
    # X_ij(P) = pi(p_i, p_j): Punkte p_i^perp ohne Erzeuger, Geraden die
    # Spuren {p_i, D}^perp ohne p_j und die Geraden durch p_i -> affine Ebene
    pi_ = idx[('p', q, 0)]
    pj_ = idx[('p', q, 1)]
    gen = {idx[X]} | {idx[('p', q, s)] for s in range(q)}
    P_ = nb[pi_] - gen
    Dset = nb[pj_] - gen
    blocks = [frozenset((nb[pi_] & nb[d]) - {pj_}) for d in Dset]
    assert all(len(b) == q and b <= P_ for b in blocks)
    pairs = Counter()
    for b in blocks:
        for u, v in combinations(sorted(b), 2):
            pairs[(u, v)] += 1
    for u, v in combinations(sorted(P_), 2):
        assert pairs[(u, v)] == (0 if v in nb[u] else 1)
    return (f'; Viereck der Ordnung {q}, alle {len(V)} Punkte antiregulaer '
            f'(Triaden mit 0/2 Zentren: {cent[0]}/{cent[2]}), pi(p_i,p_j) affin')


# ---------------------------------------------------------------- Teil C
def part_c(qmax):
    print('C  q | n0 n1 n2 n3 | Summe tk erzwungen | kleinste moegliche | Urteil')
    for q in range(3, qmax + 1, 2):
        n3 = q * (q - 1) * (q - 2) // 6
        n2 = q * (q - 1) // 2
        n1 = q * q * (q - 1) // 2
        n0 = q * q * (q - 1) - n1 - n2 - n3
        B1 = q * q * (q - 1); B2 = q * (q - 1) ** 2 // 2; B3 = n3
        odd = n1 + n3
        assert 3 * odd == q * (q - 1) * (2 * q - 1)
        assert odd - B1 + 2 * B2 - 4 * B3 == 0          # f-Identitaet
        assert (B3, B2 - 3 * B3, B1 - 2 * (B2 - 3 * B3) - 3 * B3) == (n3, n2, n1)
        forced = q * q * (q - 1)
        # Minimum von sum t*k bei gleichen Raendern (n0..n3), gleicher
        # Paritaet: linear in den zwei freien Parametern x, y
        x, y = n3, min(n2, n0)          # x = j13 = j31, y = j02 = j20, beide maximal
        best = (n1 - x) + 6 * x + 9 * (n3 - x) + 4 * (n2 - y)
        if q <= 9:                       # Kontrolle der geschlossenen Form
            brute = min((n1 - a) + 6 * a + 9 * (n3 - a) + 4 * (n2 - b)
                        for a in range(n3 + 1) for b in range(min(n2, n0) + 1))
            assert brute == best
        verdict = 'moeglich' if best <= forced else 'WIDERSPRUCH'
        if q <= 31 or q == qmax:
            print(f'C {q:3d} | {n0} {n1} {n2} {n3} | {forced} | {best} | {verdict}')
        assert (verdict == 'WIDERSPRUCH') == (q >= 7)


# ---------------------------------------------------------------- Teil D
def part_d(q):
    """Achtpunkt-Bedingung auf einem Kegelschnitt von PG(2,q): groesste
    Teilmenge ohne drei konkurrente Sehnen paarweise disjunkter Punktepaare.
    Feldfreie Schranke: C(m-2, 2) <= q - 1."""
    pts = [(1, t, t * t % q) for t in range(q)] + [(0, 0, 1)]
    n = len(pts)

    def cross(a, b):
        return ((a[1] * b[2] - a[2] * b[1]) % q, (a[2] * b[0] - a[0] * b[2]) % q,
                (a[0] * b[1] - a[1] * b[0]) % q)

    def det(a, b, c):
        return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0])) % q
    chord = {(i, j): cross(pts[i], pts[j]) for i, j in combinations(range(n), 2)}
    # verbotene Sechsermengen-Zerlegungen: drei disjunkte Sehnen konkurrent
    bad = set()
    pairs = list(chord)
    for a in range(len(pairs)):
        for b in range(a + 1, len(pairs)):
            if set(pairs[a]) & set(pairs[b]):
                continue
            for c in range(b + 1, len(pairs)):
                if set(pairs[c]) & (set(pairs[a]) | set(pairs[b])):
                    continue
                if det(chord[pairs[a]], chord[pairs[b]], chord[pairs[c]]) == 0:
                    bad.add(frozenset(pairs[a] + pairs[b] + pairs[c]))
    best = 0
    count = Counter()
    for m in range(6, n + 1):
        ok = 0
        for S in combinations(range(n), m):
            Ss = set(S)
            if not any(B <= Ss for B in bad if len(B) <= m):
                ok += 1
        count[m] = ok
        if ok:
            best = m
        else:
            break
    bound = max(m for m in range(3, n + 2) if (m - 2) * (m - 3) // 2 <= q - 1)
    print(f'D q={q}: Kegelschnitt mit {n} Punkten, {len(bad)} Sechsermengen mit drei '
          f'konkurrenten disjunkten Sehnen; groesste Teilmenge ohne solche: {best} '
          f'(Anzahl je Groesse {dict(count)}); feldfreie Schranke {bound}')


if __name__ == '__main__':
    part_a()
    for q in (3, 5, 7):
        part_b(q, full=True)
    for q in (11, 13):
        part_b(q, full=False)
    part_c(99)
    for q in (7, 11, 13):
        part_d(q)
    print('ALLE PRUEFUNGEN OK')
