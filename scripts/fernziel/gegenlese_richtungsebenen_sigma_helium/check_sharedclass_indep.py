#!/usr/bin/env python3
"""Unabhaengige vollstaendige Aufzaehlung der Normalform (8)/(9) (eine gemeinsame Parallelklasse).

Anderer Suchweg als Dots sharedclass.py:
- Vorabfilterung aller (p-1)! Permutationen g_0 mit g_0(0)=0 gegen pi(1)=1 (C=1).
- Direkte Determinanten-/Zuordnungssuche mit Bitmasken (keine gemeinsame neighbors()-Cache-Struktur).
- Prueft fuer jede gefundene Tabelle:
  1) alle C(p^2, 2) paarweisen Determinanten != 0,
  2) Matrixspann-Dimension (2 oder 4),
  3) gemeinsame Parallelklassen ueber alle C(p+1, 2) Richtungspaare,
  4) Flock-Form g_a(b) = s*b + c_a fuer alle nichtregulaeren Tabellen,
  5) Klein-Rang r(S') der p^2-1 sichtbaren Geraden (ohne 0, inf).
Nur Python-Standardbibliothek, deterministisch, ohne Zeiten.
"""
from itertools import combinations, permutations


def inv_table(p):
    return [0] + [pow(i, -1, p) for i in range(1, p)]


def gf_rank(rows, width, p, inv):
    basis = []
    for r in rows:
        v = list(r)
        for piv, b in basis:
            fv = v[piv]
            if fv:
                v = [(x - fv * y) % p for x, y in zip(v, b)]
        for k in range(width):
            vk = v[k]
            if vk:
                ik = inv[vk]
                basis.append((k, [(x * ik) % p for x in v]))
                break
        if len(basis) == width:
            return width
    return len(basis)


def valid_pair_mask(g, h, C, p, inv):
    # Prueft (9) fuer g_a = h, g_a' = g: det = C - (x - y)*(h[x] - g[y]) != 0
    for x in range(p):
        hx = h[x]
        for y in range(p):
            if x == y:
                continue
            if (C - (x - y) * (hx - g[y])) % p == 0:
                return False
    return True


def compat_perms(g, C, p, inv):
    # Erzeugt alle Permutationen h mit (9) bezueglich (g, C) via Bitmasken-Backtracking.
    allowed = []
    full = (1 << p) - 1
    for x in range(p):
        forb = 0
        for y in range(p):
            if y == x:
                continue
            d = (x - y) % p
            bad = (g[y] + C * inv[d]) % p
            forb |= 1 << bad
        allowed.append(full & ~forb)
    # Sortiere Positionen nach kleinster Kandidatenanzahl (MRV)
    order = sorted(range(p), key=lambda x: allowed[x].bit_count())
    vals = [0] * p
    res = []

    def dfs(idx, used):
        if idx == p:
            res.append(tuple(vals))
            return
        x = order[idx]
        m = allowed[x] & ~used
        while m:
            bit = m & -m
            m ^= bit
            y = bit.bit_length() - 1
            vals[x] = y
            dfs(idx + 1, used | bit)

    dfs(0, 0)
    return res


def is_affine(seq, p):
    d = (seq[1] - seq[0]) % p
    return all(seq[i] == (seq[0] + i * d) % p for i in range(p))


def common_classes_hist(mats, p):
    dirs = [(1, t) for t in range(p)] + [(0, 1)]
    fams = []
    for u, v in dirs:
        pts = [((u * m[0] + v * m[2]) % p, (u * m[1] + v * m[3]) % p) for m in mats]
        assert len(set(pts)) == p * p
        fam = set()
        for a, b in dirs:
            blocks = []
            for c in range(p):
                blk = 0
                for idx, (x, y) in enumerate(pts):
                    if (a * x + b * y) % p == c:
                        blk |= 1 << idx
                blocks.append(blk)
            fam.add(frozenset(blocks))
        fams.append(frozenset(fam))
    hist = {}
    for i, j in combinations(range(p + 1), 2):
        c = len(fams[i] & fams[j])
        hist[c] = hist.get(c, 0) + 1
    common_all = len(frozenset.intersection(*fams))
    return hist, common_all


