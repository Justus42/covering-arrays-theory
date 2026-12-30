#!/usr/bin/env python3
"""
Unabhaengige Python-Pruefung zu Teil A (LEMMA_Z_ENDKERN_OPUS.md, Nachtrag 363).
Kein Rueckgriff auf scripts/fernziel/.

Prueft:
1. Konkrete Beispiele aus §2.3 (p=11, p=19) und Dreieck aus §5.2 (p=13) projektiv.
2. Lemma S (|Gamma| >= 2 + 2*sqrt(theta)) und Kreuz-Schaerfe.
3. Vollstaendige Suche Satz N fuer p=7, 11, 13 (via teil_a_doppeldreier C-Binary),
   projektive Auswertung von Z(K), schweren Geraden, Komponenten, rho_Z, C_eps.
4. Zweiter unabhaengiger Python-Suchweg fuer p=7, 11 (exakte Mengenuebereinstimmung).
5. Vollauszählung aller 7^5 = 16807 Graphen bei p=7 mit f(0)=f(1)=0.
6. Stichproben fuer p=17 und p=19 (Teilbereiche von b2/b3 in TT und TI).
"""

import os
import subprocess
import sys
from collections import defaultdict, deque
from fractions import Fraction
from math import sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
C_BIN = os.path.join(HERE, "teil_a_doppeldreier")


def pg2_points(p):
    pts = []
    for y in range(p):
        for x in range(p):
            pts.append((1, x, y))
    for m in range(p):
        pts.append((0, 1, m))
    pts.append((0, 0, 1))
    return pts


def pg2_lines(p):
    """Normalisierte Geradengleichungen (a, b, c) mit a*z + b*x + c*y = 0."""
    lines = []
    for b in range(p):
        for c in range(p):
            lines.append((1, b, c))
    for c in range(p):
        lines.append((0, 1, c))
    lines.append((0, 0, 1))
    return lines


def norm_pt(v, p):
    z, x, y = v[0] % p, v[1] % p, v[2] % p
    for val in (z, x, y):
        if val != 0:
            inv = pow(val, p - 2, p)
            return ((z * inv) % p, (x * inv) % p, (y * inv) % p)
    raise ValueError("Nullvektor")


def norm_line(pt1, pt2, p):
    """Kreuzprodukt pt1 x pt2, normalisiert auf ersten von 0 verschiedenen Eintrag = 1."""
    a = (pt1[1] * pt2[2] - pt1[2] * pt2[1]) % p
    b = (pt1[2] * pt2[0] - pt1[0] * pt2[2]) % p
    c = (pt1[0] * pt2[1] - pt1[1] * pt2[0]) % p
    return norm_pt((a, b, c), p)


def is_linear(f, p):
    m = (f[1] - f[0]) % p
    b = f[0] % p
    return all((m * x + b) % p == f[x] % p for x in range(p))


def compute_nuclei_projective(f, p):
    """Berechnet Z(K) projektiv (unabhaengig vom Graphchart): alle Punkte auf keiner Sekante."""
    K = [(1, x, f[x] % p) for x in range(p)]
    K_set = set(K)
    secants = set()
    for i in range(p):
        for j in range(i + 1, p):
            secants.add(norm_line(K[i], K[j], p))

    # Markiere alle Punkte auf Sekanten
    covered = set()
    for (a, b, c) in secants:
        if c != 0:
            ic = pow(c, p - 2, p)
            # y = -(a*z + b*x)/c
            for x in range(p):
                y = (-(a + b * x) * ic) % p
                covered.add((1, x, y))
        else:
            # a*z + b*x = 0 -> b != 0 (da nicht beide 0)
            if b != 0:
                ib = pow(b, p - 2, p)
                x = (-a * ib) % p
                for y in range(p):
                    covered.add((1, x, y))
                covered.add((0, 0, 1))
                continue
        # Fernpunkt z=0: b*x + c*y = 0
        if b == 0:
            covered.add((0, 1, 0))
        elif c == 0:
            covered.add((0, 0, 1))
        else:
            ic = pow(c, p - 2, p)
            covered.add((0, 1, (-b * ic) % p))

    Z = [pt for pt in pg2_points(p) if pt not in covered and pt not in K_set]
    return Z, K_set


