#!/usr/bin/env python3
"""pruefe_zeuge.py datei q r [--typ 1|2]: unabhaengige Pruefung eines Zeugen S (ohne defekt_cnf.py).

Prueft direkt an der Definition:
  (a) S in L = {x : sum x_i = 0} ueber (F_q,+) = (Z_p)^k (eigene Arithmetik: Ziffernvektoren),
  (b) jede 2-Flaeche jedes Typs {i,j} ist ueberdeckt; Belegung: F_ij(0) genau 2, sonst genau 1,
  (c) |S| = q^(r-2) + 1, 0 in S (Typ 1) bzw. 0 nicht in S (Typ 2),
  (d) vc(S) = |S| - alpha(S), alpha exakt: maximale unabhaengige Menge im Konfliktgraphen
      (Kante = Hamming-Abstand 2), je Zusammenhangskomponente durch vollstaendige Suche.
Erwartet: Typ 1 vc = 1, Typ 2 vc = C(r,2). Exit 0 nur wenn alles stimmt.
"""
import sys, itertools
from math import comb

def main():
    a = sys.argv[1:]
    datei, q, r = a[0], int(a[1]), int(a[2])
    typ = int(a[a.index('--typ') + 1]) if '--typ' in a else 2
    p = next(d for d in range(2, q + 1) if q % d == 0)
    k = 0; m = q
    while m % p == 0: m //= p; k += 1
    assert m == 1
    vec = lambda x: tuple((x // p**i) % p for i in range(k))
    S = [tuple(map(int, z.split())) for z in open(datei) if z.strip()]
    fehler = []
    if len(set(S)) != len(S): fehler.append("doppelte Punkte")
    for x in S:
        if len(x) != r or not all(0 <= c < q for c in x): fehler.append(f"Format {x}")
        summe = [sum(vec(c)[i] for c in x) % p for i in range(k)]
        if any(summe): fehler.append(f"nicht in L: {x}")
    if len(S) != q**(r - 2) + 1: fehler.append(f"|S| = {len(S)} statt {q**(r-2)+1}")
    null = tuple([0] * r)
    if (null in S) != (typ == 1): fehler.append("Lage von 0 falsch")
    # (b) Flaechenbelegung: Flaeche vom Typ {i,j} <-> Werte ausserhalb {i,j}; davon gibt es q^(r-2)
    # (die letzte Koordinate ausserhalb ist durch die Summe bestimmt, also zaehlen wir Schluessel in L-Projektion)
    for i, j in itertools.combinations(range(r), 2):
        aus = [t for t in range(r) if t not in (i, j)]
        z = {}
        for x in S:
            key = tuple(x[t] for t in aus); z[key] = z.get(key, 0) + 1
        if len(z) != q**(r - 2): fehler.append(f"Typ {i,j}: {len(z)} von {q**(r-2)} Flaechen belegt")
        for key, n in z.items():
            soll = 2 if all(c == 0 for c in key) else 1
            if n != soll: fehler.append(f"Typ {i,j} Flaeche {key}: {n} statt {soll}")
    # (d) alpha exakt
    n = len(S)
    nb = [[] for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            if sum(1 for s, t in zip(S[u], S[v]) if s != t) == 2:
                nb[u].append(v); nb[v].append(u)
    gesehen = [False] * n; alpha = 0; kanten = sum(len(x) for x in nb) // 2; groesste = 0
    for s in range(n):
        if gesehen[s]: continue
        komp = [s]; gesehen[s] = True; i = 0
        while i < len(komp):
            for v in nb[komp[i]]:
                if not gesehen[v]: gesehen[v] = True; komp.append(v)
            i += 1
        groesste = max(groesste, len(komp))
        if len(komp) > 22: sys.exit(f"Komponente mit {len(komp)} Knoten: vollstaendige Suche zu gross")
        pos = {v: t for t, v in enumerate(komp)}
        best = 0
        for maske in range(1 << len(komp)):
            if bin(maske).count('1') <= best: continue
            ok = all(not (maske >> pos[v] & 1) for u in komp if maske >> pos[u] & 1 for v in nb[u])
            if ok: best = bin(maske).count('1')
        alpha += best
    vc = n - alpha
    soll_vc = 1 if typ == 1 else comb(r, 2)
    if vc != soll_vc: fehler.append(f"vc = {vc} statt {soll_vc}")
    print(f"q={q} r={r} typ={typ} |S|={n} Konfliktkanten={kanten} groesste Komponente={groesste} alpha={alpha} vc={vc}")
    if fehler:
        print("FEHLER:", *fehler[:10], sep="\n  "); sys.exit(1)
    print("OK")

if __name__ == "__main__":
    main()
