"""Gegenlese Rand 4 (Opus): die Modelle aus Nachtrag 403, §4, und 406, §§4-5.

Eigene Implementierung (Standardbibliothek). Die Zufallsvorzeichen je Index
kommen aus einem festen Hash (blake2b), sind also deterministisch und
brauchen keine Aufzaehlung aller Indizes; damit lassen sich auch q = 8, 9
stichprobenweise pruefen.

Modell 403 (q, r):  Knoten, Wahl ueber sigma * eps(Index).
  M1  genau M/2 Knoten gewaehlt                         (voll, q = 4, 6)
  M2  Tausch der freien Stelle mit gruppenfremdem Symbol wechselt die Wahl
  M3  die 3(r-1) Nachbarindizes sind paarweise und vom eigenen verschieden
  M4  jedes Kandidatenwort liegt auf genau 4 Knotengeraden
  M5  gieriges Matching: Mindestabstand >= 2, nur gewaehlte Knoten besetzt
  M6  ausgezeichnete Dreierschnitte: jedes Wort auf einer der drei
      ausgezeichneten Flaechen; Flaeche bei i = a (a gruppenfremd zu t)
      hat genau dann ein Wort, wenn der gewaehlte der beiden Knoten belegt ist
  M7  Oktaeder: 8 ausgezeichnete Tripel, gerichtete Viererkreise der Wahl
Modell 406 (m=4, t=2, r=2; q=6): Schichten, zwei kantendisjunkte Matchings,
  Abstand >= 2 der Vereinigung, Flaechenschranke 2t, |A_0| = M t/(t+1),
  t+1 Knoten je Punkt von A_0 mit leeren gemeinsamen Endgeraden, (5).
Grundmenge 406, §6 (q = 3, 5): Abstand, Deckung, sum_y C(h,2) = 2(q-1)B.
Asymptotik 406, §5: log(M/B)/q, t/D, Momentfaktor t^2/(q f), Chernoff-Bilanz.
"""
from collections import Counter, defaultdict
from hashlib import blake2b
from itertools import combinations, permutations, product
from math import comb, factorial, lgamma, log
import random


def parity(seq):
    s = 1
    seq = list(seq)
    for x in range(len(seq)):
        for y in range(x + 1, len(seq)):
            if seq[x] > seq[y]:
                s = -s
    return s


class Model:
    def __init__(self, q, r, salt=b"opus"):
        assert q % r == 0 and 1 < r < q
        self.q, self.r, self.n, self.salt = q, r, q + 2, salt

    def grp(self, a):
        return a // self.r

    def eps(self, idx):
        hsh = blake2b(repr(idx).encode() + self.salt, digest_size=1).digest()[0]
        return 1 if hsh & 1 else -1

    def info(self, node):
        q = self.q
        j = node.index(None)
        cnt = Counter(x for x in node if x is not None)
        assert len(cnt) == q and sum(cnt.values()) == q + 1
        a = next(x for x, v in cnt.items() if v == 2)
        i, k = [p for p, x in enumerate(node) if x == a]
        seq = list(node)
        seq[i], seq[j] = q, q + 1
        others = tuple(node.index(b) for b in range(q) if self.grp(b) == self.grp(a) and b != a)
        return j, a, i, k, parity(seq), (a, i, k, others)

    def chosen(self, node):
        _, _, _, _, sg, idx = self.info(node)
        return sg * self.eps(idx) == 1

    def is_node(self, line):
        cnt = Counter(x for x in line if x is not None)
        return len(cnt) == self.q

    def neighbours(self, node):
        """Die 3(r-1) Nachbarknoten ueber Woerter durch node, je b."""
        j, a, i, k, _, _ = self.info(node)
        out = []
        for b in range(self.q):
            if b == a or self.grp(b) != self.grp(a):
                continue
            w = list(node)
            l = node.index(b)
            w[j] = b
            trio = []
            for p in (l, i, k):
                v = list(w)
                v[p] = None
                trio.append(tuple(v))
            out.append((b, tuple(w), trio))
        return out

    def all_nodes(self):
        q, n = self.q, self.n
        for j in range(n):
            rest = [p for p in range(n) if p != j]
            for i, k in combinations(rest, 2):
                free = [p for p in rest if p not in (i, k)]
                for a in range(q):
                    syms = [b for b in range(q) if b != a]
                    for perm in permutations(syms):
                        v = [None] * n
                        v[i] = v[k] = a
                        for p, b in zip(free, perm):
                            v[p] = b
                        yield tuple(v)

    def swap_check(self, node):
        j, a, _, _, _, _ = self.info(node)
        c0 = self.chosen(node)
        for c in range(self.q):
            if self.grp(c) == self.grp(a):
                continue
            l = node.index(c)
            v = list(node)
            v[j], v[l] = c, None
            assert self.chosen(tuple(v)) != c0
        return True

    def index_check(self, node):
        own = self.info(node)[5]
        idx = [self.info(x)[5] for _, _, trio in self.neighbours(node) for x in trio]
        assert len(idx) == 3 * (self.r - 1)
        assert len(set(idx)) == len(idx) and own not in idx


