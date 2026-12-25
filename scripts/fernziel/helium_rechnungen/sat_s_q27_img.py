#!/usr/bin/env python3
r"""Exact 4-orbit image-set theorem + symmetry-broken SAT solver for Conjecture (S) at q = 27 (p=3, n=3).

THEOREM (Image Set Structure at q = 27, 100% exact, no DO assumption):
Let f: GF(3)^3 -> GF(3)^3 be planar and at most 2-to-1 with singleton f(0) = 0, f^{-1}(0) = {0}.
Let I = im(f) \ {0}, |I| = 13.
For every nonzero b in (GF(3)^3)^v, let n_k = #{v in I : <b, v> = k} (sum n_k = 13).
Then S_b = (1 + 2 n_0) + 2 n_1 w + 2 n_2 w^2 (w = e^{2 pi i / 3}) satisfies |S_b|^2 = 27.
Over Z[w], |a_0 + a_1 w + a_2 w^2|^2 = a_0^2 + a_1^2 + a_2^2 - a_0 a_1 - a_1 a_2 - a_2 a_0 = 27.
Exhaustive check over all (n_0, n_1, n_2) in Z_{>=0}^3 with sum = 13 gives ONLY:
  (n_0, n_1, n_2) in {(4, 3, 6), (4, 6, 3)}.
In particular, (n_1 - n_2)^2 = 9 for all 13 hyperplanes b in PG(2, 3).
Summing (n_1(b) - n_2(b))^2 = (sum_{v in I} eta(<b, v>))^2 over b in PG(2, 3),
where eta(0)=0, eta(1)=1, eta(2)=-1 is the quadratic character mod 3:
  13 * 9 = sum_b (sum_{v in I} eta(<b, v>))^2 = 9 * |I| - 18 * s = 13 * 9 - 18 * s,
where s = #{{v, -v} : v, -v in I}. Hence s = 0: I contains EXACTLY one of {+v, -v}
from every 1D line of PG(2, 3) (a transversal of PG(2, 3))!
Out of all 2^13 = 8192 transversals of PG(2, 3), EXACTLY 288 satisfy |n_1 - n_2| = 3
for all 13 hyperplanes; EXACTLY 72 contain {e_1, e_2}; and under Stab_{GL(3,3)}(e_1, e_2)
(order 18) these split into EXACTLY 4 orbits (each of size 18)!

Wait: check symmetry breaking for q = 27!
1. By Collinear Pair Exclusion (p = 3), every non-even f has a linearly independent
   pair {x, y} with f(x) = f(y) != 0. Send B(x) = e_1, B(y) = e_2, A(f(x)) = e_1.
2. f(e_1 + e_2) is not in {0, e_1} (2-to-1) and != 2 e_1 (planarity on d = e_1:
   f(e_1+e_2)-f(e_2) = e_1 = f(e_1)-f(0)),
   hence f(e_1 + e_2) not in <e_1> UNCONDITIONALLY (zero dep subcases!).
   Send A(f(e_1 + e_2)) = e_2. Now e_1, e_2 in I.
3. By Stab_A(e_1, e_2), normalize I to one of the 4 orbit representatives.
4. Remaining Stab_B(e_1, e_2) (order 18) acts transitively on W \ <e_1, e_2>.
   Exhaustive sub-split on partner y' != e_1 + e_2 of e_1 + e_2 (f(y') = e_2):
     - "y3": y' = e_3 (represents all 18 vectors in W \ <e_1, e_2>)
     - "yin=a,b": y' = (a, b, 0) in {(2,0,0), (0,2,0), (1,2,0), (2,1,0), (2,2,0)}.

Usage:
  sat_s_q27_img.py list
  sat_s_q27_img.py <orb_idx:0..3> [sub:all|none|y3|yin=a,b] [drat_dir]
"""
import sys
import time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

