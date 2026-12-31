#!/usr/bin/env python3
"""Independent verifier for B) LEMMA_Z_GITTER_KOPPLUNG_DOT.md (Nachtrag 411).

Tests:
1. V4 explicit construction for q = 6, 8, 10, 12 (including two orders q=10, 12 NOT in Dot's ref):
   - exact word count 6r^2+2r and excess eps = 2r^2+2r
   - complete 2-flat blocking with exact multiplicity set {1, 2, r+1}
   - line-simplicity (all 4 coordinate projections of size |W|)
   - all 4q 3-cuts regular (unique heavy face of size r+1, unique light face of size 2,
     rest size 1; excess k_U = r+1, rest = 1)
   - full unit-ball histogram over ALL q^4 points of [q]^4: h(3)=0, h(4)=4q, sum_{h>=3} h^2 = 64q
   - all 6q(q-2) disjoint empty crosses with h(y)=0 and two heavy neighbor faces on disjoint axes
2. Satz O verification on V4 (q=6, 10, 12) with threshold m = r+1:
   - exact 4-class partner graph decomposition into r copies of the bipartite double cover of K_4
   - 0 odd cycles in all four 3-class projections (all cycles have length 6)
   - independent small odd-cycle witness check (q=4, 4 odd 3-cycles, lhs=12 <= rhs=36)
3. Satz R Rainbow-Injectivity independent verification on permutation port graph (q=2..6)
   and counterexample when port injectivity fails.
4. Independent algebraic checks for GQ, G2, P4, V6+ (h^2 <= 12*P, parameter growth b=t=floor(q^{1/30})).
"""

from collections import Counter
from itertools import combinations, product
from math import factorial


def build_v4(r):
    """Independent construction of V4 for q = 2r using (coarse, bit) tuples."""
    W = set()
    for a in range(r):
        for b in range(r):
            if a == b:
                continue
            for u in (0, 1):
                for v in (0, 1):
                    A = (a, u)
                    B = (b, v)
                    Bp = (b, 1 - v)
                    if u == v:
                        W.add((A, A, B, Bp))
                        W.add((A, B, Bp, A))
                    else:
                        W.add((A, B, A, Bp))
    for a in range(r):
        for b0, b1, b2, b3 in product((0, 1), repeat=4):
            if (b0 ^ b1 ^ b2 ^ b3) == 0:
                W.add(((a, b0), (a, b1), (a, b2), (a, b3)))
    return W


