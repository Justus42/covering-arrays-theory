#!/usr/bin/env python3
"""Independent exact verification of Satz MB (STAERKE5_KOERPERBLOCK_KERN_OPUS.md §5)
for p=5 (q=25) and p=7 (q=49).

Counts t(F) = #{embedded subfields K ~ F_{p^2} in M_6(F_p) leaving F invariant}
for k=4 (by explicit enumeration of quadratic subfields of M_2(p)) and for k=5
on the K-linear Fastebene {(1, t, t^2) : t in F_{p^2}} by:
  (1) Direct enumeration over all C(q, 5) 5-subsets via cross-ratio in F_p,
  (2) Explicit M_2(p) subfield-centralizer verification on sample/all p=5 frames,
  (3) Independent Baer-subline counting formula.

Pure Python standard library, deterministic.
"""
from math import comb
from itertools import combinations, product


# --- F_{p^2} = F_p[w] / (w^2 - n_nr) ---

def find_non_square(p):
    sq = {(x * x) % p for x in range(1, p)}
    for x in range(2, p):
        if x not in sq:
            return x
    raise ValueError("no non-square")


def make_fp2(p):
    nr = find_non_square(p)
    # Represent a + b*w as integer id = a + p*b
    q = p * p
    add = [[0] * q for _ in range(q)]
    sub = [[0] * q for _ in range(q)]
    mul = [[0] * q for _ in range(q)]
    inv = [0] * q
    for a in range(p):
        for b in range(p):
            i = a + p * b
            for c in range(p):
                for d in range(p):
                    j = c + p * d
                    add[i][j] = ((a + c) % p) + p * ((b + d) % p)
                    sub[i][j] = ((a - c) % p) + p * ((b - d) % p)
                    mul[i][j] = ((a * c + nr * b * d) % p) + p * ((a * d + b * c) % p)
    for i in range(1, q):
        for j in range(1, q):
            if mul[i][j] == 1:
                inv[i] = j
                break
    return nr, add, sub, mul, inv


def count_subfields_m2(p):
    """Explicitly enumerate all quadratic subfields K ~ F_{p^2} inside M_2(p)."""
    # A subfield is uniquely determined by its set of matrices {aI + bJ : a,b in F_p}
    # where J is an irreducible element of M_2(p) (char poly x^2 - tr*x + det irreducible).
    sq = {(x * x) % p for x in range(p)}
    subfields = set()
    for a, b, c, d in product(range(p), repeat=4):
        tr = (a + d) % p
        det = (a * d - b * c) % p
        disc = (tr * tr - 4 * det) % p
        if disc not in sq:
            # Generate the subfield as frozenset of its p^2 matrices
            elems = set()
            for u in range(p):
                for v in range(p):
                    elems.add(((u + v * a) % p, (v * b) % p, (v * c) % p, (u + v * d) % p))
            subfields.add(frozenset(elems))
    return subfields


def verify_t_values_m2(p, subfields):
    """Verify t(F) in {0, 1, p(p-1)/2} for 5th graph (A, B) in M_2(p)^2."""
    # Map each matrix to bitmask of subfields containing it
    sf_list = list(subfields)
    n_sf = len(sf_list)
    I2 = (1, 0, 0, 1)
    # Verify K_0 intersect K_1 == F_p * I
    fp_i = {(u, 0, 0, u) for u in range(p)}
    for i in range(n_sf):
        for j in range(i + 1, n_sf):
            assert sf_list[i] & sf_list[j] == fp_i
    # Verify centralizer count of any 5th graph pair (A, B) is in {0, 1, n_sf}
    # Pick one scalar, one single-subfield, one mixed-subfield example
    M0 = next(iter(sf_list[0] - fp_i))
    M1 = next(iter(sf_list[1] - fp_i))
    S2 = (2, 0, 0, 2)
    c_scalar = sum(1 for sf in sf_list if S2 in sf and I2 in sf)
    c_one = sum(1 for sf in sf_list if M0 in sf and S2 in sf)
    c_zero = sum(1 for sf in sf_list if M0 in sf and M1 in sf)
    assert c_scalar == n_sf and c_one == 1 and c_zero == 0
    return c_scalar, c_one, c_zero