p, n, q = 3, 3, 27
def dig(x): return [(x // (3 ** i)) % 3 for i in range(3)]
def num(v): return sum((c % 3) * (3 ** i) for i, c in enumerate(v))
ADD = [[num([u + v for u, v in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
NEG = [num([-u for u in dig(a)]) for a in range(q)]
SUB = [[ADD[a][NEG[b]] for b in range(q)] for a in range(q)]
def dot(a, b): return sum(u * v for u, v in zip(dig(a), dig(b))) % 3

PG = []
_s = set()
for _x in range(1, q):
    if _x not in _s:
        _s.add(_x)
        _s.add(NEG[_x])
        PG.append(_x)
assert len(PG) == 13
REPS = PG  # same representatives!

def check_theorem_and_get_orbits():
    # 1. Norm check in Z[omega]
    sols = []
    for n0 in range(14):
        for n1 in range(14 - n0):
            n2 = 13 - n0 - n1
            a0, a1, a2 = 1 + 2 * n0, 2 * n1, 2 * n2
            if a0 * a0 + a1 * a1 + a2 * a2 - a0 * a1 - a1 * a2 - a2 * a0 == 27:
                sols.append((n0, n1, n2))
    assert sols == [(4, 3, 6), (4, 6, 3)], sols

    # 2. All 2^13 transversals
    M = [[0 if dot(b, v) == 0 else (1 if dot(b, v) == 1 else -1) for v in PG] for b in PG]
    i1, i2 = PG.index(1), PG.index(3)
    good12 = []
    for mask in range(1 << 13):
        if not ((mask >> i1) & 1) or not ((mask >> i2) & 1):
            continue
        ok = True
        for row in M:
            val = sum(row[j] if ((mask >> j) & 1) else -row[j] for j in range(13))
            if val != 3 and val != -3:
                ok = False
                break
        if ok:
            good12.append(mask)
    assert len(good12) == 72

    stab = []
    for a in range(3):
        for b in range(3):
            for c in (1, 2):
                stab.append(lambda v, a=a, b=b, c=c: num([dig(v)[0] + a * dig(v)[2], dig(v)[1] + b * dig(v)[2], c * dig(v)[2]]))
    visited = set()
    orbits = []
    for m in good12:
        if m in visited:
            continue
        I = {PG[j] if ((m >> j) & 1) else NEG[PG[j]] for j in range(13)}
        orb = set()
        for fn in stab:
            I2 = {fn(v) for v in I}
            m2 = sum((1 << j) for j in range(13) if PG[j] in I2)
            orb.add(m2)
        visited |= orb
        orbits.append(sorted(I))
    assert len(orbits) == 4
    return orbits

def build_cnf(Ilist, sub='none'):
    e1, e2, e3 = 1, 3, 9
    e1pe2 = ADD[e1][e2]
    assert len(Ilist) == 13 and e1 in Ilist and e2 in Ilist
    pool = IDPool()
    cls = []
    F = lambda x, v: pool.id(('F', x, v))
    D = lambda d, x, w: pool.id(('D', d, x, w))

    def eq1(lits):
        cls.extend(CardEnc.equals(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
    def le1(lits):
        cls.extend(CardEnc.atmost(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)

    cls.append([F(0, 0)])
    for x in range(1, q):
        eq1([F(x, v) for v in Ilist])
    for v in Ilist:
        cls.extend(CardEnc.equals(lits=[F(x, v) for x in range(1, q)], bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)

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

    fixed = [(e1, e1), (e2, e1), (e1pe2, e2)]
    if sub == 'y3':
        fixed.append((e3, e2))
    elif sub.startswith('yin='):
        a, b = map(int, sub.split('=')[1].split(','))
        fixed.append((num([a, b, 0]), e2))
    elif sub == 'none':
        pass
    elif sub == 'kontrolle':
        fixed = []
    else:
        raise ValueError(sub)

    for x, v in fixed:
        cls.append([F(x, v)])
        for vv in Ilist:
            if vv != v:
                cls.append([-F(x, vv)])
    return pool, F, cls

def solve_one(orb_idx, Ilist, sub, drat_path=None):
    t0 = time.time()
    pool, F, cls = build_cnf(Ilist, sub)
    print(f"[q=27 4-orb] orb={orb_idx} sub={sub}: vars={pool.top} cls={len(cls)} (build {time.time()-t0:.2f}s)", flush=True)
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
    orbits = check_theorem_and_get_orbits()
    if sys.argv[1] == 'list':
        for i, I in enumerate(orbits):
            print(f"orbit {i}: I={I}")
        return
    orb_idx = int(sys.argv[1])
    sub = sys.argv[2] if len(sys.argv) > 2 else 'none'
    drat_dir = sys.argv[3] if len(sys.argv) > 3 else None
    subs = ['y3', 'yin=2,0', 'yin=0,2', 'yin=1,2', 'yin=2,1', 'yin=2,2'] if sub == 'all' else [sub]
    for s_name in subs:
        dp = f"{drat_dir}/q27_orb{orb_idx}_{s_name.replace('=','').replace(',','_')}.drat" if drat_dir else None
        solve_one(orb_idx, orbits[orb_idx], s_name, dp)

if __name__ == '__main__':
    main()