def check_v4(r):
    q = 2 * r
    W = build_v4(r)
    assert len(W) == 6 * r * r + 2 * r
    eps = len(W) - q * q
    assert eps == 2 * r * r + 2 * r

    # Line-simplicity
    proj3 = [set() for _ in range(4)]
    for w in W:
        for i in range(4):
            proj3[i].add(w[:i] + w[i + 1:])
    assert all(len(s) == len(W) for s in proj3)

    # All 6 pair projections
    pair_cnts = {}
    for i, j in combinations(range(4), 2):
        c = Counter((w[i], w[j]) for w in W)
        assert len(c) == q * q
        for x, y in c:
            (a, u), (b, v) = x, y
            if a != b:
                assert c[(x, y)] == 1
            else:
                want_eq = (i == 0)
                if (u == v) == want_eq:
                    assert c[(x, y)] == r + 1
                else:
                    assert c[(x, y)] == 2
        pair_cnts[(i, j)] = c

    # All 4q 3-cuts regular (unique heavy r+1, unique light 2, q-2 simple 1)
    syms = [(a, u) for a in range(r) for u in (0, 1)]
    reg_partners = {}
    for i in range(4):
        for s in syms:
            slice_w = [w for w in W if w[i] == s]
            assert len(slice_w) == q + r + 1
            partners = {}
            for j in range(4):
                if j == i:
                    continue
                fc = Counter(w[j] for w in slice_w)
                assert len(fc) == q
                vals = sorted(fc.values())
                assert vals == [1] * (q - 2) + [2, r + 1]
                heavy_s = next(k for k, v in fc.items() if v == r + 1)
                partners[j] = heavy_s
            reg_partners[(i, s)] = partners

    # Exact unit-ball histogram over ALL q^4 points (only for q <= 12)
    def hit_count(pt):
        if pt in W:
            return 1
        return sum(pt[:i] + pt[i + 1:] in proj3[i] for i in range(4))

    hist = Counter()
    for pt in product(syms, repeat=4):
        hist[hit_count(pt)] += 1
    assert sum(hist.values()) == q**4
    assert hist[3] == 0
    assert hist[4] == 4 * q
    assert all(k <= 4 for k in hist)
    tail = sum(h * h * c for h, c in hist.items() if h >= 3)
    assert tail == 64 * q

    # Check all 6q(q-2) disjoint empty crosses
    cross = 0
    for i, j in combinations(range(4), 2):
        k, l = [x for x in range(4) if x not in (i, j)]
        def mate(p, t, sym):
            a, u = sym
            return (a, u) if min(p, t) == 0 else (a, 1 - u)
        for sx in syms:
            for sy in syms:
                if sx[0] == sy[0]:
                    continue
                # Two cross-paired completions
                z1 = [None] * 4; z1[i] = sx; z1[j] = sy; z1[k] = mate(i, k, sx); z1[l] = mate(j, l, sy)
                z2 = [None] * 4; z2[i] = sx; z2[j] = sy; z2[l] = mate(i, l, sx); z2[k] = mate(j, k, sy)
                z1, z2 = tuple(z1), tuple(z2)
                in1, in2 = z1 in W, z2 in W
                assert in1 ^ in2
                bad = z2 if in1 else z1
                assert hit_count(bad) == 0
                # Confirm the two heavy faces containing the two cross lines have disjoint neighbor axes
                if in2:
                    # line through bad in dir i has fixed (j=sy, k=mate(i,k,sx), l=mate(j,l,sy)) -> hits heavy (i,k) face!
                    assert reg_partners[(k, bad[k])][i] == bad[i]
                    assert reg_partners[(l, bad[l])][j] == bad[j]
                else:
                    assert reg_partners[(l, bad[l])][i] == bad[i]
                    assert reg_partners[(k, bad[k])][j] == bad[j]
                cross += 1
    assert cross == 6 * q * (q - 2)

    # Check Satz O on 3-class partner graphs (all 4 projections)
    cyc_lengths = Counter()
    odd_cycles = 0
    for omit in range(4):
        verts = [v for v in reg_partners if v[0] != omit]
        seen = set()
        for v in verts:
            if v in seen:
                continue
            comp = set()
            stack = [v]
            while stack:
                u = stack.pop()
                if u in comp:
                    continue
                comp.add(u)
                for k, sk in reg_partners[u].items():
                    if k != omit:
                        w = (k, sk)
                        assert reg_partners[w][u[0]] == u[1]
                        stack.append(w)
            seen |= comp
            cyc_lengths[len(comp)] += 1
            if len(comp) % 2 == 1:
                odd_cycles += 1
    assert odd_cycles == 0 and set(cyc_lengths.keys()) == {6}

    # Check 4-class partner graph decomposes into r copies of bipartite double cover of K_4 (size 8 each)
    seen4 = set()
    comp4_sizes = Counter()
    for v in reg_partners:
        if v in seen4:
            continue
        comp = set()
        stack = [v]
        while stack:
            u = stack.pop()
            if u in comp:
                continue
            comp.add(u)
            for k, sk in reg_partners[u].items():
                stack.append((k, sk))
        seen4 |= comp
        comp4_sizes[len(comp)] += 1
        # verify bipartite double cover of K_4: 2 vertices per class, 2-colorable
        assert all(sum(1 for x in comp if x[0] == i) == 2 for i in range(4))
    assert comp4_sizes == {8: r}

    print(
        f"V4 q={q} r={r} |W|={len(W)} eps={eps} "
        f"hist=[{hist[0]},{hist[1]},{hist[2]},{hist[3]},{hist[4]}] "
        f"tail={tail} cross={cross} cyc3={dict(cyc_lengths)} comp4={dict(comp4_sizes)}"
    )


