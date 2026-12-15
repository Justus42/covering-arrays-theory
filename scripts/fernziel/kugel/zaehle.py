#!/usr/bin/env python3
"""Unabhaengiger Zaehler in der vollen linearen Huelle L = {y in F_q^r : sum y = 0}.

Nutzt weder gen.py noch sa.c.  Prueft fuer S ⊆ L direkt an der Definition:
  - S ⊆ L, jede 2-Flaeche getroffen (Ueberdeckung),
  - e = |S| - q^{r-2}, Flaechenbelegungen je Typ,
  - k(a) fuer alle a ausserhalb von L (Nachbarn y_i(a) = a mit a_i ersetzt),
    N_k und N_{>=2}, Pi = sum_F u_F (u_F - 1).
Aufrufe:
  zaehle.py datei q r      Datei: je Zeile ein Punkt (r Zahlen) oder 'S i1 i2 ...'
                           (Indizes wie gen.py quot q r-1 r simplex)
  zaehle.py matching q r c1 c2   Matching-Paar (Satz M) bauen und zaehlen
"""
import sys
from itertools import product, combinations
from collections import Counter

sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/packung')
from koerper import Koerper  # noqa: E402


def zaehle(K, r, S):
    q = K.q
    S = set(S)
    for y in S:
        s = 0
        for v in y:
            s = K.add[s][v]
        assert s == 0, ("Punkt nicht in L", y)
    # Ueberdeckung und Belegungen
    belegung = {}
    for y in S:
        for i, j in combinations(range(r), 2):
            key = (i, j) + tuple(y[k] for k in range(r) if k not in (i, j))
            belegung[key] = belegung.get(key, 0) + 1
    nflaechen = r * (r - 1) // 2 * q ** (r - 2)
    unbedeckt = nflaechen - len(belegung)
    e = len(S) - q ** (r - 2)
    Pi = sum(u * (u - 1) for u in belegung.values())
    typhist = {}
    for (i, j, *_), u in belegung.items():
        typhist.setdefault((i, j), Counter())[u] += 1
    # Kugeln: zaehle k(a) ueber die Nachbarn: a = y + t e_i, t != 0
    k = Counter()
    for y in S:
        for i in range(r):
            for t in range(1, q):
                a = y[:i] + (K.add[y[i]][t],) + y[i + 1:]
                k[a] += 1
    Nk = Counter(k.values())
    aussen = q ** r - q ** (r - 1)
    Nk[0] = aussen - len(k)
    N2 = sum(v for kk, v in Nk.items() if kk >= 2)
    return dict(e=e, unbedeckt=unbedeckt, Pi=Pi, Nk=dict(sorted(Nk.items())), N2=N2,
                typhist={t: dict(sorted(c.items())) for t, c in typhist.items()})


def lies(datei, K, r):
    q = K.q
    pts = []
    for z in open(datei):
        z = z.split()
        if not z or z[0].startswith('#'):
            continue
        if z[0] == 'S':
            alle = list(product(range(q), repeat=r - 1))
            for idx in z[1:]:
                y = alle[int(idx)]
                s = 0
                for v in y:
                    s = K.add[s][v]
                pts.append(y + (K.neg[s],))
        elif len(z) == r and all(w.lstrip('-').isdigit() for w in z):
            pts.append(tuple(int(w) for w in z))
    return pts


def matching_paar(K, r, c1=0, c2=1):
    """S = H_1 ∪ H_2, H_s = {y in L : sum_i g^s_i y_i = c_s}; g^1 konstant auf
    {1,2},{3,4},..., g^2 konstant auf {2,3},{4,5},...,{r,1} (r gerade)."""
    q = K.q
    assert r % 2 == 0 and r // 2 <= q
    g1 = [i // 2 for i in range(r)]
    g2 = [((i - 1) % r) // 2 for i in range(r)]
    S = []
    for y in product(range(q), repeat=r - 1):
        s = 0
        for v in y:
            s = K.add[s][v]
        yy = y + (K.neg[s],)
        w1 = w2 = 0
        for i in range(r):
            w1 = K.add[w1][K.mul[g1[i]][yy[i]]]
            w2 = K.add[w2][K.mul[g2[i]][yy[i]]]
        if w1 == c1 or w2 == c2:
            S.append(yy)
    return S


def main():
    if sys.argv[1] == 'matching':
        q, r = int(sys.argv[2]), int(sys.argv[3])
        c1 = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        c2 = int(sys.argv[5]) if len(sys.argv) > 5 else 1
        K = Koerper(q)
        S = matching_paar(K, r, c1, c2)
    else:
        datei, q, r = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
        K = Koerper(q)
        S = lies(datei, K, r)
    res = zaehle(K, r, S)
    q, r = K.q, r
    print(f"q={q} r={r} |S|={len(S)} e={res['e']} unbedeckt={res['unbedeckt']}")
    print(f"N_k={res['Nk']} N2={res['N2']} Pi={res['Pi']}")
    if res['e'] > 0:
        print(f"N2/e={res['N2'] / res['e']:.4f}  r(q+r-2)/2={r * (q + r - 2) / 2}  "
              f"rq-r^2/4={r * q - r * r / 4}  q*C(r,2)={q * r * (r - 1) // 2}")
    for t, h in sorted(res['typhist'].items()):
        print(f"  Typ {t}: {h}")


if __name__ == '__main__':
    main()
