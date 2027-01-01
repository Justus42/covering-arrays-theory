#!/usr/bin/env python3
"""Lemma Z, Rand 4, Streuung (Opus): Pruefungen in GK.

GK wird wie in ../lemma_z_doppelloch_waechter_opus/gk_punkte.py gebaut
(Konstruktion unveraendert uebernommen). Gerechnet wird:
  (FW)  je regulaerem Dreierwuerfel U: Fremdwoerter Phi_U (Woerter in U,
        aber in keiner der drei schweren Flaechen), f_U = |Phi_U|, und die
        Inklusion Delta_k(U) \\ {t_k} in pi_k(Phi_U) fuer alle drei Achsen k;
        ausserdem Gleichheit (Defekt <=> Fremdwort mit Lochkoordinate).
  (LP)  Lochprofil der Zeugen echter Doppelloecher: Zahl der Achsen von U,
        auf denen der Zeuge z ein Loch hat (Dots D-V-Einteilung); bei
        Nichtloch Existenz eines leichten Abstand-2-Partners.
  (AS)  an jedem Punkt mit Z >= 2: alle Paare von Z-Pfaden teilen eine
        Achse (Dimension 4), und C_y <= 9 W + sum_{a>=3} a^2.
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
    i, j = min(i, j), max(i, j)
    k, l = [a for a in range(4) if a not in (i, j)]
    return (i, j, y[k], y[l])


def lkey(y, i):
    return (i,) + tuple(y[a] for a in range(4) if a != i)


def analyse(h):
    r, q, m, S = build(h)
    P = f"GK q={q} r={r}:"
    fc, words = {}, {}
    line = {}
    for w in S:
        for i, j in combinations(range(4), 2):
            key = fkey(w, i, j)
            fc[key] = fc.get(key, 0) + 1
            words.setdefault(key, []).append(w)
        for i in range(4):
            line[lkey(w, i)] = w
    heavy = {f for f, c in fc.items() if c >= m}

    def is_heavy(y, i, j):
        return fkey(y, i, j) in heavy

    # Regulaere Wuerfel: Achsentripel T, vierte Achse f mit Wert c;
    # in jeder Orientierung genau eine schwere Flaeche.
    cubes = {}
    for f in range(4):
        T = tuple(a for a in range(4) if a != f)
        for c in range(q):
            hv = {}
            ok = True
            for i, j in combinations(T, 2):
                (k,) = [a for a in T if a not in (i, j)]
                vals = [v for v in range(q)
                        if fkey(tuple(c if a == f else (v if a == k else 0)
                                      for a in range(4)), i, j) in heavy]
                if len(vals) != 1:
                    ok = False
                    break
                hv[(i, j)] = (k, vals[0])
            if ok:
                cubes[(f, c)] = (T, hv)
    nreg = len(cubes)
    fsum = fmax = 0
    incl_ok = eq_ok = 0
    nchecks = 0
    dsum = 0
    fremd = {}
    projs = {}
    for (f, c), (T, hv) in sorted(cubes.items()):
        inU = [w for w in S if w[f] == c]
        heavyw = set()
        for (i, j), (k, t) in hv.items():
            heavyw |= {w for w in inU if w[k] == t}
        Phi = [w for w in inU if w not in heavyw]
        fremd[(f, c)] = Phi
        fsum += len(Phi)
        fmax = max(fmax, len(Phi))
        for k in T:
            # schwere Flaechen, die k benutzen, und t_k (Flaeche ohne k)
            using = [(i, j) for (i, j) in hv if k in (i, j)]
            (notk,) = [(i, j) for (i, j) in hv if k not in (i, j)]
            tk = hv[notk][1]
            proj = set()
            for (i, j) in using:
                kk, t = hv[(i, j)]
                proj |= {w[k] for w in inU if w[kk] == t}
            Delta = set(range(q)) - proj
            projs[((f, c), k)] = proj
            dsum += len(Delta)
            piPhi = {w[k] for w in Phi}
            nchecks += 1
            incl_ok += (Delta - {tk}) <= piPhi
            # Defekt <=> Fremdwort mit Lochkoordinate k
            holes = {w[k] for w in Phi if w[k] not in proj}
            eq_ok += (Delta - {tk}) == (holes - {tk})
    out = [f"{P} regulaere Wuerfel={nreg}, Summe f_U={fsum}, max f_U={fmax}, "
           f"Summe |Delta|={dsum}, (FW) Inklusion {incl_ok}/{nchecks}, "
           f"Gleichheit mit Lochkoordinaten {eq_ok}/{nchecks}"]

    # Punkte mit Z-Pfaden (wie gk_punkte.py), Lochprofil und Paare
    pts = set()
    for (i, j, vk, vl) in heavy:
        k, l = [a for a in range(4) if a not in (i, j)]
        for x in range(q):
            for z in range(q):
                y = [0] * 4
                y[i], y[j], y[k], y[l] = x, z, vk, vl
                pts.add(tuple(y))
    prof = {}
    helper = 0
    nonloch = 0
    pairs = pairs_share = 0
    cy_ok = 0
    cy_pts = 0
    for y in sorted(pts):
        if y in S:
            continue
        nb = {i: [j for j in range(4) if j != i and is_heavy(y, i, j)] for i in range(4)}
        occ = {i: lkey(y, i) in line for i in range(4)}
        zp = []
        W = 0
        for i in range(4):
            if len(nb[i]) != 2 or occ[i]:
                continue
            (f,) = [a for a in range(4) if a not in [i] + nb[i]]
            if (f, y[f]) not in cubes:
                continue
            W += 1
            a, b = nb[i]
            if occ[a] or occ[b]:
                continue
            zp.append((i, a, b))
            if is_heavy(y, a, b):
                continue  # Ecke
            T, hv = cubes[(f, y[f])]
            # Zeugen: alle Woerter der ab-Flaeche durch y (= P_{y_i})
            for z in words.get(fkey(y, a, b), []):
                assert z in fremd[(f, y[f])]
                nh = 0
                for k in T:
                    if z[k] not in projs[((f, y[f]), k)]:
                        nh += 1
                        continue
                    nonloch += 1
                    # Nichtloch: leichter Abstand-2-Partner auf der Flaeche
                    # durch z mit den beiden anderen Achsen
                    u, v = [e for e in T if e != k]
                    key = fkey(z, u, v)
                    helper += key not in heavy and any(w != z for w in words[key])
                prof[nh] = prof.get(nh, 0) + 1
        Z = len(zp)
        if Z >= 2:
            cy_pts += 1
            for s, t in combinations(zp, 2):
                pairs += 1
                pairs_share += bool(set(s) & set(t))
            # C_y <= 9W + sum_{a>=3} a^2 (Grade der Geraden durch y)
            grades = [sum(1 for j in range(4) if j != i and is_heavy(y, i, j)) for i in range(4)]
            paths = []
            for i in range(4):
                if len(nb[i]) == 2 and not occ[i]:
                    (f,) = [a for a in range(4) if a not in [i] + nb[i]]
                    if (f, y[f]) in cubes:
                        paths.append(set([i] + nb[i]))
            C = sum(1 for s, t in combinations(paths, 2) if s & t)
            cy_ok += C <= 9 * W + sum(g * g for g in grades if g >= 3)
    out.append(f"{P} (LP) Zeugen nach Zahl der Lochachsen={sorted(prof.items())}, "
               f"Nichtloch-Achsen={nonloch}, davon mit leichtem Abstand-2-Partner={helper}")
    out.append(f"{P} (AS) Punkte mit Z>=2: {cy_pts}, Z-Paare={pairs}, "
               f"davon mit gemeinsamer Achse={pairs_share}, C_y-Schranke erfuellt an {cy_ok}/{cy_pts}")
    return out


if __name__ == "__main__":
    for h in map(int, sys.argv[1:]):
        for ln in analyse(h):
            print(ln)
