#!/usr/bin/env python3
"""Gegenprobe zu inv_suche.c (zweites Verfahren, Python, nur Standardbibliothek).

Teil 1: PG(2,p), p = 5, 7, in homogenen Koordinaten (Kollinearitaet ueber die Determinante).
Lagen wie in inv_suche.c (x o y = 2xy, h_mu = (mu x, mu^2 y)):
  I   V = (0:1:0) = (oo),  a = [x=0], b = l_oo
  III V = (1:0:0) = (0),   a = [y=0], b = l_oo
  V   V = (0:0:1) = (0,0), a = [x=0], b = [y=0]
ALLE Boegen der Form der Lage (Tiefensuche), dann die unter h_mu invarianten gezaehlt und nach
Ergaenzung eingeordnet. Die Zahlen muessen mit inv_suche.c (Lage, p, 1, 0, d) uebereinstimmen.

Teil 2: tw27 (x^3 y + x y^3 ueber GF(27)) und PG(2,27) als Inzidenzstruktur (Geraden als
Punktmengen, aus der Tafel gebaut), Lagen I, III, V, Gruppe C_13: alle invarianten Kandidaten
(27^2 je Lage) direkt an allen Geraden geprueft.
"""
import itertools
import re
import subprocess
import sys

ERG = {}   # (ebene, lage, d) -> (invariant, ueber a, ueber b, vollstaendig)


def det3(u, v, w, p):
    return (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0])
            + u[2] * (v[0] * w[1] - v[1] * w[0])) % p


