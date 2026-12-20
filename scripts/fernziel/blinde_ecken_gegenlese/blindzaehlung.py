#!/usr/bin/env python3
"""Zweite, unabhaengige Blindzaehlung (Python, nur Standardbibliothek) fuer die Gegenlese
blinde Ecken (Nr. 277-280).

Teile:
  1. lokale Zaehlung B, A, I, S, Z, r, T, V1 aus einer Punktliste in [q]^3
     (Ebenen-zentriert, im Unterschied zur punktzentrierten Zaehlung in ge_enum.c);
  2. Abgleich mit Zeugen aus ge_enum.c und Dots Berichten;
  3. S2-Familie q = 4..9 (Nr. 280: normierter Blindpreis O(q^2));
  4. Sternmodell um einen isolierten Punkt (Nr. 278/280, Abschnitt "Grenze");
  5. Positivkontrolle der globalen Identitaeten an echten Arrays:
       sum_C B_C = q sum_w e_w,  sum_C A_C = sum_w t(w) e_w,  sum_C I_C = sum_w F_w,
       F_w <= (q-t) e_w (t >= 1),  F_w <= C(n,3) (t = 0),  e_w <= C(n,2),
     und die lokalen Preise an allen Dreischnitten (q = 4: CA(328;4,6,4); q = 5: CA(4250;5,7,5)).
"""
import sys, os, itertools, hashlib
from math import comb

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))

def local(P, q):
    """P: Menge von Tripeln in [q]^3 (lochfrei vorausgesetzt). Ebenenzentriert."""
    P = set(P); m = len(P); k = m - q
    # Geraden: Richtung d variiert Koordinate d
    def line_pts(d, w):
        return [tuple(v if i == d else w[i] for i in range(3)) for v in range(q)]
    occ = {}
    for d in range(3):
        for w in itertools.product(range(q), repeat=3):
            key = (d,) + tuple(w[i] for i in range(3) if i != d)
            if key not in occ:
                occ[key] = sum(1 for p in line_pts(d, w) if p in P)
    def occupied(d, w):
        return occ[(d,) + tuple(w[i] for i in range(3) if i != d)] > 0
    r = sum(c - 1 for c in occ.values() if c > 1)
    Z = 0; B = 0; A = 0; Iset = set()
    for d in range(3):                      # Ebene: Koordinate d fest = v
        o = [i for i in range(3) if i != d]  # freie Achsen o[0], o[1]
        for v in range(q):
            pts = [p for p in P if p[d] == v]
            n = len(pts); a = len({p[o[0]] for p in pts}); b = len({p[o[1]] for p in pts})
            Z += (q + 1) * n - q - a * b
            if 2 <= n <= q - 1 and a == n and b == n:
                ua = {p[o[0]] for p in pts}; ub = {p[o[1]] for p in pts}
                for s in range(q):
                    for t in range(q):
                        if s in ua or t in ub: continue
                        w = [0, 0, 0]; w[d] = v; w[o[0]] = s; w[o[1]] = t; w = tuple(w)
                        B += 1
                        if occupied(d, w): A += 1
                        else: Iset.add(w)
    T = V1 = 0
    for w in itertools.product(range(q), repeat=3):
        if w in P: continue
        D = sum(occupied(d, w) for d in range(3))
        T += D == 3; V1 += D == 1
    H = (q + 1) * (q + 2) // 2; AL = 3 * q * (q + 1) // 2; BE = q * (q + 2)
    L = H * Z + AL * T - BE * r
    S = L - H * q * k
    if q == 4: assert S % 3 == 0; S //= 3          # Normierung von Nr. 277: S = 5Z+10T-8r-20k
    return dict(k=k, Z=Z, r=r, T=T, V1=V1, B=B, A=A, I=len(Iset), S=S)

def planes_from_hex(hexes, q):
    """Ebenenmasken aus ge_enum.c (Bit y*q+z je x-Ebene)."""
    P = set()
    for x, h in enumerate(hexes):
        v = int(h, 16)
        for y in range(q):
            for z in range(q):
                if v >> (y * q + z) & 1: P.add((x, y, z))
    return P

def S2(q):
    """S2(q): {(0,i+1,i)} u {(x,0,z_x)}, z_x verschieden aus [q] ohne q-2 (vgl. K6 4.4)."""
    P = {(0, i + 1, i) for i in range(q - 1)}
    zs = [z for z in range(q) if z != q - 2]
    P |= {(x, 0, zs[x - 1]) for x in range(1, q)}
    return P

def lochfrei(P, q):
    return all(len({p[d] for p in P}) == q for d in range(3))

