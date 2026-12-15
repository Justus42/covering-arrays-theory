#!/usr/bin/env python3
"""Instanzen fuer die Kugel-Stabilitaet (Bericht R3_TQ_KUGEL_OPUS.md).

Eine Instanz ist eine Inzidenzstruktur
  - Punkte 0..n-1 (die Punkte von L bzw. des Quotienten F_q^c),
  - Bloecke (2-Flaechen bzw. Geraden), die jede Ueberdeckung treffen muss,
  - Kugeln (B(a) bzw. Homothetien z - delta P) mit je r Punkten,
  - Sollgroesse b0 (= q^{r-2} bzw. q^{c-1}), also e = |S| - b0.
N_{>=2} = Zahl der Kugeln mit mindestens zwei Punkten in S.

Aufrufe (Ausgabe auf stdout, Format siehe schreibe()):
  gen.py quot q c r P [seed]     lineares Quotientenmodell psi: F_q^r -> F_q^c
         P = 'match' (Matching-Paar, r gerade, Satz M),
             'gen' (zufaellig, alle Richtungen u_i-u_j verschieden),
             'kegel' (c = 2: (1,0) und r-1 Punkte auf der y-Achse, zufaellig),
             'simplex' (c = r-1, u_i = e_i, u_r = 0: die volle lineare Huelle),
             oder explizit '1,0;0,1;2,3;...'
  gen.py latin q r seed          volle nichtlineare lateinische Huelle
         x_r = f(x_1..x_{r-1}), f Verkettung zufaelliger lateinischer Quadrate
         (Jacobson-Matthews), also im Allgemeinen keine Gruppenhuelle.
"""
import random
import sys
from itertools import combinations, product

sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/packung')
from koerper import Koerper  # noqa: E402


def schreibe(n, b0, r, bloecke, kugeln, kopf, out=sys.stdout):
    out.write(f"# {kopf}\n")
    out.write(f"{n} {b0} {r} {len(bloecke)} {len(kugeln)}\n")
    for B in bloecke:
        out.write(str(len(B)) + " " + " ".join(map(str, B)) + "\n")
    for K in kugeln:
        out.write(" ".join(map(str, K)) + "\n")


def rang(K, vs):
    """Rang einer Vektorliste ueber F_q (Gauss)."""
    M = [list(v) for v in vs]
    rg, ncol = 0, len(M[0]) if M else 0
    for col in range(ncol):
        piv = next((i for i in range(rg, len(M)) if M[i][col]), None)
        if piv is None:
            continue
        M[rg], M[piv] = M[piv], M[rg]
        inv = K.inv[M[rg][col]]
        M[rg] = [K.mul[inv][x] for x in M[rg]]
        for i in range(len(M)):
            if i != rg and M[i][col]:
                f = M[i][col]
                M[i] = [K.add[x][K.neg[K.mul[f][y]]] for x, y in zip(M[i], M[rg])]
        rg += 1
    return rg