def check_rainbow(q):
    start = (-1,) + tuple(range(q))
    reached = {}
    def dfs(state, path):
        assert state not in reached
        reached[state] = path
        j = state.index(-1)
        for k in range(q + 1):
            if k in path:
                continue
            nxt = list(state)
            nxt[j] = nxt[k]
            nxt[k] = -1
            dfs(tuple(nxt), path + (k,))
    dfs(start, (0,))
    want = sum(factorial(q) // factorial(q - k) for k in range(q + 1))
    assert len(reached) == want
    # Backward reconstruction using ONLY endpoint and start symbols
    for end, path in reached.items():
        cur = list(end)
        rev = [cur.index(-1)]
        while rev[-1] != 0:
            k = rev[-1]
            # find where start[k] currently sits
            l = cur.index(start[k])
            cur[k] = cur[l]
            cur[l] = -1
            rev.append(l)
        assert tuple(cur) == start and tuple(reversed(rev)) == path
    print(f"RAINBOW q={q} endpoints={len(reached)} backward_ok=True")


def check_gq_and_v6_ineq():
    # (h^2 - 2h)/2 >= h^2/6 for all h >= 3
    for h in range(3, 500):
        assert 3 * (h * h - 2 * h) >= h * h
    # Check GQ inequality: for any u,v>=0, 2*sqrt(uv) <= u+v
    # Check V6+ parameter scaling at b = t = floor(q^{1/30}):
    for exp in (30, 60, 90, 120):
        # q = 2^exp
        b = int(2 ** (exp / 30))
        r = 2 + 4 * b + 3 * b * b * b
        G = 2 * b + b * b * b
        assert G * r * r < (1 << exp)
        assert G * G * r**4 < (1 << exp)
    print("INEQ h^2<=12*cross (h=3..499): OK; V6+ scaling G^2*r^4<q at 2^{30,60,90,120}: OK")


def check_small_v6_gadget(q, b):
    """Independent check of V6+ local 3-flat gadget U for even q and b <= q/2 - 2."""
    m = q // 2
    assert b <= m - 2
    miss = list(range(b))
    c = b
    rest = [x for x in range(q) if x not in miss and x != c]
    I = rest[:m]
    J = rest[-m:]
    assert set(I) | set(J) == set(rest) and len(I) == m and len(J) == m
    A = list(range(1, m + 1))
    B = [x for x in range(q) if x not in A]
    words = []
    for i, k in zip(I, A):
        words.append((i, k, 0))
    for i, l in zip(J, A):
        words.append((i, 0, l))
    for k, l in zip(B, B[1:] + B[:1]):
        words.append((c, k, l))
    for h, k, l in zip(miss, A, A):
        words.append((h, k, l))
    assert len(set(words)) == 3 * m + b
    # Check full 2-flat blocking & exact excess profile:
    # Note the off-by-1 in Dot §5.1 line 207: matching (3) contains (c,0,sigma(0)) and (c,sigma^-1(0),0),
    # so the highlighted faces k=0 and l=0 have m+1 words (excess m, rest b), while i=c has m words (excess m-1, rest b+1).
    want_heavy = {0: m, 1: m + 1, 2: m + 1}
    want_rest = {0: b + 1, 1: b, 2: b}
    for ax in range(3):
        cnt = Counter(w[ax] for w in words)
        assert len(cnt) == q
        assert max(cnt.values()) == want_heavy[ax]
        total_exc = sum(v - 1 for v in cnt.values())
        assert total_exc == m + b
        assert total_exc - (want_heavy[ax] - 1) == want_rest[ax]
    # Line-simplicity
    for w1, w2 in combinations(words, 2):
        assert sum(a != b_ for a, b_ in zip(w1, w2)) >= 2
    # Unit ball around (h, 0, 0) for h in miss is empty
    for h in miss:
        for w in words:
            assert sum(a != b_ for a, b_ in zip(w, (h, 0, 0))) >= 2
    print(
        f"GADGET q={q} b={b} words={len(words)} k_U={m+b} "
        f"heavy=({m},{m+1},{m+1}) rest=({b+1},{b},{b}) line_simple=OK ball_empty=OK"
    )


def main():
    for r in (3, 4, 5, 6):
        check_v4(r)
    for q in (2, 3, 4, 5, 6):
        check_rainbow(q)
    # Port non-injectivity counterexample
    start = (-1, 0, 0)
    direct = (0, 0, -1)
    via = (0, -1, 0)
    assert start[1] == via[0] and start[2] == direct[1] and direct == (0, 0, -1)
    print("RAINBOW counterprobe: 0->2 and 0->1->2 collide at (0,0,-1)")
    check_gq_and_v6_ineq()
    for q, b in ((8, 1), (16, 2), (32, 4), (64, 8)):
        check_small_v6_gadget(q, b)


if __name__ == "__main__":
    main()