def main():
    print("== 2. Zeugen ==")
    tests = [
        # (Name, q, Punkte, erwartete Werte)
        ("q=4 k=1 Minimum (ge_enum)", 4, planes_from_hex("2100 1 40 80".split(), 4), dict(I=5, A=7, B=12, S=10)),
        ("q=4 k=2 Gleichheit (ge_enum)", 4, planes_from_hex("4210 1 2 8".split(), 4), dict(I=8, A=2, B=10, S=0)),
        ("q=5 k=3 Dots Zeuge", 5, {(0,0,0),(0,1,1),(0,2,2),(0,3,3),(1,0,4),(2,1,4),(3,2,4),(4,4,4)}, dict(I=27, A=2, B=29, S=0)),
        ("q=5 k=3 Gleichheit (ge_enum)", 5, planes_from_hex("820820 1 2 4 10".split(), 5), dict(I=27, A=2, B=29, S=0)),
        ("q=5 k=1 Minimum (ge_enum)", 5, planes_from_hex("208000 4 8 200 4000".split(), 5), dict(I=13, A=12, B=27, S=84)),
        ("q=6 k=4 S2 (K6 4.4)", 6, S2(6), dict(I=64, A=2, B=66, S=0)),
    ]
    for name, q, P, exp in tests:
        assert lochfrei(P, q), name
        v = local(P, q)
        ok = all(v[x] == exp[x] for x in exp)
        print(f"{name}: {v}  {'OK' if ok else 'ABWEICHUNG ' + str(exp)}")
        assert ok
    print()
    print("== 3. S2-Familie (Nr. 280) ==")
    for q in range(4, 10):
        P = S2(q); assert lochfrei(P, q)
        v = local(P, q); k = v["k"]
        n = q + 2
        D = q * comb(q + 2, 2) - (q * q + q - 1)
        c_dedup = (v["I"] - (q - 1) * v["A"]) / k
        c_inc = (v["B"] - q * v["A"]) / k
        print(f"q={q}: k={k} S={v['S']} B={v['B']} A={v['A']} I={v['I']}  (B-qA)/k={c_inc:.3f} "
              f"[(q-2)^2-2-2/(q-2)={(q-2)**2-2-2/(q-2):.3f}]  (I-(q-1)A)/k={c_dedup:.3f}  "
              f"C(n,3)={comb(n,3)}  Bilanzkoeffizient D_q={D}  c/D_q={c_dedup/D:.4f}")
        assert v["S"] == 0 and v["B"] == (q - 2) ** 3 + 2 and v["A"] == 2
    print()
    print("== 4. Sternmodell um den Ursprung (q+2 Spalten) ==")
    for q in (4, 5, 6):
        n = q + 2
        rows = set()
        for i, j in itertools.combinations(range(n), 2):
            for s in (1, 2):
                r = [0] * n; r[i] = s; r[j] = s; rows.add(tuple(r))
        for tri in itertools.combinations(range(n), 3):
            for s in range(3, q):
                r = [0] * n
                for i in tri: r[i] = s
                rows.add(tuple(r))
        o = (0,) * n
        axes_empty = all(not any(r[i] != 0 and all(r[j] == 0 for j in range(n) if j != i) for r in rows) for i in range(n))
        blind = 0
        for i, j in itertools.combinations(range(n), 2):
            F = [r for r in rows if all(r[l] == 0 for l in range(n) if l not in (i, j))]
            a = {r[i] for r in F}; b = {r[j] for r in F}
            if 2 <= len(F) <= q - 1 and len(a) == len(F) == len(b) and 0 not in a and 0 not in b: blind += 1
        cubes_ok = True; sizes = set()
        for tri in itertools.combinations(range(n), 3):
            C = {tuple(r[i] for i in tri) for r in rows if all(r[l] == 0 for l in range(n) if l not in tri)}
            sizes.add(len(C)); cubes_ok &= lochfrei(C, q)
        print(f"q={q}: Zeilen={len(rows)}  Achsen durch 0 leer: {axes_empty}  blinde Flaechen durch 0: {blind}/{comb(n,2)}"
              f"  Dreischnitte durch 0 lochfrei: {cubes_ok}, Groessen {sorted(sizes)} (q+3={q+3})")
        assert axes_empty and blind == comb(n, 2) and cubes_ok and sizes == {q + 3}
    print()
    print("== 5. Globale Identitaeten an echten Arrays ==")
    arrays = [(4, "scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt",
               "2a16c13d2d32b08af0ed0071c335db1607d84f08557d1a3378e52df33d25d079")]
    if "--mit-4250" in sys.argv or os.environ.get("MIT_4250"):
        arrays.append((5, "results/phase7/CA_4250_5_7_5.txt",
                       "0fb696c821d25467be4d6625b37f81d0cb7956afb47350ed9f035ca9104505ec"))
    for q, rel, sha in arrays:
        path = os.path.join(ROOT, rel); data = open(path, "rb").read()
        assert hashlib.sha256(data).hexdigest() == sha, rel
        rows = {tuple(map(int, l.split())) for l in data.decode().split("\n") if l.strip()}
        global_check(q, rows, rel)
        # Kontrolle mit H0 > 0 und R > 0: drei feste Zusatzzeilen (deterministisch)
        extra = set(rows)
        for s in range(3):
            extra.add(tuple((s * (i + 1) + 1) % q for i in range(q + 2)))
        global_check(q, extra, rel + " + Zusatzzeilen (s=0..2, Duplikate entfallen)")