def heavy_lines_and_stats(Z, p):
    """Berechnet schwere Geraden (|Lambda cap Z| >= 3), rho_Z, Komponenten und C_eps."""
    if not Z:
        return [], {}, [], {}
    line_pts = defaultdict(list)
    n = len(Z)
    for i in range(n):
        for j in range(i + 1, n):
            line_pts[norm_line(Z[i], Z[j], p)].append(i)
            line_pts[norm_line(Z[i], Z[j], p)].append(j)
    # Eindeutige Punktmengen je Gerade
    heavy = []
    for L, idxs in line_pts.items():
        s = sorted(set(idxs))
        if len(s) >= 3:
            heavy.append((L, s))

    def rho_map(active_set):
        rmap = {z: 0 for z in active_set}
        for _, pts in heavy:
            act = [z for z in pts if z in active_set]
            k = len(act)
            if k >= 3:
                add = (k - 1) * (k - 2)
                for z in act:
                    rmap[z] += add
        return rmap

    def components(active_set):
        adj = defaultdict(set)
        for _, pts in heavy:
            act = [z for z in pts if z in active_set]
            if len(act) >= 3:
                for i in range(len(act)):
                    for j in range(i + 1, len(act)):
                        adj[act[i]].add(act[j])
                        adj[act[j]].add(act[i])
        seen = set()
        comps = []
        for z in active_set:
            if z in seen:
                continue
            comp = []
            q = deque([z])
            seen.add(z)
            while q:
                u = q.popleft()
                comp.append(u)
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v)
                        q.append(v)
            comps.append(sorted(comp))
        return comps

    def is_collinear(comp_idx):
        if len(comp_idx) <= 2:
            return True
        L0 = norm_line(Z[comp_idx[0]], Z[comp_idx[1]], p)
        a, b, c = L0
        return all((a * Z[i][0] + b * Z[i][1] + c * Z[i][2]) % p == 0 for i in comp_idx[2:])

    full_set = set(range(n))
    rmap_full = rho_map(full_set)
    deg_heavy = {z: 0 for z in full_set}
    for _, pts in heavy:
        for z in pts:
            deg_heavy[z] += 1

    # Iterative Abschälung für C_eps: behalte rho > (1 - eps) * p
    thresholds = [
        ("1/10", Fraction(9, 10) * p),
        ("1/4", Fraction(3, 4) * p),
        ("1/2", Fraction(1, 2) * p),
        ("3/4", Fraction(1, 4) * p),
        ("1-2/p", Fraction(2, 1)),
    ]
    core_noncol = {}
    for label, thr in thresholds:
        cur = set(full_set)
        while True:
            rm = rho_map(cur)
            nxt = {z for z in cur if rm[z] > thr}
            if nxt == cur:
                break
            cur = nxt
        comps = components(cur)
        nc = [len(c) for c in comps if not is_collinear(c)]
        core_noncol[label] = nc

    stats = {
        "z_size": n,
        "heavy_sizes": sorted([len(pts) for _, pts in heavy]),
        "max_deg_heavy": max(deg_heavy.values()) if deg_heavy else 0,
        "max_rho": max(rmap_full.values()) if rmap_full else 0,
        "has_doppeldreier": any(v >= 2 for v in deg_heavy.values()),
        "core_noncol": core_noncol,
    }
    return heavy, rmap_full, components(full_set), stats


def run_c_search(p, mode, b2_lo=2, b2_hi=None, b3_filter=-1, list_sols=1):
    if b2_hi is None:
        b2_hi = p - 1
    cmd = [C_BIN, str(p), mode, str(b2_lo), str(b2_hi), str(b3_filter), str(list_sols)]
    out = subprocess.check_output(cmd, text=True)
    sols = []
    summary = None
    for line in out.splitlines():
        if line.startswith("SOL "):
            sols.append(tuple(int(x) for x in line.split()[1:]))
        elif line.startswith("SUMMARY "):
            summary = line
    return summary, sols


def python_backtrack(p, mode):
    """Zweiter unabhaengiger Python-Suchweg (feste Reihenfolge, Mengen, kein MRV)."""
    inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
    sols = set()

    if mode == "TT":
        for b2 in range(2, p):
            for b3 in range(1, p):
                for b4 in range(b3 + 1, p):
                    f = [0] * p
                    s0a = {(-1) % p}
                    s0b = {(-b2) % p}
                    s1a = {b3 % p}
                    s1b = {b4 % p}

                    def rec(x):
                        if x == p:
                            sols.add(tuple(f))
                            return
                        ix = inv[x]
                        ix1 = inv[(x - 1) % p]
                        for y in range(p):
                            v0a = ((y - 1) * ix) % p
                            if v0a in s0a: continue
                            v0b = ((y - b2) * ix) % p
                            if v0b in s0b: continue
                            v1a = ((y - b3) * ix1) % p
                            if v1a in s1a: continue
                            v1b = ((y - b4) * ix1) % p
                            if v1b in s1b: continue
                            f[x] = y
                            s0a.add(v0a); s0b.add(v0b); s1a.add(v1a); s1b.add(v1b)
                            rec(x + 1)
                            s0a.remove(v0a); s0b.remove(v0b); s1a.remove(v1a); s1b.remove(v1b)

                    rec(2)
    else:
        for b2 in range(2, p):
            f = [0] * p
            sf = {0}
            sfx = {0}
            s0a = set()
            s0b = set()

            def rec(x):
                if x == p:
                    sols.add(tuple(f))
                    return
                ix = inv[x]
                for y in range(p):
                    if y in sf: continue
                    fx = (y - x) % p
                    if fx in sfx: continue
                    v0a = ((y - 1) * ix) % p
                    if v0a in s0a: continue
                    v0b = ((y - b2) * ix) % p
                    if v0b in s0b: continue
                    f[x] = y
                    sf.add(y); sfx.add(fx); s0a.add(v0a); s0b.add(v0b)
                    rec(x + 1)
                    sf.remove(y); sfx.remove(fx); s0a.remove(v0a); s0b.remove(v0b)

            rec(1)
    return sols


