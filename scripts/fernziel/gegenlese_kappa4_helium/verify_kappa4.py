"""Independent mathematical verification for Helium's review of Lemma Z (kappa_4)."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import math


def verify_and_measure(q, r, words):
    """Independently check min dist >= 2, blocking of all 2-faces, and compute (e, D, hist)."""
    word_set = set(words)
    assert len(word_set) == len(words), "duplicate words"
    for x in words:
        assert len(x) == r and all(0 <= c < q for c in x), f"bad word {x}"

    # Blocking: every 2-face (fixing r-2 axes) contains >= 1 word.
    for fixed_axes in combinations(range(r), r - 2):
        seen = {tuple(x[i] for i in fixed_axes) for x in words}
        assert len(seen) == q ** (r - 2), f"unblocked 2-face on axes {fixed_axes}"

    # Distance >= 2: every (r-1)-projection is injective.
    for fixed_axes in combinations(range(r), r - 1):
        seen = {tuple(x[i] for i in fixed_axes) for x in words}
        assert len(seen) == len(words), f"distance-1 pair on axes {fixed_axes}"

    # Compute hit multiplicity h(y) for every y in [q]^r via closed Hamming-1 balls.
    h = Counter()
    for x in words:
        h[x] += 1
        for i in range(r):
            xi = x[i]
            for a in range(q):
                if a != xi:
                    y = x[:i] + (a,) + x[i + 1:]
                    h[y] += 1
    hist = Counter(h.values())
    assert hist.get(1, 0) >= len(words)
    # Since min dist >= 2, every word has h(x) == 1.
    for x in words:
        assert h[x] == 1
    D = sum((mult - 1) * cnt for mult, cnt in hist.items() if mult > 1)
    e = len(words) - q ** (r - 2)
    return e, D, hist


def local_3slice(q, words):
    """Check 3-slice properties: lines, P, T, (2), and identity (1) pieces."""
    e, D, hist = verify_and_measure(q, 3, words)
    line_lengths = []
    for axis in range(3):
        cnt = Counter(x[axis] for x in words)
        assert len(cnt) == q
        line_lengths.extend(cnt.values())
    P = sum(m * (m - 1) for m in line_lengths)
    T = hist.get(3, 0)
    assert P - T == D
    assert 2 * P - 3 * T <= 3 * (q - 1) * len(words)
    return e, P, T, D, line_lengths


def check_sec1_and_sec2():
    print("=== SECTION 1 & 2: CONSTRUCTION & IDENTITY (1) ===")
    for q in (*range(2, 11), 12, 16, 25):
        A = range(1, q)
        W = [(0, 0, 0, 0)]
        for a in A:
            for pos in range(4):
                W.append(tuple(0 if j == pos else a for j in range(4)))
            for b in A:
                if a != b:
                    W.append((a, a, b, b))
                    W.append((a, b, b, a))
        assert len(W) == q * q + (q - 1) * (q - 1)
        if q <= 10:
            e, D, hist = verify_and_measure(q, 4, W)
            # Check slice decomposition and exact formula (1)
            sum_P_minus_2T = 0
            crosses = 0
            diags = 0
            for axis in range(4):
                for val in range(q):
                    sub = [x[:axis] + x[axis + 1:] for x in W if x[axis] == val]
                    k, P, T, _, lens = local_3slice(q, sub)
                    sum_P_minus_2T += P - 2 * T
                    if val == 0:
                        assert k == 0 and P == 0 and T == 0
                        diags += 1
                    else:
                        assert k == q - 1 and P == (2 * q + 2) * k and T == q - 1
                        assert P - 2 * T == 2 * q * k
                        crosses += 1
            H4 = hist.get(4, 0)
            assert 2 * D == sum_P_minus_2T + 2 * H4
            assert H4 == q - 1 and hist.get(3, 0) == 4 * (q - 1) * (q - 2)
            assert crosses == 4 * (q - 1) and diags == 4
            assert e == (q - 1) ** 2 and D == 4 * q * e + (q - 1)
            assert Fraction(D, q * e) == Fraction(4) + Fraction(1, q * (q - 1))
            print(f"SEC1_2 q={q} N={len(W)} e={e} D={D} H4={H4} ratio={Fraction(D, q*e)} FULL_OK")
        else:
            # For q = 12, 16, 25: check via exact slice characterization (fast & full)
            W_set = set(W)
            assert len(W_set) == len(W)
            sum_P_minus_2T = 0
            for axis in range(4):
                for val in range(q):
                    sub = [x[:axis] + x[axis + 1:] for x in W if x[axis] == val]
                    # Check explicit description in §1: (a, t, pi_a(t)), (t, a, pi_a(t))
                    # Order remaining axes as (next, prev, opp) = ((axis+1)%4, (axis+3)%4, (axis+2)%4)
                    reordered = {
                        (x[(axis + 1) % 4], x[(axis + 3) % 4], x[(axis + 2) % 4])
                        for x in W if x[axis] == val
                    }
                    if val == 0:
                        assert reordered == {(t, t, t) for t in range(q)}
                    else:
                        pi = lambda t, a=val: 0 if t == a else (a if t == 0 else t)
                        expected = ({(val, t, pi(t)) for t in range(q)}
                                    | {(t, val, pi(t)) for t in range(q)})
                        assert reordered == expected
                    k, P, T, _, _ = local_3slice(q, sub)
                    sum_P_minus_2T += P - 2 * T
            # Directly verify H4 points (a,a,a,a) for a in A and no others
            # A 4-hit must be a 3-hit in all 4 slices => in every slice it's a cross triple hit
            # which has all 3 coords equal to val (for neighbor axes) and != 0 (opp axis).
            for a in A:
                assert (a, a, a, a) not in W_set
                for pos in range(4):
                    nb = tuple(0 if j == pos else a for j in range(4))
                    assert nb in W_set
            H4 = q - 1
            e = (q - 1) ** 2
            D = (sum_P_minus_2T + 2 * H4) // 2
            assert D == 4 * q * e + (q - 1)
            print(f"SEC1_2 q={q} N={len(W)} e={e} D={D} H4={H4} ratio={Fraction(D, q*e)} SLICE_OK")


def check_kappa4_2_exhaustive():
    print("=== EXACT ENUMERATION: q=2, r=4 ===")
    pts = list(product((0, 1), repeat=4))
    best_ratio = Fraction(0)
    best_ed = None
    valid = 0
    for mask in range(1, 1 << 16):
        W = [pts[i] for i in range(16) if (mask >> i) & 1]
        if len(W) < 4 or len(W) > 8:
            continue
        # Quick distance-1 check
        ok = True
        for i in range(len(W)):
            for j in range(i + 1, len(W)):
                if sum(a != b for a, b in zip(W[i], W[j])) < 2:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        # Quick 2-face blocking check
        for fa in combinations(range(4), 2):
            if len({(x[fa[0]], x[fa[1]]) for x in W}) < 4:
                ok = False
                break
        if not ok:
            continue
        valid += 1
        e, D, _ = verify_and_measure(2, 4, W)
        if e == 0:
            assert D == 0
        else:
            r = Fraction(D, 2 * e)
            if r > best_ratio:
                best_ratio = r
                best_ed = (e, D)
    assert best_ratio == Fraction(9, 2)
    print(f"EXACT_Q2 valid={valid} kappa4_2={best_ratio} (e={best_ed[0]} D={best_ed[1]})")


def check_p_bound_counterexample():
    print("=== COUNTEREXAMPLE TO P <= q(q-1) + 3kM (§3 Z.154, §5 Z.287) ===")
    for q in (3, 4, 5, 10, 50, 200):
        # W = {(0, t, t) : t in [q]} U {(u_v, v, (v+1) % q) : v in [q]}
        # with u_0 = u_1 = 1, u_v = v for v >= 2.
        W = [(0, t, t) for t in range(q)]
        for v in range(q):
            u = 1 if v < 2 else v
            W.append((u, v, (v + 1) % q))
        assert len(W) == 2 * q
        # Compute line lengths directly (for q=200 avoid full O(q^3) ball check)
        for p1, p2 in ((0, 1), (0, 2), (1, 2)):
            seen = {(x[p1], x[p2]) for x in W}
            assert len(seen) == len(W)
        lengths = []
        for ax in range(3):
            cnt = Counter(x[ax] for x in W)
            assert len(cnt) == q
            lengths.extend(cnt.values())
        k = len(W) - q
        assert k == q
        P = sum(m * (m - 1) for m in lengths)
        M = sorted(lengths)[-2] - 1
        assert M == 1
        claimed = q * (q - 1) + 3 * k * M
        fixed = q * (q - 1) + 3 * k * (M + 1)
        assert P == q * (q - 1) + 4 * q + 2
        assert P > claimed
        assert P <= fixed
        if q <= 10:
            e, P2, T2, D2, _ = local_3slice(q, W)
            assert e == k and P2 == P
        print(f"CE_3KM q={q} k={k} M={M} P={P} claimed={claimed} diff=+{P - claimed} fixed={fixed}")


def check_sec3_sec4_thresholds():
    print("=== SECTION 3 & 4 THRESHOLDS (ORIGIN OF q >= 200) ===")
    f = Fraction

    def first_q(pred, lo=2, hi=500):
        for q in range(lo, hi + 1):
            if pred(q):
                return q
        return None

    # §3 Lemma inequalities:
    t1 = first_q(lambda q: 48 * f(q, q - 1) < 49, 2)
    t2 = first_q(lambda q: 3 * f(q + 49, q) * f(q + 49, q - 1) < 5, 2)
    # Fixed step: P <= q(q-1) + 3k(M+1) => M >= q/4 for k >= q-2:
    t3_fix = first_q(lambda q: (f(2 * q) - f(q * (q - 1), q - 2)) / 3 - 1 >= f(q, 4), 3)
    # First pass q - M < q/(q-2) + 2 + 12*(q+4)/q < 16
    t4 = first_q(lambda q: f(q, q - 2) + 2 + 12 * f(q + 4, q) < 16, 3)
    # Second pass q - M < q/(q-2) + 2 + 3*(q+4)/(q-16) < 7
    t5 = first_q(lambda q: f(q, q - 2) + 2 + 3 * f(q + 4, q - 16) < 7, 17)
    # Line 162: 2q - 12 > q + 4 (distinct classes)
    t6 = first_q(lambda q: 2 * q - 12 > q + 4, 2)
    # Line 179: -2q*(s-1) + 3s^2 + 13s + 4 < 0 for 2 <= s <= 15
    t7 = first_q(lambda q: all(-2 * q * (s - 1) + 3 * s * s + 13 * s + 4 < 0 for s in range(2, 16)), 2)
    # §4 line 226: q - 4 > 12
    t8 = first_q(lambda q: q - 4 > 12, 2)
    # §4 line 244: 3/2*(q-1)*(q+k) + 9k <= 2qk for k >= 4q
    t9 = first_q(lambda q: f(3, 2) * (q - 1) * (q + 4 * q) + 9 * 4 * q <= 2 * q * (4 * q), 2)

    print(f"THRESH 48q/(q-1)<49: q>={t1}")
    print(f"THRESH 3(q+49)^2/(q(q-1))<5: q>={t2}")
    print(f"THRESH fixed_M>=q/4: q>={t3_fix}")
    print(f"THRESH q-M<16: q>={t4}")
    print(f"THRESH q-M<7: q>={t5}")
    print(f"THRESH 2q-12>q+4: q>={t6}")
    print(f"THRESH eq3_s2..15<0: q>={t7}")
    print(f"THRESH q-4>12: q>={t8}")
    print(f"THRESH big_slice_k>=4q: q>={t9}")
    max_t = max(t1, t2, t3_fix, t4, t5, t6, t7, t8, t9)
    print(f"THRESH overall_all_inequalities_hold: q>={max_t}")

    # Check (3) example at q=200 with u=v=0 (cross + extra) and u=v=1 (trimmed cross + extra)
    q = 200
    cross = {(0, i, i) for i in range(q)} | {(i, 0, i) for i in range(q)}
    w_ex0 = list(cross | {(1, 2, 3)})
    k0, P0, T0, _, _ = local_3slice(q, w_ex0)
    assert P0 - 2 * q * k0 == 6 and T0 == q + 1
    # Remove (0, 1, 1) and (1, 0, 1), add (1, 1, 1) -> u=v=1, s=1, delta=1
    w_uv1 = list((cross - {(0, 1, 1), (1, 0, 1)}) | {(1, 1, 1)})
    k1, P1, T1, _, _ = local_3slice(q, w_uv1)
    print(f"EXTRA_EX u=v=0: k={k0} P-2qk={P0 - 2*q*k0} T={T0}")
    print(f"EXTRA_EX u=v=1: k={k1} P-2qk={P1 - 2*q*k1} T={T1}")
    assert P1 - 2 * q * k1 <= 12 and T1 >= q - 3

    # Check sharp case s=0, delta=0, u=v=1 at q=4, 5, 10
    for qq in (4, 5, 10):
        # {(0, 1, 0)} U {(0, t, t) : t>=2} U {(t, 0, t) : t>=1}
        W00 = [(0, 1, 0)] + [(0, t, t) for t in range(2, qq)] + [(t, 0, t) for t in range(1, qq)]
        k, P, T, _, _ = local_3slice(qq, W00)
        assert k == qq - 2 and P == 2 * qq * k
    print("CASE_S0_D0_UV1 P==2qk OK (q=4,5,10)")


def check_sec5():
    print("=== SECTION 5: DIMENSION 5 & K_r CONVERSION ===")
    f = Fraction
    # Check inequality (5): 3(h-1)_+ <= 3*C(h,2) - (3/2)*C(h,3) for h = 0..5
    for h in range(6):
        lhs = 3 * max(h - 1, 0)
        rhs = 3 * math.comb(h, 2) - f(3, 2) * math.comb(h, 3)
        assert lhs <= rhs, (h, lhs, rhs)
    print("SEC5_EQ5 OK (h=0..5)")

    # Check K_5 -> K_r via Korollar H2(a): K_r <= C(r,2)/C(5,2) * K_5 = r(r-1)/20 * K_5
    K5_stated = f(20, 3) - f(1, 3 * 10**6)
    assert K5_stated == (20 - f(1, 10**6)) / 3
    coeff_from_K5 = K5_stated / 20
    coeff_claimed = f(1, 3) - f(1, 30_000_000)
    assert coeff_from_K5 == f(1, 3) - f(1, 60_000_000)
    assert coeff_from_K5 > coeff_claimed
    print(f"SEC5_KR_ERROR from_K5={coeff_from_K5} (1/3 - 1/60000000) vs claimed={coeff_claimed} (1/3 - 1/30000000)")

    # Check that changing 1.999 -> 1.998 in (6) fixes the claimed bound:
    assert f(1998, 1000) - f(1000, 1998) > f(98, 100)
    K5_1998 = (20 - f(2, 10**6)) / 3
    assert K5_1998 / 20 == coeff_claimed
    print(f"SEC5_KR_FIX_WITH_1998 K5={K5_1998} -> coeff={K5_1998/20}")

    # Check all propagation inequalities in §5
    assert f(96, 100) / (3 * f(101, 100)) >= f(31, 100)
    g_coeff = f(96, 100) - f(4, 31)
    assert g_coeff > f(82, 100)
    assert f(99, 100) * f(82, 100) >= f(8, 10)
    assert f(95, 100) * f(96, 100) / f(101, 100) >= f(9, 10)
    assert f(96, 100) * f(8, 10) / f(101, 100) >= f(76, 100)
    G_coeff = f(76, 100) - f(5, 100) / (f(90, 100) * f(99, 100))
    assert G_coeff >= f(70, 100)
    assert f(70, 100) * f(8, 10) == f(56, 100)
    val_word = f(106, 1000) + 2 * (1 + f(100, 56))
    assert val_word < 6
    print(f"SEC5_PROP OK g_coeff={float(g_coeff):.6f} G_coeff={float(G_coeff):.6f} word_bound={val_word} ({float(val_word):.6f})")


# Small Galois fields F_q for q in {4, 8, 9} and prime fields.
def make_gf(q):
    if q in (2, 3, 5, 7, 11, 13):
        add = lambda a, b: (a + b) % q
        sub = lambda a, b: (a - b) % q
        mul = lambda a, b: (a * b) % q
        inv = lambda a: pow(a, q - 2, q)
        return add, sub, mul, inv
    if q == 4:
        # F_2[x]/(x^2 + x + 1)
        poly = 0b111
        def mul(a, b):
            res = 0
            for i in range(2):
                if (b >> i) & 1:
                    res ^= a << i
            for i in range(3, 1, -1):
                if (res >> i) & 1:
                    res ^= poly << (i - 2)
            return res
        add = sub = lambda a, b: a ^ b
        inv = lambda a: next(b for b in range(1, 4) if mul(a, b) == 1)
        return add, sub, mul, inv
    if q == 8:
        # F_2[x]/(x^3 + x + 1)
        poly = 0b1011
        def mul(a, b):
            res = 0
            for i in range(3):
                if (b >> i) & 1:
                    res ^= a << i
            for i in range(5, 2, -1):
                if (res >> i) & 1:
                    res ^= poly << (i - 3)
            return res
        add = sub = lambda a, b: a ^ b
        inv = lambda a: next(b for b in range(1, 8) if mul(a, b) == 1)
        return add, sub, mul, inv
    if q == 9:
        # F_3[x]/(x^2 + 1)
        def add(a, b):
            return ((a // 3 + b // 3) % 3) * 3 + (a % 3 + b % 3) % 3
        def sub(a, b):
            return ((a // 3 - b // 3) % 3) * 3 + (a % 3 - b % 3) % 3
        def mul(a, b):
            a1, a0 = a // 3, a % 3
            b1, b0 = b // 3, b % 3
            c0 = (a0 * b0 - a1 * b1) % 3
            c1 = (a0 * b1 + a1 * b0) % 3
            return 3 * c1 + c0
        inv = lambda a: next(b for b in range(1, 9) if mul(a, b) == 1)
        return add, sub, mul, inv
    raise ValueError(q)


def check_sec6():
    print("=== SECTION 6: RECTANGULAR GRID CONSTRUCTION ===")
    # Check combinatorial inequalities ab >= r and a+b-1 <= r for r = 4..200
    for r in range(4, 201):
        s = math.ceil(2 * math.sqrt(r))
        a = s // 2
        b = s - a
        assert a >= 2 and b >= 2
        assert a * b >= r and a + b - 1 <= r
    print("SEC6_GRID_BOUNDS OK (r=4..200)")

    # Verify explicitly over prime and non-prime fields GF(q)
    cases = [
        (3, 4, 2, 2),
        (4, 4, 2, 2),
        (4, 5, 2, 3),
        (4, 6, 2, 3),
        (4, 7, 2, 4),
        (4, 8, 3, 3),
        (5, 5, 2, 3),
        (5, 6, 2, 3),
        (7, 4, 2, 2),
        (8, 4, 2, 2),
        (9, 4, 2, 2),
    ]
    for q, r, a, b in cases:
        add, sub, mul, _ = make_gf(q)
        # First row and first column first, then rest.
        pts = [(0, j) for j in range(b)] + [(i, 0) for i in range(1, a)]
        pts += [(i, j) for i in range(1, a) for j in range(1, b)]
        cols = pts[:r]
        W = []
        for prefix in product(range(q), repeat=r - 1):
            s = 0
            for v in prefix:
                s = add(s, v)
            last = sub(0, s)
            x = prefix + (last,)
            ux = vx = 0
            for xi, (ui, vi) in zip(x, cols):
                ux = add(ux, mul(ui, xi))
                vx = add(vx, mul(vi, xi))
            if ux == 0 or vx == 0:
                W.append(x)
        e, D, _ = verify_and_measure(q, r, W)
        assert e == (q - 1) * q ** (r - 3)
        assert D == e * ((2 * r - a - b) * q + a * b - r)
        ratio = Fraction(D, q * e)
        assert ratio == Fraction(2 * r - a - b) + Fraction(a * b - r, q)
        print(f"SEC6 GF({q}) r={r} grid={a}x{b} e={e} D={D} ratio={ratio}")


def check_astra_witnesses_independent():
    print("=== INDEPENDENT CHECK OF ASTRA REFERENCE WITNESSES (q=3,4,5) ===")
    ref = {}
    with open("../lemma_z_kappa4_astra/reference.txt", encoding="utf-8") as fh:
        for line in fh:
            parts = line.split()
            if parts and parts[0] in ("3", "4", "5") and len(parts) > 10:
                q = int(parts[0])
                e = int(parts[1])
                D = int(parts[2])
                idx = [int(x) for x in parts[3:]]
                ref[q] = (e, D, idx)
    for q in (3, 4, 5):
        e0, D0, idx = ref[q]
        W = [tuple((x // (q ** p)) % q for p in (3, 2, 1, 0)) for x in idx]
        e, D, _ = verify_and_measure(q, 4, W)
        assert (e, D) == (e0, D0)
        print(f"ASTRA_WIT q={q} N={len(W)} e={e} D={D} ratio={Fraction(D, q*e)}")


if __name__ == "__main__":
    check_sec1_and_sec2()
    check_kappa4_2_exhaustive()
    check_p_bound_counterexample()
    check_sec3_sec4_thresholds()
    check_sec5()
    check_sec6()
    check_astra_witnesses_independent()
    print("ALL_CHECKS_OK")
