#!/usr/bin/env python3
"""Independent verification of:
1. All spread classes in cls3.txt and cls5.txt (4x4 determinant skew check).
2. Exact bijection between our Q+(5,5) spread classes (cls5.txt) and Fable's c25.txt
   (up to GL(4,5) renormalization), comparing stabilizer orders and class sizes.
3. Full 6x6 determinant check of ALL C(q+1, 3) triples of the pseudo-conic in PG(5,3)
   (120 triples) and PG(5,5) (2,600 triples).
4. Completeness check of pv5_direct_out5.txt (all 21 classes, all 49 line orbits,
   sum of orbit sizes = 21 * 26 = 546).
"""
import os, re, sys

def det2(m, p):
    return (m[0]*m[3] - m[1]*m[2]) % p

def msub(x, y, p):
    return tuple((x[i] - y[i]) % p for i in range(4))

def mmul(x, y, p):
    return (
        (x[0]*y[0] + x[1]*y[2]) % p,
        (x[0]*y[1] + x[1]*y[3]) % p,
        (x[2]*y[0] + x[3]*y[2]) % p,
        (x[2]*y[1] + x[3]*y[3]) % p,
    )

def minv(x, p):
    d = det2(x, p)
    assert d != 0
    di = pow(d, p - 2, p)
    return ((x[3]*di) % p, (-x[1]*di) % p, (-x[2]*di) % p, (x[0]*di) % p)

def parse_cls(path):
    with open(path) as f:
        toks = f.read().split()
    it = iter(toks)
    p = int(next(it))
    q = p * p
    classes = []
    for tok in it:
        assert tok == 'C'
        cid = int(next(it)); reg = int(next(it)); sz = int(next(it))
        stab = int(next(it)); norb = int(next(it))
        assert next(it) == 'L'
        orbs = [(int(next(it)), int(next(it))) for _ in range(norb)]
        assert next(it) == 'M'
        mats = [tuple(int(next(it)) for _ in range(4)) for _ in range(q)]
        classes.append((cid, reg, sz, stab, orbs, mats))
    return p, classes

def verify_spread_mats(p, mats):
    q = p * p
    assert len(mats) == q
    for i in range(q):
        for j in range(i + 1, q):
            assert det2(msub(mats[i], mats[j], p), p) != 0
    # Verify distinct first rows (covering all of F_p^2)
    frows = {(m[0], m[1]) for m in mats}
    assert len(frows) == q

def pgl2(p):
    out = []
    for a in range(p):
        for b in range(p):
            if not (a == 1 or (a == 0 and b == 1)):
                continue
            for c in range(p):
                for d in range(p):
                    m = (a, b, c, d)
                    if det2(m, p) != 0:
                        out.append(m)
    return out

def canon_spread(p, mats, pgl):
    q = p * p
    # Build all q+1 components: mats + INF
    comps = list(mats) + [None]
    best = None
    for A in range(q + 1):
        # Map A -> INF
        if A == q:
            S1 = list(comps)
        else:
            al = comps[A]
            S1 = []
            for c in range(q + 1):
                if c == A:
                    S1.append(None)
                elif comps[c] is None:
                    S1.append((0, 0, 0, 0))
                else:
                    S1.append(minv(msub(comps[c], al, p), p))
        for B in range(q + 1):
            if B == A:
                continue
            be = S1[B]
            S2 = [None if x is None else msub(x, be, p) for x in S1]
            for C in range(q + 1):
                if C == A or C == B:
                    continue
                gi = minv(S2[C], p)
                fin = [mmul(gi, x, p) for x in S2 if x is not None]
                for P in pgl:
                    Pi = minv(P, p)
                    # Canonical key: sorted list of normalized matrices
                    arr = [None] * q
                    for x in fin:
                        y = mmul(mmul(P, x, p), Pi, p)
                        arr[y[0]*p + y[1]] = y[2]*p + y[3]
                    key = tuple(arr)
                    if best is None or key < best:
                        best = key
    return best