def verify_examples():
    print("=== Teil A.1: Konkrete Beispiele aus §2.3 und §5.2 ===")
    cases = [
        ("p=11 Doppeldreier (§2.3)", 11, (0, 0, 8, 8, 9, 5, 5, 8, 0, 2, 1),
         {(0, 0, 1), (1, 0, 1), (1, 0, 2), (1, 1, 3), (1, 1, 7)}),
        ("p=19 Doppeldreier (§2.3)", 19, (0, 2, 4, 18, 12, 9, 5, 13, 15, 6, 1, 14, 17, 3, 8, 7, 11, 10, 16),
         {(0, 0, 1), (1, 0, 1), (1, 0, 2), (0, 1, 0), (0, 1, 1)}),
        ("p=13 Dreieck (§5.2)", 13, (0, 0, 0, 1, 2, 8, 7, 9, 4, 9, 0, 11, 9), None),
    ]
    for name, p, f, exp_z in cases:
        Z, _ = compute_nuclei_projective(f, p)
        _, _, _, st = heavy_lines_and_stats(Z, p)
        z_ok = True if exp_z is None else (set(Z) == exp_z)
        print(f"{name}: lin={is_linear(f, p)} |Z|={st['z_size']} Z_match={z_ok} "
              f"heavy={st['heavy_sizes']} max_deg={st['max_deg_heavy']} max_rho={st['max_rho']} "
              f"core_nc={st['core_noncol']}")
        assert not is_linear(f, p)
        assert z_ok
        assert st["has_doppeldreier"]


def verify_lemma_s():
    print("\n=== Teil A.2: Lemma S und Kreuz-Schaerfe ===")
    # Pruefe Kreuz: zwei Geraden durch (0:0:1) mit je s Punkten => |Gamma| = 2s - 1, min rho = (s-1)(s-2)
    for theta in (2, 6, 12, 20, 50, 100):
        s = 3
        while (s - 1) * (s - 2) <= theta:
            s += 1
        kreuz_size = 2 * s - 1
        bound = 2 + 2 * sqrt(theta)
        gap = kreuz_size - bound
        print(f"theta={theta:3d}: min_s={s:2d} |Kreuz|={kreuz_size:2d} >= 2+2sqrt(theta)={bound:.3f} (gap={gap:.3f})")
        assert kreuz_size > bound
        assert gap < 3.5


def verify_full_p(p, do_python_cross=False):
    sum_tt, sols_tt = run_c_search(p, "TT")
    sum_ti, sols_ti = run_c_search(p, "TI")
    all_sols = set(sols_tt) | set(sols_ti)
    nl_sols = sorted([f for f in all_sols if not is_linear(f, p)])
    lin_cnt = len(all_sols) - len(nl_sols)

    if do_python_cross:
        py_tt = python_backtrack(p, "TT")
        py_ti = python_backtrack(p, "TI")
        assert py_tt == set(sols_tt), f"p={p} TT mismatch"
        assert py_ti == set(sols_ti), f"p={p} TI mismatch"

    z_sizes = set()
    heavy_patterns = set()
    max_deg = 0
    max_rho = 0
    core_nc_cnt = {k: 0 for k in ("1/10", "1/4", "1/2", "3/4", "1-2/p")}
    core_nc_sizes = {k: set() for k in ("1/10", "1/4", "1/2", "3/4", "1-2/p")}
    for f in nl_sols:
        Z, _ = compute_nuclei_projective(f, p)
        _, _, _, st = heavy_lines_and_stats(Z, p)
        assert st["has_doppeldreier"], f"p={p} f={f} kein Doppeldreier!"
        z_sizes.add(st["z_size"])
        heavy_patterns.add(tuple(st["heavy_sizes"]))
        max_deg = max(max_deg, st["max_deg_heavy"])
        max_rho = max(max_rho, st["max_rho"])
        for k, nc in st["core_noncol"].items():
            if nc:
                core_nc_cnt[k] += 1
                core_nc_sizes[k].update(nc)

    print(f"p={p:2d}: {sum_tt}")
    print(f"p={p:2d}: {sum_ti}")
    print(f"p={p:2d}: distinct={len(all_sols)} linear={lin_cnt} nonlin={len(nl_sols)} "
          f"py_cross={do_python_cross} |Z|={sorted(z_sizes)} heavy={sorted(heavy_patterns)} "
          f"max_deg={max_deg} max_rho={max_rho} core_nc_cnt={core_nc_cnt} core_nc_sizes={ {k: sorted(v) for k, v in core_nc_sizes.items()} }")
    assert lin_cnt == p - 1


