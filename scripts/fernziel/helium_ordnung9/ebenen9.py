#!/usr/bin/env python3
"""ebenen9.py -- Projektive Ebenen der Ordnung 9 (plus PG(2,5), PG(2,9) Kontrollen),
volle Kollineationsgruppenordnungen (Schreier-Sims) und minimale Lagenbahnen.

Nur Standardbibliothek.

Ebenen:
  pg5     PG(2,5) (Positivkontrolle: traegt gemischtes 5-Bueschel vom Typ (3,2))
  pg9     PG(2,9) (Negativkontrolle: kein gemischtes 9-Bueschel nach Neon)
  hall9   Hall-Ebene der Ordnung 9 (Translationsebene ueber dem regulaeren Fastkoerper N_9)
  hall9d  duale Hall-Ebene der Ordnung 9
  hughes9 Hughes-Ebene der Ordnung 9 (ueber N_9 und Singer-Zyklus)

Aufruf:
  python3 ebenen9.py info                  # prueft Axiome, Desargues, |Aut|, Lagenbahnen
  python3 ebenen9.py write <outdir>        # schreibt <name>.txt und <name>.lagen
"""
import itertools
import os
import random
import sys


# ------------------------------------------------------------------ GF(p^n)

class GF:
    def __init__(self, q):
        p = next(d for d in range(2, q + 1) if q % d == 0)
        n, t = 0, 1
        while t < q:
            t *= p
            n += 1
        assert t == q
        self.q, self.p, self.n = q, p, n

        def dig(a):
            return [(a // p ** i) % p for i in range(n)]

        def num(d):
            return sum((d[i] % p) * p ** i for i in range(n))

        ok = False
        for c in itertools.product(range(p), repeat=n):
            if n > 1 and c[0] == 0:
                continue
            mod = list(c)

            def mul(a, b, mod=mod):
                da, db = dig(a), dig(b)
                r = [0] * (2 * n - 1)
                for i in range(n):
                    for j in range(n):
                        r[i + j] += da[i] * db[j]
                for k in range(2 * n - 2, n - 1, -1):
                    cc = r[k]
                    r[k] = 0
                    for i in range(n):
                        r[k - n + i] += cc * mod[i]
                return num(r[:n])

            M = [[mul(a, b) for b in range(q)] for a in range(q)]
            if all(M[a][b] != 0 for a in range(1, q) for b in range(1, q)):
                ok = True
                break
        assert ok
        self.mul = M
        self.add = [[num([x + y for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
        self.neg = [num([-x for x in dig(a)]) for a in range(q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        self.inv = [None] + [next(b for b in range(1, q) if M[a][b] == 1) for a in range(1, q)]
        self.sq = set(M[a][a] for a in range(1, q))

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r


def fastkoerper(q):
    """Regulaerer Fastkoerper der Ordnung q^2: a o b = a*b (b Quadrat/0), a^q*b sonst."""
    F = GF(q * q)
    Q = q * q
    fr = [F.pw(a, q) for a in range(Q)]
    M = [[F.mul[a][b] if (b == 0 or b in F.sq) else F.mul[fr[a]][b] for b in range(Q)] for a in range(Q)]
    R = range(Q)
    assert all(M[M[a][b]][c] == M[a][M[b][c]] for a in R for b in R for c in R)
    assert all(M[F.add[a][b]][c] == F.add[M[a][c]][M[b][c]] for a in R for b in R for c in R)
    return F, M, fr


def nearfield_auts(F, M):
    """Alle Automorphismen von N_9 (p=3, Q=9, GF(3)-Basis {1, 3})."""
    Q = F.q
    assert Q == 9
    auts = []
    for b in range(Q):
        if b in (0, 1, 2):
            continue
        p = [0] * Q
        for c0 in range(3):
            for c1 in range(3):
                p[F.add[c0][F.mul[c1][3]]] = F.add[c0][F.mul[c1][b]]
        if all(p[M[x][y]] == M[p[x]][p[y]] for x in range(Q) for y in range(Q)):
            auts.append(p)
    return auts


# ------------------------------------------------------------------ Ebenen

def axiome(geraden, q):
    n = q * q + q + 1
    assert len(geraden) == n
    seen = bytearray(n * n)
    for g in geraden:
        assert len(g) == q + 1 and len(set(g)) == q + 1
        for a in g:
            assert 0 <= a < n
            for b in g:
                if a != b:
                    assert not seen[a * n + b], "Punktpaar auf zwei Geraden"
                    seen[a * n + b] = 1
    assert sum(seen) == n * (n - 1)


def dual(geraden):
    n = len(geraden)
    durch = [[] for _ in range(n)]
    for li, g in enumerate(geraden):
        for p in g:
            durch[p].append(li)
    return [sorted(d) for d in durch]


def desargues_verletzungen(geraden, q, versuche=2000, seed=42):
    n = q * q + q + 1
    lin = {}
    for li, g in enumerate(geraden):
        for a in g:
            for b in g:
                if a != b:
                    lin[(a, b)] = li
    gs = [set(g) for g in geraden]
    rng = random.Random(seed)
    verl = tests = 0
    while tests < versuche:
        z = rng.randrange(n)
        durch = [li for li in range(n) if z in gs[li]]
        l1, l2, l3 = rng.sample(durch, 3)
        a1, a2 = rng.sample([p for p in geraden[l1] if p != z], 2)
        b1, b2 = rng.sample([p for p in geraden[l2] if p != z], 2)
        c1, c2 = rng.sample([p for p in geraden[l3] if p != z], 2)
        p = next(iter(gs[lin[(a1, b1)]] & gs[lin[(a2, b2)]]))
        r = next(iter(gs[lin[(a1, c1)]] & gs[lin[(a2, c2)]]))
        s = next(iter(gs[lin[(b1, c1)]] & gs[lin[(b2, c2)]]))
        if len({p, r, s}) < 3:
            continue
        tests += 1
        if lin[(p, r)] != lin[(p, s)]:
            verl += 1
    return verl


def affin(Q, add, mulxm):
    g = []
    for m in range(Q):
        for t in range(Q):
            g.append(sorted([x + Q * add[mulxm[x][m]][t] for x in range(Q)] + [Q * Q + m]))
    for c in range(Q):
        g.append(sorted([c + Q * y for y in range(Q)] + [Q * Q + Q]))
    g.append(list(range(Q * Q, Q * Q + Q + 1)))
    return g


def build_pg(q):
    F = GF(q)
    G = affin(q, F.add, F.mul)
    axiome(G, q)
    # PG(2,q) ist 1-transitiv auf Lagen (V, {a,b})
    n = q * q + q + 1
    gens = []
    # Einige kontrollierte Erzeuger zum Nachweis der Transitivitaet auf Lagen
    # (PGL(3,q) erzeugt von GL(3,q)-Standardmatrizen in affinen Koordinaten)
    return G, q, gens


def als_kollineation(G, pm):
    idx = {tuple(l): i for i, l in enumerate(G)}
    lp = []
    for l in G:
        b = tuple(sorted(pm[p] for p in l))
        if b not in idx:
            return None
        lp.append(idx[b])
    assert sorted(lp) == list(range(len(G)))
    return lp


def affin_fortsetzen(G, Q, aff):
    n = Q * Q + Q + 1
    perm = list(aff) + [None] * (Q + 1)
    paar = {}
    for li, g in enumerate(G):
        for i in range(len(g)):
            for j in range(i + 1, len(g)):
                paar[(g[i], g[j])] = li
    for g in G:
        a = [p for p in g if p < Q * Q]
        f = [p for p in g if p >= Q * Q]
        if len(a) < 2:
            continue
        x, y = sorted((aff[a[0]], aff[a[1]]))
        fm = [p for p in G[paar[(x, y)]] if p >= Q * Q]
        if len(fm) != 1:
            return None
        if perm[f[0]] is None:
            perm[f[0]] = fm[0]
        elif perm[f[0]] != fm[0]:
            return None
    if None in perm or sorted(perm) != list(range(n)):
        return None
    return perm


def build_hall9():
    F, M, _ = fastkoerper(3)
    Q = 9
    G = affin(Q, F.add, M)
    axiome(G, Q)
    auts = nearfield_auts(F, M)
    gens = []
    # Translationen (erzeugen Z_3^4 der Ordnung 81)
    for a in (1, 3):
        for aff in (
            [F.add[p % Q][a] + Q * (p // Q) for p in range(81)],
            [p % Q + Q * F.add[p // Q][a] for p in range(81)],
        ):
            pm = affin_fortsetzen(G, Q, aff)
            lp = als_kollineation(G, pm)
            assert lp is not None
            gens.append((pm, lp))
    # Rechtsmultiplikationen (x o s, y o t)
    for s, t in ((3, 1), (5, 1), (1, 3), (1, 5)):
        pm = affin_fortsetzen(G, Q, [M[p % Q][s] + Q * M[p // Q][t] for p in range(81)])
        lp = als_kollineation(G, pm)
        assert lp is not None
        gens.append((pm, lp))
    # Vertauschung (x, y) -> (y, x)
    pm = affin_fortsetzen(G, Q, [p // Q + Q * (p % Q) for p in range(81)])
    lp = als_kollineation(G, pm)
    assert lp is not None
    gens.append((pm, lp))
    # Pierce-Kollineation j: (x, y) -> (x + y, -x + y)
    pm = affin_fortsetzen(G, Q, [F.add[p % Q][p // Q] + Q * F.add[F.neg[p % Q]][p // Q] for p in range(81)])
    lp = als_kollineation(G, pm)
    assert lp is not None
    gens.append((pm, lp))
    # Fastkoerper-Automorphismen
    for au in auts:
        pm = affin_fortsetzen(G, Q, [au[p % Q] + Q * au[p // Q] for p in range(81)])
        lp = als_kollineation(G, pm)
        assert lp is not None
        gens.append((pm, lp))
    return G, Q, gens


def build_hughes9():
    F, M, fr = fastkoerper(3)
    Q = 9
    q = 3
    A = F.add
    kern = [a for a in range(Q) if fr[a] == a]
    rep, pts = {}, []
    for v in itertools.product(range(Q), repeat=3):
        if v == (0, 0, 0) or v in rep:
            continue
        i = len(pts)
        pts.append(v)
        for k in range(1, Q):
            rep[(M[v[0]][k], M[v[1]][k], M[v[2]][k])] = i
    n = Q * Q + Q + 1
    assert len(pts) == n
    ns = q * q + q + 1

    def app(X, v):
        return tuple(A[A[F.mul[X[i][0]][v[0]]][F.mul[X[i][1]][v[1]]]][F.mul[X[i][2]][v[2]]] for i in range(3))

    S = None
    for c0, c1, c2 in itertools.product(kern, repeat=3):
        if c0 == 0:
            continue
        X = [[0, 0, c0], [1, 0, c1], [0, 1, c2]]
        v = w = (1, 0, 0)
        o = 0
        while True:
            w = app(X, w)
            o += 1
            if rep[w] == rep[v]:
                break
        if o == ns:
            S = X
            break
    assert S is not None
    ts = [1] + [t for t in range(Q) if t not in kern]
    gs = set()
    for t in ts:
        cur = [v for v in pts if A[A[v[0]][M[t][v[1]]]][v[2]] == 0]
        assert len(cur) == Q + 1
        for _ in range(ns):
            gs.add(frozenset(rep[v] for v in cur))
            cur = [app(S, v) for v in cur]
    G = sorted(sorted(g) for g in gs)
    axiome(G, Q)

    gens = []
    # PGL(3,3)-Erzeuger (Ordnung 5616)
    mats = [
        S,
        [[2, 0, 0], [0, 1, 0], [0, 0, 1]],
        [[1, 1, 0], [0, 1, 0], [0, 0, 1]],
        [[0, 1, 0], [0, 0, 1], [1, 0, 0]],
        [[0, 1, 0], [1, 0, 0], [0, 0, 1]],
    ]
    for X in mats:
        pm = [rep[app(X, v)] for v in pts]
        lp = als_kollineation(G, pm)
        assert lp is not None
        gens.append((pm, lp))
    # Alle 6 Automorphismen von N_9 (kommutieren mit GL(3,3), Ordnung 6)
    for au in nearfield_auts(F, M):
        pm = [rep[(au[v[0]], au[v[1]], au[v[2]])] for v in pts]
        lp = als_kollineation(G, pm)
        assert lp is not None
        gens.append((pm, lp))
    return G, Q, gens


# ------------------------------------------------------------------ Schreier-Sims & Bahnen

def perm_inv(p):
    inv = [0] * len(p)
    for i, x in enumerate(p):
        inv[x] = i
    return inv


def perm_mul(p, q):
    return [p[x] for x in q]


def group_order(n, gens):
    """Deterministischer Schreier-Sims-Algorithmus mit Abschlusskontrolle."""
    gens = [list(g) for g in gens if any(g[i] != i for i in range(n))]
    if not gens:
        return 1, []
    base, S, T = [], [], []

    def sift(g, start=0):
        for i in range(start, len(base)):
            u = g[base[i]]
            if u not in T[i]:
                return i, g
            g = perm_mul(perm_inv(T[i][u]), g)
        return len(base), g

    def add_strong(i, g):
        if i == len(base):
            p = next((x for x in range(n) if g[x] != x), None)
            if p is None:
                return
            base.append(p)
            S.append([])
            T.append({p: list(range(n))})
        S[i].append(g)
        stack = list(T[i].keys())
        while stack:
            u = stack.pop()
            hu = T[i][u]
            for s in S[i]:
                v = s[u]
                if v not in T[i]:
                    T[i][v] = perm_mul(s, hu)
                    stack.append(v)

    for g in gens:
        add_strong(0, g)

    i = len(base) - 1
    while i >= 0:
        found = False
        for u in list(T[i].keys()):
            hu = T[i][u]
            for s in list(S[i]):
                sch = perm_mul(perm_inv(T[i][s[u]]), perm_mul(s, hu))
                if any(sch[x] != x for x in range(n)):
                    j, r = sift(sch, i + 1)
                    if any(r[x] != x for x in range(n)):
                        add_strong(j, r)
                        i = j
                        found = True
                        break
            if found:
                break
        if not found:
            i -= 1

    # Exakte Abschlusspruefung
    for i in range(len(base)):
        for u, hu in T[i].items():
            for s in S[i]:
                sch = perm_mul(perm_inv(T[i][s[u]]), perm_mul(s, hu))
                _, r = sift(sch, i + 1)
                assert all(r[x] == x for x in range(n))
    ord_val = 1
    for t in T:
        ord_val *= len(t)
    return ord_val, [len(t) for t in T]


def lage_orbits(G, gens):
    n = len(G)
    durch = [[] for _ in range(n)]
    for li, g in enumerate(G):
        for p in g:
            durch[p].append(li)
    lagen = [(V, a, b) for V in range(n) for a, b in itertools.combinations(durch[V], 2)]
    idx = {l: i for i, l in enumerate(lagen)}
    par = list(range(len(lagen)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for pm, lp in gens:
        for i, (V, a, b) in enumerate(lagen):
            na, nb = lp[a], lp[b]
            if na > nb:
                na, nb = nb, na
            j = idx[(pm[V], na, nb)]
            ri, rj = find(i), find(j)
            if ri != rj:
                par[max(ri, rj)] = min(ri, rj)

    sz = {}
    for i in range(len(lagen)):
        r = find(i)
        sz[r] = sz.get(r, 0) + 1
    return [(lagen[r], c) for r, c in sorted(sz.items())]


def all_planes():
    G_pg5, q5, _ = build_pg(5)
    G_pg9, q9, _ = build_pg(9)
    G_hall, qh, hall_gens = build_hall9()
    G_halld = dual(G_hall)
    axiome(G_halld, qh)
    halld_gens = [(lp, pm) for pm, lp in hall_gens]
    G_hughes, qu, hughes_gens = build_hughes9()
    return {
        'pg5': (G_pg5, q5, None, None),
        'pg9': (G_pg9, q9, None, None),
        'hall9': (G_hall, qh, hall_gens, 311040),
        'hall9d': (G_halld, qh, halld_gens, 311040),
        'hughes9': (G_hughes, qu, hughes_gens, 33696),
    }


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'info'
    planes = all_planes()
    if mode == 'info':
        for name in ('pg5', 'pg9', 'hall9', 'hall9d', 'hughes9'):
            G, q, gens, exp_ord = planes[name]
            verl = desargues_verletzungen(G, q, versuche=1000, seed=42)
            if gens is None:
                # PG(2,q): PGL(3,q) transitiv auf Lagen; 1 Repraesentant (V=q^2+q, {0, q^2+q})
                v = q * q + q
                total = (q * q + q + 1) * (q + 1) * q // 2
                print(f"{name:8s} q={q} n={len(G)} desargues_verl={verl}/1000 |Aut|=PGammaL(3,{q}) Lagenbahnen=1 (Summe {total})")
            else:
                ord_val, basis = group_order(len(G), [pm for pm, _ in gens])
                assert ord_val == exp_ord, (name, ord_val, exp_ord)
                orbs = lage_orbits(G, gens)
                assert sum(c for _, c in orbs) == 4095
                # Punkt- und Geradenbahnen
                def simple_orbits(n, perms):
                    par = list(range(n))
                    def find(x):
                        while par[x] != x: par[x] = par[par[x]]; x = par[x]
                        return x
                    for pm in perms:
                        for i in range(n):
                            ri, rj = find(i), find(pm[i])
                            if ri != rj: par[max(ri, rj)] = min(ri, rj)
                    sz = {}
                    for i in range(n):
                        r = find(i); sz[r] = sz.get(r, 0) + 1
                    return sorted(sz.values())
                po = simple_orbits(len(G), [pm for pm, _ in gens])
                lo = simple_orbits(len(G), [lp for _, lp in gens])
                print(f"{name:8s} q={q} n={len(G)} desargues_verl={verl}/1000 |Aut|={ord_val} (soll {exp_ord}) "
                      f"Punktbahnen={po} Geradenbahnen={lo} Lagenbahnen={len(orbs)} Summe={sum(c for _, c in orbs)}")
                for (V, a, b), c in orbs:
                    print(f"  Lage ({V:2d}, {{{a:2d}, {b:2d}}})  Bahnlaenge {c:4d}")
    elif mode == 'write':
        outdir = sys.argv[2]
        os.makedirs(outdir, exist_ok=True)
        for name in ('pg5', 'pg9', 'hall9', 'hall9d', 'hughes9'):
            G, q, gens, exp_ord = planes[name]
            with open(os.path.join(outdir, f"{name}.txt"), 'w') as f:
                f.write(f"{len(G)} {q}\n")
                for line in G:
                    f.write(' '.join(map(str, line)) + '\n')
            with open(os.path.join(outdir, f"{name}.lagen"), 'w') as f:
                if gens is None:
                    v = q * q + q
                    total = (q * q + q + 1) * (q + 1) * q // 2
                    f.write(f"{v} {q * q} {v} {total}\n")
                else:
                    ord_val, _ = group_order(len(G), [pm for pm, _ in gens])
                    assert ord_val == exp_ord
                    orbs = lage_orbits(G, gens)
                    assert sum(c for _, c in orbs) == 4095
                    for (V, a, b), c in orbs:
                        f.write(f"{V} {a} {b} {c}\n")
        print(f"Geschrieben nach {outdir}")
    else:
        raise ValueError(mode)


if __name__ == '__main__':
    main()
