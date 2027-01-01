#!/usr/bin/env python3
"""Eigene Nachrechnung der Verdrehung TW (Dot, Nachtrag 419, Par. 3.3) und
der Lochtausch-Aussagen von Satz T (Par. 3.1-3.2).

Unabhaengig von Dots check.py geschrieben, nur aus dem Text.
Achsen 0..m mit m = q+1, Achse 0 ausgezeichnet, Symbol 0 ausgezeichnet.
P = Achsen 1..h, h = floor(m/2); pi zyklisch auf 1..q-1 (x -> x+1, q-1 -> 1).
Flaeche = (frei_a, frei_b, Tupel der festen Werte, None an den freien Stellen).
Ausgabe exakt (Fraction), ohne Zeiten.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations, permutations
from math import comb, factorial
from collections import deque


def family(q, twist):
    m = q + 1
    n = q + 2
    h = m // 2
    P = set(range(1, h + 1))
    pi = lambda x: x % (q - 1) + 1
    faces = {}
    # F_{0j}: q feste gewoehnliche Stellen mit allen q Symbolen
    for j in range(1, m + 1):
        fixpos = [a for a in range(1, m + 1) if a != j]
        for perm in permutations(range(q)):
            w = [None] * n
            for a, v in zip(fixpos, perm):
                w[a] = v
            faces[(0, j, tuple(w))] = None
    lam = {}
    for j, k in combinations(range(1, m + 1), 2):
        fixpos = [a for a in range(1, m + 1) if a not in (j, k)]
        for vals in permutations(range(q), q - 1):
            t = (set(range(q)) - set(vals)).pop()
            w = [None] * n
            for a, v in zip(fixpos, vals):
                w[a] = v
            if t == 0 or not twist:
                l0 = t
            else:
                p0 = fixpos[vals.index(0)]
                l0 = pi(t) if p0 in P else t
            w[0] = l0
            faces[(j, k, tuple(w))] = None
            lam[(j, k, tuple(w[1:]))] = l0
    return m, n, h, list(faces), lam


def analyse(q, twist):
    m, n, h, faces, lam = family(q, twist)
    out = []
    tag = f"TW q={q} {'verdreht' if twist else 'unverdreht'}:"
    # Dreierschnitte
    sec = {}
    for F in faces:
        a, b, w = F
        for c in range(n):
            if c in (a, b):
                continue
            key = list(w)
            key[c] = None
            sec.setdefault(tuple(key), set()).add(F)
    nf = {}
    regular = set()
    for key, fs in sec.items():
        nf[len(fs)] = nf.get(len(fs), 0) + 1
        ors = {(F[0], F[1]) for F in fs}
        if len(fs) == 3 and len(ors) == 3:
            regular.add(key)
    nreg = len(regular)
    nirr = sum(c for s, c in nf.items() if s != 3) + sum(
        1 for key, fs in sec.items() if len(fs) == 3 and key not in regular)
    # reguläre Erweiterungen je Fläche, Ports
    regext = {}
    port_ok = 0
    for F in faces:
        a, b, w = F
        pa, pb = [], []
        cnt = 0
        for c in range(n):
            if c in (a, b):
                continue
            key = list(w)
            key[c] = None
            key = tuple(key)
            if key not in regular:
                continue
            cnt += 1
            for G in sec[key]:
                if G == F:
                    continue
                ga, gb, gw = G
                if a in (ga, gb):   # freie Achsen a, c: Port auf b
                    pb.append(gw[b])
                else:               # freie Achsen b, c: Port auf a
                    pa.append(gw[a])
        regext[cnt] = regext.get(cnt, 0) + 1
        if len(set(pa)) == len(pa) and len(set(pb)) == len(pb):
            port_ok += 1
    # Geradengrade
    ldeg = {}
    for F in faces:
        a, b, w = F
        for free, other in ((a, b), (b, a)):
            for v in range(q):
                key = list(w)
                key[other] = v
                key = (free, tuple(key))
                ldeg[key] = ldeg.get(key, 0) + 1
    dh = {}
    for c in ldeg.values():
        dh[c] = dh.get(c, 0) + 1
    sstar = (comb(m, 3) - comb(h, 3) - comb(m - h, 3)) * factorial(q - 1) if twist else 0
    out.append(f"{tag} Flaechen={len(faces)} (C(q+2,2)q!={comb(q+2,2)*factorial(q)}), "
               f"regulaer={nreg}, irregulaer={nirr}, Schnitte nach Flaechenzahl {sorted(nf.items())}")
    out.append(f"{tag} s*={sstar}; erwartet regulaer {comb(q+2,3)*factorial(q)}-s*={comb(q+2,3)*factorial(q)-sstar}, "
               f"irregulaer 2s*={2*sstar}; Flaechen nach Zahl regulaerer Erweiterungen {sorted(regext.items())} "
               f"(3s*={3*sstar} mit q-1); Geradengrade {sorted(dh.items())} (4s*={4*sstar}); "
               f"Ports injektiv {port_ok}/{len(faces)}")

    # Lochtausch: Zustände = Wörter auf Achsen 1..m mit zwei Löchern, t fehlt
    eps_sum = Fr(0)
    dist_sum = Fr(0)
    del_sum = Fr(0)
    ratio_ok = True
    diam = 0
    for t in range(q):
        states = [key for key in lam if (set(range(q)) - set(x for x in key[2] if x is not None)) == {t}]
        sidx = {}
        for (j, k, w) in states:
            sidx[w] = lam[(j, k, w)]
        bad = 0
        tot = 0
        adj = {}
        for w, l0 in sidx.items():
            holes = [i for i, x in enumerate(w) if x is None]
            nb = []
            for hpos in holes:
                for p in range(len(w)):
                    if w[p] is None:
                        continue
                    v = list(w)
                    v[hpos] = w[p]
                    v[p] = None
                    v = tuple(v)
                    nb.append(v)
                    tot += 1
                    bad += (sidx[v] != l0)
            adj[w] = nb
        eps_t = Fr(bad, tot)
        vals = {}
        for l0 in sidx.values():
            vals[l0] = vals.get(l0, 0) + 1
        dist_t = 1 - Fr(max(vals.values()), len(sidx))
        # Viererprobe: zwei Doppelpaare
        sym = [x for x in range(q) if x != t]
        nonconst = 0
        total4 = 0
        for d1, d2 in combinations(sym, 2):
            rest = [x for x in sym if x not in (d1, d2)]
            multiset = rest + [d1, d1, d2, d2]
            for arr in set(permutations(multiset)):
                p1 = [i for i, x in enumerate(arr) if x == d1]
                p2 = [i for i, x in enumerate(arr) if x == d2]
                ls = set()
                for i1 in p1:
                    for i2 in p2:
                        v = list(arr)
                        v[i1] = None
                        v[i2] = None
                        ls.add(sidx[tuple(v)])
                total4 += 1
                nonconst += (len(ls) > 1)
        delta_t = Fr(nonconst, total4)
        if not (eps_t <= delta_t <= 4 * eps_t):
            ratio_ok = False
        eps_sum += eps_t
        dist_sum += dist_t
        del_sum += delta_t
        # Durchmesser (BFS von einem Zustand; Graph knotentransitiv)
        start = next(iter(sidx))
        seen = {start: 0}
        dq = deque([start])
        while dq:
            x = dq.popleft()
            for y in adj[x]:
                if y not in seen:
                    seen[y] = seen[x] + 1
                    dq.append(y)
        assert len(seen) == len(sidx)
        diam = max(diam, max(seen.values()))
    eps_bar = eps_sum / q
    del_bar = del_sum / q
    dist_bar = dist_sum / q
    f_eps = Fr(2 * h * (m - h), q * m * (m - 1)) if twist else Fr(0)
    f_dist = Fr(q - 1, q) * Fr(h, m) if twist else Fr(0)
    out.append(f"{tag} Lochtausch eps_mittel={eps_bar} (Formel {f_eps}), delta_mittel={del_bar} (2 eps={2*eps_bar}), "
               f"eps_t<=delta_t<=4eps_t: {ratio_ok}, Abstand zur konst. Zuordnung={dist_bar} (Formel {f_dist}), "
               f"Durchmesser Lochtauschgraph={diam} (3q={3*q})")
    return out


def main():
    qs = [int(x) for x in sys.argv[1:]] or [4, 5]
    for q in qs:
        for twist in (False, True):
            for line in analyse(q, twist):
                print(line)


if __name__ == "__main__":
    main()
