"""G1: Fermat-Bau (Nachtrag 357, §§1-2) unabhaengig nachgerechnet.
Lokal (alle Achsenpaare, alle Syndrome): Spalteninjektivitaet, Blockierung, <= 3 Punkte je Flaeche.
DP nach Teilsummen: |T|, Wortklassen der Involution, Schranke (1).
Stichprobe: Involution auf zufaelligen Woertern von T.
Voll aufgezaehlt fuer p = 5 und p = 8: Abstand, Projektionen, P2; p = 5 zusaetzlich exaktes Maximum-Matching."""
import random
from fractions import Fraction
from feld import Bau
from matching import max_matching


def lokal(B):
    n, p = B.n, B.p
    for ax in range(p):
        assert len(set(B.v[ax])) == p, "Spalte nicht injektiv"
    maxface, minface = 0, 99
    for k in range(p):
        for l in range(k + 1, p):
            for s in range(n * n):
                m = len(B.face_solutions(k, l, s))
                maxface = max(maxface, m)
                minface = min(minface, m)
    return minface, maxface


def dp_count(B, allowed):
    """Zahl der Woerter mit Syndrom 0; allowed[ax] = Menge zulaessiger Symbole."""
    cnt = {0: 1}
    for ax in range(B.p):
        new = {}
        for s, c in cnt.items():
            for sym in allowed[ax]:
                t = B.addv(s, B.v[ax][sym])
                new[t] = new.get(t, 0) + c
        cnt = new
    return cnt.get(0, 0)


def involution(B, w):
    """erste endliche Achse mit Wert 0 oder Stern; x_inf gewoehnlich."""
    n = B.n
    if w[B.INF] == B.STAR:
        return None
    for a in range(n):
        if w[a] in (0, B.STAR):
            u = list(w)
            if w[a] == 0:
                u[a] = B.STAR       # Stern einfuegen: +(0,1), x_inf um -1
                u[B.INF] = B.F.add(w[B.INF], B.F.minus_one)
            else:
                u[a] = 0            # Stern entfernen: x_inf um +1
                u[B.INF] = B.F.add(w[B.INF], 1)
            return tuple(u)
    return None


def zufallswort(B, rng):
    p = B.p
    w = [rng.randrange(p) for _ in range(p)]
    k, l = B.n - 1, B.INF        # letzte endliche Achse und unendlich frei
    s = 0
    for ax in range(p):
        if ax not in (k, l):
            s = B.addv(s, B.v[ax][w[ax]])
    sols = B.face_solutions(k, l, B.negv(s))
    a, b = rng.choice(sols)
    w[k], w[l] = a, b
    return tuple(w)


def trunc6(x):
    x = Fraction(x)
    return f"{(x.numerator * 10**6 // x.denominator) / 10**6:.6f}"


def voll(B):
    p = B.p
    import itertools
    T = []
    k, l = p - 2, p - 1
    for pre in itertools.product(range(p), repeat=p - 2):
        s = 0
        for ax, sym in enumerate(pre):
            s = B.addv(s, B.v[ax][sym])
        for a, b in B.face_solutions(k, l, B.negv(s)):
            T.append(pre + (a, b))
    Tset = set(T)
    assert len(Tset) == len(T)
    # Abstand >= 2: keine zwei Woerter mit gleicher Projektion ohne eine Achse
    for ax in range(p):
        proj = {w[:ax] + w[ax + 1:] for w in T}
        assert len(proj) == len(T), "Abstand 1"
    # Blockierung: jede Projektion ohne zwei Achsen surjektiv
    Q = p ** (p - 2)
    for i in range(p):
        for j in range(i + 1, p):
            proj = {tuple(w[a] for a in range(p) if a not in (i, j)) for w in T}
            assert len(proj) == Q, "nicht blockierend"
    # Abstand-2-Paare: je Flaeche (Achsenpaar, Rest) m(m-1)/2
    P2 = 0
    for i in range(p):
        for j in range(i + 1, p):
            occ = {}
            for w in T:
                key = tuple(w[a] for a in range(p) if a not in (i, j))
                occ[key] = occ.get(key, 0) + 1
            P2 += sum(m * (m - 1) // 2 for m in occ.values())
    return T, P2


def main():
    rng = random.Random(20261229)
    print("== G1 Fermat-Bau ==")
    for n in (4, 7, 8, 16, 31):
        B = Bau(n)
        p = B.p
        Q = p ** (p - 2)
        minf, maxf = lokal(B)
        allsym = [range(p)] * p
        T = dp_count(B, allsym)
        formel = 2 + (p ** p - 1 - p * n) // (n * n)
        assert (p ** p - 1 - p * n) % (n * n) == 0
        # Wortklassen
        star_inf = dp_count(B, [range(p)] * n + [[B.STAR]])
        noadm = dp_count(B, [range(1, n)] * n + [range(n)])
        dom = T - star_inf - noadm
        c = T - Q
        rhs1 = Fraction(T) - Fraction(3 * Q, p) - (p - 2) ** (p - 2)
        print(f"p={p} n={n}: Spalten injektiv, Flaechen {minf}..{maxf} Punkte (blockierend: {minf >= 1}, <=3: {maxf <= 3})")
        print(f"  |T|={T} Formel={formel} gleich={T == formel}")
        print(f"  x_inf=*: {star_inf} <= 3Q/p: {star_inf * p <= 3 * Q}; ohne geeignete Achse: {noadm} <= (p-2)^(p-2): {noadm <= (p - 2) ** (p - 2)}")
        print(f"  Involutionspaare={dom // 2} (Bereich gerade: {dom % 2 == 0}); (1) erfuellt: {dom >= rhs1}")
        print(f"  pc/Q={trunc6(Fraction(p * c, Q))}  M_inv/(pc)={trunc6(Fraction(dom // 2, p * c))}  (1)/(2pc)={trunc6(rhs1 / (2 * p * c))}")
        # Stichprobe Involution
        ok = 0
        for _ in range(2000):
            w = zufallswort(B, rng)
            assert B.syndrom(w) == 0
            u = involution(B, w)
            if u is None:
                continue
            assert B.syndrom(u) == 0
            assert sum(x != y for x, y in zip(w, u)) == 2
            assert involution(B, u) == w
            ok += 1
        print(f"  Involution an {ok} Stichprobenwoertern: in T, Abstand 2, involutiv")
        if p in (5, 8):
            Tl, P2 = voll(B)
            print(f"  voll: {len(Tl)} Woerter, Abstand>=2, alle {p*(p-1)//2} Projektionen surjektiv, P2={P2}")
            if p == 5:
                idx = {w: k for k, w in enumerate(Tl)}
                edges = []
                for a in range(len(Tl)):
                    for b in range(a + 1, len(Tl)):
                        if sum(x != y for x, y in zip(Tl[a], Tl[b])) == 2:
                            edges.append((a, b))
                mm = max_matching(len(Tl), edges)
                inv = {frozenset((idx[w], idx[involution(B, w)])) for w in Tl if involution(B, w) is not None}
                print(f"  p=5: Kanten={len(edges)}, Involutionsmatching={len(inv)}, Maximum-Matching={mm}, |T|/2={len(Tl)//2}")


if __name__ == "__main__":
    main()