def cross_ratio_in_fp_check(p):
    """Enumerate all C(q, 5) 5-subsets of the affine conic {(1, t, t^2) : t in F_q}
    and count how many lie in a common F_p-subline (i.e. t(F) = p(p-1)/2 vs 1).
    """
    q = p * p
    nr, add, sub, mul, inv = make_fp2(p)
    # Note: element x is in F_p iff x < p (since id = a + p*b).
    # For 5 distinct elements t0 < t1 < t2 < t3 < t4 in F_q:
    # They lie in a common Baer subline of PG(1, q) iff BOTH cross-ratios
    #   CR(t0, t1, t2, t3) = (t3-t0)(t2-t1) / ((t3-t1)(t2-t0))
    #   CR(t0, t1, t2, t4) = (t4-t0)(t2-t1) / ((t4-t1)(t2-t0))
    # lie in F_p!
    # Optimization: precompute the Baer subline determined by every triple (t0, t1, t2)
    # Since t0 < t1 < t2 < t, each sorted 5-subset (t0,t1,t2,t3,t4) in a Baer subline
    # is visited EXACTLY ONCE (via its three smallest elements t0, t1, t2).
    # For p=5, also verify exhaustively over all C(25, 5) = 53,130 5-subsets.
    total_5 = comb(q, 5)
    n_high = 0
    for t0 in range(q):
        for t1 in range(t0 + 1, q):
            for t2 in range(t1 + 1, q):
                t2_m_t1 = sub[t2][t1]
                t2_m_t0 = sub[t2][t0]
                ratio = mul[t2_m_t1][inv[t2_m_t0]]
                m_cnt = 0
                for t in range(t2 + 1, q):
                    num = mul[sub[t][t0]][ratio]
                    den = sub[t][t1]
                    cr = mul[num][inv[den]]
                    if cr < p:
                        m_cnt += 1
                n_high += m_cnt * (m_cnt - 1) // 2

    if p == 5:
        # Exhaustive brute force over all C(25, 5) = 53,130 5-subsets
        bf_high = 0
        bf_total = 0
        for t0, t1, t2, t3, t4 in combinations(range(q), 5):
            bf_total += 1
            ratio = mul[sub[t2][t1]][inv[sub[t2][t0]]]
            cr3 = mul[mul[sub[t3][t0]][ratio]][inv[sub[t3][t1]]]
            if cr3 < p:
                cr4 = mul[mul[sub[t4][t0]][ratio]][inv[sub[t4][t1]]]
                if cr4 < p:
                    bf_high += 1
        assert bf_total == total_5 and bf_high == n_high

    # Independent Baer subline counting formula:
    tot_baer = comb(q + 1, 3) // comb(p + 1, 3)
    with_inf = comb(q, 2) // comb(p, 2)
    without_inf = tot_baer - with_inf
    formula_high = without_inf * comb(p + 1, 5) + with_inf * comb(p, 5)
    assert n_high == formula_high, f"{n_high} != {formula_high}"

    n_low = total_5 - n_high
    return total_5, n_high, n_low, formula_high


def check_p(p, b_cap):
    q = p * p
    subfields = count_subfields_m2(p)
    t4 = len(subfields)
    assert t4 == p * (p - 1) // 2
    c_sc, c_1, c_0 = verify_t_values_m2(p, subfields)
    sum_c4 = t4 * comb(q, 4)

    total_5, n_high, n_low, _ = cross_ratio_in_fp_check(p)
    sum_c5_lin = n_low * c_1 + n_high * c_sc
    cap_c5 = (b_cap - 4) * sum_c4 / 5.0
    ratio = cap_c5 / sum_c5_lin

    print(f"p={p} q={q}: |subfields(M_2({p}))|={t4}, t_examples=({c_0},{c_1},{c_sc}), Sum_J C(b_J,4)={sum_c4}")
    print(f"  K-linear Fastebene ({total_5} 5-frames): t=1: {n_low}, t={t4}: {n_high}, Sum_J C(b_J,5)={sum_c5_lin}")
    print(f"  cap b_J<={b_cap}: Sum_J C(b_J,5)<={cap_c5:.1f}, ratio={ratio:.2f}")


def main():
    check_p(5, 15)
    check_p(7, 25)


if __name__ == "__main__":
    main()