def model_full(q, r):
    md = Model(q, r)
    n = q + 2
    nodes = list(md.all_nodes())
    M = n * comb(n - 1, 2) * factorial(q)
    assert len(nodes) == M
    ch = {v: md.chosen(v) for v in nodes}
    assert sum(ch.values()) * 2 == M                         # M1
    for v in nodes:                                           # M2, M3
        md.swap_check(v)
        md.index_check(v)
    edges = set()
    degs = Counter()
    for v in nodes:
        if not ch[v]:
            continue
        dv = 0
        for b, w, trio in md.neighbours(v):
            if all(ch[x] for x in trio):
                edges.add(w)
                dv += 1
        degs[dv] += 1
    for w in edges:                                           # M4
        lines = [tuple(None if p == l else x for p, x in enumerate(w)) for l in range(n)]
        nl = [L for L in lines if md.is_node(L)]
        assert len(nl) == 4 and all(ch[L] for L in nl)
    used, S0 = set(), set()
    for w in sorted(edges):                                   # gieriges Matching
        nl = [tuple(None if p == l else x for p, x in enumerate(w)) for l in range(n)]
        nl = [L for L in nl if md.is_node(L)]
        if not any(L in used for L in nl):
            used.update(nl)
            S0.add(w)
    for w in S0:                                              # M5
        for p in range(n):
            for c in range(q):
                if c != w[p]:
                    assert w[:p] + (c,) + w[p + 1:] not in S0
    covered = used
    # M6: alle ausgezeichneten Dreierschnitte (q = 4) bzw. Stichprobe.
    byfix = defaultdict(list)
    for w in S0:
        for T in combinations(range(n), 3):
            byfix[T, tuple(x for p, x in enumerate(w) if p not in T)].append(w)
    rnd = random.Random(q * 100 + r)
    secs = []
    for T in combinations(range(n), 3):
        outside = [p for p in range(n) if p not in T]
        for t in range(q):
            syms = [b for b in range(q) if b != t]
            if q == 4:
                for perm in permutations(syms):
                    secs.append((T, t, perm))
            else:
                for _ in range(40):
                    perm = list(syms)
                    rnd.shuffle(perm)
                    secs.append((T, t, tuple(perm)))
    tests = ones = 0
    for T, t, perm in secs:
        words = byfix[T, perm]
        for w in words:
            assert any(w[p] == t for p in T)
        outside = [p for p in range(n) if p not in T]
        for x in T:
            y, z = [p for p in T if p != x]
            for a in range(q):
                if a == t or md.grp(a) == md.grp(t):
                    continue
                base = [None] * n
                for p, b in zip(outside, perm):
                    base[p] = b
                base[x] = a
                n1 = list(base); n1[y] = t        # z frei
                n2 = list(base); n2[z] = t        # y frei
                n1, n2 = tuple(n1), tuple(n2)
                c1, c2 = md.chosen(n1), md.chosen(n2)
                assert c1 != c2
                cnt = sum(1 for w in words if w[x] == a)
                good = (n1 if c1 else n2) in covered
                assert cnt == int(good)
                tests += 1
                ones += cnt
    hist = sorted(degs.items())
    print(f"Modell 403 q={q} r={r}: M={M} gewaehlt={M // 2} Kandidatenwoerter={len(edges)} "
          f"Matching={len(S0)} Grade={hist} | M1-M5 voll; M6 an {len(secs)} Schnitten, "
          f"{tests} Tests, {ones} einfach blockiert")


