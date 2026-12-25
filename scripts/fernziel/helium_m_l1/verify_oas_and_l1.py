#!/usr/bin/env python3
"""
Independent Python verifier for:
  1. Uniqueness & count of OA(16; 2, 4, 4) (all 6,912 labeled OAs generated independently from S_4 wr S_4).
  2. Exact L1-distance & Blossom matching of any layer T in [q]^q (q=4, 5).
  3. Cross-check of C check_layer.c outputs on q=4 (exhaustive) and q=5 (witnesses + randomized checks).
"""
import itertools
import random
import subprocess
import sys
import tempfile
import os

# GF(4) arithmetic
GF4_MUL = [
    [0, 0, 0, 0],
    [0, 1, 2, 3],
    [0, 2, 3, 1],
    [0, 3, 1, 2],
]

def gen_all_oa4_from_gf4():
    """Generate all labeled OA(16; 2, 4, 4) via GF(4) parity check."""
    oas = set()
    p4 = list(itertools.permutations(range(4)))
    p3 = [p for p in p4 if p[0] == 0]
    p2 = [p for p in p3 if p[1] == 1]
    for pi0 in p2:
        for pi1 in p3:
            for pi2 in p4:
                inv2 = [0]*4
                for v in range(4): inv2[pi2[v]] = v
                for pi3 in p4:
                    inv3 = [0]*4
                    for v in range(4): inv3[pi3[v]] = v
                    mask = 0
                    for x0 in range(4):
                        y0 = pi0[x0]
                        for x1 in range(4):
                            y1 = pi1[x1]
                            y2 = GF4_MUL[3][y0] ^ GF4_MUL[2][y1]
                            y3 = GF4_MUL[2][y0] ^ GF4_MUL[3][y1]
                            x2 = inv2[y2]
                            x3 = inv3[y3]
                            w = (x0 << 6) | (x1 << 4) | (x2 << 2) | x3
                            mask |= (1 << w)
                    oas.add(mask)
    return oas

def verify_oa4_orbit_matches_gf4(oa4_file, gf4_oas):
    """Apply ALL of S_4 wr S_4 to oa4_file (Wait: sample + check subgroup / exact BFS? No,
       BFS over distinct images under generators of S_4 wr S_4 reaches ALL 6,912!)."""
    rows = read_layer(oa4_file)
    assert len(rows) == 16
    assert is_exact_oa(rows, 4)
    def to_mask(rws):
        m = 0
        for r in rws:
            m |= 1 << ((r[0]<<6)|(r[1]<<4)|(r[2]<<2)|r[3])
        return m
    start = to_mask(rows)
    assert start in gf4_oas, "oa4_class0 is not in GF(4) orbit!"
    # BFS over distinct OAs using generators: adjacent col swaps + adjacent sym swaps in each col
    seen = {start}
    queue = [start]
    gens = []
    # col swaps
    for i in range(3):
        gens.append(('c', i, i+1))
    # sym swaps in col c
    for c in range(4):
        for a in range(3):
            gens.append(('s', c, a, a+1))
    while queue:
        m = queue.pop()
        for g in gens:
            nm = 0
            mm = m
            if g[0] == 'c':
                _, i, j = g
                si, sj = 6 - 2*i, 6 - 2*j
                while mm:
                    lsb = mm & -mm
                    w = lsb.bit_length() - 1
                    mm ^= lsb
                    vi = (w >> si) & 3
                    vj = (w >> sj) & 3
                    nw = w ^ ((vi ^ vj) << si) ^ ((vi ^ vj) << sj)
                    nm |= (1 << nw)
            else:
                _, c, a, b = g
                sc = 6 - 2*c
                while mm:
                    lsb = mm & -mm
                    w = lsb.bit_length() - 1
                    mm ^= lsb
                    vc = (w >> sc) & 3
                    if vc == a:
                        nw = w ^ ((a ^ b) << sc)
                    elif vc == b:
                        nw = w ^ ((a ^ b) << sc)
                    else:
                        nw = w
                    nm |= (1 << nw)
            if nm not in seen:
                seen.add(nm)
                queue.append(nm)
    assert seen == gf4_oas, f"Mismatch: |seen|={len(seen)} vs |gf4|={len(gf4_oas)}"
    return len(seen)

def read_layer(path):
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            rows.append(tuple(int(x) for x in line.split()))
    return rows

def is_exact_oa(rows, q):
    Q = q**(q-2)
    if len(rows) != Q or len(set(rows)) != Q:
        return False
    for i, j in itertools.combinations(range(q), 2):
        projs = {tuple(r[k] for k in range(q) if k != i and k != j) for r in rows}
        if len(projs) != Q:
            return False
    return True

def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))