def verify_orbits_witness(p, mats, orbs):
    """For each spread class, verify that orb reps are pairwise inequivalent under Stab(S)
    and that every line in 0..q is mapped to some rep (actually check orbit sizes match
    a completely independent stabilizer action computation!)."""
    q = p * p
    pgl = pgl2(p)
    lookup = {(m[0], m[1]): (m[2], m[3]) for m in mats}
    comps = list(mats) + [None]
    par = list(range(q + 1))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    def uni(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            if rx < ry: par[ry] = rx
            else: par[rx] = ry
    # Only need to check A mapped to INF=q (by transitivity of PGL(2,p) conjugation, B=0, C=I).
    # Count exact stabilizer size up to scalars (i.e. in PGL(4,p)) as well!
    pstab = 0
    for A in range(q + 1):
        if A == q:
            S1 = list(comps)
        else:
            al = comps[A]
            S1 = [None if c == A else ((0,0,0,0) if comps[c] is None else minv(msub(comps[c], al, p), p))
                  for c in range(q + 1)]
        for B in range(q + 1):
            if B == A: continue
            be = S1[B]
            S2 = [None if x is None else msub(x, be, p) for x in S1]
            for C in range(q + 1):
                if C == A or C == B: continue
                gi = minv(S2[C], p)
                T = [None if x is None else mmul(gi, x, p) for x in S2]
                for P in pgl:
                    Pi = minv(P, p)
                    ok = True
                    for c in range(q + 1):
                        if T[c] is None: continue
                        y = mmul(mmul(P, T[c], p), Pi, p)
                        if lookup[(y[0], y[1])] != (y[2], y[3]):
                            ok = False
                            break
                    if ok:
                        pstab += 1
                        uni(A, q)
                        for c in range(q + 1):
                            if T[c] is None:
                                img = q
                            else:
                                y = mmul(mmul(P, T[c], p), Pi, p)
                                img = y[0]*p + y[1]
                            uni(c, img)
    groups = {}
    for i in range(q + 1):
        r = find(i)
        groups.setdefault(r, []).append(i)
    got = sorted((min(v), len(v)) for v in groups.values())
    exp = sorted(orbs)
    assert got == exp, f"Orbit mismatch: got {got}, exp {exp}"
    return pstab * (p - 1)

def det6(M, p):
    A = [list(row) for row in M]
    for col in range(6):
        piv = None
        for r in range(col, 6):
            if A[r][col] % p != 0:
                piv = r
                break
        if piv is None:
            return 0
        A[col], A[piv] = A[piv], A[col]
        inv = pow(A[col][col] % p, p - 2, p)
        for r in range(col + 1, 6):
            if A[r][col] % p != 0:
                f = (A[r][col] * inv) % p
                for c in range(col, 6):
                    A[r][c] = (A[r][c] - f * A[col][c]) % p
    return 1

def verify_full_conic(p):
    d = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
    def fmul(x, y): return ((x[0]*y[0] + d*x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0]) % p)
    lines = []
    for a in range(p):
        for b in range(p):
            s = (a, b)
            s2 = fmul(s, s)
            as1 = fmul((0, 1), s)
            as2 = fmul((0, 1), s2)
            lines.append(([1,0,s[0],s[1],s2[0],s2[1]], [0,1,as1[0],as1[1],as2[0],as2[1]]))
    lines.append(([0,0,0,0,1,0], [0,0,0,0,0,1]))
    n = len(lines)
    ntrip = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                assert det6(list(lines[i]) + list(lines[j]) + list(lines[k]), p) == 1
                ntrip += 1
    print(f"CONIC p={p}: all {ntrip} / {n*(n-1)*(n-2)//6} full 6x6 determinants nonzero OK")

