#!/usr/bin/env python3
"""Gegenlese Nachtrag 332, Satz KH (Opus, unabhaengig von Dots geometry.py).

Iterativer Kern C_eps(Z) fuer Graphen K = {(1,x,f(x))} ueber F_p:
  Z im Graphchart (affine Punkte: p-1 verschiedene Steigungen; Fernpunkte:
  f(x) - m x Permutation; (0,0,1) immer), fuer jeden K mit nichtleerem
  C_eps zusaetzlich projektiv gegengerechnet (Punkt gegen alle Sekanten).
  rho_D(z) = sum_{Lambda ∋ z} (s-1)(s-2), s = |D ∩ Lambda|, ueber Paare von D.
  Abschaelung Z_{j+1} = {z : rho_{Z_j}(z) > (1-eps) p}, exakt mit Fraction.
Familien: alle Binome x^k + c x^j (2 <= j < k <= p-1) fuer p = 13, 17, 19, 23,
alle Trinome x^k + b x^j + c x^i (2 <= i < j < k <= p-1, b,c != 0) fuer p = 11, 13,
Satz H (Halbkegelschnitt) fuer p = 11, 19, 23, Vollaufzaehlung aller Graphen mit
f(0) = f(1) = 0 fuer p = 5, 7, Typ 'p-1 kollinear plus eine'.
Typ 'p-1 kollinear plus eine' (M0 >= p-1) wird in den Familien ausgelassen und
getrennt gezeigt. Exakt, ohne Zufall.
"""
from fractions import Fraction
from itertools import combinations
from collections import Counter, defaultdict


def nrm(v, p):
    v = [x % p for x in v]
    for a in v:
        if a:
            ia = pow(a, -1, p)
            return tuple(x * ia % p for x in v)
    raise ValueError("Nullvektor")


def join(a, b, p):
    return nrm((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
                a[0] * b[1] - a[1] * b[0]), p)


def on(l, x, p):
    return (l[0] * x[0] + l[1] * x[1] + l[2] * x[2]) % p == 0


def zset_graph(f, p):
    inv = [0] + [pow(i, -1, p) for i in range(1, p)]
    Z = [(0, 0, 1)]
    for m in range(p):
        if len({(f[x] - m * x) % p for x in range(p)}) == p:
            Z.append((0, 1, m))
    for x0 in range(p):
        for y0 in range(p):
            if y0 == f[x0]:
                continue
            sl = {(f[x] - y0) * inv[(x - x0) % p] % p for x in range(p) if x != x0}
            if len(sl) == p - 1:
                Z.append((1, x0, y0))
    return Z


def zset_proj(K, p):
    pts = [(1, x, y) for x in range(p) for y in range(p)] + [(0, 1, x) for x in range(p)] + [(0, 0, 1)]
    sec = {join(a, b, p) for a, b in combinations(K, 2)}
    Ks = set(K)
    return [z for z in pts if z not in Ks and not any(on(l, z, p) for l in sec)]


def lines_of(D, p):
    """Geraden mit >= 2 Punkten aus D -> Punktmenge."""
    L = defaultdict(set)
    for a, b in combinations(D, 2):
        l = join(a, b, p)
        L[l].add(a)
        L[l].add(b)
    return L


def rho(D, p):
    r = dict.fromkeys(D, 0)
    for Q in lines_of(D, p).values():
        s = len(Q)
        if s >= 3:
            for z in Q:
                r[z] += (s - 1) * (s - 2)
    return r


def core(Z, p, eps):
    thr = (1 - eps) * p
    D = list(Z)
    stages = [len(D)]
    while D:
        r = rho(D, p)
        E = [z for z in D if r[z] > thr]
        if len(E) == len(D):
            break
        D = E
        stages.append(len(D))
    return D, stages


def components(C, p):
    par = {z: z for z in C}

    def fd(z):
        while par[z] != z:
            par[z] = par[par[z]]
            z = par[z]
        return z
    tri = [(l, Q) for l, Q in lines_of(C, p).items() if len(Q) >= 3]
    for _, Q in tri:
        Q = sorted(Q)
        for z in Q[1:]:
            par[fd(z)] = fd(Q[0])
    comp = defaultdict(set)
    for z in C:
        comp[fd(z)].add(z)
    out = []
    for S in comp.values():
        col = len(S) <= 2 or len(lines_of(S, p)) == 1
        out.append((len(S), col))
    return sorted(out), tri


def graph_K(f, p):
    return [(1, x, f[x]) for x in range(p)]


def M0(K, p):
    return max(len(Q) for Q in lines_of(K, p).values())


EPS = (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))


