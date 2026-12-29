"""Bruchstelle der Planaritaet (Bericht §3): eine Familie, deren Kappe eine verdrehte Kubik ist.

Kappe X(t:u) = [ -t N : u N : t^3 : u^3 ] in PG(3,s) = PG(W* + V), N = t^2 - nu u^2 irreduzibel
(nu Nichtquadrat).  ell = (-tN, uN) ist nie 0, die Projektion von der Achse J = {ell = 0} ist
bijektiv auf PG(1,s); J ist eine imaginaere Sehne (N = 0).  Also: s+1 Kosetten der s+1
Komponenten einer ersetzten Familie (voll sichtbar), keine drei kopunktal, keine Ebene mit vier
Kappenpunkten.

Geprueft: (a) Kappe, keine 4 koplanar, Projektion bijektiv (exakt, alle Teilmengen);
(b) fuer s = 7, 11 direkt in GF(q)^2: die Kosetten {z : ell_t(x) = a1, ell_t(y) = a2} sind
paarweise schneidend, keine drei kopunktal, und jede GF(q)-Gerade reeller Richtung enthaelt
hoechstens drei von ihnen;
(c) Zahlen: Ebenen mit 3 Punkten C(s+1,3); bei K = 1 (Hall) waeren alle frei (k = 3 im Fenster,
s >= 17) und C(s+1,3) > t: Widerspruch; bei K >= 2 ist keine Ebene erzwungen frei.
"""
from itertools import combinations
from math import comb
from gf import GF
from schwellen import fenster, groessen
from struktur import rang_mod


def nichtquadrat(s):
    return next(a for a in range(2, s) if pow(a, (s - 1) // 2, s) == s - 1)


def kubik(s):
    nu = nichtquadrat(s)
    pts = []
    for (t, u) in [(t, 1) for t in range(s)] + [(1, 0)]:
        N = (t * t - nu * u * u) % s
        pts.append([(-t * N) % s, (u * N) % s, pow(t, 3, s), pow(u, 3, s)])
    return pts


def pruefe_pg3(s):
    P = kubik(s)
    assert all(p[0] or p[1] for p in P)
    proj = set()
    for p in P:
        i = 0 if p[0] else 1
        iv = pow(p[i], s - 2, s)
        proj.add(((p[0] * iv) % s, (p[1] * iv) % s))
    assert len(proj) == s + 1
    for a, b, c in combinations(P, 3):
        assert rang_mod([a, b, c], s) == 3
    vier = sum(1 for Q in combinations(P, 4) if rang_mod(list(Q), s) <= 3)
    assert vier == 0
    return len(P)


def realisiere(s):
    """Kosetten in GF(q)^2 (Hall-Koordinaten der Familie: Komponenten lambda*GF(s)^2)."""
    F = GF(s, 2)
    q = F.q
    P = kubik(s)

    def ell(l, w):       # l = (l(1), l(theta)), w = w0 + w1 theta
        return (l[0] * F.dig[w][0] + l[1] * F.dig[w][1]) % s
    kos = []
    for p in P:
        l = (p[0], p[1])
        menge = frozenset(x * q + y for x in range(q) for y in range(q)
                          if ell(l, x) == p[2] and ell(l, y) == p[3])
        assert len(menge) == q
        kos.append(menge)
    # paarweise genau ein Schnittpunkt, keine drei kopunktal
    for A, B in combinations(kos, 2):
        assert len(A & B) == 1
    zaehl = {}
    for A in kos:
        for z in A:
            zaehl[z] = zaehl.get(z, 0) + 1
    assert max(zaehl.values()) == 2
    # GF(q)-Geraden reeller Richtung: y = m x + c (m in GF(s)), x = c
    maxtreffer, verteilung = 0, {}
    for m in list(range(s)) + [None]:
        for c in range(q):
            g = ([c * q + y for y in range(q)] if m is None else
                 [x * q + F.add[F.mul[m][x]][c] for x in range(q)])
            gs = set(g)
            k = 0
            for A in kos:
                h = len(A & gs)
                assert h in (0, s)
                k += h == s
            verteilung[k] = verteilung.get(k, 0) + 1
    return verteilung


def main():
    print("== verdrehte Kubik als Familienkappe")
    for s in (7, 11, 13, 17, 19, 23):
        n = pruefe_pg3(s)
        print(f"s={s}: {n} Kappenpunkte, keine 3 kollinear, keine 4 koplanar, Projektion von J bijektiv")
    for s in (7, 11):
        v = realisiere(s)
        print(f"s={s}: in GF({s*s})^2 realisiert; Geraden reeller Richtung nach Zahl der getroffenen Kosetten "
              f"(je s Punkte): {dict(sorted(v.items()))}")
    print()
    print("== Zaehlung: Ebenen mit 3 Kappenpunkten = C(s+1,3); freie Punkte hoechstens t")
    print("s | C(s+1,3) | K=1: t, 3 im Fenster?, Widerspruch? | K=2: t, kleinstes k im Fenster, Widerspruch?")
    for s in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
        e3 = comb(s + 1, 3)
        zeile = [str(s), str(e3)]
        for K in (1, 2):
            w = [fenster(s, K, h) for h in range(3)]
            _, tmax, _, _ = groessen(s, K, 2)
            drei = all(3 in x for x in w)
            km = min((x[0] for x in w if x), default='-') if K == 2 else ''
            wid = 'ja' if drei and e3 > tmax else 'nein'
            zeile.append(f"t<={tmax}, {'ja' if drei else 'nein'}, {wid}" if K == 1 else
                         f"t<={tmax}, k_min={km}, {wid}")
        print(' | '.join(zeile))


if __name__ == '__main__':
    main()
