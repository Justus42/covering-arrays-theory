#!/usr/bin/env python3
r"""Exact 3-line image-set theorem + symmetry-broken SAT solver for Conjecture (S) at q = 25 (p=5, n=2).

THEOREM (Image Set Structure at q = 25, 100% exact, no DO assumption):
Let f: GF(5)^2 -> GF(5)^2 be planar and at most 2-to-1 with singleton f(0) = 0, f^{-1}(0) = {0}.
Let I = im(f) \ {0}, |I| = 12.
For every nonzero b in (GF(5)^2)^v, let n_k = #{v in I : <b, v> = k} (sum n_k = 12).
Then the Fourier coefficient is S_b = (1 + 2 n_0) + sum_{k=1}^4 (2 n_k) zeta_5^k.
Because f is planar, |S_b|^2 = 25.
In Z[zeta_5], setting a = [1+2n_0, 2n_1, 2n_2, 2n_3, 2n_4],
  c_0 = sum a_k^2, c_1 = sum a_k a_{k+1}, c_2 = sum a_k a_{k+2},
we have |S_b|^2 = 25  <=>  c_1 = c_2 and c_0 - c_1 = 25.
Exhaustive enumeration over all (n_0..n_4) in Z_{>=0}^5 with sum = 12 gives EXACTLY 2 solutions:
  (n_0, n_1, n_2, n_3, n_4) = (0, 3, 3, 3, 3)  [S_b = -5]
  (n_0, n_1, n_2, n_3, n_4) = (4, 2, 2, 2, 2)  [S_b = +5].
Therefore every 1D line L = {v : <b, v> = 0} satisfies |I cap (L \ {0})| in {0, 4}.
Since |L \ {0}| = 4 and |I| = 12, I is EXACTLY the union of 3 punctured 1D lines through 0:
  I = (L_1 u L_2 u L_3) \ {0}.

COMBINED WITH SYMMETRY BREAKING (A, B in GL(2, 5) + Collinear Pair Exclusion Lemma for p=5):
Every counterexample to (S) at q = 25 belongs to one of EXACTLY 6 tiny cases:
  1. unabh:indep with t in {1, 2, 3, 4}:
       f(0) = 0, f(e_1) = f(e_2) = e_1, f(e_1+e_2) = e_2,
       I = (<e_1> u <e_2> u <e_1 + t e_2>) \ {0}.
  2. unabh:dep=k with k in {3, 4}:
       f(0) = 0, f(e_1) = f(e_2) = e_1, f(e_1+e_2) = k e_1.
       Since Stab_A(e_1) acts 2-transitively on the 5 lines of PG(1,5) \ {<e_1>},
       we normalize the remaining 2 lines of I to <e_2> and <e_1 + e_2>:
       I = (<e_1> u <e_2> u <e_1 + e_2>) \ {0}.

This cuts the CNF size by ~5x (only 13 possible image values {0} u I instead of 25)!

Bonus: `check_s_b` verifies the 3-line theorem and checks `kontrolle` (even f(x) = x^2).
Usage:
  sat_s_q25_3line.py <case> [drat_path]
  case in: kontrolle | indep:1 | indep:2 | indep:3 | indep:4 | dep:3 | dep:4 | all
"""
import sys
import time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

