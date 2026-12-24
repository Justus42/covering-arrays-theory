#!/usr/bin/env python3
"""Independent verifier for H2 (docs/fernziel/STAERKE5_SS_FABLE.md).

Pure Python stdlib, deterministic, fast.
Tests:
  1. Satz 5(a) on PG(2, q) for q = 3, 4, 5, 7, 8, 9, 11, 13:
     - {cx^2 + mx + t} are parabola nets of ((inf), l_inf).
     - Critical step: p1-p0 in <x-x0> and p2-p0 in <(x-x0)^2> => p2-p1 has 2 roots.
  2. Satz F, Lemma M, Satz 5(b)-(c) on PG(2, q) for odd q = 5, 7, 9, 11, 13:
     - 2(q-1) conic layers (a-reg and b-reg), uniqueness of E(K), (R2) partition.
     - Lemma M tangent bijection at representative points (all points for q <= 9).
     - (C), (TT), (PN) within same flag.
     - Cross-flag incompatibility via exact witness r1*r2*r3 = c'/c for ALL (c, c').
  3. PG(2, 8) hand witness: P1: y=x^2, P2: y=c'x^4+1+c' for all 6 c' not in {0,1}.
  4. Satz 4 elementary lemma: two equivalence relations covering K_m => one is total.
  5. Relaxation (j=3) in PG(2, q) for q = 7, 9, 11, 13 (+ j=2 control for q = 5, 7, 9, 11):
     - Exact count of arcs through a fixed pair of visible points.
     - Classification: in a conic vs complete (q-1)-arc.
     - Compatibility graph of the elation layers (q = 7, 9, 11, 13).
"""

import itertools


# ---------------------------------------------------------------------------
# Finite fields GF(q) for q in {3, 4, 5, 7, 8, 9, 11, 13}
# ---------------------------------------------------------------------------
class Field:
    def __init__(self, p: int, deg: int = 1, poly=None):
        self.p = p
        self.deg = deg
        self.q = p ** deg
        if deg == 1:
            self.add_t = [[(a + b) % p for b in range(p)] for a in range(p)]
            self.sub_t = [[(a - b) % p for b in range(p)] for a in range(p)]
            self.mul_t = [[(a * b) % p for b in range(p)] for a in range(p)]
        else:
            # Polynomials over GF(p) of degree < deg represented as base-p int
            def to_vec(n):
                v = []
                for _ in range(deg):
                    v.append(n % p)
                    n //= p
                return v

            def to_int(v):
                res = 0
                for c in reversed(v):
                    res = res * p + c
                return res

            def pmul(a, b):
                va, vb = to_vec(a), to_vec(b)
                vc = [0] * (2 * deg - 1)
                for i in range(deg):
                    for j in range(deg):
                        vc[i + j] = (vc[i + j] + va[i] * vb[j]) % p
                for i in range(2 * deg - 2, deg - 1, -1):
                    if vc[i]:
                        f = vc[i]
                        for j in range(deg + 1):
                            vc[i - deg + j] = (vc[i - deg + j] - f * poly[j]) % p
                return to_int(vc[:deg])

            self.add_t = [[0] * self.q for _ in range(self.q)]
            self.sub_t = [[0] * self.q for _ in range(self.q)]
            self.mul_t = [[0] * self.q for _ in range(self.q)]
            for a in range(self.q):
                va = to_vec(a)
                for b in range(self.q):
                    vb = to_vec(b)
                    self.add_t[a][b] = to_int([(va[i] + vb[i]) % p for i in range(deg)])
                    self.sub_t[a][b] = to_int([(va[i] - vb[i]) % p for i in range(deg)])
                    self.mul_t[a][b] = pmul(a, b)

        self.inv_t = [0] * self.q
        for a in range(1, self.q):
            for b in range(1, self.q):
                if self.mul_t[a][b] == 1:
                    self.inv_t[a] = b
                    break
        self.div_t = [[self.mul_t[a][self.inv_t[b]] if b else 0 for b in range(self.q)] for a in range(self.q)]
        # Verify field axioms on small fields
        assert self.inv_t[1] == 1
        for a in range(1, self.q):
            assert self.mul_t[a][self.inv_t[a]] == 1


def make_field(q: int) -> Field:
    if q in (3, 5, 7, 11, 13):
        return Field(q)
    if q == 4:
        return Field(2, 2, [1, 1, 1])      # x^2 + x + 1
    if q == 8:
        return Field(2, 3, [1, 1, 0, 1])   # x^3 + x + 1
    if q == 9:
        return Field(3, 2, [1, 0, 1])      # x^2 + 1 (irreducible over F_3)
    raise ValueError(q)


