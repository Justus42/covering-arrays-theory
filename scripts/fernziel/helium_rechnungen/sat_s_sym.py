#!/usr/bin/env python3
r"""Symmetry-broken SAT solver for Conjecture (S) on GF(p)^n (Part 2).

Conjecture (S): Every planar at-most-2-to-1 function f: W -> W (q = p^n odd)
is point-symmetric (f(a + x) = f(a - x) for some a).

Admissible symmetry breaking (EXACT equivalence, no loss of generality):
1. Translation (x, y) -> (x + a, y + b):
   By Koelsch-Polujan (Prop. 6.1), planar + at-most-2-to-1 gives a unique
   singleton x_0 with |f^{-1}(f(x_0))| = 1 and (q-1)/2 values with 2 preimages.
   Translating moves x_0 to 0 and f(x_0) to 0, so f(0) = 0 and f^{-1}(0) = {0}.
   By Lemma 0 (STAERKE5_DO_PARABELN_OPUS.md), point-symmetry implies center = x_0 = 0,
   so "not point-symmetric" <=> "f is not even" <=> there exists a pair {x, y}
   with f(x) = f(y) != 0, x != y, y != -x.
   NOTE: Adding an arbitrary linear map L(x) (full EA-equivalence) is NOT admissible
   because f + L does NOT preserve "at most 2-to-1" in general! We therefore only use
   the affine-equivalent subgroup f -> A o f o B^{-1} with A, B in GL(W), which
   preserves planarity, 2-to-1, singleton 0, and non-evenness.

2. Linear equivalence (A, B) in GL(W) x GL(W):
   - Case "unabh" (n >= 2): There exists a linearly independent pair {x, y} with
     f(x) = f(y) != 0. Send B(x) = e_1, B(y) = e_2, A(f(x)) = e_1 => f(e_1) = f(e_2) = e_1.
     Planarity on d = e_2 gives f(e_1 + e_2) - f(e_1) != f(e_2) - f(0) = e_1, so
     f(e_1 + e_2) != 2 e_1; 2-to-1 gives f(e_1 + e_2) not in {0, e_1}.
     Remaining stabilizer Stab_A(e_1) acts transitively on W \ <e_1>:
       * "unabh:indep": f(e_1 + e_2) = e_2  (fixes A completely when n = 2)
       * "unabh:dep=k" (k in {3, ..., p-1}): f(e_1 + e_2) = k e_1
         (EMPTY for p = 3! Only k = 3, 4 for p = 5!)
   - Lemma (Collinear Pair Exclusion for p = 3, 5):
     If NO pair {x, y} is linearly independent, every pair lies inside a 1D line
     <x> \ {0}. By planarity, the (p-1)/2 pairs on <x> \ {0} must have all (p-1)/2
     distinct differences in {+-1, ..., +-(p-1)/2} * x.
     * p = 3: only pairing is {x, -x} (even).
     * p = 5: {1,2},{3,4} repeats diff 1; {1,3},{2,4} repeats diff 2; only
              {1,4},{2,3} survives (even).
     Hence for p in {3, 5} (in particular q = 25 and q = 27), the "unabh" subcases
     are 100% EXHAUSTIVE!
   - Optional further stabilizer breaking for n = 3, p = 3 (q = 27):
     In "unabh:indep" (f(e_1)=f(e_2)=e_1, f(e_1+e_2)=e_2), Stab_B(e_1, e_2) acts
     transitively on W \ <e_1, e_2>. We can split on the partner y' of e_1 + e_2:
       * "unabh:indep:y3": y' = e_3 (so f(e_3) = e_2)
       * "unabh:indep:yin=<vec>": y' in <e_1, e_2> \ {0, e_1, e_2, e_1+e_2}
         (the 5 vectors (2,0,0), (0,2,0), (1,2,0), (2,1,0), (2,2,0)).
   - Optional further stabilizer breaking for n = 2, p = 5 (q = 25) in "unabh:dep=k":
     Stab_A(e_1) acts transitively on W \ <e_1>. Split on the first x in a fixed order
     with f(x) not in <e_1> and normalize f(x) = e_2 (at most 9 positions, since
     |f^{-1}(<e_1>)| <= 1 + 2*(p-1) = 9).

3. Stronger SAT encoding (Starter partition + bidirectional difference links):
   - Starter variables U(d, x) = D(d, x, 0) for d in R = (W \ {0}) / {+-1}.
   - Exact partition: for each d in R, sum_x U(d, x) = 1;
                      for each x in W \ {0}, sum_{d in R} (U(d, x) + U(d, x - d)) = 1.
   - Bidirectional difference propagation on D(d, x, w) = [f(x+d) - f(x) = w]:
     bijection in both x and w (equals 1 in each row and column).
   - Equivalence link for zero differences: U(d, x) => (F(x, v) <-> F(x+d, v)).
   - Im[v] boolean: for each v != 0, sum_x F(x, v) = 2 * Im[v].

Supports DRAT proof export via CaDiCaL 1.9.5 (`with_proof=True`).

Usage:
  sat_s_sym.py <p> <n> <case> [drat_path]
  Cases:
    kontrolle
    ohneplanar:unabh:indep
    lam=<k>   (n=1, prime p >= 5, k in {2, ..., p-2}, modulo {k, k^{-1}})
    unabh:indep
    unabh:dep=3 | unabh:dep=4
    unabh:indep:y3 | unabh:indep:yin=2,0 | unabh:indep:yin=0,2 | unabh:indep:yin=1,2 | unabh:indep:yin=2,1
    all_q25 [drat_dir]
    all_q27 [drat_dir]
"""
import os
import sys
import time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool


def make_space(p, n):
    q = p ** n

    def dig(x):
        return [(x // (p ** i)) % p for i in range(n)]

    def num(v):
        return sum((c % p) * (p ** i) for i, c in enumerate(v))

    ADD = [[num([u + v for u, v in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
    NEG = [num([-u for u in dig(a)]) for a in range(q)]
    SUB = [[ADD[a][NEG[b]] for b in range(q)] for a in range(q)]
    reps, seen = [], set()
    for d in range(1, q):
        if d in seen:
            continue
        seen.add(d)
        seen.add(NEG[d])
        reps.append(d)
    return q, dig, num, ADD, NEG, SUB, reps


def verify_fn(f, q, ADD, NEG):
    planar = all(len({ADD[f[ADD[x][d]]][NEG[f[x]]] for x in range(q)}) == q for d in range(1, q))
    cnt = {}
    for x in range(q):
        cnt[f[x]] = cnt.get(f[x], 0) + 1
    zwei = max(cnt.values()) <= 2
    gerade = all(f[NEG[x]] == f[x] for x in range(q))
    sym = any(all(f[ADD[a][x]] == f[ADD[a][NEG[x]]] for x in range(q)) for a in range(q))
    return planar, zwei, gerade, sym


def build_cnf(p, n, fall, use_starter=True, use_im=True, use_dep_break=False):
    ohneplanar = fall.startswith('ohneplanar:')
    if ohneplanar:
        fall = fall[len('ohneplanar:'):]

    q, dig, num, ADD, NEG, SUB, reps = make_space(p, n)
    pool = IDPool()
    cls = []

    F = lambda x, v: pool.id(('F', x, v))
    D = lambda d, x, w: pool.id(('D', d, x, w))

    def card_eq1(lits):
        cls.extend(CardEnc.equals(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)

    def card_le(lits, k):
        cls.extend(CardEnc.atmost(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses)

    def card_eq(lits, k):
        cls.extend(CardEnc.equals(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses)

    # f is a function, f(0) = 0, f(x) != 0 for x != 0
    for x in range(q):
        card_eq1([F(x, v) for v in range(q)])
    cls.append([F(0, 0)])
    for x in range(1, q):
        cls.append([-F(x, 0)])

    # at most 2-to-1 (and exact {0, 2} multiplicity via Im[v] if enabled)
    if use_im:
        IM = lambda v: pool.id(('IM', v))
        im_lits = []
        for v in range(1, q):
            lits = [F(x, v) for x in range(1, q)]
            card_le(lits, 2)
            # IM(v) <-> some x has F(x, v)
            imv = IM(v)
            im_lits.append(imv)
            for l in lits:
                cls.append([-l, imv])
            cls.append([-imv] + lits)
        # Exactly (q-1)/2 nonzero values are hit!
        card_eq(im_lits, (q - 1) // 2)
    else:
        for v in range(1, q):
            card_le([F(x, v) for x in range(1, q)], 2)

    # Planarity & Starter partition
    if not ohneplanar:
        for d in reps:
            # Create D(d, x, w) = [f(x+d) - f(x) = w]
            # For w = 0, x cannot be 0 or -d (since f(0)=0 is unique singleton!)
            nd = NEG[d]
            for x in range(q):
                xd = ADD[x][d]
                row_lits = []
                for w in range(q):
                    if w == 0 and (x == 0 or x == nd):
                        continue
                    row_lits.append(D(d, x, w))
                # Bijection: each x gets a unique w
                cls.append(row_lits)
                card_le(row_lits, 1)
                for a in range(q):
                    # f(x) = a and f(x+d) = a+w -> D(d, x, w)
                    # Note: if w == 0 and (x==0 or x==nd), forbidden!
                    for w in range(q):
                        b = ADD[a][w]
                        if a == 0 and x != 0:
                            continue
                        if b == 0 and xd != 0:
                            continue
                        if x == 0 and a != 0:
                            continue
                        if xd == 0 and b != 0:
                            continue
                        if w == 0 and (x == 0 or x == nd):
                            # Since f(0) = 0 is singleton, f(x)=a and f(x+d)=a is impossible!
                            # (Already implied by -F(x,0) for x!=0.)
                            continue
                        dv = D(d, x, w)
                        cls.append([-F(x, a), -F(xd, b), dv])
                        # Reverse implications for stronger propagation when w == 0 (or always?)
                        if w == 0:
                            cls.append([-dv, -F(x, a), F(xd, b)])
                            cls.append([-dv, F(x, a), -F(xd, b)])
            # Bijection in x for each w
            for w in range(q):
                col_lits = []
                for x in range(q):
                    if w == 0 and (x == 0 or x == nd):
                        continue
                    col_lits.append(D(d, x, w))
                cls.append(col_lits)
                card_le(col_lits, 1)

        if use_starter:
            # Exact starter partition of W \ {0}: every x != 0 belongs to EXACTLY ONE pair {u_d, u_d + d}
            for x in range(1, q):
                plits = []
                for d in reps:
                    nd = NEG[d]
                    if x != nd:
                        plits.append(D(d, x, 0))
                    xm = SUB[x][d]
                    if xm != 0 and xm != nd:
                        plits.append(D(d, xm, 0))
                card_eq1(plits)

    # Symmetry breaking cases
    e1 = 1
    e2 = p if n >= 2 else None
    e3 = p * p if n >= 3 else None
    e1pe2 = ADD[e1][e2] if n >= 2 else None

    if fall == 'kontrolle':
        pass
    elif fall.startswith('lam='):
        assert n == 1 and p >= 5
        lam = int(fall.split('=')[1]) % p
        assert lam not in (0, 1, p - 1)
        cls.extend([[F(1, 1)], [F(lam, 1)]])
    elif fall == 'unabh:indep':
        assert n >= 2
        cls.extend([[F(e1, e1)], [F(e2, e1)], [F(e1pe2, e2)]])
    elif fall.startswith('unabh:dep='):
        assert n >= 2
        k = int(fall.split('=')[1]) % p
        assert k not in (0, 1, 2)
        cls.extend([[F(e1, e1)], [F(e2, e1)], [F(e1pe2, k * e1)]])
        if use_dep_break and n == 2:
            # Stabilizer of e_1 in A maps first x with f(x) not in <e_1> to e_2.
            # Fixed order of x in W \ {0, e1, e2, e1+e2}:
            line_e1 = {i * e1 for i in range(p)}
            order = [x for x in range(1, q) if x not in (e1, e2, e1pe2)]
            # P_out(x) = f(x) not in <e_1>
            out_vars = []
            for x in order:
                ox = pool.id(('OUT', x))
                for v in line_e1:
                    cls.append([-ox, -F(x, v)])
                cls.append([ox] + [F(x, v) for v in line_e1])
                # if ox and all previous not ox, then F(x, e2)
                cls.append([-ox] + out_vars + [F(x, e2)])
                out_vars.append(ox)
            cls.append(out_vars)
    elif fall == 'unabh:indep:y3':
        assert n >= 3 and p == 3
        cls.extend([[F(e1, e1)], [F(e2, e1)], [F(e1pe2, e2)], [F(e3, e2)]])
    elif fall.startswith('unabh:indep:yin='):
        assert n >= 3 and p == 3
        coords = list(map(int, fall.split('=')[1].split(',')))
        y = num([coords[0], coords[1], 0])
        cls.extend([[F(e1, e1)], [F(e2, e1)], [F(e1pe2, e2)], [F(y, e2)]])
    elif fall == 'unabh':
        assert n >= 2
        cls.extend([[F(e1, e1)], [F(e2, e1)]])
    else:
        raise ValueError(f"Unknown case: {fall}")

    return pool, F, cls, (q, ADD, NEG)


def solve_one(p, n, fall, drat_path=None, timeout_s=None):
    t0 = time.time()
    pool, F, cls, (q, ADD, NEG) = build_cnf(p, n, fall)
    print(f"q={q} (p={p}, n={n}) case={fall}: vars={pool.top} clauses={len(cls)} (build {time.time()-t0:.2f}s)", flush=True)
    t1 = time.time()
    with Solver(name='cadical195', bootstrap_with=cls, with_proof=(drat_path is not None)) as s:
        res = s.solve()
        dt = time.time() - t1
        if res is False:
            nlines = 0
            if drat_path is not None:
                os.makedirs(os.path.dirname(drat_path) or '.', exist_ok=True)
                cnf_p = drat_path[:-5] + '.cnf' if drat_path.endswith('.drat') else drat_path + '.cnf'
                with open(cnf_p, 'w') as cfp:
                    cfp.write(f"p cnf {pool.top} {len(cls)}\n")
                    for c in cls:
                        cfp.write(' '.join(map(str, c)) + ' 0\n')
                prf = s.get_proof()
                with open(drat_path, 'w') as fp:
                    for line in prf:
                        fp.write(line + '\n')
                        nlines += 1
            print(f"  UNSAT [{dt:.2f}s]" + (f" (DRAT: {nlines} lines -> {drat_path})" if drat_path else ""), flush=True)
            return False, None, dt
        elif res is True:
            m = set(l for l in s.get_model() if l > 0)
            f = [next(v for v in range(q) if F(x, v) in m) for x in range(q)]
            planar, zwei, gerade, sym = verify_fn(f, q, ADD, NEG)
            print(f"  SAT [{dt:.2f}s]: planar={planar} 2-to-1={zwei} even={gerade} ptsym={sym}", flush=True)
            print(f"    f={f}", flush=True)
            return True, f, dt
        else:
            print(f"  UNKNOWN [{dt:.2f}s]", flush=True)
            return None, None, dt


def main():
    p = int(sys.argv[1])
    n = int(sys.argv[2])
    fall = sys.argv[3]
    extra = sys.argv[4] if len(sys.argv) > 4 else None

    if fall == 'all_q25':
        assert p == 5 and n == 2
        cases = ['unabh:indep', 'unabh:dep=3', 'unabh:dep=4']
        for c in cases:
            dp = f"{extra}/q25_{c.replace(':', '_').replace('=', '')}.drat" if extra else None
            solve_one(p, n, c, drat_path=dp)
    elif fall == 'all_q27':
        assert p == 3 and n == 3
        cases = ['unabh:indep:y3', 'unabh:indep:yin=2,0', 'unabh:indep:yin=0,2', 'unabh:indep:yin=1,2', 'unabh:indep:yin=2,1', 'unabh:indep:yin=2,2']
        for c in cases:
            dp = f"{extra}/q27_{c.replace(':', '_').replace('=', '').replace(',', '_')}.drat" if extra else None
            solve_one(p, n, c, drat_path=dp)
    else:
        solve_one(p, n, fall, drat_path=extra)


if __name__ == '__main__':
    main()