def verify_p7_bruteforce():
    print("\n=== Teil A.3: Vollauszaehlung p=7 (alle 7^5 = 16807 Graphen mit f(0)=f(1)=0) ===")
    p = 7
    total = 0
    collinear_K = 0
    dd_count = 0
    core34_nc = 0
    core_sizes = set()
    # Iteriere alle 7^5 Tupel (f(2), ..., f(6))
    for code in range(p ** (p - 2)):
        total += 1
        vals = [0, 0]
        c = code
        for _ in range(p - 2):
            vals.append(c % p)
            c //= p
        if is_linear(vals, p):
            collinear_K += 1
            continue
        Z, _ = compute_nuclei_projective(vals, p)
        if len(Z) < 5:
            continue
        _, _, _, st = heavy_lines_and_stats(Z, p)
        if st["has_doppeldreier"]:
            dd_count += 1
        if st["core_noncol"]["3/4"]:
            core34_nc += 1
            core_sizes.update(st["core_noncol"]["3/4"])
    print(f"p=7 bruteforce: total={total} linear={collinear_K} nonlin_dd={dd_count} "
          f"core_3/4_noncol={core34_nc} core_3/4_comp_sizes={sorted(core_sizes)}")
    assert total == 16807
    assert dd_count == 588
    assert core34_nc == 588


def verify_samples_17_19():
    print("\n=== Teil A.4: Stichproben fuer p=17 und p=19 (Teilbereiche b2/b3) ===")
    sample_jobs = [
        # (p, mode, b2_lo, b2_hi, b3_filter)
        (17, "TI", 2, 16, -1),   # TI komplett fuer p=17 (3.7M Knoten, sehr schnell)
        (17, "TT", 2, 2, 1),     # TT Stichprobe b2=2, b3=1
        (17, "TT", 2, 2, 5),     # TT Stichprobe b2=2, b3=5
        (17, "TT", 5, 5, 2),     # TT Stichprobe b2=5, b3=2
        (17, "TT", 9, 9, 4),     # TT Stichprobe b2=9, b3=4
        (19, "TI", 2, 6, -1),    # TI Stichprobe b2 in 2..6
        (19, "TT", 2, 2, 1),     # TT Stichprobe b2=2, b3=1
        (19, "TT", 3, 3, 4),     # TT Stichprobe b2=3, b3=4
    ]
    for p, mode, lo, hi, b3f in sample_jobs:
        summary, sols = run_c_search(p, mode, lo, hi, b3f, list_sols=1)
        nl = [f for f in sols if not is_linear(f, p)]
        z_sizes = set()
        heavy_patterns = set()
        max_deg = 0
        max_rho = 0
        any_core_nc = False
        for f in nl:
            Z, _ = compute_nuclei_projective(f, p)
            _, _, _, st = heavy_lines_and_stats(Z, p)
            assert st["has_doppeldreier"]
            z_sizes.add(st["z_size"])
            heavy_patterns.add(tuple(st["heavy_sizes"]))
            max_deg = max(max_deg, st["max_deg_heavy"])
            max_rho = max(max_rho, st["max_rho"])
            if any(st["core_noncol"].values()):
                any_core_nc = True
        print(f"{summary} | nonlin={len(nl)} |Z|={sorted(z_sizes)} "
              f"heavy={sorted(heavy_patterns)} max_deg={max_deg} max_rho={max_rho} any_core_nc={any_core_nc}")
        assert not any_core_nc
        assert max_deg <= 2
        assert max_rho <= 4


def main():
    verify_examples()
    verify_lemma_s()
    print("\n=== Teil A.3a: Vollstaendige Suche p=7, 11, 13 ===")
    verify_full_p(7, do_python_cross=True)
    verify_full_p(11, do_python_cross=True)
    verify_full_p(13, do_python_cross=False)
    verify_p7_bruteforce()
    verify_samples_17_19()
    print("\nTeil A: OK.")


if __name__ == "__main__":
    main()