def enumerate_p(p):
    inv = inv_table(p)
    # Alle g_0 mit g_0(0)=0
    g0_list = [(0,) + tail for tail in permutations(range(1, p))]
    # Alle pi mit pi(0)=0, pi(1)=1
    pi_list = [(0, 1) + tail for tail in permutations(range(2, p))]

    # Cache (g, C) -> frozenset von kompatiblen Permutationen
    # Hier absichtlich als Bitmaske ueber Indizes in all_perms[g]? Zu gross bei p=7 (5040).
    # Stattdessen dict[int, set[tuple]] je C-Wert auf Basis der ersten Kompatibilitaetsstufe.
    compat_cache = {}

    def get_compat(g, C):
        key = (g, C)
        out = compat_cache.get(key)
        if out is None:
            out = set(compat_perms(g, C, p, inv))
            compat_cache[key] = out
        return out

    # Schritt 1: Vorab fuer jedes g0 pruefen, ob fuer alle C in {1..p-1} kompatible h existieren
    g0_active = []
    for g0 in g0_list:
        ok = True
        for C in range(1, p):
            if not get_compat(g0, C):
                ok = False
                break
        if ok:
            g0_active.append(g0)

    reg_count = 0
    nonreg_count = 0
    flock_ok = 0
    span_hist = {}
    cc_hist_nonreg = {}
    cc_hist_reg = {}
    klein_nonreg = {}
    klein_reg = {}
    init_pairs = 0
    first_nonreg = None

    for pi in pi_list:
        # C(a, 0) = a * pi[a] mod p
        for g0 in g0_active:
            cands = {}
            ok = True
            for a in range(1, p):
                C = (a * pi[a]) % p
                s = get_compat(g0, C)
                if not s:
                    ok = False
                    break
                cands[a] = s
            if not ok:
                continue
            init_pairs += 1

            def backtrack(chosen, rem):
                nonlocal reg_count, nonreg_count, flock_ok, first_nonreg
                if not rem:
                    # Vollstaendige Tabelle pruefen
                    mats = [
                        (a, b, chosen[a][b], pi[a])
                        for a in range(p)
                        for b in range(p)
                    ]
                    # Direkte Determinantenpruefung aller Paare
                    for i in range(len(mats)):
                        ai, bi, ci, di = mats[i]
                        for j in range(i):
                            aj, bj, cj, dj = mats[j]
                            det = ((ai - aj) * (di - dj) - (bi - bj) * (ci - cj)) % p
                            assert det != 0
                    nz = [m for m in mats if m != (0, 0, 0, 0)]
                    sp = gf_rank(nz, 4, p, inv)
                    assert sp in (2, 4)
                    span_hist[sp] = span_hist.get(sp, 0) + 1
                    # Klein-Rang ohne 0 und inf (also die p^2-1 invertierbaren Matrizen)
                    pvecs = [
                        (1, m[0], m[1], m[2], m[3], (m[0] * m[3] - m[1] * m[2]) % p)
                        for m in nz
                    ]
                    kr = gf_rank(pvecs, 6, p, inv)
                    cch, call = common_classes_hist(mats, p)
                    # Regulär <=> Matrixspann 2
                    if sp == 2:
                        reg_count += 1
                        key = (tuple(sorted(cch.items())), call)
                        cc_hist_reg[key] = cc_hist_reg.get(key, 0) + 1
                        klein_reg[kr] = klein_reg.get(kr, 0) + 1
                    else:
                        nonreg_count += 1
                        slopes = {(chosen[a][1] - chosen[a][0]) % p for a in range(p)}
                        if (
                            all(is_affine(chosen[a], p) for a in range(p))
                            and len(slopes) == 1
                        ):
                            flock_ok += 1
                        key = (tuple(sorted(cch.items())), call)
                        cc_hist_nonreg[key] = cc_hist_nonreg.get(key, 0) + 1
                        klein_nonreg[kr] = klein_nonreg.get(kr, 0) + 1
                        if first_nonreg is None:
                            s_val = next(iter(slopes))
                            c_vec = tuple(chosen[a][0] for a in range(p))
                            first_nonreg = (pi, s_val, c_vec)
                    return

                # Waehle Zeile a mit kleinster Kandidatenmenge (bei Gleichstand kleinstes a)
                a_pick = min(rem, key=lambda a: (len(rem[a]), a))
                for ga in sorted(rem[a_pick]):
                    nxt = {}
                    ok2 = True
                    for a2, s2 in rem.items():
                        if a2 == a_pick:
                            continue
                        C = ((a2 - a_pick) * (pi[a2] - pi[a_pick])) % p
                        inter = s2 & get_compat(ga, C)
                        if not inter:
                            ok2 = False
                            break
                        nxt[a2] = inter
                    if ok2:
                        chosen[a_pick] = ga
                        backtrack(chosen, nxt)
                        del chosen[a_pick]

            backtrack({0: g0}, cands)

    print(
        f"p={p}: active_g0={len(g0_active)} init_pairs={init_pairs} "
        f"regular={reg_count} nonregular={nonreg_count} flock_form={flock_ok}"
    )
    print(f"  span_hist={sorted(span_hist.items())}")
    print(f"  reg_common={sorted(cc_hist_reg.items())} reg_klein={sorted(klein_reg.items())}")
    print(
        f"  nonreg_common={sorted(cc_hist_nonreg.items())} nonreg_klein={sorted(klein_nonreg.items())}"
    )
    if first_nonreg is not None:
        print(f"  sample_nonreg pi={first_nonreg[0]} s={first_nonreg[1]} c={first_nonreg[2]}")


def main():
    for p in (3, 5, 7):
        enumerate_p(p)


if __name__ == "__main__":
    main()
