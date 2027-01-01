#!/usr/bin/env python3
"""Eigene Nachrechnung der Konstruktion GK (Dot, Nachtrag 421, Par. 3).

Unabhaengig von Dots completegrid.py geschrieben, nur aus dem Text.
Aufbau: q = r^2, r = 2^h, vier Achsen 0..3.
  spezielle Werte 0..r-1 = Elemente von GF(r), Bit = niedrigstes Bit,
  gepaart sind v und v^1 (gleiches c, anderes Bit);
  gewoehnliche Werte r..q-1, Index o = v-r, Haelften O_0 = {o < N/2}, O_1 = Rest.
Alle Pruefungen laufen danach nur auf der fertigen Wortmenge S.
Ausgabe deterministisch, ohne Zeiten.
"""
import sys
from itertools import combinations

POLY = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101}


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
    alpha = 2  # Element x in Polynomdarstellung, != 0, 1
    S = set()
    # spezielles OA (x, y, x+y, x+alpha*y) ueber GF(r)
    for x in range(r):
        for y in range(r):
            S.add((x, y, x ^ y, x ^ gf_mul(alpha, y, h)))
    # gewoehnliches OA: direktes Produkt GF(r) x Z/(r-1)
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
        # zyklisch o0 -> o1 -> o2 -> o0
        return k if (pos[k] + 1) % 3 == pos[l] else l

    dist = set()
    for i, j in combinations(range(4), 2):
        k, l = [a for a in range(4) if a not in (i, j)]
        for vk in range(r):
            vl = vk ^ 1
            fix = {k: vk, l: vl}
            oi = cyc_origin(i, k, l)
            oj = cyc_origin(j, k, l)
            Hi = half[fix[oi] & 1]
            Hj = half[fix[oj] & 1]
            dist.add((i, j, vk, vl))
            sh = vk % m
            for t in range(m):
                w = [0] * 4
                w[i] = Hi[t]
                w[j] = Hj[(t + sh) % m]
                w[k] = vk
                w[l] = vl
                S.add(tuple(w))
    return r, q, N, m, S, dist


def face_key(w, i, j):
    k, l = [a for a in range(4) if a not in (i, j)]
    return (i, j, w[k], w[l])


