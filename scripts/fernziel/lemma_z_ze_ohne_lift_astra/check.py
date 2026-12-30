"""Exakte Kontrollen ohne Solver. Alle verwendeten q sind prim."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb


def words(q, m):
    """Parität null, jede Koordinate in range(m)."""
    for x in product(range(m), repeat=q - 1):
        a = -sum(x) % q
        if a < m:
            yield x + (a,)


def moment(x, q):
    return sum(i * a for i, a in enumerate(x)) % q


def core(q):
    return {x for x in words(q, q) if not moment(x, q)}


def omit(x, i, j):
    return x[:i] + x[i + 1:j] + x[j + 1:]


def holes(q, t):
    """Kugelvielfachheit und Mehrfachbesetzung der Lochgeraden direkt."""
    cov = multiplicities(t, q)
    h = set(product(range(q), repeat=q)) - cov.keys()
    delta = sum(v - 1 for v in cov.values())
    assert len(h) == q**q - (q*q - q + 1)*len(t) + delta
    excess = 0
    keep = h.copy()
    for i in range(q):
        seen = set()
        for x in sorted(h):
            z = x[:i] + x[i + 1:]
            if z in seen:
                keep.discard(x)
                excess += 1
            seen.add(z)
    assert excess <= q * delta
    assert len(keep) >= len(h) - excess
    assert all(len({x[:i] + x[i+1:] for x in keep}) == len(keep) for i in range(q))
    print(f"q={q} |T|={len(t)} Delta={delta} holes={len(h)} "
          f"line_excess={excess} independent={len(keep)}")


def direct():
    q, m = 7, 4
    Q = q**(q - 2)
    b = core(q)
    u = set(words(q, m)) - b
    t = b | u
    assert len(b) == Q and len(u) * q*q <= 8*Q
    # (i) direkt über alle Einspaltenstreichungen
    for i in range(q):
        assert len({x[:i] + x[i+1:] for x in t}) == len(t)
    hist = Counter()
    witnesses = defaultdict(list)
    for i, j in combinations(range(q), 2):
        faces = defaultdict(list)
        for x in t:
            faces[omit(x, i, j)].append(x)
        assert len(faces) == Q
        for z, rows in faces.items():
            (v,) = (x for x in rows if x in b)
            hist[len(rows) - 1] += 1
            if len(rows) > 1:
                assert max(z) < m
                for x in rows:
                    if x != v:
                        witnesses[x].append(v)
    p = sum(comb(e + 1, 2)*n for e, n in hist.items())
    # Zweite Zählung nur von den Zusatzpunkten aus, ohne Flächenschlüssel.
    pairs = 0
    for x in u:
        for i, j in combinations(range(q), 2):
            for a in range(1, q):
                y = list(x)
                y[i], y[j] = (x[i]+a) % q, (x[j]-a) % q
                y = tuple(y)
                pairs += y in b or (y in u and x < y)
    assert p == pairs and 4*p >= q*Q

    # Disjunkte Kanten U -> B. Jede Kante des ganzen Graphen trifft U.
    used = {}

    def augment(x, seen):
        for v in witnesses[x]:
            if v not in seen:
                seen.add(v)
                if v not in used or augment(used[v], seen):
                    used[v] = x
                    return True
        return False

    for x in sorted(u):
        assert augment(x, set())
    assert set(used.values()) == u and len(used) == len(u)
    assert all(v in b and sum(a != d for a, d in zip(v, x)) == 2
               for v, x in used.items())
    assert 2*q*len(used) >= Q
    print(f"q={q} m={m} Q={Q} c={len(u)} P2={p} M={len(used)} "
          f"hist={sorted(hist.items())}")
    return hist


def compressed(q, m):
    """Alle Flächen im Produkt über die zwei Restsummen zählen."""
    Q = q**(q - 2)
    hist = Counter()
    for i, j in combinations(range(q), 2):
        counts = Counter({(0, 0): 1})
        for k in range(q):
            if k in (i, j):
                continue
            nxt = Counter()
            for (s, t), n in counts.items():
                for a in range(m):
                    nxt[(s+a) % q, (t+k*a) % q] += n
            counts = nxt
        assert sum(counts.values()) == m**(q-2)
        hist[0] += Q - m**(q-2)
        for (s, t), n in counts.items():
            e = sum((-s-a) % q < m and (t+i*a+j*(-s-a)) % q != 0
                    for a in range(m))
            hist[e] += n
    J = comb(q, 2)
    assert sum(hist.values()) == J*Q
    c, rem = divmod(sum(e*n for e, n in hist.items()), J)
    assert not rem
    p = sum(comb(e+1, 2)*n for e, n in hist.items())
    assert c*q*q <= 8*Q and 4*p >= q*Q
    assert 2*p*m**(q-2) >= J*c*(c+m**(q-2))
    print(f"q={q} m={m} c={c} P2={p} M<=c suffices to exclude (iv): {2*q*c < Q}")
    return hist


def multiplicities(t, q):
    cov = Counter(t)
    for x in t:
        for i in range(len(x)):
            for a in range(q):
                if a != x[i]:
                    cov[x[:i] + (a,) + x[i+1:]] += 1
    assert all(cov[x] == 1 for x in t)
    return cov


def capped(t, q):
    cov = multiplicities(t, q)
    delta = sum(h-1 for h in cov.values())
    p = sum(comb(h, 2) for h in cov.values()) // 2
    loads = Counter()
    degrees = Counter()
    for i, j in combinations(range(q), 2):
        faces = Counter(omit(x, i, j) for x in t)
        assert len(faces) == q**(q-2)
        for x in t:
            e = faces[omit(x, i, j)] - 1
            if e:
                for k in (i, j):
                    loads[x, k] += e
                    degrees[x, k] += 1
    cap = sum(min(q-1, s) for s in loads.values())
    assert sum(loads.values()) == 4*p
    assert delta <= cap <= 4*p and delta <= 2*p
    assert sum(degrees.values()) <= 4*comb(q, 2)*(len(t)-q**(q-2))
    return delta, cap, p


def anchors(q):
    # Deterministisch aus der Paritätshülle ausdünnen.
    n = q+2
    axes = list(combinations(range(n), 2))
    rows = [x+(-sum(x) % q,) for x in product(range(q), repeat=n-1)]
    counts = {(i, j): Counter(omit(x, i, j) for x in rows) for i, j in axes}
    s = set()
    for x in rows:
        if all(counts[i, j][omit(x, i, j)] > 1 for i, j in axes):
            for i, j in axes:
                counts[i, j][omit(x, i, j)] -= 1
        else:
            s.add(x)
    cov = multiplicities(s, q)
    delta = sum(h-1 for h in cov.values())
    assert delta >= (q-1)*q**q
    total = 0
    for i, j in axes:
        layers = defaultdict(set)
        for x in s:
            layers[x[i], x[j]].add(omit(x, i, j))
        assert len(layers) == q*q
        Q = q**(q-2)
        left = [set().union(*(layers[a, b] for b in range(q))) for a in range(q)]
        right = [set().union(*(layers[a, b] for a in range(q))) for b in range(q)]
        kept = 0
        overlap = 0
        for (a, b), t in layers.items():
            r = len((left[a] & right[b]) - t)
            loss = (q-1)*(len(left[a]) + len(right[b]) - 2*q*Q) + r
            local = capped(t, q)[0]
            assert local >= (q-1)*Q + (q*q-q-1)*(len(t)-Q) - loss
            kept += local
            overlap += r
        assert overlap == sum(m*(m-1) for m in counts[i, j].values())
        assert overlap <= q*(len(s)-q**q)
        # Zweiter Weg direkt im Gesamtraum mit gesperrten Ankerachsen.
        restricted = Counter(s)
        for x in s:
            for k in set(range(n)) - {i, j}:
                for a in range(q):
                    if a != x[k]:
                        restricted[x[:k] + (a,) + x[k+1:]] += 1
        assert kept == sum(h-1 for h in restricted.values()) <= delta
        total += kept
    assert n*total >= (n-4)*len(axes)*delta
    print(f"q={q} |S|={len(s)} Delta(S)={delta} "
          f"mean retained={Fraction(total, len(axes)*delta)}")


def rank_five(q):
    # Beispiel aus Nr. 446 §6. Ein Radius-1-Schritt im Syndromraum.
    columns = [(1, i, int(i == 0), int(i == 1), int(i == 2)) for i in range(q)]
    w = {(0, 0) + y for y in product(range(q), repeat=3)}
    w.update((0, a, b, 0, 0) for a in range(1, q) for b in (0, 1))
    cov = Counter(w)
    for x in w:
        for v in columns:
            for a in range(1, q):
                cov[tuple((u+a*t) % q for u, t in zip(x, v))] += 1
    delta = sum(h-1 for h in cov.values())
    twice_p = sum(comb(h, 2) for h in cov.values())
    assert twice_p % 2 == 0 and 2*twice_p >= q**4
    assert delta == q*(q-1)*2*(q-1)
    print(f"r=5 q={q} per kernel size: Delta={delta} P2={twice_p//2}")


if __name__ == "__main__":
    anchors(3)
    anchors(4)
    rank_five(11)
    b5 = core(5)
    holes(5, b5)
    holes(5, b5 | set(words(5, 3)))
    # Einen Basispunkt durch vier Nachbarn auf verschiedenen Achsen ersetzen.
    star = (b5 - {(0,)*5}) | {tuple(int(j == i) for j in range(5)) for i in range(4)}
    for i, j in combinations(range(5), 2):
        assert len({omit(x, i, j) for x in star}) == 125
    holes(5, star)
    hist = direct()
    assert hist == compressed(7, 4)
    print("q=7 lift bounds", [(r, str(Fraction(4, 7)**(7-r))) for r in range(2, 8)])
    compressed(13, 8)
    compressed(17, 11)
