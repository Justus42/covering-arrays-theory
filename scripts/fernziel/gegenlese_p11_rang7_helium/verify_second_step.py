#!/usr/bin/env python3
"""Independent exact-Q verification of a sample (3 of 19) of Astra's §3
second-step rank-7 spaces over U_odd(3), including e=0 and e=14907 (two of
Opus's undecided |P|=5760 lines).

Uses integer-packed vectors for fast exact pair enumeration, and exact
rational arithmetic (fractions.Fraction) for all span/independence proofs.
Standard library only.
"""

from fractions import Fraction
import itertools
import time

P = 11
DIRS = [(i, j) for i in range(P) for j in range(i)]
ONES = sum(1 << (5 * i) for i in range(P))
HIGH = ONES << 4


def pack(v):
    r = 0
    for i, x in enumerate(v):
        r |= x << (5 * i)
    return r


def unpack(x):
    return tuple((x >> (5 * i)) & 31 for i in range(P))


def vadd(x, y):
    s = x + y
    c = ((s + 5 * ONES) & HIGH) >> 4
    return s - 11 * c


def vsub(x, y):
    # w_i + 11 - x_i is in 1..21; subtract 11 where bit 4 is set? Simpler:
    # add 11*ONES - y (each digit 1..11), then reduce >= 11 via HIGH.
    return vadd(x, 11 * ONES - y)


def vmul(x, t):
    r = 0
    cur = x
    while t:
        if t & 1:
            r = vadd(r, cur)
        cur = vadd(cur, cur)
        t >>= 1
    return r


def dot_mod(u, v):
    return sum(a * b for a, b in zip(u, v)) % P


def perm_col_mask_int(x, y):
    xd = [(x >> (5 * i)) & 31 for i in range(P)]
    yd = [(y >> (5 * i)) & 31 for i in range(P)]
    mask = 0
    row_base = 0
    for i, j in DIRS:
        v = (xd[i] - xd[j] - yd[i] + yd[j]) % P
        d = v if v <= P - v else P - v
        mask |= 1 << (row_base + d)
        row_base += 6
    return mask


def col_not_in_span_int(other_cols_bits, target_col_bits, verify_Q=True):
    """Fast check over F_1000003 first; if it reports outside-span, verify
    EXACTLY over Q using Fraction (zero false positives possible!)."""
    # Actually, for exactness: if a column is outside span over F_p (for ANY prime p),
    # is it outside span over Q?
    # Careful: ONLY if we check rank_Q(others) == rank_{F_p}(others) — OR just check directly
    # with Fraction! Since other_cols has <= 200 sparse columns (55 ones), let's just do
    # sparse integer elimination (exact over Z/Q, no Fraction overhead!).
    # Maintain pivot_row -> (list_of_nonzero_items as dict(r -> int), already reduced by gcd).
    # Actually, sparse Fraction with mod-1000003 pre-filter is guaranteed sound IF we only
    # trust True when Fraction confirms True!
    PRIME = 1000003

    def try_mod(cols, tgt):
        basis = {}
        for mask in cols:
            vec = {}
            x = mask
            while x:
                lsb = x & -x
                vec[lsb.bit_length() - 1] = 1
                x ^= lsb
            while vec:
                p = min(vec)
                if p not in basis:
                    inv = pow(vec[p], PRIME - 2, PRIME)
                    basis[p] = {r: (v * inv) % PRIME for r, v in vec.items()}
                    break
                f = vec[p]
                for r, val in basis[p].items():
                    nv = (vec.get(r, 0) - f * val) % PRIME
                    if nv:
                        vec[r] = nv
                    else:
                        vec.pop(r, None)
        vec = {}
        x = tgt
        while x:
            lsb = x & -x
            vec[lsb.bit_length() - 1] = 1
            x ^= lsb
        while vec:
            p = min(vec)
            if p not in basis:
                return True
            f = vec[p]
            for r, val in basis[p].items():
                nv = (vec.get(r, 0) - f * val) % PRIME
                if nv:
                    vec[r] = nv
                else:
                    vec.pop(r, None)
        return False

    if not try_mod(other_cols_bits, target_col_bits):
        return False
    if not verify_Q:
        return True

    # Exact verification over Q using Fraction (when mod-PRIME says independent)
    # Note: if tgt is outside span_Q(others), it MUST be outside span_Q!
    basis = {}
    for mask in other_cols_bits:
        vec = {}
        x = mask
        while x:
            lsb = x & -x
            vec[lsb.bit_length() - 1] = Fraction(1)
            x ^= lsb
        while vec:
            p = min(vec)
            if p not in basis:
                inv = Fraction(1) / vec[p]
                basis[p] = {r: v * inv for r, v in vec.items()}
                break
            f = vec[p]
            for r, val in basis[p].items():
                nv = vec.get(r, Fraction(0)) - f * val
                if nv:
                    vec[r] = nv
                else:
                    vec.pop(r, None)
    vec = {}
    x = target_col_bits
    while x:
        lsb = x & -x
        vec[lsb.bit_length() - 1] = Fraction(1)
        x ^= lsb
    while vec:
        p = min(vec)
        if p not in basis:
            return True
        f = vec[p]
        for r, val in basis[p].items():
            nv = vec.get(r, Fraction(0)) - f * val
            if nv:
                vec[r] = nv
            else:
                vec.pop(r, None)
    return False


def pairs_for_w(w, u_perms, u_set, a_int):
    """Return (target_tuple, others_list) where target_tuple is (x, y, mask)
    containing a_int."""
    target = None
    others = []
    for x in u_perms:
        y = vsub(w, x)
        if x < y and y in u_set:
            m = perm_col_mask_int(x, y)
            if x == a_int or y == a_int:
                target = (x, y, m)
            else:
                others.append((x, y, m))
    assert target is not None
    return target, others