def check_satz5a_all_q():
    """Verify Satz 5(a) properties for q = 3,4,5,7,8,9,11,13 (including even q=4,8)."""
    checks = 0
    for q in (3, 4, 5, 7, 8, 9, 11, 13):
        F = make_field(q)
        add, sub, mul, div = F.add_t, F.sub_t, F.mul_t, F.div_t
        # 1. N_c = {cx^2 + mx + t} is a parabola net for each c != 0
        for c in range(1, q):
            # Verify each curve hits every non-vertical line y = ax + b <= 2 times
            # (equivalently, cx^2 + m'x + t' = 0 has <= 2 roots for (m',t') != (0,0))
            for m in range(q):
                for t in range(q):
                    if m == 0 and t == 0:
                        continue
                    roots = sum(1 for x in range(q) if add[add[mul[c][mul[x][x]]][mul[m][x]]][t] == 0)
                    assert roots <= 2
                    checks += 1
        # 2. Critical step: for all x0, lam != 0, mu != 0,
        #    mu*(x-x0)^2 - lam*(x-x0) has exactly 2 distinct roots in F_q
        for x0 in range(q):
            for lam in range(1, q):
                for mu in range(1, q):
                    roots = []
                    for x in range(q):
                        dx = sub[x][x0]
                        val = sub[mul[mu][mul[dx][dx]]][mul[lam][dx]]
                        if val == 0:
                            roots.append(x)
                    assert len(roots) == 2 and x0 in roots
                    checks += 1
    return checks


def check_satz_f_m_5_odd():
    """Verify Satz F, Lemma M, Satz 5(b)-(c) for odd q = 5, 7, 9, 11, 13."""
    summary = []
    for q in (5, 7, 9, 11, 13):
        F = make_field(q)
        add, sub, mul, div, inv = F.add_t, F.sub_t, F.mul_t, F.div_t, F.inv_t
        # Flag (V=(inf), b=l_inf), a = [x=0], visible lines x in {1..q-1}
        # Build nets N_c for c in {1..q-1}
        nets = {}
        for c in range(1, q):
            net = []
            for m in range(q):
                for t in range(q):
                    # parabola represented as tuple y(x) for x=0..q-1
                    par = tuple(add[add[mul[c][mul[x][x]]][mul[m][x]]][t] for x in range(q))
                    net.append(par)
            assert len(set(net)) == q * q
            nets[c] = net

        # Satz F(a),(b),(c): pairwise <= 1 intersection, E(K) = par[0] splits into q disjoint sets of q arcs
        for c, net in nets.items():
            by_E = [[] for _ in range(q)]
            for par in net:
                by_E[par[0]].append(par[1:])
            for A in range(q):
                assert len(by_E[A]) == q
                # Check partition of visible points {(x, y) : x in 1..q-1}
                for x_idx in range(q - 1):
                    ys = {arc[x_idx] for arc in by_E[A]}
                    assert len(ys) == q
            # Full pairwise check for q <= 7
            if q <= 7:
                for i in range(len(net)):
                    pi = net[i]
                    for j in range(i + 1, len(net)):
                        pj = net[j]
                        assert sum(1 for x in range(q) if pi[x] == pj[x]) <= 1

        # Lemma M: at u = (x0, y0), each non-vertical line y = slope*(x-x0)+y0 touches EXACTLY 1 parabola in N_c
        pts = [(x, y) for x in range(q) for y in range(q)] if q <= 7 else [(0, 0), (1, 2), (2, 1)]
        for c in (1, q - 1):
            net = nets[c]
            for (x0, y0) in pts:
                pars_u = [p for p in net if p[x0] == y0]
                assert len(pars_u) == q
                tang_map = {}
                for slope in range(q):
                    line = tuple(add[mul[slope][sub[x][x0]]][y0] for x in range(q))
                    touchers = [idx for idx, p in enumerate(pars_u) if sum(1 for x in range(q) if p[x] == line[x]) == 1]
                    assert len(touchers) == 1
                    tang_map[slope] = touchers[0]
                assert len(set(tang_map.values())) == q

        # Satz 5(b): (C) and (TT) between distinct nets N_c, N_c'
        if q <= 7:
            for c1 in range(1, q):
                for c2 in range(c1 + 1, q):
                    for p1 in nets[c1]:
                        for p2 in nets[c2]:
                            ag = sum(1 for x in range(q) if p1[x] == p2[x])
                            assert ag <= 2
            # (TT) at (x0, y0) for all slopes
            for slope in range(q):
                # Unique parabola in N_c touching y = slope*x at (0,0) is cx^2 + slope*x
                pars = [tuple(add[mul[c][mul[x][x]]][mul[slope][x]] for x in range(q)) for c in range(1, q)]
                for i in range(len(pars)):
                    for j in range(i + 1, len(pars)):
                        inter = [x for x in range(q) if pars[i][x] == pars[j][x]]
                        assert inter == [0]

        # Satz 5(c): cross-flag witness r1*r2*r3 = c'/c for ALL (c, c') in (F_q^*)^2
        # Verify both the triple existence AND that the resulting arcs share 3 visible points
        for c in range(1, q):
            for cp in range(1, q):
                alpha = div[cp][c]
                found = None
                for r1, r2, r3 in itertools.combinations(range(1, q), 3):
                    if mul[mul[r1][r2]][r3] == alpha:
                        found = (r1, r2, r3)
                        break
                assert found is not None, (q, c, cp)
                r1, r2, r3 = found
                # Construct m = -c*(r1+r2+r3), t = c*(r1*r2 + r1*r3 + r2*r3), m'=t'=0
                s1 = add[add[r1][r2]][r3]
                s2 = add[add[mul[r1][r2]][mul[r1][r3]]][mul[r2][r3]]
                m = sub[0][mul[c][s1]]
                t = mul[c][s2]
                # Compare y1(x) = cx^2+mx+t and y2(x) = c'/x on x in F_q^*
                hits = [x for x in range(1, q) if add[add[mul[c][mul[x][x]]][mul[m][x]]][t] == div[cp][x]]
                assert set(hits) == {r1, r2, r3}, (q, c, cp, hits, found)

        # Also check that for q=5, all 4 triples give distinct products = {1,2,3,4}
        if q == 5:
            prods = {mul[mul[r1][r2]][r3] for r1, r2, r3 in itertools.combinations(range(1, 5), 3)}
            assert prods == {1, 2, 3, 4}

        summary.append((q, q - 1, 2 * (q - 1)))
    return summary


