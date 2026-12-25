#!/usr/bin/env python3
"""Symmetry-broken SAT solver for Lemma Z (St) open question:
Does there exist a layer S in [4]^4 with |S| = 4^2 + 2 = 18 and M(S) >= 7?

Mathematical basis for symmetry breaking and tighter encoding:
- For any direction I in C(4, 2) (6 directions), each of the 16 fibers F has
  size |F cap S| = 1 + e_F with e_F >= 0 and sum_F e_F = c = 2.
- Inside one fiber F, all words are pairwise at Hamming distance <= 2 (clique).
  Hence F contributes M_F <= floor((1 + e_F)/2) matching edges in direction I.
  For c = 2, the only excess patterns e_F are (2, 0, ..., 0) (gives sum M_F <= 1)
  or (1, 1, 0, ..., 0) (gives sum M_F <= 2).
  In ALL cases: M_I = sum_F M_F <= 2, and if a fiber has size 3 then M_I <= 1.
- Since M(S) = sum_I M_I >= 7 and there are 6 directions with M_I <= 2:
  1. By pigeonhole, at least one direction has M_I = 2.
  2. By coordinate permutation (S_4), let I_0 = {2, 3} have M_{I_0} = 2.
     Then I_0 has EXACTLY two size-2 fibers F_1, F_2, both matched (M_{F_1}=M_{F_2}=1),
     and the remaining 14 fibers have size EXACTLY 1 (so M_F = 0).
  3. By permuting coordinates {0, 1} and symbols independently in coords 0 and 1
     (which preserves I_0 and the layer/matching structure), F_1 = (0, 0) and F_2 is:
       - Case A: (0, 1)  (F_1 and F_2 agree in one of coords 0, 1)
       - Case B: (1, 1)  (F_1 and F_2 differ in both coords 0, 1)
  4. By permuting coordinates {2, 3} and symbols independently in coords 2 and 3,
     the two distinct words in F_1 = (0, 0) are:
       - dist 1: (0, 0, 0, 0) and (0, 0, 0, 1)
       - dist 2: (0, 0, 0, 0) and (0, 0, 1, 1)
  5. Note: swapping coords 2 and 3 and permuting {2, 3} (or {1, 2, 3} in coord 2
     and {2, 3} in coord 3 for dist 1) gives optional further sub-breaking.
- This gives 4 exhaustive, sound cases: (A,1), (A,2), (B,1), (B,2).
  Moreover, since F_1 = (0, 0) has both words matched in I_0, NO other direction I
  can match either word of F_1; same for F_2!
- Global matching bound: M(S) >= 7 <=> sum_{I != I_0} M_I >= 5 (each M_I <= 2).

Also supports sanity-check mode `m=6` (must be SAT) and DRAT proof export.
Usage:
  schicht_q4_c2_m7.py <case> [m_target] [drat_file]
  case in: A1, A2, B1, B2, all, check_m6
"""
import sys
import time
import itertools
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
from functools import lru_cache

q = 4
n = 4
Q = 16
c = 2
WORDS = list(itertools.product(range(q), repeat=n))
W2I = {w: i for i, w in enumerate(WORDS)}
NW = len(WORDS)  # 256
PAIRS = list(itertools.combinations(range(n), 2))
I0 = (2, 3)


def max_matching_size(n_nodes, adj):
    @lru_cache(maxsize=None)
    def dp(mask):
        if mask == 0:
            return 0
        lsb = mask & -mask
        v = lsb.bit_length() - 1
        rest = mask ^ lsb
        best = dp(rest)
        cand = adj[v] & rest
        while cand:
            nb = cand & -cand
            cand ^= nb
            val = 1 + dp(rest ^ nb)
            if val > best:
                best = val
        return best
    return dp((1 << n_nodes) - 1)


def verify_layer(S):
    assert len(S) == Q + c and len(set(S)) == len(S)
    adj = [0] * len(S)
    for I in PAIRS:
        fb = {}
        for k, x in enumerate(S):
            fb.setdefault(tuple(x[j] for j in range(n) if j not in I), []).append(k)
        if len(fb) != Q:
            return False, -1
        for lst in fb.values():
            for a, b in itertools.combinations(lst, 2):
                adj[a] |= 1 << b
                adj[b] |= 1 << a
    M = max_matching_size(len(S), tuple(adj))
    return True, M