def analyse(h):
    r, q, N, m, S, dist = build(h)
    out = []
    P = f"GK q={q} r={r}:"
    S = sorted(S)
    # Geradeneinfachheit
    ok_line = True
    for i in range(4):
        seen = set()
        for w in S:
            key = (i,) + tuple(w[a] for a in range(4) if a != i)
            if key in seen:
                ok_line = False
            seen.add(key)
    # Flaechen
    fc = {}
    proj = {}
    for w in S:
        for i, j in combinations(range(4), 2):
            key = face_key(w, i, j)
            fc[key] = fc.get(key, 0) + 1
            proj.setdefault(key, []).append(w)
    nfaces = 6 * q * q
    blocked = len(fc) == nfaces
    hist = {}
    for c in fc.values():
        hist[c] = hist.get(c, 0) + 1
    thr = m  # schwer: m_F >= m = (q-r)/2; Luecke unten geprueft
    heavy = {f for f, c in fc.items() if c >= thr}
    max_light = max(c for f, c in fc.items() if f not in heavy)
    min_heavy = min(fc[f] for f in heavy)
    heavy_is_dist = heavy == dist  # beide Schluessel (i, j, Wert k, Wert l) mit k < l
    out.append(f"{P} |S|={len(S)} (q^2+r(q-r)={q*q+r*(q-r)}), eps={len(S)-q*q}, geradeneinfach={ok_line}, "
               f"alle {nfaces} Zweiflaechen getroffen={blocked}")
    out.append(f"{P} m_F-Histogramm={sorted(hist.items())}, schwer={len(heavy)} (6r={6*r}), "
               f"min schwer={min_heavy}, max leicht={max_light}, schwer=ausgezeichnet={heavy_is_dist}")

    # Dreierschnitte U: Achse f fest auf v
    secsize = {}
    for w in S:
        for f in range(4):
            secsize[(f, w[f])] = secsize.get((f, w[f]), 0) + 1

    def section(f, v):
        words = secsize.get((f, v), 0)
        free = [a for a in range(4) if a != f]
        hv = {}
        for (i, j) in combinations(free, 2):
            (k,) = [a for a in free if a not in (i, j)]
            hf = [x for x in heavy if x[0] == i and x[1] == j and
                  dict(zip([a for a in range(4) if a not in (i, j)], x[2:]))[f] == v]
            hv[(i, j)] = hf
        return words, free, hv

    reg = {}
    nreg = 0
    exact = 0
    comp_ok = 0
    comp_dev = 0
    for f in range(4):
        for v in range(q):
            words, free, hv = section(f, v)
            if not all(len(x) == 1 for x in hv.values()):
                continue
            kU = words - q
            es = [fc[x[0]] - 1 for x in hv.values()]
            nreg += 1
            if all(e == kU for e in es):
                exact += 1
            reg[(f, v)] = {p: x[0] for p, x in hv.items()}
            # Komplementaritaet je freie Achse
            good = True
            for a in free:
                fs = [x[0] for p, x in hv.items() if a in p]
                pr = [{w[a] for w in proj[F]} for F in fs]
                inter = pr[0] & pr[1]
                union = pr[0] | pr[1]
                ordinary_union = {x for x in union if x >= r}
                if len(ordinary_union) != N or any(x >= r for x in inter):
                    good = False
                comp_dev = max(comp_dev, len(inter), q - len(union))
            comp_ok += good
    out.append(f"{P} regulaere Dreierschnitte={nreg} (4r={4*r}), davon k_U=e_F exakt={exact}, "
               f"gewoehnliche Haelften komplementaer={comp_ok}, max(|Schnitt|, q-|Vereinigung|)={comp_dev}")

    # jede schwere Flaeche: beide Erweiterungen regulaer, Ports injektiv
    both_reg = 0
    inj = 0
    for F in heavy:
        i, j, a, b = F
        k, l = [x for x in range(4) if x not in (i, j)]
        fixed = {k: a, l: b}
        ports_i, ports_j, nre = [], [], 0
        for c in (k, l):
            d = l if c == k else k
            key = (d, fixed[d])
            if key not in reg:
                continue
            nre += 1
            sec = reg[key]
            Fic = sec[tuple(sorted((i, c)))]
            Fjc = sec[tuple(sorted((j, c)))]
            # festes j-Symbol der ic-Flaeche, festes i-Symbol der jc-Flaeche
            def fixed_val(G, ax):
                gi, gj = G[0], G[1]
                oth = [x for x in range(4) if x not in (gi, gj)]
                return dict(zip(oth, G[2:]))[ax]
            ports_j.append(fixed_val(Fic, j))
            ports_i.append(fixed_val(Fjc, i))
        if nre == 2:
            both_reg += 1
            if len(set(ports_i)) == 2 and len(set(ports_j)) == 2:
                inj += 1
    out.append(f"{P} schwere Flaechen mit beiden Erweiterungen regulaer={both_reg}/{len(heavy)}, "
               f"Symbolports injektiv={inj}/{len(heavy)}")

    # Geradengrade bezueglich schwerer Flaechen
    ldeg = {}
    for F in heavy:
        i, j, a, b = F
        k, l = [x for x in range(4) if x not in (i, j)]
        for free, other in ((i, j), (j, i)):
            for val in range(q):
                fx = {k: a, l: b, other: val}
                key = (free,) + tuple(fx[x] for x in range(4) if x != free)
                ldeg[key] = ldeg.get(key, 0) + 1
    dh = {}
    for c in ldeg.values():
        dh[c] = dh.get(c, 0) + 1
    out.append(f"{P} Geradengrade (schwer) {sorted(dh.items())}, max={max(dh)}")

    # D-Kreuze in Orientierung ab = (0,1), k=2, l=3
    a_, b_, k_, l_ = 0, 1, 2, 3
    Sset = set(S)

    def fixed_of(G, ax):
        oth = [x for x in range(4) if x not in (G[0], G[1])]
        return dict(zip(oth, G[2:]))[ax]

    def dport(dirax, fixax, fixval, val):
        """Port in Richtung dirax durch ab-Flaeche, Schnitt mit fixax=fixval.
        None: keine gewaehlte Gerade; sonst (ist_D, Zentrumswert)."""
        key = (fixax, fixval)
        if key not in reg:
            return None
        sec = reg[key]
        center = sec[(a_, b_)]
        t = fixed_of(center, dirax)
        if t == val:
            return None
        Ga = sec[tuple(sorted((a_, dirax)))]
        Gb = sec[tuple(sorted((b_, dirax)))]
        pr = {w[dirax] for w in proj[Ga]} | {w[dirax] for w in proj[Gb]}
        return (val not in pr, t)

    dcross = 0
    corner = {}
    resid = {}
    for vk in range(q):
        for vl in range(q):
            F = (a_, b_, vk, vl)
            if F in heavy:
                continue
            pk = dport(k_, l_, vl, vk)
            pl = dport(l_, k_, vk, vl)
            if pk is None or pl is None or not pk[0] or not pl[0]:
                continue
            dcross += 1
            zs = proj.get(F, [])
            resid[len(zs)] = resid.get(len(zs), 0) + 1
            for z in zs:
                y = list(z)
                y[k_] = pk[1]
                y[l_] = pl[1]
                y = tuple(y)
                hits = []
                if y in Sset:
                    hits.append(0)
                for ax in range(4):
                    for val in range(q):
                        if val == y[ax]:
                            continue
                        w = list(y)
                        w[ax] = val
                        w = tuple(w)
                        if w in Sset:
                            hits.append(sum(1 for t in range(4) if w[t] != z[t]))
                key = "Kugelloch" if not hits else "Abstand " + ",".join(str(x) for x in sorted(hits))
                corner[key] = corner.get(key, 0) + 1
    out.append(f"{P} D-Kreuze (ab=01)={dcross}, r^2-5r={r*r-5*r}, r^2-5r+7={r*r-5*r+7}, "
               f"q*D/eps={q*dcross/(len(S)-q*q):.5f}, Restwoerter je Basis {sorted(resid.items())}, "
               f"Gegenecke {sorted(corner.items())}")
    return out


def main():
    hs = [int(x) for x in sys.argv[1:]] or [2, 3]
    for h in hs:
        for line in analyse(h):
            print(line)


if __name__ == "__main__":
    main()
