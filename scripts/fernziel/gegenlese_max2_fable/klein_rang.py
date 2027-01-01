#!/usr/bin/env python3
"""Klein-Rang-Zensus ueber den Royle-Katalog der 1347 Spreizungen von PG(3,7).

Fuer jede Spreizung S = {x=0, y=0, y=xA} und jedes Paar {i,j} fehlender Geraden:
Rang der Pluecker-Vektoren der uebrigen 48 Geraden in F_7^6.
Rang <= 5  <=>  die 48 Geraden sind total isotrop fuer eine alternierende Form
(liegen in einem linearen Komplex).  Nur Standardbibliothek, deterministisch.
"""
import sys, itertools, collections
P = 7
INV = [0] + [pow(a, P - 2, P) for a in range(1, P)]

def vec(m):
    a, b, c, d = (int(ch) for ch in m)
    return (1, a, b, c, d, (a * d - b * c) % P)

def rank(vs):
    basis = []  # Liste (pivot, vektor)
    for v in vs:
        v = list(v)
        for piv, b in basis:
            if v[piv]:
                f = v[piv]
                v = [(x - f * y) % P for x, y in zip(v, b)]
        for k in range(6):
            if v[k]:
                iv = INV[v[k]]
                basis.append((k, [(x * iv) % P for x in v]))
                break
        if len(basis) == 6:
            return 6
    return len(basis)

def main(path):
    voll = collections.Counter()
    paar = collections.Counter()
    treffer = []
    for line in open(path):
        parts = line.split()
        if not parts:
            continue
        sid, mats = parts[0], parts[1:]
        assert len(mats) == 48
        vs = [(1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1)] + [vec(m) for m in mats]
        names = ["0", "inf"] + mats
        rv = rank(vs)
        voll[rv] += 1
        low = []
        for i, j in itertools.combinations(range(50), 2):
            r = rank([v for k, v in enumerate(vs) if k != i and k != j])
            paar[r] += 1
            if r <= 5:
                low.append((names[i], names[j], r))
        if rv <= 5 or low:
            rs = collections.Counter(r for _, _, r in low)
            treffer.append((sid, rv, dict(sorted(rs.items())), low[:3]))
    print("Spreizungen:", sum(voll.values()))
    print("Rang aller 50 Geraden:", dict(sorted(voll.items())))
    print("Rang der 48 Geraden ueber alle (S, Paar):", dict(sorted(paar.items())))
    print("Typen mit Rang <= 5 (voll oder an einem Paar):")
    for t in treffer:
        print("  Typ", t[0], "| Rang voll", t[1], "| Paare nach Rang", t[2], "| Beispiele", t[3])

if __name__ == "__main__":
    main(sys.argv[1])