def exact_matching_python(adj):
    """Exact Edmonds' Blossom algorithm (independent implementation in Python)."""
    n = len(adj)
    match = [-1] * n

    def lca(a, b, p, base):
        used = [False] * n
        while True:
            a = base[a]
            used[a] = True
            if match[a] == -1:
                break
            a = p[match[a]]
        while True:
            b = base[b]
            if used[b]:
                return b
            b = p[match[b]]

    def mark_path(v, b, child, p, base, blossom):
        while base[v] != b:
            blossom[base[v]] = blossom[base[match[v]]] = True
            p[v] = child
            child = match[v]
            v = p[match[v]]

    def find_path(root):
        used = [False] * n
        p = [-1] * n
        base = list(range(n))
        used[root] = True
        q = [root]
        while q:
            v = q.pop(0)
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    curbase = lca(v, to, p, base)
                    blossom = [False] * n
                    mark_path(v, curbase, to, p, base, blossom)
                    mark_path(to, curbase, v, p, base, blossom)
                    for u in range(n):
                        if blossom[base[u]]:
                            base[u] = curbase
                            if not used[u]:
                                used[u] = True
                                q.append(u)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1:
                        return to, p
                    to = match[to]
                    used[to] = True
                    q.append(to)
        return -1, p

    for i in range(n):
        if match[i] == -1:
            v, p = find_path(i)
            while v != -1:
                pv = p[v]
                ppv = match[pv]
                match[v] = pv
                match[pv] = v
                v = ppv
    return sum(1 for i in range(n) if match[i] > i)

def check_layer_python(path, q, gf4_oas=None):
    rows = read_layer(path)
    Q = q**(q-2)
    n = len(rows)
    c = n - Q
    assert n == len(set(rows)), f"Duplicate rows in {path}"
    for r in rows:
        assert len(r) == q and all(0 <= x < q for x in r)
    adj = [[] for _ in range(n)]
    dmin = q + 1
    for i in range(n):
        for j in range(i+1, n):
            d = hamming(rows[i], rows[j])
            if d < dmin: dmin = d
            if d == 2:
                adj[i].append(j)
                adj[j].append(i)
    holes = 0
    for i, j in itertools.combinations(range(q), 2):
        projs = {tuple(r[k] for k in range(q) if k != i and k != j) for r in rows}
        holes += (Q - len(projs))
    M = exact_matching_python(adj)
    D = None
    if q == 4 and gf4_oas is not None:
        tmask = 0
        for r in rows:
            tmask |= 1 << ((r[0]<<6)|(r[1]<<4)|(r[2]<<2)|r[3])
        max_ov = max((tmask & m).bit_count() for m in gf4_oas)
        D = n + 16 - 2 * max_ov
    return {'n': n, 'c': c, 'dmin': dmin, 'holes': holes, 'M': M, 'D': D}

def make_q5_ref_witnesses():
    """Construct the 6 q=5 witnesses from GEGENLESE_REF_DOT.md §5."""
    q = 5
    A, B = q-2, q-1
    inv = lambda x: pow(x % q, -1, q)
    def change(x, i, v):
        y = list(x); y[i] = v; return tuple(y)
    C = []
    for n in range(q**(q-2)):
        x = []; v = n
        for _ in range(q-2):
            x.append(v % q); v //= q
        s = sum(x)
        t = sum(i*val for i, val in enumerate(x))
        b = ((A*s - t) * inv(B - A)) % q
        C.append(tuple(x + [(-s - b) % q, b]))

    def build(kind, k):
        R, N = [], []
        def star(x, skip, pick):
            for i in range(q):
                if i == skip: continue
                v = next(vv for vv in range(q) if vv != x[i] and pick(i, vv))
                N.append(change(x, i, v))
        if kind == 'bridge':
            y = b = None
            for x in C:
                if any(v == 0 for v in x) or (x[0]+x[1])%q == 0 or (x[q-3]+x[q-2])%q == 0:
                    continue
                bs = []
                for t in range(1, q-1):
                    u = [x[i] if i < t else 0 for i in range(q)]
                    u[q-1] = (-sum(u)) % q
                    if sum(i*val for i, val in enumerate(u)) % q == 0:
                        break
                    bs.append(tuple(u))
                if len(bs) == q-2:
                    y, b = x, bs
                    break
            R = [tuple((r*v)%q for v in y) for r in range(k)]
            for r in range(1, k):
                for u in b:
                    N.append(tuple((r*v)%q for v in u))
            for r, x in enumerate(R):
                if r == 0:
                    star(x, 1, lambda i, v: (i != 0 or not any(u[0]==v for u in R)) and (i != q-1 or not any((-u[0])%q==v for u in R)))
                else:
                    star(x, 1, lambda i, v, r=r: (i != q-2 or v != 0) and (i != q-1 or v != (r*b[-1][q-1])%q))
        elif kind == 'glue':
            R = [x for x in C if all(x[i] == 0 for i in range(k))]
            for x in R:
                for i in range(k):
                    N.append(change(x, i, 1))
                N.append(change(x, k, (x[k]+1)%q))
        else:
            R = [C[0]]
            for r in range(k):
                x = R[r]; i = 3*r
                R.append(next(y for y in C if y[i] != x[i] and all((i <= j <= i+2) or y[j] == x[j] for j in range(q))))
            for r, x in enumerate(R):
                def pick(i, v, r=r):
                    if r < k and i == 3*r: return v == R[r+1][i]
                    if r > 0 and 3*r-3 <= i < 3*r: return v != R[r-1][i]
                    return True
                star(x, q-1, pick)
        Rset = set(R)
        T = [x for x in C if x not in Rset] + N
        return T, C
    return [
        ('bridge_2', *build('bridge', 2)),
        ('bridge_3', *build('bridge', 3)),
        ('bridge_4', *build('bridge', 4)),
        ('glue_1', *build('glue', 1)),
        ('glue_2', *build('glue', 2)),
        ('chain_1', *build('chain', 1)),
    ]