def check_pv5_output(cls_path, out_path):
    p, classes = parse_cls(cls_path)
    expected = {}
    for cid, reg, sz, stab, orbs, mats in classes:
        for oi, (rep, osz) in enumerate(orbs):
            expected[(cid, oi)] = (reg, rep, osz)
    seen = {}
    nonreg_sols = 0
    reg_sols = 0
    with open(out_path) as f:
        for line in f:
            if not line.startswith("CASE "):
                continue
            m = re.match(
                r"CASE cls=\s*(\d+) reg=(\d+) orb=\s*(\d+) line=\s*(\d+) orbesz=\s*(\d+) sols=(\d+) max_depth=(\d+) nodes=(\d+) quad=(-?\d+)",
                line.strip()
            )
            assert m, f"Bad line: {line}"
            cid, reg, oi, rep, osz, sols, md, nodes, quad = map(int, m.groups())
            assert (cid, oi) in expected and (cid, oi) not in seen
            assert expected[(cid, oi)] == (reg, rep, osz)
            seen[(cid, oi)] = (sols, md, nodes, quad)
            if reg:
                reg_sols += sols
                assert sols == 1 and quad == 1, f"Unexpected regular case: {line}"
            else:
                nonreg_sols += sols
                assert sols == 0, f"FOUND NON-REGULAR PSEUDO-OVAL: {line}"
    assert set(seen.keys()) == set(expected.keys()), f"Missing cases: {set(expected) - set(seen)}"
    total_pairs = sum(x[2] for x in expected.values())
    assert total_pairs == len(classes) * (p*p + 1)
    print(f"COVERAGE p={p}: {len(classes)} classes, {len(seen)} orbits, {total_pairs} (spread,line) pairs ALL verified; reg_sols={reg_sols} (quad=1), nonreg_sols={nonreg_sols}")

def compare_with_fable(cls5_path, fable_c25_path):
    p, classes = parse_cls(cls5_path)
    pgl = pgl2(p)
    # Build canonical map for our 21 classes
    ours = {}
    for cid, reg, sz, stab, orbs, mats in classes:
        verify_spread_mats(p, mats)
        key = canon_spread(p, mats, pgl)
        assert key not in ours, f"Duplicate class in cls5.txt!"
        ours[key] = (cid, reg, sz, stab)
    # Parse Fable's c25.txt
    fable_keys = set()
    with open(fable_c25_path) as f:
        for line in f:
            parts = line.split(':')
            fid, fsz = map(int, parts[0].split())
            g = list(map(int, parts[1].split()))
            mats = [(v // p, v % p, g[v] // p, g[v] % p) for v in range(p * p)]
            key = canon_spread(p, mats, pgl)
            assert key in ours, f"Fable class {fid} missing from cls5.txt!"
            cid, reg, sz, stab = ours[key]
            assert sz == fsz, f"Size mismatch for Fable {fid} vs ours {cid}: {fsz} vs {sz}"
            fable_keys.add(key)
    assert len(fable_keys) == len(ours) == 21
    print("BIJECTION cls5.txt <-> Fable c25.txt: 21/21 classes match (exact GL(4,5) equivalence and sizes)")

if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    verify_full_conic(3)
    verify_full_conic(5)
    for cp in ("cls3.txt", "cls5.txt"):
        path = os.path.join(base, cp)
        p, classes = parse_cls(path)
        for cid, reg, sz, stab, orbs, mats in classes:
            verify_spread_mats(p, mats)
            if p == 3:
                st = verify_orbits_witness(p, mats, orbs)
                assert st == stab
        print(f"SPREADS {cp}: {len(classes)} classes verified (sum sizes={sum(c[2] for c in classes)})")
    # Independent orbit check for cls5.txt (quick: verify all 21 stabilizer sizes and orbits? ~15s in Python - skip if arg --fast)
    if "--full-orbits" in sys.argv:
        p, classes = parse_cls(os.path.join(base, "cls5.txt"))
        for cid, reg, sz, stab, orbs, mats in classes:
            st = verify_orbits_witness(p, mats, orbs)
            assert st == stab, f"cls {cid}: stab {st} vs {stab}"
        print("ORBITS cls5.txt: all 21 classes stabilizer & line-orbit check OK (independent Python)")
    fable_c25 = os.path.join(base, "..", "staerke5_additiv", "c25.txt")
    if os.path.exists(fable_c25) and "--no-fable" not in sys.argv:
        compare_with_fable(os.path.join(base, "cls5.txt"), fable_c25)
    out5 = os.path.join(base, "pv5_direct_out5.txt")
    if os.path.exists(out5):
        check_pv5_output(os.path.join(base, "cls5.txt"), out5)
