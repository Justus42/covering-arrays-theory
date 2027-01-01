#!/usr/bin/env python3
"""Punktbild des Doppellochzweigs in GK (Dot, Nachtrag 421, Par. 3).

Baut GK wie in der Gegenlese (gk.py, unabhaengig von Dots Code) und rechnet
an jedem Punkt y auf einer schweren Flaeche:
  G(y)  = Graph der schweren Flaechen durch y (Kante {i,a} = Flaeche mit
          freien Achsen i,a durch y),
  O(y)  = besetzte Richtungen (die Gerade durch y in Richtung i traegt ein Wort),
  W(y)  = leere Richtungen vom Grad 2 in G(y), deren Dreierwuerfel regulaer ist,
  Z(y)  = davon die mit beiden Nachbarn leer (Doppelloch),
  T(y)  = besetzte Richtungen vom Grad 2 (y nicht in S).
Prueft:
  (a) Z-Inzidenz <=> y_i in keiner i-Projektion der beiden Pfadflaechen,
  (b) Defektsymbol y_i liegt im Sonderalphabet A = {0..r-1},
  (c) D-V: Zeuge z in S auf der ab-Flaeche durch y, Abstand 2,
      virtuelles Wort z_{i<-t} nicht in S, ohne schwere ai-/bi-Flaeche,
  (d) (y,i) -> (z,i,{a,b}) injektiv.
Ecken (ab-Flaeche durch y selbst schwer) werden getrennt gezaehlt; D-V
betrifft nur die echten Doppelloecher.
Ausgabe deterministisch, ohne Zeiten.
"""
import sys
from itertools import combinations

POLY = {2: 0b111, 3: 0b1011, 4: 0b10011}


def gf_mul(a, b, h):
    p = POLY[h]
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a >> h:
            a ^= p
    return res


def build(h):
    r = 1 << h
    q = r * r
    N = q - r
    m = N // 2
    alpha = 2
    S = set()
    for x in range(r):
        for y in range(r):
            S.add((x, y, x ^ y, x ^ gf_mul(alpha, y, h)))
    u = r - 1
    enc = lambda a, b: r + a * u + b
    for x1 in range(r):
        for y1 in range(r):
            c1 = (x1, y1, x1 ^ y1, x1 ^ gf_mul(alpha, y1, h))
            for x2 in range(u):
                for y2 in range(u):
                    c2 = (x2, y2, (x2 + y2) % u, (x2 + 2 * y2) % u)
                    S.add(tuple(enc(c1[t], c2[t]) for t in range(4)))
    half = [[v for v in range(r, q) if (v - r < m) == (b == 0)] for b in (0, 1)]

    def cyc_origin(i, k, l):
        others = [a for a in range(4) if a != i]
        pos = {a: t for t, a in enumerate(others)}
        return k if (pos[k] + 1) % 3 == pos[l] else l

    for i, j in combinations(range(4), 2):
        k, l = [a for a in range(4) if a not in (i, j)]
        for vk in range(r):
            vl = vk ^ 1
            fix = {k: vk, l: vl}
            Hi = half[fix[cyc_origin(i, k, l)] & 1]
            Hj = half[fix[cyc_origin(j, k, l)] & 1]
            sh = vk % m
            for t in range(m):
                w = [0] * 4
                w[i] = Hi[t]
                w[j] = Hj[(t + sh) % m]
                w[k] = vk
                w[l] = vl
                S.add(tuple(w))
    return r, q, m, S


def fkey(y, i, j):
    """Schluessel der Zweiflaeche durch y mit freien Achsen i<j."""
    i, j = min(i, j), max(i, j)
    k, l = [a for a in range(4) if a not in (i, j)]
    return (i, j, y[k], y[l])


def lkey(y, i):
    return (i,) + tuple(y[a] for a in range(4) if a != i)


