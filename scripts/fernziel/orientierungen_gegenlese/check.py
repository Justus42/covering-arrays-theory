"""Gegenlese Nr. 241-243: exakte Arithmetik und endliche Zaehlschranken.

Teil 1 prueft die Konstanten und Ungleichungen aus (2), (3), (4), (5) exakt
mit Bruechen. Teil 2 prueft die kombinatorischen Kerne von (2), (3), (5)
und Paragraph 4 an der Bestandsmenge CA(328;4,6,4). Die Tripel sind dort
wie in Paragraph 2 definiert (eindeutige H-Flaeche im Wuerfel, Rechteckpunkt,
Querflaechen L < m <= s, Schicht m <= s), ohne Wertfilter und ohne
Freiheitsausschluss. Geprueft werden Zaehlungen, keine Grenzwerte.
"""
from collections import defaultdict, Counter
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random


def part1():
    # (4): 1 + 2/(1-a) + a/(1-a)^2 = 1 + 1/(1-a) + 1/(1-a)^2
    for num in range(0, 100):
        a = Fr(num, 100)
        lhs = 1 + 2/(1-a) + a/(1-a)**2
        assert lhs == 1 + 1/(1-a) + 1/(1-a)**2
    # K(c), Nr. 229, Skizze 240 und Gewinn 4/(c^2-1)
    rows = []
    for c2 in (Fr(2), Fr(4), Fr(3, 2), Fr(9, 4), Fr(10)):
        u = 1 - 1/c2
        K = 2*(1 + 1/u + 1/u**2)
        n229 = 2 + 2*c2/(c2-1)**2
        n240 = 6 + 2*c2/(c2-1)**2
        assert K - n240 == 4/(c2-1)
        rows.append((c2, K, n229, n240))
    assert rows[0][1:] == (14, 6, 10) and rows[1][1:] == (Fr(74, 9), Fr(26, 9), Fr(62, 9))
    # (2): (q-b)Q/(Q-b) <= Q
    for q in range(1, 301):
        Q = q+1
        for b in range(0, q+1):
            assert Fr((q-b)*Q, Q-b) <= Q
    # (3): C(Q-r,2) f(r/Q) <= Q r/2, f(t) = t/(1-t)^2, r <= Q-2
    for Q in range(2, 601):
        for r in range(0, Q-1):
            t = Fr(r, Q)
            assert comb(Q-r, 2)*t/(1-t)**2 <= Fr(Q*r, 2)
    # (5): (2N)^2/(2(1-w)R) mit N = wqR ergibt 2w^2/(1-w) q^2 R,
    # Erfolgsquote P/(2N q) = w/(1-w); (2) erzwingt 1-a >= 2w/(1-w)
    for num in range(1, 50):
        w = Fr(num, 100)
        assert (2*w)**2/(2*(1-w)) == 2*w**2/(1-w)
        assert (2*w**2/(1-w))/(2*w) == w/(1-w)
    print("Teil 1 ok:", [(str(c2), str(K)) for c2, K, _, _ in rows])


def flat(x, *free):
    return tuple(None if i in free else a for i, a in enumerate(x))