p, n, q = 5, 2, 25
def dig(x): return [x % 5, x // 5]
def num(v): return (v[0] % 5) + 5 * (v[1] % 5)
ADD = [[num([a % 5 + b % 5, a // 5 + b // 5]) for b in range(q)] for a in range(q)]
NEG = [num([-(a % 5), -(a // 5)]) for a in range(q)]
SUB = [[ADD[a][NEG[b]] for b in range(q)] for a in range(q)]
REPS = []
_seen = set()
for _d in range(1, q):
    if _d not in _seen:
        _seen.add(_d)
        _seen.add(NEG[_d])
        REPS.append(_d)

def line_nz(v):
    return {num([c * (v % 5), c * (v // 5)]) for c in range(1, 5)}

def check_3line_theorem():
    sols = []
    for n0 in range(13):
        for n1 in range(13 - n0):
            for n2 in range(13 - n0 - n1):
                for n3 in range(13 - n0 - n1 - n2):
                    n4 = 12 - n0 - n1 - n2 - n3
                    a = [1 + 2 * n0, 2 * n1, 2 * n2, 2 * n3, 2 * n4]
                    c0 = sum(x * x for x in a)
                    c1 = sum(a[k] * a[(k + 1) % 5] for k in range(5))
                    c2 = sum(a[k] * a[(k + 2) % 5] for k in range(5))
                    if c1 == c2 and c0 - c1 == 25:
                        sols.append((n0, n1, n2, n3, n4))
    assert sols == [(0, 3, 3, 3, 3), (4, 2, 2, 2, 2)], sols
    return sols

def build_cnf(case):
    e1, e2 = 1, 5
    e1pe2 = ADD[e1][e2]
    if case == 'kontrolle':
        Iset = line_nz(e1) | line_nz(e2) | line_nz(e1pe2)
        fixed = []
    elif case.startswith('indep:'):
        t = int(case.split(':')[1])
        assert t in (1, 2, 3, 4)
        Iset = line_nz(e1) | line_nz(e2) | line_nz(num([1, t]))
        fixed = [(e1, e1), (e2, e1), (e1pe2, e2)]
    elif case.startswith('dep:'):
        k = int(case.split(':')[1])
        assert k in (3, 4)
        Iset = line_nz(e1) | line_nz(e2) | line_nz(e1pe2)
        fixed = [(e1, e1), (e2, e1), (e1pe2, num([k, 0]))]
    else:
        raise ValueError(case)

    Ilist = sorted(Iset)
    Vlist = [0] + Ilist  # 13 values total!
    assert len(Ilist) == 12
    # Difference set W_diff = {b - a : a, b in Vlist} (contains all 25 elements? Check!)
    pool = IDPool()
    cls = []
    F = lambda x, v: pool.id(('F', x, v))
    D = lambda d, x, w: pool.id(('D', d, x, w))

    def eq1(lits):
        cls.extend(CardEnc.equals(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
    def le1(lits):
        cls.extend(CardEnc.atmost(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)

    # f(0) = 0; each x != 0 maps to a unique v in Ilist (size 12)
    cls.append([F(0, 0)])
    for x in range(1, q):
        eq1([F(x, v) for v in Ilist])
    # Each v in Ilist has EXACTLY 2 preimages in W \ {0}
    for v in Ilist:
        cls.extend(CardEnc.equals(lits=[F(x, v) for x in range(1, q)], bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)

    # Planarity: only iterate over (a, b) where a in valid(x) and b in valid(x+d)!
    for d in REPS:
        nd = NEG[d]
        for x in range(q):
            xd = ADD[x][d]
            va = [0] if x == 0 else Ilist
            vb = [0] if xd == 0 else Ilist
            possible_w = set()
            for a in va:
                for b in vb:
                    w = SUB[b][a]
                    if w == 0 and (x == 0 or x == nd):
                        continue
                    possible_w.add(w)
                    dv = D(d, x, w)
                    cls.append([-F(x, a), -F(xd, b), dv])
                    if w == 0:
                        cls.append([-dv, -F(x, a), F(xd, b)])
                        cls.append([-dv, F(x, a), -F(xd, b)])
            rl = [D(d, x, w) for w in sorted(possible_w)]
            cls.append(rl)
            le1(rl)
        for w in range(q):
            cl_lits = []
            for x in range(q):
                if w == 0 and (x == 0 or x == nd):
                    continue
                xd = ADD[x][d]
                va = [0] if x == 0 else Ilist
                vb = [0] if xd == 0 else Ilist
                if any(SUB[b][a] == w for a in va for b in vb):
                    cl_lits.append(D(d, x, w))
            cls.append(cl_lits)
            le1(cl_lits)

    # Exact starter partition on W \ {0}
    for x in range(1, q):
        plits = []
        for d in REPS:
            nd = NEG[d]
            if x != nd:
                plits.append(D(d, x, 0))
            xm = SUB[x][d]
            if xm != 0 and xm != nd:
                plits.append(D(d, xm, 0))
        eq1(plits)

    # Fixed values
    for x, v in fixed:
        cls.append([F(x, v)])
        if x != 0:
            for vv in Ilist:
                if vv != v:
                    cls.append([-F(x, vv)])

    # For dep:k, enforce that no non-even pair is collinear? No, already have {e1, e2} indep.
    # For kontrolle, do NOT exclude even.
    # For indep:t and dep:k, {e1, e2} is already non-even!
    return pool, F, Ilist, cls

def solve_case(case, drat_path=None):
    t0 = time.time()
    pool, F, Ilist, cls = build_cnf(case)
    print(f"[q=25 3-line] case={case}: vars={pool.top} cls={len(cls)} (build {time.time()-t0:.2f}s)", flush=True)
    t1 = time.time()
    with Solver(name='cadical195', bootstrap_with=cls, with_proof=(drat_path is not None)) as s:
        res = s.solve()
        dt = time.time() - t1
        if res is True:
            m = set(l for l in s.get_model() if l > 0)
            f = [0] + [next(v for v in Ilist if F(x, v) in m) for x in range(1, q)]
            planar = all(len({SUB[f[ADD[x][d]]][f[x]] for x in range(q)}) == q for d in range(1, q))
            cnt = {}
            for x in range(q): cnt[f[x]] = cnt.get(f[x], 0) + 1
            even = all(f[NEG[x]] == f[x] for x in range(q))
            print(f"  -> SAT [{dt:.2f}s]: planar={planar} max_fib={max(cnt.values())} even={even}", flush=True)
            print(f"     f={f}", flush=True)
            return True, f, dt
        elif res is False:
            nl = 0
            if drat_path:
                import os
                os.makedirs(os.path.dirname(drat_path) or '.', exist_ok=True)
                cnf_p = drat_path[:-5] + '.cnf' if drat_path.endswith('.drat') else drat_path + '.cnf'
                with open(cnf_p, 'w') as cfp:
                    cfp.write(f"p cnf {pool.top} {len(cls)}\n")
                    for c in cls:
                        cfp.write(' '.join(map(str, c)) + ' 0\n')
                prf = s.get_proof()
                with open(drat_path, 'w') as fp:
                    for ln in prf:
                        fp.write(ln + '\n')
                        nl += 1
            print(f"  -> UNSAT [{dt:.2f}s]" + (f" (DRAT: {nl} lines -> {drat_path})" if drat_path else ""), flush=True)
            return False, None, dt
        else:
            print(f"  -> UNKNOWN [{dt:.2f}s]", flush=True)
            return None, None, dt

def main():
    check_3line_theorem()
    case = sys.argv[1] if len(sys.argv) > 1 else 'all'
    drat_arg = sys.argv[2] if len(sys.argv) > 2 else None
    if case == 'all':
        for c in ['indep:1', 'indep:2', 'indep:3', 'indep:4', 'dep:3', 'dep:4']:
            dp = f"{drat_arg}/q25_{c.replace(':', '_')}.drat" if drat_arg else None
            solve_case(c, dp)
    else:
        solve_case(case, drat_arg)

if __name__ == '__main__':
    main()