def analyse(h):
    r, q, m, S = build(h)
    P = f"GK q={q} r={r}:"
    fc, proj = {}, {}
    line = {}
    for w in S:
        for i, j in combinations(range(4), 2):
            key = fkey(w, i, j)
            fc[key] = fc.get(key, 0) + 1
            proj.setdefault(key, []).append(w)
        for i in range(4):
            line[lkey(w, i)] = w
    heavy = {f for f, c in fc.items() if c >= m}

    def is_heavy(y, i, j):
        return fkey(y, i, j) in heavy

    def cube_regular(y, axes):
        (f,) = [a for a in range(4) if a not in axes]
        cnt = {}
        for i, j in combinations(sorted(axes), 2):
            k, l = [a for a in range(4) if a not in (i, j)]
            # schwere ij-Flaechen im Wuerfel: feste Achse f auf y[f], andere frei
            other = k if l == f else l
            n = sum(1 for v in range(q)
                    if (i, j) + tuple((y[f] if a == f else v) for a in (k, l)) in heavy)
            cnt[(i, j)] = n
        return all(c == 1 for c in cnt.values())

    # Punkte auf schweren Flaechen
    pts = set()
    for (i, j, vk, vl) in heavy:
        k, l = [a for a in range(4) if a not in (i, j)]
        for x in range(q):
            for z in range(q):
                y = [0] * 4
                y[i], y[j], y[k], y[l] = x, z, vk, vl
                pts.add(tuple(y))
    regcache = {}
    hist = {}
    zinc = 0
    corner = 0
    defect_in_A = 0
    proj_ok = 0
    dv_ok = 0
    images = set()
    maxZ = 0
    maxW = 0
    Wsum = Zsum = 0
    for y in sorted(pts):
        if y in S:
            continue
        nb = {i: [j for j in range(4) if j != i and is_heavy(y, i, j)] for i in range(4)}
        occ = {i: lkey(y, i) in line for i in range(4)}
        W = Z = T = 0
        for i in range(4):
            if len(nb[i]) != 2:
                continue
            if occ[i]:
                T += 1
                continue
            axes = tuple(sorted([i] + nb[i]))
            ck = (axes, tuple(y[a] for a in range(4) if a not in axes))
            if ck not in regcache:
                regcache[ck] = cube_regular(y, axes)
            if not regcache[ck]:
                continue
            W += 1
            a, b = nb[i]
            if occ[a] or occ[b]:
                continue
            Z += 1
            zinc += 1
            # (a) Projektionen der Pfadflaechen
            pa = {w[i] for w in proj[fkey(y, i, a)]}
            pb = {w[i] for w in proj[fkey(y, i, b)]}
            proj_ok += (y[i] not in pa and y[i] not in pb)
            # (b) Sonderalphabet
            defect_in_A += (y[i] < r)
            # Ecke: ab-Flaeche durch y selbst schwer (kein D-V-Fall)
            if is_heavy(y, a, b):
                corner += 1
                continue
            # (c) D-V-Zeuge auf der nicht schweren ab-Flaeche durch y
            wit = [w for w in proj.get(fkey(y, a, b), [])]
            wit = [w for w in wit if sum(w[t] != y[t] for t in range(4)) == 2]
            good = False
            for z in wit:
                # schwere ab-Flaeche im Wuerfel: i-Wert t
                ts = [v for v in range(q)
                      if fkey(tuple(v if t == i else y[t] for t in range(4)), a, b) in heavy]
                if len(ts) != 1:
                    continue
                t = ts[0]
                yv = tuple(t if c == i else z[c] for c in range(4))
                if yv in S:
                    continue
                if is_heavy(yv, a, i) or is_heavy(yv, b, i):
                    continue
                if not is_heavy(yv, a, b):
                    continue
                good = True
                img = (z, i, tuple(sorted((a, b))))
                images.add(img)
                break
            dv_ok += good
        if W or T:
            hist[(W, Z, T)] = hist.get((W, Z, T), 0) + 1
        maxZ = max(maxZ, Z)
        maxW = max(maxW, W)
        Wsum += W
        Zsum += Z
    out = [f"{P} Punkte auf schweren Flaechen={len(pts)}, Summe W={Wsum}, Summe Z={Zsum}, max W={maxW}, max Z={maxZ}",
           f"{P} (W,Z,T)-Histogramm={sorted(hist.items())}",
           f"{P} Z-Inzidenzen={zinc}, Doppelloch in beiden Projektionen={proj_ok}, "
           f"Defektsymbol im Sonderalphabet (|A|=r)={defect_in_A}, davon Ecken={corner}, "
           f"echte Doppelloecher={zinc-corner}, D-V-Zeuge={dv_ok}, "
           f"verschiedene Bilder (z,i,ab)={len(images)}"]
    return out


if __name__ == "__main__":
    for h in map(int, sys.argv[1:]):
        for line in analyse(h):
            print(line)