def report(tag, p, fs):
    n = 0
    rmax = (-1, None)
    nonempty = Counter()
    noncol = Counter()
    hist = Counter()
    zcoup = 0
    zex = None
    for key, f in fs:
        K = graph_K(f, p)
        if M0(K, p) >= p - 1:
            continue
        n += 1
        Z = zset_graph(f, p)
        if not Z:
            continue
        r = rho(Z, p)
        mr = max(r.values())
        zc, _ = components(Z, p)
        if any(not c for _, c in zc):
            zcoup += 1
            if zex is None:
                zex = (key, mr)
        hist[Fraction(mr, p) > Fraction(1, 4)] += 1
        if mr > rmax[0]:
            rmax = (mr, key, len(Z))
        for e in EPS:
            C, _ = core(Z, p, e)
            if C:
                assert sorted(Z) == sorted(zset_proj(K, p))
                nonempty[e] += 1
                comps, _ = components(C, p)
                if any(not c for _, c in comps):
                    noncol[e] += 1
    print(f"{tag} p={p}: K={n} (M0<=p-2); max rho={rmax[0]} bei {rmax[1]} |Z|={rmax[2]}; "
          f"#K mit max rho > p/4: {hist[True]}; Z selbst mit nichtkoll. Dreierkomponente: {zcoup} "
          f"(erstes {zex}); "
          + "; ".join(f"eps={e}: C nichtleer {nonempty[e]}, nichtkoll. Komp. {noncol[e]}" for e in EPS))


def binomials(p):
    for k in range(2, p):
        for j in range(2, k):
            for c in range(p):
                if c == 0 and j > 2:
                    continue
                yield (k, j, c), [(pow(x, k, p) + c * pow(x, j, p)) % p for x in range(p)]


def trinomials(p):
    for k in range(2, p):
        for j in range(2, k):
            for i in range(2, j):
                for b in range(1, p):
                    for c in range(1, p):
                        yield (k, j, i, b, c), [(pow(x, k, p) + b * pow(x, j, p) + c * pow(x, i, p)) % p
                                                for x in range(p)]


def all_graphs(p):
    """alle f mit f(0) = f(1) = 0: bis auf Affinitaet jede p-Menge mit Z != {} (Graph
    bezueglich der K-freien Geraden l_z eines Kernpunkts z, Richtung z senkrecht)."""
    from itertools import product as prd
    for tail in prd(range(p), repeat=p - 2):
        yield tail, [0, 0] + list(tail)


def satz_h(p):
    sq = {x * x % p for x in range(1, p)}
    return [pow(x, (p + 1) // 4, p) if x in sq else 0 for x in range(p)]


def main():
    # 1. Dots Beispiel p = 17 unabhaengig.
    p = 17
    f = [(pow(x, 13, p) + 6 * pow(x, 5, p)) % p for x in range(p)]
    K = graph_K(f, p)
    Z = zset_graph(f, p)
    assert sorted(Z) == sorted(zset_proj(K, p))
    r = rho(Z, p)
    comps, tri = components(Z, p)
    kin = [sum(on(l, k, p) for k in K) for l, _ in tri]
    print("p=17 x^13+6x^5: |Z|", len(Z), "rho", sorted(Counter(r.values()).items()),
          "Dreiergeraden", sorted((l, len(Q)) for l, Q in tri), "K-Punkte darauf", sorted(kin))
    ints = sorted(join(a, b, p) for (a, _), (b, _) in combinations(tri, 2))
    print("  Schnittpunkte", ints, "in Z:", [x in set(Z) for x in ints], "Komponenten", comps)
    for e in EPS:
        print("  eps", e, "Stufen", core(Z, p, e)[1])
    # Jede Gerade durch z in Z ausser l_z traegt genau einen K-Punkt (Tangente).
    for z in Z:
        cnt = Counter()
        for k in K:
            cnt[join(z, k, p)] += 1
        assert len(cnt) == p and set(cnt.values()) == {1}
    print("  jede Gerade durch z in Z: genau p Tangenten, eine K-freie Gerade (alle 12 z)")
    # 2. Typ p-1 kollinear plus eine: C_eps nichtleer (Kontrolle, durch Satz I ausgeschlossen).
    for q in (11, 13, 17):
        Kq = [(1, x, 0) for x in range(q - 1)] + [(0, 0, 1)]
        Zq = zset_proj(Kq, q)
        out = []
        for e in EPS:
            C, st = core(Zq, q, e)
            out.append((str(e), st, components(C, q)[0] if C else []))
        print(f"Kontrolle p-1 kollinear plus eine, p={q}: |Z|={len(Zq)}", out)
    # 3. Familien.
    for q in (5, 7):
        report("Vollaufzaehlung", q, all_graphs(q))
    for q in (13, 17, 19, 23):
        report("Binome", q, binomials(q))
    for q in (11, 13):
        report("Trinome", q, trinomials(q))
    for q in (11, 19, 23):
        report("Satz H", q, [("H", satz_h(q))])


if __name__ == "__main__":
    main()
