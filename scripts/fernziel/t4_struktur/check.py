#!/usr/bin/env python3
"""Kontrollen zu docs/fernziel/T4_STRUKTUR_FABLE.md (nur Standardbibliothek).

Teil 1  echter Code q = 3: C = {x in Z_3^5 : Summe 0}, ein (5, 3^4, 2)_3-Code.
        Geprueft: Buendel (Satz 1), Genau-eins-Regel, Tangentenzahl 0/2
        (Satz 2a), Horozykel-Regel 0/2 (Satz 2b), Parallelpaarung (Satz 2c).
Teil 2  miquelsche Laguerre-Ebenen, q = 3, 5, 7, 11, 13 (Kreise = Polynome vom
        Grad <= 2 auf F_q und Leitkoeffizient im Erzeuger oo).  Dieselben
        Aussagen 2a-2c auf Ebenenniveau, dazu: Zahl der Komponenten des
        Beruehr-Semibiplans und Seiten = quadratischer Charakter.
Teil 3  harmonisches Paarwortmodell (Gemini), q = 5, 7, 9, 11, 13: Restgroessen
        e_X in {0, q}; Vergleich mit e_X = C(q,2) mod 3 (Abschnitt 4.3).
Teil 4  gehobenes harmonisches Modell HL(q) (mp_model.py), q = 3 ... 19:
        Regeln B, H, P2, D des Paarwort-Geruests ueber alle Schichten (Satz 3).
Teil 5  gerades q = 4: zwei Beruehrkreise an verschiedenen Punkten treffen
        sich in genau einem Punkt (Bemerkung zu Satz 2).

Ausgabe deterministisch; jede Zeile endet mit OK oder FAIL.
"""
import sys
from itertools import combinations, product

import mp_model

OKALL = True


def report(tag, ok, extra=""):
    global OKALL
    OKALL &= bool(ok)
    print("%-66s %s %s" % (tag, extra, "OK" if ok else "FAIL"))


def agr(u, v):
    return [m for m in range(len(u)) if u[m] == v[m]]


# ---------------------------------------------------------------- Teil 1
def part1():
    q, n = 3, 5
    C = [w for w in product(range(q), repeat=n) if sum(w) % q == 0]
    report("T1 q=3: |C| = q^4, je zwei Woerter <= 3 Uebereinstimmungen",
           len(C) == q ** 4 and all(len(agr(u, v)) <= 3
                                    for u, v in combinations(C, 2)))
    # Satz 1: "stimmen genau auf e ueberein" ist Aequivalenzrelation,
    # Klassen der Groesse q
    ok = True
    for e in combinations(range(n), 2):
        cls = {}
        for u in C:
            key = None
            for rep in cls:
                a = agr(u, rep)
                if a == list(e):
                    key = rep
                    break
            if key is None:
                cls[u] = [u]
            else:
                cls[key].append(u)
        for rep, mem in cls.items():
            ok &= len(mem) == q
            ok &= all(agr(a, b) == list(e) for a, b in combinations(mem, 2))
        ok &= len(cls) == q ** 3
    report("T1 Satz 1: Paarbuendel sind Klassen der Groesse q (alle e)", ok)
    # Genau-eins-Regel: zwei Woerter, die auf e uebereinstimmen, stimmen an
    # genau einer weiteren Stelle ueberein oder liegen im selben Buendel
    ok = True
    for u, v in combinations(C, 2):
        a = agr(u, v)
        if len(a) >= 2:
            ok &= len(a) in (2, 3)
    report("T1 Genau-eins-Regel (folgt aus Satz 1 und Abstand)", ok)
    # Satz 2a: Wort c, Dreierbuendel T auf {A,i,P} mit Werten (c_A, s, X),
    # s != c_i, X != c_P: Zahl der Woerter in T mit genau zwei
    # Uebereinstimmungen mit c ist 0 oder 2.
    ok, hist = True, {0: 0, 2: 0}
    c = C[0]
    for c in (C[0], C[17], C[80]):
        for A in range(n):
            for i, P in combinations([m for m in range(n) if m != A], 2):
                for s in range(q):
                    for X in range(q):
                        if s == c[i] or X == c[P]:
                            continue
                        T = [u for u in C if u[A] == c[A] and u[i] == s
                             and u[P] == X]
                        k = sum(1 for u in T if len(agr(u, c)) == 2)
                        ok &= k in (0, 2)
                        hist[k] = hist.get(k, 0) + 1
    report("T1 Satz 2a: 0 oder 2 Tangenten je einfach treffendem Buendel",
           ok and hist[0] == hist[2], "hist=%s" % hist)
    # Satz 2b: agr(c,u) = {A,B}, agr(c,u') = {A,B'}, B != B':
    # u, u' stimmen ausserhalb von A an 0 oder 2 Stellen ueberein.
    ok, hist = True, {}
    for c in (C[0], C[17]):
        near = [u for u in C if len(agr(u, c)) == 2]
        for u, v in combinations(near, 2):
            a, b = agr(u, c), agr(v, c)
            com = set(a) & set(b)
            if len(com) != 1:
                continue
            A = com.pop()
            k = len([m for m in agr(u, v) if m != A])
            ok &= k in (0, 2)
            hist[k] = hist.get(k, 0) + 1
    report("T1 Satz 2b: Horozykel-Regel 0/2", ok, "hist=%s" % hist)
    # Satz 2c: Ebene (A,i) = (c_A, s), s != c_i; Tangente t_B; die zu t_B
    # parallelen Sekanten bilden ein perfektes Matching von N - {A,i,B}.
    ok = True
    c = C[0]
    for A, i in product(range(n), repeat=2):
        if A == i:
            continue
        for s in range(q):
            if s == c[i]:
                continue
            plane = [u for u in C if u[A] == c[A] and u[i] == s]
            for B in range(n):
                if B in (A, i):
                    continue
                t = [u for u in plane if agr(u, c) == sorted((A, B))]
                ok &= len(t) == 1
                par = [u for u in plane if u != t[0]
                       and agr(u, t[0]) == sorted((A, i))]
                ok &= len(par) == q - 1
                cover = []
                for u in par:
                    z = [m for m in agr(u, c) if m != A]
                    ok &= len(z) in (0, 2)
                    cover += z
                rest = sorted(m for m in range(n) if m not in (A, i, B))
                ok &= sorted(cover) == rest
    report("T1 Satz 2c: Parallelpaarung (Pol einer Sekante)", ok)