def norm(v, p):
    for c in v:
        if c % p:
            inv = pow(c, p - 2, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError


def punkte(p):
    pts = set()
    for v in itertools.product(range(p), repeat=3):
        if any(v):
            pts.add(norm(v, p))
    return sorted(pts)


def lage_daten(p, lage):
    V = {'I': (0, 1, 0), 'III': (1, 0, 0), 'V': (0, 0, 1)}[lage]
    # a, b als Geraden (Normalvektoren): Punkt X liegt auf L, wenn X.L = 0
    a, b = {'I': ((1, 0, 0), (0, 0, 1)), 'III': ((0, 1, 0), (0, 0, 1)),
            'V': ((1, 0, 0), (0, 1, 0))}[lage]
    P = punkte(p)
    Ls = P  # Geraden = Normalvektoren, gleiche Menge
    durchV = [L for L in Ls if sum(x * y for x, y in zip(V, L)) % p == 0]
    sicht = [L for L in durchV if norm(L, p) not in (norm(a, p), norm(b, p))]
    auf = {L: [X for X in P if X != V and sum(x * y for x, y in zip(X, L)) % p == 0] for L in sicht}
    return V, a, b, P, sicht, auf


def ist_bogen(pts, V, p):
    alle = list(pts) + [V]
    for u, v, w in itertools.combinations(alle, 3):
        if det3(u, v, w, p) == 0:
            return False
    return True


def ergaenzung(pts, V, a, b, P, p):
    """Punkte auf a oder b (ohne V), die den q-Bogen pts u {V} zu einem Oval ergaenzen."""
    alle = list(pts) + [V]
    ra, rb = [], []
    for X in P:
        if X == V or X in pts:
            continue
        on_a = sum(x * y for x, y in zip(X, a)) % p == 0
        on_b = sum(x * y for x, y in zip(X, b)) % p == 0
        if not (on_a or on_b):
            continue
        ok = all(det3(X, u, v, p) for u, v in itertools.combinations(alle, 2))
        if ok:
            (ra if on_a else rb).append(X)
    return ra, rb


def alle_boegen(p, V, sicht, auf):
    """Tiefensuche: ein Punkt je sichtbarer Gerade, mit V keine drei kollinear."""
    erg = []
    wahl = []

    def rek(i):
        if i == len(sicht):
            erg.append(tuple(wahl))
            return
        for X in auf[sicht[i]]:
            if all(det3(X, u, v, p) for u, v in itertools.combinations(wahl + [V], 2)):
                wahl.append(X)
                rek(i + 1)
                wahl.pop()
    rek(0)
    return erg


def h(mu, X, p):
    # (x:y:z) -> (mu x : mu^2 y : z)
    return norm((mu * X[0], mu * mu * X[1], X[2]), p)


def erzeuger(p):
    for g in range(2, p):
        if len({pow(g, i, p) for i in range(p - 1)}) == p - 1:
            return g


def main():
    gesamt_fehler = 0
    for p in (5, 7):
        g = erzeuger(p)
        for lage in ('I', 'III', 'V'):
            V, a, b, P, sicht, auf = lage_daten(p, lage)
            B = alle_boegen(p, V, sicht, auf)
            for d in [d for d in range(2, p) if (p - 1) % d == 0]:
                mu = pow(g, (p - 1) // d, p)
                inv = [K for K in B if {h(mu, X, p) for X in K} == set(K)]
                na = nb = nv = 0
                for K in inv:
                    ra, rb = ergaenzung(set(K), V, a, b, P, p)
                    if ra:
                        na += 1
                    elif rb:
                        nb += 1
                    else:
                        nv += 1
                ERG[((p, 1, 0), lage, d)] = (len(inv), na, nb, nv)
                print(f"PG(2,{p}) Lage {lage:3s} C_{d}: Boegen der Form {len(B)}, invariant {len(inv)}"
                      f" (ueber a {na}, ueber b {nb}, vollstaendig {nv})")
    gesamt_fehler += teil2()
    if len(sys.argv) > 1:
        gesamt_fehler += vergleich(sys.argv[1])
    print(f"Gesamt Fehler {gesamt_fehler}")


def vergleich(programm):
    """Dieselben Faelle mit inv_suche.c; Zahlen muessen uebereinstimmen."""
    abw = 0
    for ((p, n, k), lage, d), soll in sorted(ERG.items()):
        aus = subprocess.run([programm, lage, str(p), str(n), str(k), str(d)],
                             capture_output=True, text=True).stdout
        m = re.search(r"Ergebnis: (\d+) invariante.*?ueber a ergaenzbar (\d+).*?ueber b ergaenzbar (\d+), "
                      r"vollstaendig (\d+)", aus)
        if m:
            ist = tuple(int(x) for x in m.groups())
        elif "invariante Boegen: 0" in aus:
            ist = (0, 0, 0, 0)
        else:
            ist = None
        if ist != soll:
            abw += 1
            print(f"  ABWEICHUNG {p}^{n} k={k} Lage {lage} C_{d}: Python {soll}, C {ist}")
    print(f"Vergleich mit inv_suche.c: {len(ERG)} Faelle, Abweichungen {abw}")
    return abw


def teil2():
    from do_sektor import GF
    fehler = 0
    for name, k in (("PG(2,27)", 0), ("tw27", 1)):
        F = GF(3, 3)
        q, s = 27, 3 ** k
        def o(x, y):
            return F.add(F.mul(F.pw(x, s), y), F.mul(x, F.pw(y, s)))
        # Punkte: ('a', x, y), ('f', m), ('oo',);  Geraden als frozensets
        pts = [('a', x, y) for x in range(q) for y in range(q)] + [('f', m) for m in range(q)] + [('oo',)]
        lines = []
        for m in range(q):
            for t in range(q):
                lines.append(frozenset([('a', x, F.add(o(x, m), t)) for x in range(q)] + [('f', m)]))
        for c in range(q):
            lines.append(frozenset([('a', c, y) for y in range(q)] + [('oo',)]))
        loo = frozenset([('f', m) for m in range(q)] + [('oo',)])
        lines.append(loo)
        assert len(lines) == q * q + q + 1
        # Ebenenaxiom (Stichprobe): je zwei Geraden genau ein gemeinsamer Punkt
        for i in range(0, len(lines), 37):
            for j in range(i + 1, len(lines), 41):
                if len(lines[i] & lines[j]) != 1:
                    fehler += 1
        e = s + 1
        g = F.exp[1]
        mu = F.pw(g, 2)          # Ordnung 13
        def h(P):
            if P[0] == 'a':
                return ('a', F.mul(mu, P[1]), F.mul(F.pw(mu, e), P[2]))
            if P[0] == 'f':
                return ('f', F.mul(mu, P[1]))
            return P
        def gerade(menge):
            for L in lines:
                if menge <= L:
                    return L
        lagen = {
            'I': (('oo',), gerade({('a', 0, 0), ('oo',)}), loo),
            'III': (('f', 0), gerade({('a', 0, 0), ('f', 0)}), loo),
            'V': (('a', 0, 0), gerade({('a', 0, 0), ('oo',)}), gerade({('a', 0, 0), ('f', 0)})),
        }
        for lage, (V, A, B) in lagen.items():
            sicht = [L for L in lines if V in L and L not in (A, B)]
            # Bahnen von <h> auf den sichtbaren Geraden
            rest = set(sicht)
            bahnen = []
            while rest:
                L0 = min(rest, key=lambda L: sorted(map(str, L)))
                b = [L0]
                L = L0
                while True:
                    L = frozenset(h(P) for P in L)
                    if L == L0:
                        break
                    b.append(L)
                for L in b:
                    rest.discard(L)
                bahnen.append(b)
            # invariante Boegen: auf L0 jeder Bahn einen Punkt waehlen, Rest per h
            kand = [sorted(L0 - {V}) for L0 in (b[0] for b in bahnen)]
            nb = na = nbb = nv = 0
            for wahl in itertools.product(*kand):
                menge = set()
                ok = True
                for P0, b in zip(wahl, bahnen):
                    P = P0
                    for _ in b:
                        menge.add(P)
                        P = h(P)
                    if P != P0:
                        ok = False
                if not ok or len(menge) != q - 1:
                    continue
                bog = menge | {V}
                if any(len(L & bog) > 2 for L in lines):
                    continue
                nb += 1
                erg = [P for P in pts if P not in bog and (P in A or P in B)
                       and all(len(L & bog) <= 1 for L in lines if P in L)]
                if any(P in A for P in erg):
                    na += 1
                elif erg:
                    nbb += 1
                else:
                    nv += 1
            ERG[((3, 3, k), lage, 13)] = (nb, na, nbb, nv)
            print(f"{name} Lage {lage:3s} C_13: invariant {nb} (ueber a {na}, ueber b {nbb}, vollstaendig {nv})")
    return fehler


if __name__ == '__main__':
    main()