def global_check(q, rows, name):
    n = q + 2; N = len(rows); d = N - q ** q
    proj = {}
    for S in itertools.combinations(range(n), q):
        proj[S] = {tuple(r[i] for i in S) for r in rows}
        assert len(proj[S]) == q ** q, "kein CA"
    # Achsgeraden: Richtung i, feste Werte auf den uebrigen Spalten
    lines = {}
    for r in rows:
        for i in range(n):
            key = (i, r[:i] + r[i + 1:]); lines[key] = lines.get(key, 0) + 1
    # Flaechen: freie Spalten {i,j}
    faces = {}
    for r in rows:
        for i, j in itertools.combinations(range(n), 2):
            key = (i, j, tuple(r[l] for l in range(n) if l not in (i, j)))
            faces.setdefault(key, []).append(r)
    good = {}
    for (i, j, fx), F in faces.items():
        a = {r[i] for r in F}; b = {r[j] for r in F}
        if 2 <= len(F) <= q - 1 and len(a) == len(F) == len(b): good[(i, j, fx)] = (a, b)
    # punktweise Groessen
    sum_e = sum_te = sum_F = H0 = Hiso = 0; bad_t = bad_0 = 0
    for w in itertools.product(range(q), repeat=n):
        if w in rows: continue
        occ = [lines.get((i, w[:i] + w[i + 1:]), 0) > 0 for i in range(n)]
        t = sum(occ)
        if t == 0: H0 += 1
        edges = set()
        for i, j in itertools.combinations(range(n), 2):
            if occ[i] or occ[j]: continue
            g = good.get((i, j, tuple(w[l] for l in range(n) if l not in (i, j))))
            if g and w[i] not in g[0] and w[j] not in g[1]: edges.add((i, j))
        e = len(edges)
        if not e: continue
        free = [i for i in range(n) if not occ[i]]
        Fw = sum(1 for tri in itertools.combinations(free, 3) if any(p in edges for p in itertools.combinations(tri, 2)))
        sum_e += e; sum_te += t * e; sum_F += Fw
        if t >= 1 and Fw > (q - t) * e: bad_t += 1
        if t == 0:
            Hiso += 1
            if Fw > comb(n, 3) or e > comb(n, 2): bad_0 += 1
    # lokale Summen ueber alle Dreischnitte
    sB = sA = sI = sk = sS = 0; minprice = None
    for tri in itertools.combinations(range(n), 3):
        rest = [l for l in range(n) if l not in tri]
        cubes = {}
        for r in rows:
            cubes.setdefault(tuple(r[l] for l in rest), set()).add(tuple(r[i] for i in tri))
        assert len(cubes) == q ** (n - 3)
        for P in cubes.values():
            v = local(P, q)
            sB += v["B"]; sA += v["A"]; sI += v["I"]; sk += v["k"]; sS += v["S"]
            if q == 4: pr = v["B"] - 4 * v["A"] + 2 * v["S"] - v["k"]
            else: pr = 15 * (v["I"] - 4 * v["A"]) + 9 * v["S"] - 95 * v["k"]
            minprice = pr if minprice is None else min(minprice, pr)
    ok = (sB == q * sum_e and sA == sum_te and sI == sum_F and sk == comb(n, 3) * d and bad_t == 0 and bad_0 == 0 and minprice >= 0)
    print(f"{name}: N={N} d={d} H0={H0} (davon mit Kanten {Hiso})  sumB={sB} = q*sum e={q*sum_e}; sumA={sA} = sum t e={sum_te}; "
          f"sumI={sI} = sum F={sum_F}; sum k={sk} = C(n,3)d={comb(n,3)*d}; F-Schranken verletzt {bad_t}/{bad_0}; "
          f"min lokaler Preis={minprice}; sum S={sS}  -> {'OK' if ok else 'FEHLER'}")
    assert ok

if __name__ == "__main__":
    main()