# ---------------------------------------------------------------- Teil 2
def miquel(q):
    """Kreise als Tupel der Laenge q+1: (f(0..q-1), f_2)."""
    out = []
    for a, b, c2 in product(range(q), repeat=3):
        out.append(tuple((a + b * t + c2 * t * t) % q for t in range(q))
                   + (c2,))
    return out


def part2(q):
    L = miquel(q)
    n = q + 1
    idx = {w: k for k, w in enumerate(L)}
    for w in (L[0], L[(q * q + 3) % len(L)], L[len(L) // 2 + 1]):
        touch = [u for u in L if len(agr(u, w)) == 1]
        ok = len(touch) == (q + 1) * (q - 1)
        # Bloecke nach Beruehrpunkt
        byB = {}
        for u in touch:
            byB.setdefault(agr(u, w)[0], []).append(u)
        ok &= all(len(v) == q - 1 for v in byB.values())
        # 2b: zwei Beruehrkreise an verschiedenen Punkten: 0 oder 2
        h2 = {}
        for u, v in combinations(touch, 2):
            k = len(agr(u, v))
            if agr(u, w) == agr(v, w):
                ok &= k == 1          # nur der Beruehrpunkt
            else:
                ok &= k in (0, 2)
                h2[k] = h2.get(k, 0) + 1
        # 2a: zwei Punkte ausserhalb von w auf verschiedenen Erzeugern:
        # 0 oder 2 Beruehrkreise durch beide; Seiten
        pts = [(m, s) for m in range(n) for s in range(q) if s != w[m]]
        pid = {p: k for k, p in enumerate(pts)}
        through = {p: set() for p in pts}
        for k, u in enumerate(touch):
            for m in range(n):
                if u[m] != w[m]:
                    through[(m, u[m])].add(k)
        par = list(range(len(pts)))

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        h1 = {}
        for p, r in combinations(pts, 2):
            if p[0] == r[0]:
                continue
            k = len(through[p] & through[r])
            ok &= k in (0, 2)
            h1[k] = h1.get(k, 0) + 1
            if k:
                par[find(pid[p])] = find(pid[r])
        comps = {}
        for p in pts:
            comps.setdefault(find(pid[p]), []).append(p)
        sizes = sorted(len(v) for v in comps.values())
        # Seiten = quadratischer Charakter der Hoehendifferenz
        sq = {x * x % q for x in range(1, q)}
        ok &= all(len({((s - w[m]) % q) in sq for m, s in v}) == 1
                  for v in comps.values())
        ok &= h1.get(0, 0) == h1.get(2, 0)
        report("T2 q=%d Kreis %d: Semibiplan 0/2 beidseitig, Seiten" %
               (q, idx[w]), ok and sizes == [(q * q - 1) // 2] * 2,
               "Komp=%s" % sizes)
    # 2c auf Ebenenniveau: Ableitung in (i,s), w als Oval
    w = L[0]
    ok = True
    for i in (0, q):
        for s in range(1, q):
            plane = [u for u in L if u[i] == s]
            tang = {}
            for u in plane:
                a = agr(u, w)
                if len(a) == 1:
                    tang[a[0]] = u
            ok &= len(tang) == q
            for B, t in tang.items():
                par = [u for u in plane if u != t and agr(u, t) == [i]]
                ok &= len(par) == q - 1
                cover = []
                for u in par:
                    z = agr(u, w)
                    ok &= len(z) in (0, 2)
                    cover += z
                ok &= sorted(cover) == sorted(m for m in range(n)
                                              if m not in (i, B))
    report("T2 q=%d Satz 2c: Parallelpaarung in abgeleiteten Ebenen" % q, ok)


# ---------------------------------------------------------------- Teil 3
def gf(q):
    if q == 9:                      # F_3[i]/(i^2+1), Element a + 3 b
        def add(x, y):
            return (x % 3 + y % 3) % 3 + 3 * ((x // 3 + y // 3) % 3)

        def mul(x, y):
            a, b, c, d = x % 3, x // 3, y % 3, y // 3
            return (a * c - b * d) % 3 + 3 * ((a * d + b * c) % 3)
    else:
        def add(x, y):
            return (x + y) % q

        def mul(x, y):
            return x * y % q
    neg = {x: next(y for y in range(q) if add(x, y) == 0) for x in range(q)}
    inv = {x: next(y for y in range(q) if mul(x, y) == 1)
           for x in range(1, q)}
    return add, mul, neg, inv


def part3(q):
    add, mul, neg, inv = gf(q)
    INF = q
    label, k = {}, 0
    for d in range(1, q):
        if d not in label:
            k += 1
            label[d] = label[neg[d]] = k

    def u(Cc, y):
        if Cc == INF:
            return y
        if y == INF:
            return 0
        return inv[add(Cc, neg[y])]
    words = {}
    for A, B in combinations(range(q + 1), 2):
        words[(A, B)] = [0 if X in (A, B) else
                         label[add(u(X, B), neg[u(X, A)])]
                         for X in range(q + 1)]
    # Definitionen: benachbarte Paarwoerter genau eine weitere Stelle
    ok = True
    for (e, x), (f, y) in combinations(words.items(), 2):
        if len(set(e) & set(f)) == 1:
            ok &= sum(1 for m in range(q + 1)
                      if x[m] == y[m] and x[m] != 0) == 1
    # Restgroessen je Stelle und Farbe (alle q-1 Farben, auch unbenutzte)
    sizes = set()
    for P in range(q + 1):
        cnt = {X: 0 for X in range(1, q)}
        for e, x in words.items():
            if P not in e:
                cnt[x[P]] += 1
        sizes |= set(cnt.values())
    need = (q * (q - 1) // 2) % 3
    viol = sorted(s for s in sizes if s % 3 != need)
    verdict = ("verletzt e = C(q,2) mod 3 bei e in %s" % viol) if viol \
        else "mod 3 erfuellt"
    report("T3 q=%d harmonisch: Restgroessen %s, C(q,2) mod 3 = %d" %
           (q, sorted(sizes), need),
           ok and sizes == {0, q} and (bool(viol) == (q % 3 != 0)), verdict)


def part4(q):
    bad, dmax = mp_model.violations(q, mp_model.HL(q))
    if q % 4 == 3:
        ok = bad["B"] == bad["H"] == bad["P2"] == 0
        ok &= (bad["D"] == 0) == (q == 3) and dmax == (1 if q == 3 else 5)
    else:
        ok = bad["B"] == 0 and bad["H"] > 0
    report("T4 HL(%d), q mod 4 = %d: Verstoesse B/H/P2/D = %d/%d/%d/%d" %
           (q, q % 4, bad["B"], bad["H"], bad["P2"], bad["D"]), ok,
           "max. disjunkt %d" % dmax)


def part5():
    # F_4 = {0, 1, w, w+1} als 0..3; Addition = XOR
    mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    L = [tuple(a ^ mul[b][t] ^ mul[c2][mul[t][t]] for t in range(4)) + (c2,)
         for a, b, c2 in product(range(4), repeat=3)]
    w = L[0]
    touch = [u for u in L if len(agr(u, w)) == 1]
    ok = len(touch) == 5 * 3
    for u, v in combinations(touch, 2):
        if agr(u, w) != agr(v, w):
            ok &= len(agr(u, v)) == 1
        else:
            ok &= len(agr(u, v)) == 1 and agr(u, v) == agr(u, w)
    report("T5 q=4 miquelsch: Beruehrkreise verschiedener Punkte, genau 1",
           ok)


def main():
    part1()
    for q in (3, 5, 7, 11, 13):
        part2(q)
    for q in (5, 7, 9, 11, 13):
        part3(q)
    for q in (3, 5, 7, 11, 13, 17, 19):
        part4(q)
    part5()
    print("ALLE OK" if OKALL else "FEHLER")
    sys.exit(0 if OKALL else 1)


if __name__ == "__main__":
    main()