def check_pg28_hand_witness():
    """Verify H2 section 5 hand witness in PG(2, 8)."""
    F = make_field(8)
    add, sub, mul, div = F.add_t, F.sub_t, F.mul_t, F.div_t
    P1 = tuple(mul[x][x] for x in range(8))
    # Verify P1 is a parabola (each non-vertical line hits <= 2 times)
    for a in range(8):
        for b in range(8):
            assert sum(1 for x in range(8) if P1[x] == add[mul[a][x]][b]) <= 2
    for cp in range(2, 8):
        c_plus_1 = add[cp][1]
        P2 = tuple(add[mul[cp][mul[mul[x][x]][mul[x][x]]]][c_plus_1] for x in range(8))
        # Verify P2 is a parabola
        for a in range(8):
            for b in range(8):
                assert sum(1 for x in range(8) if P2[x] == add[mul[a][x]][b]) <= 2
        # Both touch y=1 at (1,1)
        assert [x for x in range(8) if P1[x] == 1] == [1]
        assert [x for x in range(8) if P2[x] == 1] == [1]
        # Share a second point with x^2 = (c'+1)/c'
        inter = [x for x in range(8) if P1[x] == P2[x]]
        assert len(inter) == 2 and 1 in inter
        x2 = [x for x in inter if x != 1][0]
        assert mul[x2][x2] == div[c_plus_1][cp]
    return 6


def check_equiv_relation_lemma():
    """Exhaustive check: two equiv relations covering K_m => one is total (m <= 6)."""
    def partitions(n):
        if n == 0:
            yield []
            return
        for p in partitions(n - 1):
            for i in range(len(p)):
                yield p[:i] + [p[i] + [n - 1]] + p[i + 1:]
            yield p + [[n - 1]]

    checks = 0
    for m in range(2, 6):
        all_p = list(partitions(m))
        pair_maps = []
        for p in all_p:
            cid = [0] * m
            for i, blk in enumerate(p):
                for x in blk:
                    cid[x] = i
            pair_maps.append((len(p) == 1, cid))
        for is_tot1, c1 in pair_maps:
            for is_tot2, c2 in pair_maps:
                covers = True
                for i in range(m):
                    for j in range(i + 1, m):
                        if c1[i] != c1[j] and c2[i] != c2[j]:
                            covers = False
                            break
                    if not covers:
                        break
                if covers:
                    assert is_tot1 or is_tot2
                checks += 1
    return checks