def part2(q, n, S, h, s, L, one_per_layer, label):
    axes = range(n)
    Q = n-1
    lines = Counter(flat(x, i) for x in S for i in axes)
    planes = defaultdict(list)
    for x in S:
        for i, j in combinations(axes, 2):
            planes[flat(x, i, j)].append(x)
    if n == q+2 and len(S) >= q**q:
        assert len(planes) == comb(n, 2)*q**(n-2)
    size = lambda F: len(planes.get(F, ()))

    def heavy(F):
        return all(len({x[k] for x in planes.get(F, ())}) >= q-h
                   for k in axes if F[k] is None)

    H = {F for F in planes if heavy(F)}

    def free_dirs(F):
        return [k for k in axes if F[k] is None]

    def r(y, k):
        return sum(size(flat(y, i, k)) > s for i in axes if i != k)

    triples = []
    for F in H:
        i, j = free_dirs(F)
        for k in axes:
            if k in (i, j):
                continue
            cube = flat(F, k)
            # eindeutige H-Flaeche im Wuerfel (alle drei Orientierungen)
            others = [cube[:a]+(v,)+cube[a+1:] for a in (i, j, k)
                      for v in range(q)]
            if any(G in H and G != F for G in others):
                continue
            for v in range(q):
                if v == F[k]:
                    continue
                layer = cube[:k]+(v,)+cube[k+1:]
                if size(layer) > s:
                    continue
                for y in sorted(planes.get(layer, ())):
                    x = y[:k]+(F[k],)+y[k+1:]
                    if any(flat(x, a) in lines for a in (i, j)):
                        continue
                    if not all(L < size(flat(y, a, k)) <= s for a in (i, j)):
                        continue
                    triples.append((F, k, y))
                    if one_per_layer:
                        break
    # (2): je (G, y) hoechstens q-b Tripel, Last <= Q
    use = defaultdict(list)
    for F, k, y in triples:
        i, j = free_dirs(F)
        for a in (i, j):
            use[flat(y, a, k), y].append((F, k, y))
    lhs = Fr(0)
    for (G, y), ts in use.items():
        a, k = free_dirs(G)
        b = max(r(y, a), r(y, k))
        assert len(ts) <= (n-2) - b
        thirds = set()
        load = Fr(0)
        for F, kk, _ in ts:
            assert kk in (a, k)
            z = Fr(r(y, kk), Q)
            assert z <= Fr(b, Q) < 1
            load += 1/(1-z)
            (third,) = [d for d in free_dirs(F) + [kk] if d not in (a, k)]
            assert third not in thirds
            thirds.add(third)
        assert load <= Q
        lhs += load
    rhs = Q*sum(size(G) for G in {G for G, _ in use})
    assert lhs <= rhs
    # (3): je k-Gerade g hoechstens u(g) C(Q-r,2) Tripel
    per_g = Counter(flat(y, k) for _, k, y in triples)
    for g, cnt in per_g.items():
        k = g.index(None)
        y = next(p for p in S if flat(p, k) == g)
        assert cnt <= lines[g]*comb(Q-r(y, k), 2)
    # Paragraph 4: je (F, x) hoechstens u t(x) Tripel
    per_Fx = Counter((F, y[:k]+(F[k],)+y[k+1:]) for F, k, y in triples)
    umax = max(lines.values())
    for (F, x), cnt in per_Fx.items():
        t = sum(flat(x, a) in lines for a in axes)
        assert cnt <= umax*t
    # (5): gleiche k-Werte in einer Gruppe => l nicht frei fuer F
    groups = defaultdict(list)
    for F, k, y in triples:
        for a in free_dirs(F):
            groups[flat(y, a, k), y, a].append((F, k, y))
    pairs = same = 0
    for (G, y, a), ts in groups.items():
        for (F1, k, _), (F2, _, _) in combinations(ts, 2):
            pairs += 2
            if F1[k] == F2[k]:
                same += 2
                (l,) = [d for d in free_dirs(F2) if d != a]
                # F2 liegt im Dreierwuerfel F1 + L_l als H-Querflaeche
                cube = flat(F1, l)
                assert F2 in H and all(c is None or c == F2[d]
                                       for d, c in enumerate(cube))
    print(label, f"h={h} s={s} L={L} eins_je_Schicht={one_per_layer}",
          f"Tripel={len(triples)} (G,y)={len(use)} Paare={pairs} gleiche_k={same}",
          f"Last={float(lhs):.3f} <= {rhs}")


def planted(q, n, perms, noise, seed):
    rng = Random(seed)
    S = set()
    for _ in range(perms):
        i, j = rng.sample(range(n), 2)
        base = [rng.randrange(q) for _ in range(n)]
        m = q - rng.randrange(0, 3)
        a = rng.sample(range(q), m)
        b = rng.sample(range(q), m)
        for u, v in zip(a, b):
            x = list(base)
            x[i], x[j] = u, v
            S.add(tuple(x))
    while len(S) < perms*(q-1) + noise:
        S.add(tuple(rng.randrange(q) for _ in range(n)))
    return S


part1()
for q, n, perms, noise, seed in ((7, 5, 40, 300, 1), (7, 6, 60, 900, 2),
                                  (9, 5, 60, 500, 3), (11, 5, 80, 900, 4)):
    S = planted(q, n, perms, noise, seed)
    for h, s, L in ((2, 3, 0), (3, 4, 1), (3, 2, 0)):
        for opl in (True, False):
            part2(q, n, S, h, s, L, opl, f"Pflanz q={q} n={n} seed={seed}")
def witness(q, kappa2):
    # y = 0; F (ij, k=1) und F' (il, k=kappa2) teilen die ik-Querflaeche
    # durch y; B (k,4) durch y ist gross und sperrt j = 4.
    n = 6
    S = {(0,)*n}
    for u in range(1, q):
        S.add((u, (u % (q-1)) + 1, 1, 0, 0, 0))
        S.add((u, 0, kappa2, (u+1) % (q-1) + 1, 0, 0))
    for b in range(1, q):
        S.add((0, 0, b, 0, (b+2) % (q-1) + 1, 0))
    return S


for kappa2 in (2, 1):
    part2(7, 6, witness(7, kappa2), 1, 3, 0, True, f"Zeuge k-Wert {kappa2}")
path = (Path(__file__).resolve().parents[1]
        / "nachopt464/out/CA_328_4_6_4_start_c0.txt")
S = {tuple(map(int, row.split())) for row in path.read_text().splitlines()}
for h in (1, 2):
    part2(4, 6, S, h, 3, 0, True, "CA328")