def model_sample(q, r, count):
    md = Model(q, r)
    n = q + 2
    rnd = random.Random(1000 * q + r)
    for _ in range(count):
        j = rnd.randrange(n)
        rest = [p for p in range(n) if p != j]
        i, k = sorted(rnd.sample(rest, 2))
        a = rnd.randrange(q)
        syms = [b for b in range(q) if b != a]
        rnd.shuffle(syms)
        v = [None] * n
        v[i] = v[k] = a
        for p, b in zip([p for p in rest if p not in (i, k)], syms):
            v[p] = b
        v = tuple(v)
        md.swap_check(v)
        md.index_check(v)
    print(f"Modell 403 q={q} r={r}: M2, M3 an {count} Zufallsknoten")


def octahedra(q, r, count):
    md = Model(q, r)
    n = q + 2
    rnd = random.Random(7 * q + r)
    done = 0
    while done < count:
        T = sorted(rnd.sample(range(n), 3))
        t = rnd.randrange(q)
        syms = [b for b in range(q) if b != t]
        rnd.shuffle(syms)
        y = [None] * n
        for p, b in zip([p for p in range(n) if p not in T], syms):
            y[p] = b
        for p in T:
            y[p] = rnd.choice(syms)
        groups = {md.grp(t)} | {md.grp(y[p]) for p in T}
        if len(groups) != 4:
            continue
        y = tuple(y)
        pairs = [tuple(sorted(p2 for p2 in range(n) if y[p2] == y[p])) for p in T]
        assert all(len(P) == 2 for P in pairs)
        # Die ausgezeichneten Tripel durch y: genau ein Vertreter je Paar.
        trip = [U for U in combinations(range(n), 3)
                if len({y[p] for p in range(n) if p not in U}) == q - 1]
        assert sorted(trip) == sorted(tuple(sorted(c)) for c in product(*pairs))
        arrow = {}
        for a_ in range(3):
            for v in pairs[a_]:
                z = list(y)
                z[v] = t
                for b_ in range(3):
                    if b_ == a_:
                        continue
                    for u in pairs[b_]:
                        L = list(z)
                        L[u] = None
                        L = tuple(L)
                        assert md.is_node(L)
                        arrow[v, u] = md.chosen(L)
        for a_, b_ in combinations(range(3), 2):
            for v in pairs[a_]:
                for u in pairs[b_]:
                    assert arrow[v, u] != arrow[u, v]
            for v in pairs[a_]:
                assert sum(arrow[v, u] for u in pairs[b_]) == 1
            for u in pairs[b_]:
                assert sum(arrow[u, v] for v in pairs[a_]) == 1
        done += 1
    print(f"Modell 403 q={q} r={r}: M7 gerichtete Viererkreise an {count} Punkten "
          f"(vier verschiedene Gruppen), je 8 Tripel")