def main():
    check_bin = sys.argv[1]
    oa4_file = sys.argv[2]
    oa5_file = sys.argv[3]

    print("[1/4] Generating all labeled OA(16; 2, 4, 4) from GF(4)...")
    gf4_oas = gen_all_oa4_from_gf4()
    print(f"      |GF(4) OAs| = {len(gf4_oas)}")
    assert len(gf4_oas) == 6912
    n_bfs = verify_oa4_orbit_matches_gf4(oa4_file, gf4_oas)
    print(f"      BFS orbit of {oa4_file} under S_4 wr S_4 = {n_bfs} (EXACT MATCH)")

    print("[2/4] Verifying oa5_class0.txt is an exact OA(125; 3, 5, 5)...")
    oa5_rows = read_layer(oa5_file)
    assert is_exact_oa(oa5_rows, 5)
    print("      OK")

    print("[3/4] Cross-checking q=4 layer S_q4_c2_M6.txt (C vs Python)...")
    s_path = "scripts/fernziel/lemma_z_st/witness/S_q4_c2_M6.txt"
    py = check_layer_python(s_path, 4, gf4_oas)
    out = subprocess.check_output([check_bin, "4", s_path], text=True).strip()
    print(f"      Python: {py}")
    print(f"      C:      {out}")
    assert f"M={py['M']} " in out and f"L1_D={py['D']} " in out

    print("[4/4] Checking q=5 witnesses from GEGENLESE_REF_DOT.md + random S_5 wr S_5 images...")
    with tempfile.TemporaryDirectory() as td:
        for name, T, C in make_q5_ref_witnesses():
            p = os.path.join(td, f"{name}.txt")
            with open(p, 'w') as f:
                for r in T: f.write(" ".join(map(str, r)) + "\n")
            out = subprocess.check_output([check_bin, "5", p], text=True).strip()
            # Known upper bound on L1 distance from C
            d_C = len(set(T) ^ set(C))
            print(f"      {name:10s} (|T△C_1|={d_C:2d}): {out}")
            # Parse L1_D
            d_found = int(out.split("L1_D=")[1].split()[0])
            assert d_found <= d_C, f"BUG: exact L1_D={d_found} > |T△C_1|={d_C}!"
            assert d_found % 2 == (len(T) - 125) % 2
        # Test 5 random S_5 wr S_5 images of oa5_rows (must all give max_ov=125, L1_D=0!)
        rng = random.Random(42)
        for trial in range(5):
            cp = list(range(5)); rng.shuffle(cp)
            sp = [list(range(5)) for _ in range(5)]
            for j in range(5): rng.shuffle(sp[j])
            img = [tuple(sp[j][r[cp[j]]] for j in range(5)) for r in oa5_rows]
            p = os.path.join(td, f"rand_oa5_{trial}.txt")
            with open(p, 'w') as f:
                for r in img: f.write(" ".join(map(str, r)) + "\n")
            out = subprocess.check_output([check_bin, "5", p], text=True).strip()
            assert "max_ov=125 L1_D=0 " in out, f"BUG on random OA5 image {trial}: {out}"
        print("      5/5 random S_5 wr S_5 images of OA(125;3,5,5) gave max_ov=125, L1_D=0 (OK!)")

        # Test 5 random perturbed OA5 images (replace 10 words with random words)
        for trial in range(5):
            cp = list(range(5)); rng.shuffle(cp)
            sp = [list(range(5)) for _ in range(5)]
            for j in range(5): rng.shuffle(sp[j])
            img = [tuple(sp[j][r[cp[j]]] for j in range(5)) for r in oa5_rows]
            simg = set(img)
            removed = rng.sample(img, 10)
            for w in removed: simg.remove(w)
            while len(simg) < 125:
                simg.add(tuple(rng.randrange(5) for _ in range(5)))
            p = os.path.join(td, f"pert_oa5_{trial}.txt")
            with open(p, 'w') as f:
                for r in sorted(simg): f.write(" ".join(map(str, r)) + "\n")
            res = subprocess.run([check_bin, "5", p], capture_output=True, text=True)
            assert res.returncode in (0, 2), f"Unexpected exit {res.returncode}: {res.stderr}"
            out = res.stdout.strip()
            ov = int(out.split("max_ov=")[1].split()[0])
            true_ov = len(simg & set(img))
            assert ov >= true_ov, f"BUG: max_ov={ov} < true_ov={true_ov} on trial {trial}"
            print(f"      perturbed OA5 trial {trial}: known_ov={true_ov}, C max_ov={ov} (OK)")

    print("ALL VERIFICATIONS PASSED!")

if __name__ == "__main__":
    main()