def build_cnf(case, mt=7, use_extra_sym=False, sub_f2=None):
    """Build CNF for case in {A1, A2, B1, B2} with M(S) >= mt.
    Returns (pool, X_fn, clauses, meta).
    """
    assert case in ('A1', 'A2', 'B1', 'B2')
    f1 = (0, 0)
    f2 = (0, 1) if case[0] == 'A' else (1, 1)
    w1a = (0, 0, 0, 0)
    w1b = (0, 0, 0, 1) if case[1] == '1' else (0, 0, 1, 1)

    pool = IDPool(start_from=NW + 1)
    cl = []
    X = lambda i: i + 1

    # Fix F_1 = (0, 0) to contain exactly w1a, w1b
    f1_words = [W2I[(0, 0, a, b)] for a in range(q) for b in range(q)]
    for wi in f1_words:
        if wi in (W2I[w1a], W2I[w1b]):
            cl.append([X(wi)])
        else:
            cl.append([-X(wi)])

    # Fix F_2 to have size EXACTLY 2 (and all other 14 fibers of I0 to have size EXACTLY 1)
    fibs_I0 = {}
    for i, w in enumerate(WORDS):
        fibs_I0.setdefault((w[0], w[1]), []).append(i)
    for key, lst in fibs_I0.items():
        if key == f1:
            continue
        elif key == f2:
            cl.extend(CardEnc.equals([X(i) for i in lst], bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)
        else:
            cl.extend(CardEnc.equals([X(i) for i in lst], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)

    # Note: global |S| = 18 is now AUTOMATIC from I0 fiber sizes! (2 + 2 + 14*1 = 18)

    # Optional extra symmetry breaking on F_2 (valid for mt >= 7 because M_{I_0} = 2)
    # Wait: carefully verify soundness!
    # In case A1/B1: w1a=(0,0,0,0), w1b=(0,0,0,1). Remaining stabilizers of {w1a, w1b}:
    #   - swap {0, 1} in coord 3 (2 choices)
    #   - permute {1, 2, 3} in coord 2 (S_3)
    #   - permute {2, 3} in coord 3 (S_2)
    #   So we can force the lexicographically smaller word (a, b) of F_2 to have:
    #     a in {0, 1}  (if a != 0, map it to 1)
    #     b in {0, 1, 2} (if b in {2, 3}, map it to 2)
    #     (a, b) != (0, 0) and (a, b) != (0, 1) (already forbidden by other fibers? No, by other directions! Wait: (0,0,0,0) and (0,1,0,0) share coords (0,2,3) -> OK in layer, distance 1).
    # In case A2/B2: w1a=(0,0,0,0), w1b=(0,0,1,1). Remaining stabilizers:
    #   - swap coords 2 and 3
    #   - swap {0,1} in both coords 2 and 3 simultaneously (swaps w1a <-> w1b)
    #   - swap {2,3} in coord 2, swap {2,3} in coord 3 independently.
    #   For a chosen word (a, b) in F_2: we can ensure:
    #     - not (a == 3) (if a==3 map 3->2)
    #     - not (b == 3) (if b==3 map 3->2)
    #     - if a==1 and b==0: swap coords 2,3 -> (0,1)
    #   Specifically, forbid ALL words with a==3 or b==3 from being the lex-min? No, simpler:
    #   just require at least one word in F_2 has a != 3 and b != 3! Wait: what if both words are (3, x)?
    #   Then swapping 2<->3 in coord 2 puts (2, x) in F_2! So at least one word has a <= 2,
    #   and similarly at least one has b <= 2... wait: if F_2 = {(2,3),(3,2)}, swapping puts {(2,2),(3,3)}.
    #   So the lex-min word (a, b) of F_2 ALWAYS can be moved to have a in {0,1,2} AND b in {0,1,2}!
    #   Wait: is that true for ANY pair {(a1,b1),(a2,b2)} in [4]^2?
    #   YES! For the single word (a1, b1), apply S_2 on {2,3} to coord 2 so a1 != 3, and independently
    #   apply S_2 on {2,3} to coord 3 so b1 != 3! (Doesn't guarantee (a1,b1) stays lex-min, just
    #   that F_2 contains SOME word with a != 3 and b != 3!)
    if use_extra_sym:
        # In ALL cases (A1, A2, B1, B2), S_2({2,3}) x S_2({2,3}) preserves {w1a, w1b} and f1, f2!
        # So we can always map ANY chosen word of F_2 into {0,1,2} x {0,1,2}.
        f2_good = [W2I[(f2[0], f2[1], a, b)] for a in (0, 1, 2) for b in (0, 1, 2)]
        cl.append([X(i) for i in f2_good])
        if case[1] == '1':
            # For dist 1, coord 2 also preserves {0} and permutes {1,2,3} freely -> F_2 has a word in {0,1} x {0,1,2}
            f2_good1 = [W2I[(f2[0], f2[1], a, b)] for a in (0, 1) for b in (0, 1, 2)]
            cl.append([X(i) for i in f2_good1])
            # Also for A1, swapping 0 <-> 1 in coord 1 swaps F_1 <-> F_2; unused here.
            # Also if (a,b) in {0,1} x {0,1,2} has b==0, wait: we can swap 0<->1 in coord 3 freely!
            # So F_2 has a word in {0,1} x {0,2}!
            f2_good2 = [W2I[(f2[0], f2[1], a, b)] for a in (0, 1) for b in (0, 2)]
            cl.append([X(i) for i in f2_good2])

    # Optional explicit fixing of one word of F_2 (for splitting A2/B2)
    if sub_f2 is not None:
        a, b = sub_f2
        cl.append([X(W2I[(f2[0], f2[1], a, b)])])

    # Matching encoding for I != I0 (and M_{I_0} = 2 forced if mt >= 7!)
    # If mt == 7, then M_{I_0} = 2 is forced, so all 4 words in F_1 u F_2 are matched in I_0!
    # Therefore NO word in F_1 u F_2 can be matched in any I != I0!
    force_I0_two = (mt >= 7)
    mv = {}  # (I, wi) -> var
    edge_vars_per_dir = {}

    for I in PAIRS:
        if I == I0:
            if not force_I0_two:
                # only needed for sanity check m=6
                pass
            else:
                continue
        fibs = {}
        for i, w in enumerate(WORDS):
            fibs.setdefault(tuple(w[j] for j in range(n) if j not in I), []).append(i)
        dir_fib_matched = []
        for key, lst in fibs.items():
            xs = [X(i) for i in lst]
            # Layer condition: 1 <= sum x <= 3
            cl.append(xs)
            cl.extend(CardEnc.atmost(xs, bound=1 + c, vpool=pool, encoding=EncType.seqcounter).clauses)

            # Matching inside fiber F:
            # Since c = 2, fiber F contributes at most 1 edge (2 vertices) to the matching!
            # M_F = 1 iff exactly 2 vertices of F are matched in direction I.
            # If M_F = 0, 0 vertices of F are matched in I.
            mf = pool.id()  # 1 iff fiber F uses 1 matching edge in direction I
            dir_fib_matched.append(mf)

            # Available vertices in F (exclude F_1 u F_2 if force_I0_two!)
            avail = []
            for i in lst:
                w = WORDS[i]
                if force_I0_two and (w[0], w[1]) in (f1, f2):
                    continue
                avail.append(i)

            if len(avail) < 2:
                cl.append([-mf])
                continue

            ms = []
            for i in avail:
                v = pool.id()
                mv[(I, i)] = v
                ms.append(v)
                cl.append([-v, X(i)])
                cl.append([-v, mf])

            # If mf == 1, then sum ms == 2; if mf == 0, then sum ms == 0.
            # Encode: atmost 2 ALWAYS, and if mf == 1 then atleast 2.
            cl.extend(CardEnc.atmost(ms, bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)
            # Reified atleast(ms, 2) given mf: add -mf as an extra literal?
            # Even cleaner: add a dummy literal [-mf] twice? No, CardEnc.atleast on (ms + [-mf, -mf]) >= 2!
            # Check: if mf=1, (-mf)=0 so sum(ms) >= 2. If mf=0, (-mf)=1 so 2 >= 2 (trivial)!
            cl.extend(CardEnc.atleast(ms + [-mf, -mf], bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)

            # Also: if mf == 1, fiber F must have at least 2 words in S (automatically implied by sum ms == 2 & -v + X(i)!).
            # Crucial extra valid clause: if a fiber has size 3 (so e_F = 2), NO other fiber in I can have size >= 2!
            # Wait: we can derive directly: mf_1 + mf_2 <= 2 always (automatic since sum e_F = 2).
            # Even better: add direct conflict clauses: if mf == 1, then NO word in S can be outside? No,
            # for every fiber, if |F cap S| == 3 (size 3), then M_I <= 1!
            # Encoding: let s3 = [sum(xs) >= 3] (or directly: for every 3-subset {a,b,c} of lst,
            # if a,b,c in S then for every other fiber F' != F, -mf').
            for a, b, d in itertools.combinations(lst, 3):
                # Since sum_{F} (|F|-1) = 2, if a,b,c in S then all other fibers have size 1!
                # Unit propagation on X(a), X(b), X(c) -> -X(other) or directly -mf'!
                # Adding [-X(a), -X(b), -X(c), -mf'] is only 4*15 = 60 clauses per fiber — tiny!
                # Wait, even better: if a,b,c in S, every other fiber has size <= 1!
                pass
        # At most 2 fibers in direction I can be matched (since c = 2)
        # Actually, let's link mf_F to excess! Better yet: a fiber F of size 1 has mf = 0.
        # Adding atmost(dir_fib_matched, 2) is redundant with sum e_F = 2, BUT helps unit propagation!
        cl.extend(CardEnc.atmost(dir_fib_matched, bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)
        edge_vars_per_dir[I] = dir_fib_matched

    # Each word matched in at most 1 direction I != I0
    for i in range(NW):
        lits = [mv[(I, i)] for I in PAIRS if (I, i) in mv]
        if len(lits) > 1:
            cl.extend(CardEnc.atmost(lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)

    # Global matching bound
    if force_I0_two:
        all_mf = [v for lst in edge_vars_per_dir.values() for v in lst]
        # sum_{I != I0} M_I >= mt - 2  (for mt = 7: >= 5!)
        cl.extend(CardEnc.atleast(all_mf, bound=mt - 2, vpool=pool, encoding=EncType.totalizer).clauses)
    else:
        # for sanity check m=6: add I0 matching vars too
        fibs = fibs_I0
        dir_fib_matched = []
        for key, lst in fibs.items():
            mf = pool.id()
            dir_fib_matched.append(mf)
            ms = []
            for i in lst:
                v = pool.id()
                mv[(I0, i)] = v
                ms.append(v)
                cl.append([-v, X(i)])
                cl.append([-v, mf])
            cl.extend(CardEnc.atmost(ms, bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)
            cl.extend(CardEnc.atleast(ms + [-mf, -mf], bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)
        cl.extend(CardEnc.atmost(dir_fib_matched, bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)
        edge_vars_per_dir[I0] = dir_fib_matched
        for i in range(NW):
            lits = [mv[(I, i)] for I in PAIRS if (I, i) in mv]
            if len(lits) > 1:
                cl.extend(CardEnc.atmost(lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
        all_mf = [v for lst in edge_vars_per_dir.values() for v in lst]
        cl.extend(CardEnc.atleast(all_mf, bound=mt, vpool=pool, encoding=EncType.totalizer).clauses)

    return pool, X, cl


def solve_case(case, mt=7, drat_path=None, use_extra_sym=True, sub_f2=None):
    t0 = time.time()
    pool, X, cl = build_cnf(case, mt=mt, use_extra_sym=use_extra_sym, sub_f2=sub_f2)
    nv = pool.top
    nc = len(cl)
    tag = f"{case}" + (f" f2={sub_f2}" if sub_f2 is not None else "")
    print(f"[q=4 c=2 M>={mt} case={tag}] vars={nv} clauses={nc} (build {time.time()-t0:.2f}s)", flush=True)
    t1 = time.time()
    with Solver(name='cadical195', bootstrap_with=cl, with_proof=(drat_path is not None)) as s:
        res = s.solve()
        dt = time.time() - t1
        if res is True:
            mdl = set(l for l in s.get_model() if l > 0)
            S = [WORDS[i] for i in range(NW) if X(i) in mdl]
            ok, M = verify_layer(S)
            print(f"  -> SAT [{dt:.2f}s] verify: layer={ok} M={M}", flush=True)
            print(f"     S={S}", flush=True)
            return True, S, M, dt
        elif res is False:
            proof_lines = 0
            if drat_path is not None:
                import os
                os.makedirs(os.path.dirname(drat_path) or '.', exist_ok=True)
                cnf_path = drat_path[:-5] + '.cnf' if drat_path.endswith('.drat') else drat_path + '.cnf'
                with open(cnf_path, 'w') as cfp:
                    cfp.write(f"p cnf {nv} {nc}\n")
                    for c in cl:
                        cfp.write(' '.join(map(str, c)) + ' 0\n')
                prf = s.get_proof()
                with open(drat_path, 'w') as fp:
                    for line in prf:
                        fp.write(line + '\n')
                        proof_lines += 1
            print(f"  -> UNSAT [{dt:.2f}s]" + (f" (DRAT: {proof_lines} lines -> {drat_path})" if drat_path else ""), flush=True)
            return False, None, None, dt
        else:
            print(f"  -> UNKNOWN [{dt:.2f}s]", flush=True)
            return None, None, None, dt


def main():
    args = sys.argv[1:]
    use_extra = True
    if '--no-extra-sym' in args:
        use_extra = False
        args.remove('--no-extra-sym')
    mode = args[0] if len(args) > 0 else 'all'
    mt = int(args[1]) if len(args) > 1 else 7
    drat_dir = args[2] if len(args) > 2 else None

    if mode == 'check_m6':
        solve_case('A2', mt=6, use_extra_sym=False)
        return

    cases = ['A1', 'A2', 'B1', 'B2'] if mode == 'all' else [mode]
    for case in cases:
        dp = f"{drat_dir}/part3_{case}_m{mt}.drat" if drat_dir else None
        solve_case(case, mt=mt, drat_path=dp, use_extra_sym=use_extra)


if __name__ == '__main__':
    main()