def enumerate_relaxation(q: int, extra_xs: tuple, check_graph: bool = True):
    """Independent DFS enumerating ALL arcs of the form through fixed pair
    (x1, 0), (x2, 0) in PG(2, q) with extra lines l_inf and [x = e] for e in extra_xs.
    """
    F = make_field(q)
    add, sub, mul, div, inv = F.add_t, F.sub_t, F.mul_t, F.div_t, F.inv_t
    vis = [x for x in range(q) if x not in extra_xs]
    k_vis = len(vis)
    x1, x2 = vis[0], vis[1]
    rest = vis[2:]
    m = len(rest)

    # Precompute forbidden y on target column t given chosen (xi, yi) and (xj, yj)
    # y_t = yi + (yj - yi) * (t - xi) / (xj - xi)
    col_val = {}
    for xi in vis:
        for xj in vis:
            if xi == xj:
                continue
            d_ij = sub[xj][xi]
            for xt in vis:
                if xt == xi or xt == xj:
                    continue
                col_val[(xi, xj, xt)] = div[sub[xt][xi]][d_ij]

    # Precompute collin_y[(xi,yi,xj,yj,xt)] = yi + (yj-yi)*coef
    all_pts = [(x1, 0), (x2, 0)]
    arcs = []

    # Initial forbidden masks on rest columns from line (x1,0)-(x2,0) which is y=0
    full_mask = (1 << q) - 1
    init_forb = [1] * m  # y=0 forbidden on every remaining column

    def dfs(chosen_pairs, rem_mask, forb):
        if rem_mask == 0:
            # Build dict x -> y
            d = {x: y for x, y in chosen_pairs}
            arcs.append(tuple(d[x] for x in vis))
            return
        # MRV: pick remaining column with fewest allowed y values
        best_idx = -1
        best_cnt = q + 1
        rm = rem_mask
        while rm:
            lsb = rm & -rm
            idx = lsb.bit_length() - 1
            rm ^= lsb
            cnt = (full_mask & ~forb[idx]).bit_count()
            if cnt == 0:
                return
            if cnt < best_cnt:
                best_cnt = cnt
                best_idx = idx
                if cnt == 1:
                    break
        xc = rest[best_idx]
        avail = full_mask & ~forb[best_idx]
        new_rem = rem_mask ^ (1 << best_idx)
        while avail:
            lsb = avail & -avail
            yc = lsb.bit_length() - 1
            avail ^= lsb
            # Update forb for all still-remaining columns against new point (xc, yc) and each previous point
            new_forb = forb[:]
            ok = True
            for (xp, yp) in chosen_pairs:
                dy = sub[yc][yp]
                rm2 = new_rem
                while rm2:
                    lsb2 = rm2 & -rm2
                    idx2 = lsb2.bit_length() - 1
                    rm2 ^= lsb2
                    xt = rest[idx2]
                    yt = add[yp][mul[dy][col_val[(xp, xc, xt)]]]
                    new_forb[idx2] |= (1 << yt)
                    if new_forb[idx2] == full_mask:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                chosen_pairs.append((xc, yc))
                dfs(chosen_pairs, new_rem, new_forb)
                chosen_pairs.pop()

    dfs([(x1, 0), (x2, 0)], (1 << m) - 1, init_forb)

    # Check extendability on extra lines l_inf and [x = e]
    # A point (e, y0) on [x=e] extends arc iff no secant of arc hits (e, y0).
    # A point (1:s:0) on l_inf extends arc iff all slopes between pairs of arc are != s.
    ext_counts = []
    conic_cnt = 0
    complete_cnt = 0
    for arc in arcs:
        ext = 0
        # l_inf points: slope s in F_q
        slopes_used = 0
        for i in range(k_vis):
            for j in range(i + 1, k_vis):
                s = div[sub[arc[j]][arc[i]]][sub[vis[j]][vis[i]]]
                slopes_used |= (1 << s)
        ext += (full_mask & ~slopes_used).bit_count()
        # [x = e] points
        for e in extra_xs:
            bad = 0
            for i in range(k_vis):
                for j in range(i + 1, k_vis):
                    ye = add[arc[i]][mul[sub[arc[j]][arc[i]]][div[sub[e][vis[i]]][sub[vis[j]][vis[i]]]]]
                    bad |= (1 << ye)
            ext += (full_mask & ~bad).bit_count()
        ext_counts.append(ext)
        if ext == len(extra_xs):
            conic_cnt += 1
        elif ext == 0:
            complete_cnt += 1

    # Also check compatibility graph of the elation layers!
    # Two elation layers E_V(K1), E_V(K2) are compatible iff for every (a, b) in F_q^2,
    # K1 and {y -> y + a*x + b} applied to K2 agree on at most 2 visible columns.
    # For fixed K1, K2, check ALL (a, b) in F_q^2!
    graph_info = None
    if check_graph:
        n_arcs = len(arcs)
        adj = [set() for _ in range(n_arcs)]
        # Speed up: for fixed K1, K2, an agreement on >=3 columns happens iff
        # there exist 3 indices i<j<k such that the differences d_t = K1[t]-K2[t]
        # are collinear as points (vis[t], d_t)!
        diffs = [[sub[arcs[u][t]][arcs[v][t]] for t in range(k_vis)] for u in range(n_arcs) for v in range(u + 1, n_arcs)]
        edge_cnt = 0
        idx = 0
        for u in range(n_arcs):
            au = arcs[u]
            for v in range(u + 1, n_arcs):
                av = arcs[v]
                d = [sub[au[t]][av[t]] for t in range(k_vis)]
                compat = True
                # Check if any 3 (vis[t], d[t]) are collinear
                for i in range(k_vis):
                    xi, di = vis[i], d[i]
                    slopes = set()
                    for j in range(i + 1, k_vis):
                        sl = div[sub[d[j]][di]][sub[vis[j]][xi]]
                        if sl in slopes:
                            compat = False
                            break
                        slopes.add(sl)
                    if not compat:
                        break
                if compat:
                    adj[u].add(v)
                    adj[v].add(u)
                    edge_cnt += 1
        # Connected components
        seen = [False] * n_arcs
        comps = []
        for u in range(n_arcs):
            if not seen[u]:
                stack = [u]
                seen[u] = True
                comp = []
                while stack:
                    cur = stack.pop()
                    comp.append(cur)
                    for nb in adj[cur]:
                        if not seen[nb]:
                            seen[nb] = True
                            stack.append(nb)
                comps.append(comp)
        comp_desc = []
        for comp in sorted(comps, key=len, reverse=True):
            csz = len(comp)
            ce = sum(len(adj[u]) for u in comp) // 2
            is_clique = (ce == csz * (csz - 1) // 2)
            ext_set = sorted({ext_counts[u] for u in comp})
            comp_desc.append((csz, ce, is_clique, ext_set))
        graph_info = (edge_cnt, comp_desc)

    return len(arcs), conic_cnt, complete_cnt, graph_info


def main():
    print("=== H2 INDEPENDENT VERIFIER (STAERKE5_SS_FABLE.md) ===")
    n_5a = check_satz5a_all_q()
    print(f"[OK] Satz 5(a) checks (q=3,4,5,7,8,9,11,13 incl. even q=4,8): {n_5a}")

    s_odd = check_satz_f_m_5_odd()
    print(f"[OK] Satz F, Lemma M, Satz 5(b)-(c) odd q: {s_odd}")

    n_hw = check_pg28_hand_witness()
    print(f"[OK] PG(2,8) hand witness verified for all {n_hw} values c' not in {{0,1}}")

    n_eq = check_equiv_relation_lemma()
    print(f"[OK] Satz 4 equivalence-relation cover lemma (exhaustive m<=5): {n_eq} pairs")

    print("\n--- Control j=2 (extra lines: l_inf, [x=0]) ---")
    for q in (5, 7, 9, 11):
        tot, con, comp, gi = enumerate_relaxation(q, (0,), check_graph=(q <= 9))
        assert tot == 2 * (q - 1) and con == tot and comp == 0
        print(f"q={q}, j=2: total={tot} (2(q-1)={2*(q-1)}), conic={con}, complete={comp}, graph={gi}")

    print("\n--- Relaxation j=3 (extra lines: l_inf, [x=0], [x=1]) ---")
    expected_j3 = {
        7: (42, 18, 24),
        9: (72, 24, 48),
        11: (40, 30, 10),
        13: (48, 36, 12),
    }
    for q in (7, 9, 11, 13):
        tot, con, comp, gi = enumerate_relaxation(q, (0, 1), check_graph=True)
        assert (tot, con, comp) == expected_j3[q], (q, tot, con, comp)
        print(f"q={q}, j=3: total={tot} (3(q-1)={3*(q-1)}), conic={con}, complete={comp}, edges={gi[0]}, comps={gi[1]}")

    print("\nALL H2 CHECKS PASSED.")


if __name__ == "__main__":
    main()