def reject_pair_exact(u, v, u_perms, u_set):
    ut, vt = unpack(u), unpack(v)
    if dot_mod(ut, vt) == 0:
        return None
    for t in range(1, P):
        w = vadd(u, vmul(v, t))
        target = None
        others = []
        for x in u_perms:
            y = vsub(w, x)
            if x < y and y in u_set:
                if x == u or y == u:
                    target = (x, y)
                else:
                    others.append((x, y))
        if len(others) >= 220:
            continue
        assert target is not None
        tmask = perm_col_mask_int(target[0], target[1])
        omasks = [perm_col_mask_int(x, y) for x, y in others]
        if col_not_in_span_int(omasks, tmask, verify_Q=True):
            return t
    return None


def main():
    t0 = time.time()
    a = tuple(range(P))
    b = (0, 1, 2, 3, 4, 5, 6, 8, 7, 10, 9)
    a_int, b_int = pack(a), pack(b)
    norm_perms = [(0, 1) + q for q in itertools.permutations(range(2, P))]

    # Sample of 3 of Astra's 19 second-step rank-7 spaces:
    # - e=0 (Opus undecided |P|=5760, #9 of Astra's 19)
    # - e=14907 (Opus undecided |P|=5760, #1 of Astra's 19)
    # - #5 of Astra's 19 (h5=1, g7=1)
    sample_spaces = [
        ("e=0 (h4=h5=h6=1, g7=1)", (1, 1, 1, 5, 1, 1, 1, 0, 0, 0, 0), (0, 0, 0, 9, 0, 0, 0, 1, 0, 0, 1)),
        ("e=14907 (h4=1, g5=1)", (0, 0, 1, 9, 1, 0, 0, 0, 0, 0, 0), (0, 1, 0, 9, 0, 1, 0, 0, 0, 0, 0)),
        ("#5 (h5=1, g7=1)", (0, 1, 0, 9, 0, 1, 0, 0, 0, 0, 0), (0, 0, 0, 9, 0, 0, 0, 1, 0, 0, 1)),
    ]

    print("== Independent exact-Q check of 3 of Astra's 19 second-step rank-7 spaces ==", flush=True)
    for label, h, g in sample_spaces:
        assert sum(h) % P == 0 and sum(g) % P == 0
        assert dot_mod(h, a) == 0 and dot_mod(h, b) == 0
        assert dot_mod(g, a) == 0 and dot_mod(g, b) == 0
        for t in range(1, 6):
            assert h[(3 + t) % P] == h[(3 - t) % P]
            assert g[(3 + t) % P] == g[(3 - t) % P]

        inU_norm = [pack(z) for z in norm_perms if dot_mod(h, z) == 0 and dot_mod(g, z) == 0]
        u_perms = []
        for s in range(1, P):
            for z in inU_norm:
                u_perms.append(vmul(z, s))
        u_set = set(u_perms)

        # Direct check for ALL t = 1..10 (including t = 10)
        direct_hits = []
        by_t = {}
        for t in range(1, P):
            w = vadd(a_int, vmul(b_int, t))
            tgt, others = pairs_for_w(w, u_perms, u_set, a_int)
            by_t[t] = (tgt, others)
            if col_not_in_span_int([m for _, _, m in others], tgt[2], verify_Q=True):
                direct_hits.append(t)

        # Second step
        killed = None
        for t in (3, 4, 5, 9, 7, 8, 2, 6, 1):
            tgt, others = by_t[t]
            cnt = [0] * 330
            for m in [tgt[2]] + [m for _, _, m in others]:
                tmp = m
                while tmp:
                    lsb = tmp & -tmp
                    cnt[lsb.bit_length() - 1] += 1
                    tmp ^= lsb

            def overlap_min(item):
                ov = tgt[2] & item[2]
                if ov == 0:
                    return 999
                best = 999
                tmp = ov
                while tmp:
                    lsb = tmp & -tmp
                    best = min(best, cnt[lsb.bit_length() - 1])
                    tmp ^= lsb
                return best

            others_sorted = sorted(others, key=overlap_min)
            kept = [m for _, _, m in others_sorted]
            dropped = []
            for x, y, m in others_sorted:
                reason = None
                for p_label, u, v in (
                    ("(a,x)", a_int, x),
                    ("(a,y)", a_int, y),
                    ("(b,x)", b_int, x),
                    ("(b,y)", b_int, y),
                    ("(x,y)", x, y),
                ):
                    rt = reject_pair_exact(u, v, u_perms, u_set)
                    if rt is not None:
                        reason = (p_label, rt)
                        break
                if reason is not None:
                    kept.remove(m)
                    dropped.append(reason)
                    if col_not_in_span_int(kept, tgt[2], verify_Q=True):
                        killed = (t, len(others) + 1, len(dropped), dropped[-1])
                        break
            if killed is not None:
                break

        assert killed is not None, f"Failed to kill {label}"
        tk, n_orig, n_drop, last_r = killed
        print(
            f"  {label}: |P|={len(inU_norm)}, direct_hits(t=1..10)={direct_hits}, "
            f"second-step KILLED over Q at t={tk} (cols={n_orig}, dropped={n_drop}, last_reason={last_r})",
            flush=True,
        )

    print(f"ALL 3 SECOND-STEP EXACT-Q CHECKS PASSED ({time.time() - t0:.1f}s).", flush=True)


if __name__ == "__main__":
    main()