def layered():
    m, t, r = 4, 2, 2
    q, n = m + t, m + t + 2
    base = Model(m, r)                   # Modell auf m+2 gewoehnlichen Stellen
    nb = m + 2
    nodes = list(base.all_nodes())
    M0 = nb * comb(nb - 1, 2) * factorial(m)
    assert len(nodes) == M0
    ch = {v: base.chosen(v) for v in nodes}
    edges = set()
    for v in nodes:
        if ch[v]:
            for b, w, trio in base.neighbours(v):
                if all(ch[x] for x in trio):
                    edges.add(w)

    def nl(w):
        out = [tuple(None if p == l else x for p, x in enumerate(w)) for l in range(nb)]
        return [L for L in out if base.is_node(L)]

    matchings = []
    left = sorted(edges)
    for _ in range(t):
        used, mt = set(), []
        for w in left:
            if not any(L in used for L in nl(w)):
                used.update(nl(w))
                mt.append(w)
        matchings.append(mt)
        left = [w for w in left if w not in set(mt)]
    split = False
    if not matchings[1]:
        # Bei r = 2 sind alle Grade <= 1: die Kandidaten bilden schon ein
        # Matching. Zwei kantendisjunkte Matchings dann durch Teilen.
        matchings = [matchings[0][0::2], matchings[0][1::2]]
        split = True
    assert not set(matchings[0]) & set(matchings[1])
    words = set()
    layer_of = {}
    layers = 0
    for P in combinations(range(n), t):
        O = [p for p in range(n) if p not in P]
        for e in product(range(m, q), repeat=t):
            layers += 1
            mt = matchings[sum(x - m for x in e) % t]
            for w in mt:
                v = [None] * n
                for p, x in zip(P, e):
                    v[p] = x
                for p, x in zip(O, w):
                    v[p] = x
                v = tuple(v)
                assert v not in words
                words.add(v)
                layer_of[v] = (P, e)
    assert layers == comb(n, t) * t ** t
    for w in words:                                    # Abstand >= 2
        assert sum(x >= m for x in w) == t
        for p in range(n):
            for c in range(q):
                if c != w[p]:
                    assert w[:p] + (c,) + w[p + 1:] not in words
    faces = defaultdict(list)
    for w in words:
        for i, j in combinations(range(n), 2):
            faces[i, j, tuple(x for p, x in enumerate(w) if p not in (i, j))].append(w)
    dist = 0
    for (i, j, key), ws in faces.items():
        ext = sum(x >= m for x in key)
        ordc = Counter(x for x in key if x < m)
        if ext == t and len(ordc) == m:
            dist += 1
            assert len({layer_of[w] for w in ws}) == 1
        else:
            assert len(ws) <= 2 * t
    # A_0: Knotengeraden aller Schichten mit eingesetztem Zusatzsymbol.
    M = layers * M0
    A0 = Counter()
    empty_nodes = Counter()
    occupied_line = set()
    for w in words:
        for l in range(n):
            occupied_line.add((l, w[:l] + w[l + 1:]))
    for P in combinations(range(n), t):
        O = [p for p in range(n) if p not in P]
        for e in product(range(m, q), repeat=t):
            for v0 in nodes:
                v = [None] * n
                for p, x in zip(P, e):
                    v[p] = x
                for p, x in zip(O, v0):
                    v[p] = x
                jf = v.index(None)
                is_empty = (jf, tuple(x for x in v if x is not None)) not in occupied_line
                for x in range(m, q):
                    z = list(v)
                    z[jf] = x
                    z = tuple(z)
                    A0[z] += 1
                    empty_nodes[z] += is_empty
    assert len(A0) * (t + 1) == M * t
    assert all(c == t + 1 for c in A0.values())
    for z in A0:
        ords = Counter(x for x in z if x < m)
        dbl = [x for x, c in ords.items() if c == 2]
        assert len(dbl) == 1
        ends = [p for p in range(n) if z[p] == dbl[0]]
        for k in ends:
            assert (k, z[:k] + z[k + 1:]) not in occupied_line
    W2 = sum(c * c for c in empty_nodes.values())
    u = sum(empty_nodes.values()) // t        # leere Knoten (je t Punkte in A_0)
    assert W2 * M >= u * u * t * (t + 1)
    hist = sorted(Counter(empty_nodes.values()).items())
    print(f"Modell 406 m={m} t={t} r={r}: Schichten={layers} Matchings={[len(x) for x in matchings]}{' (geteilt)' if split else ''} "
          f"Woerter={len(words)} Abstand>=2, ausgezeichnete Flaechen={dist}, sonst <= 2t; "
          f"|A_0|={len(A0)} = M t/(t+1), je {t+1} Knoten, Endgeraden leer; "
          f"leere Knoten je Punkt {hist}; (5): {W2}*M >= u^2 t(t+1), u={u}")