def quotient(q, c, r, P, rng):
    K = Koerper(q)
    pts = list(product(range(q), repeat=c))
    idx = {p: i for i, p in enumerate(pts)}

    def vadd(a, b):
        return tuple(K.add[x][y] for x, y in zip(a, b))

    def skal(t, a):
        return tuple(K.mul[t][x] for x in a)

    def vneg(a):
        return tuple(K.neg[x] for x in a)

    def norm(d):
        lead = next(x for x in d if x)
        return skal(K.inv[lead], d)

    if P == 'simplex':
        assert c == r - 1
        P = [tuple(1 if k == i else 0 for k in range(c)) for i in range(c)] + [tuple([0] * c)]
    elif P == 'kegel':
        assert c == 2
        ys = rng.sample(range(q), r - 1)
        P = [(1, 0)] + [(0, y) for y in ys]
    elif P == 'match':
        # Matching-Paar (Satz M): erste Koordinaten konstant auf {1,2},{3,4},..,
        # zweite auf {2,3},..,{r,1}; weitere Koordinaten zufaellig
        while True:
            P = [tuple([i // 2, ((i - 1) % r) // 2] + [rng.randrange(q) for _ in range(c - 2)])
                 for i in range(r)]
            if len(set(P)) == r and rang(K, [vadd(a, vneg(P[0])) for a in P[1:]]) == c:
                break
    elif P == 'gen':
        assert r * (r - 1) // 2 <= (q ** c - 1) // (q - 1), "zu wenige Richtungen fuer 'gen'"
        for _ in range(10 ** 6):
            P = rng.sample(pts, r)
            D = {norm(vadd(a, vneg(b))) for a, b in combinations(P, 2)}
            # affin aufspannend: pruefe ueber Rang der Differenzen (c=2 genuegt Nicht-Kollinearitaet)
            if len(D) == r * (r - 1) // 2 and rang(K, [vadd(a, vneg(P[0])) for a in P[1:]]) == c:
                break
        else:
            raise SystemExit("'gen': kein P in 10^6 Versuchen")
    else:
        P = [tuple(int(x) for x in s.split(',')) for s in P.split(';')]
    assert len(P) == r and len(set(P)) == r
    assert rang(K, [vadd(a, vneg(P[0])) for a in P[1:]]) == c, "P spannt F_q^c nicht affin auf"
    D = {}
    for i, j in combinations(range(r), 2):
        D.setdefault(norm(vadd(P[i], vneg(P[j]))), []).append((i, j))
    bloecke = []
    for d in D:
        gesehen = set()
        for x in pts:
            if x in gesehen:
                continue
            g = []
            for t in range(q):
                y = vadd(x, skal(t, d))
                g.append(idx[y])
                gesehen.add(y)
            bloecke.append(g)
    kugeln = []
    for z in pts:
        for dl in range(1, q):
            kugeln.append([idx[vadd(z, vneg(skal(dl, u)))] for u in P])
    mu = sorted(len(v) for v in D.values())
    kopf = f"quot q={q} c={c} r={r} P={P} Richtungen={len(D)} mu={mu}"
    return len(pts), q ** (c - 1), r, bloecke, kugeln, kopf


def lat_quadrat(q, rng, schritte=None):
    """Zufaelliges lateinisches Quadrat (Jacobson-Matthews), als Tafel."""
    # Inzidenzwuerfel M[x][y][z] in {-1,0,1}
    M = [[[1 if (x + y) % q == z else 0 for z in range(q)] for y in range(q)] for x in range(q)]
    if schritte is None:
        schritte = 50 * q ** 3
    eigen = True
    imp = None
    for _ in range(schritte):
        if eigen:
            while True:
                x, y, z = rng.randrange(q), rng.randrange(q), rng.randrange(q)
                if M[x][y][z] == 0:
                    break
            x1 = next(a for a in range(q) if M[a][y][z] == 1)
            y1 = next(b for b in range(q) if M[x][b][z] == 1)
            z1 = next(c for c in range(q) if M[x][y][c] == 1)
        else:
            x, y, z = imp
            x1 = rng.choice([a for a in range(q) if M[a][y][z] == 1])
            y1 = rng.choice([b for b in range(q) if M[x][b][z] == 1])
            z1 = rng.choice([c for c in range(q) if M[x][y][c] == 1])
        M[x][y][z] += 1
        M[x][y1][z1] += 1
        M[x1][y][z1] += 1
        M[x1][y1][z] += 1
        M[x][y1][z] -= 1
        M[x1][y][z] -= 1
        M[x][y][z1] -= 1
        M[x1][y1][z1] -= 1
        if M[x1][y1][z1] == -1:
            eigen, imp = False, (x1, y1, z1)
        else:
            eigen = True
    while not eigen:  # bis zum eigentlichen Quadrat weiterlaufen
        x, y, z = imp
        x1 = rng.choice([a for a in range(q) if M[a][y][z] == 1])
        y1 = rng.choice([b for b in range(q) if M[x][b][z] == 1])
        z1 = rng.choice([c for c in range(q) if M[x][y][c] == 1])
        for (a, b, c_, s) in [(x, y, z, 1), (x, y1, z1, 1), (x1, y, z1, 1), (x1, y1, z, 1),
                              (x, y1, z, -1), (x1, y, z, -1), (x, y, z1, -1), (x1, y1, z1, -1)]:
            M[a][b][c_] += s
        if M[x1][y1][z1] == -1:
            imp = (x1, y1, z1)
        else:
            eigen = True
    T = [[next(z for z in range(q) if M[x][y][z] == 1) for y in range(q)] for x in range(q)]
    for x in range(q):
        assert sorted(T[x]) == list(range(q))
        assert sorted(T[a][x] for a in range(q)) == list(range(q))
    return T


def lateinisch(q, r, rng):
    Qs = [lat_quadrat(q, rng) for _ in range(r - 2)]

    def f(xs):
        v = xs[0]
        for Q, x in zip(Qs, xs[1:]):
            v = Q[v][x]
        return v
    pts = [xs + (f(xs),) for xs in product(range(q), repeat=r - 1)]
    idx = {p: i for i, p in enumerate(pts)}
    # Achsengeraden: (i, Rest ohne i) -> Punkt
    achse = {}
    for p in pts:
        for i in range(r):
            key = (i, p[:i] + p[i + 1:])
            assert key not in achse, "keine lateinische Huelle"
            achse[key] = idx[p]
    bl = {}
    for p in pts:
        for i, j in combinations(range(r), 2):
            key = (i, j, tuple(p[k] for k in range(r) if k != i and k != j))
            bl.setdefault(key, []).append(idx[p])
    bloecke = list(bl.values())
    assert all(len(B) == q for B in bloecke)
    Lset = set(pts)
    kugeln = []
    for a in product(range(q), repeat=r):
        if a in Lset:
            continue
        kugeln.append([achse[(i, a[:i] + a[i + 1:])] for i in range(r)])
    kopf = f"latin q={q} r={r} Quadrate={Qs}"
    return len(pts), q ** (r - 2), r, bloecke, kugeln, kopf


def main():
    art = sys.argv[1]
    if art == 'quot':
        q, c, r = map(int, sys.argv[2:5])
        P = sys.argv[5]
        seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
        schreibe(*quotient(q, c, r, P, random.Random(seed)))
    elif art == 'latin':
        q, r, seed = map(int, sys.argv[2:5])
        schreibe(*lateinisch(q, r, random.Random(seed)))
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