def asymptotics():
    print("Asymptotik 406, §5 (s Zweierpotenz, q=s^5, t=s^3, r=s^3(s+1), f=ln q):")
    for k in (3, 4, 5, 6, 8, 10):
        s = 2 ** k
        q, t = s ** 5, s ** 3
        m, n, r = q - t, q + 2, s ** 3 * (s + 1)
        D = (r - 1) / 8
        lnM = (lgamma(n + 1) - lgamma(t + 1) - lgamma(n - t + 1) + t * log(t)
               + log(m + 2) + log(comb(m + 1, 2)) + lgamma(m + 1))
        lnB = q * log(q)
        f = log(q)
        # ln( C(n,2) B exp(-q/(10t)) / (T/q) ),  T = 4B/f
        cher = log(comb(n, 2)) - q / (10 * t) + log(q * f / 4)
        print(f"  s={s}: (ln M - ln B)/q = {(lnM - lnB) / q:.6f}, t/D = {t / D:.4f}, "
              f"t^2/(q f) = {t * t / (q * f):.3f}, Chernoff-Bilanz ln = {cher:.1f}")
    worst = max(factorial(x) * 2 ** (x // 2) / x ** x for x in range(1, 201))
    assert worst <= 1
    print("  q!/q^q <= 2^-floor(q/2) fuer 1 <= q <= 200: ok")


def base_set(q):
    """406, §6: Kern zweier Pruefgleichungen, Spalten (1,x) und zwei Wiederholungen."""
    n = q + 2
    B = q ** q
    cols = [(1, x) for x in range(q)] + [(1, 0), (1, 1)]
    words = set()
    for head in product(range(q), repeat=q):
        u = -sum(a * c[0] for a, c in zip(head, cols)) % q
        v = -sum(a * c[1] for a, c in zip(head, cols)) % q
        # x_{n-2} (1,0) + x_{n-1} (1,1) = (u, v)
        w = head + ((u - v) % q, v)
        words.add(w)
    assert len(words) == B
    exc = {(0, q), (1, q + 1)}                 # proportionale Spaltenpaare
    h = Counter()
    for w in words:
        h[w] += 1
        for p in range(n):
            for c in range(q):
                if c != w[p]:
                    z = w[:p] + (c,) + w[p + 1:]
                    assert z not in words                    # Abstand >= 2
                    h[z] += 1
    unc = 0
    for i, j in combinations(range(n), 2):
        cnt = Counter(tuple(x for k, x in enumerate(w) if k not in (i, j)) for w in words)
        if (i, j) in exc:
            assert len(cnt) == B // q and set(cnt.values()) == {q}
            unc += B - B // q
        else:
            assert len(cnt) == B and set(cnt.values()) == {1}
    pairs = sum(comb(c, 2) for c in h.values())
    assert pairs == 2 * (q - 1) * B
    tot = comb(n, 2) * B
    print(f"Grundmenge 406 q={q}: |S|=B={B}, Abstand>=2, ungedeckt {unc}/{tot} Flaechen "
          f"(= 2B(1-1/q)), sum_y C(h,2) = {pairs} = 2(q-1)B (Rand 4 verlangt ~ qB)")


def main():
    if not __debug__:
        raise RuntimeError("ohne -O starten")
    model_full(4, 2)
    model_full(6, 2)
    model_full(6, 3)
    model_sample(8, 2, 3000)
    model_sample(8, 4, 3000)
    model_sample(9, 3, 3000)
    octahedra(8, 2, 3000)
    octahedra(12, 3, 1000)
    layered()
    base_set(3)
    base_set(5)
    asymptotics()


if __name__ == "__main__":
    main()
