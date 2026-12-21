"""Lemma Z, Glied. Deterministische Prüfungen an vorhandenen Arrays."""
import sys
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "lemma_z_streifen_fable"))
import streifen_pruefer as fable


def spectral(rows, q):
    """Alle Masken mit k >= s für s = 1,...,max k. Ganzzahlige Projektion."""
    n, B, N = q + 2, q**q, len(rows)
    d = N - B
    f = np.zeros((q,) * n, dtype=np.int64)
    f[tuple(np.array(rows).T)] = 1
    assert f.sum() == N
    assert all(f.sum(axis=i).max() == 1 for i in range(n))
    planes = [f.sum(axis=p) for p in combinations(range(n), 2)]
    assert all(m.min() >= 1 for m in planes)
    X = sum(int((m * (m - 1)).sum()) for m in planes)
    # B mal G und B mal Normquadrat des Restes, siehe (1).
    gap = B * (X - (q - 1) * N) - comb(q + 1, 2) * N * d
    residual = 0
    tests = defaultdict(Counter)
    for m in planes:
        a = m - 1
        top = a.copy()
        for i in range(q):
            top = q * top - top.sum(axis=i, keepdims=True)
        r = B * a - d - top
        residual += int((a * r).sum())
        assert sum(int(x)**2 for x in r.flat) == B * int((a * r).sum())
        cubes = [a.sum(axis=i, keepdims=True) for i in range(q)]
        for s in range(1, max(int(k.max()) for k in cubes) + 1):
            D = sum((k >= s).astype(np.int64) for k in cubes)
            t = tests[s]
            t["hits"] += int(((B * a - d) * D).sum())
            t["norm"] += int((D * D).sum())
            t["inc"] += int(D.sum()) // q
            assert int((top * D).sum()) == 0
            assert int(D.sum()) == q * sum(int((k >= s).sum()) for k in cubes)
    assert 0 <= residual <= 3 * gap
    for t in tests.values():
        assert t["hits"]**2 <= B * residual * t["norm"]
    # Fünferschnitte und das Momentenargument, direkt durch Varianzen.
    M = []
    for j in range(6):
        ss = sum(int((f.sum(axis=axes)**2).sum()) for axes in combinations(range(n), j))
        M.append(q**(2-j) * ss * B if j <= 2 else ss * B // q**(j-2))
        M[j] -= comb(n, j) * N**2
    assert M[2] - M[1] + M[0] == gap
    assert 3 * M[3]**2 <= gap * (4 * M[4] + 3 * M[3])
    assert 4 * M[4]**2 <= M[3] * (5 * M[5] + 4 * M[4])
    t = tests[(q + 1)//2]
    print(f"q={q} N={N} BG={gap} BZ={residual} masks={len(tests)}"
          f" M={t['inc']} U={t['norm']} B*moment5={M[5]}")


def packing(sets, limited):
    """Disjunkte Kandidatenmengen. 0/1-Packung je Label."""
    options = sorted(set(sets), key=int.bit_count)
    assert 0 not in options
    if len(options) > 40:
        from scipy.optimize import Bounds, LinearConstraint, milp
        # Eine Spalte je Aufgabe, eine Kapazitätszeile je Reparaturort.
        positions = defaultdict(list)
        for j, mask in enumerate(options):
            for i in fable.bits(mask):
                positions[i].append(j)
        n = len(options)
        mat = np.zeros((len(positions), n))
        for i, ids in enumerate(positions.values()):
            mat[i, ids] = 1
        options_mip = {"mip_rel_gap": 0.0}
        if limited:
            options_mip["node_limit"] = 1
        result = milp(-np.ones(n), integrality=1, bounds=Bounds(0, 1),
                      constraints=LinearConstraint(mat, 0, 1), options=options_mip)
        assert result.success or limited
        if result.x is None:
            taken = []
            for x in options:
                if all(not x & y for y in taken):
                    taken.append(x)
            return len(taken)
        taken = [x for x, val in zip(options, result.x) if val > 0.5]
        assert all(not a & b for a, b in combinations(taken, 2))
        assert abs(len(taken) + result.fun) < 1e-6
        return len(taken)
    adj = [sum(1 << j for j, b in enumerate(options) if a & b) for a in options]

    @cache
    def solve(mask):
        if not mask:
            return 0
        i = max(fable.bits(mask), key=lambda j: (adj[j] & mask).bit_count())
        if (adj[i] & mask).bit_count() == 1:
            return mask.bit_count()
        return max(solve(mask ^ (1 << i)), 1 + solve(mask & ~adj[i]))

    return solve((1 << len(adj)) - 1)


def stars(q, proj, words, limited):
    """Alle Lücken in alten Flächen. Auch unbenutzte zulässige Orte zählen."""
    base = {}
    for x, u, v in proj:
        base.setdefault(x, (u, v))
    assert len(base) == len(words)
    families = list(combinations(range(q), 2))
    holes = Counter()
    pack = block = max_star = 0
    for label in product(range(q), repeat=2):
        present = [x for x in words if base[x] == label]
        illegal = [{fable.drop(x, i) for x in present} for i in range(q)]
        allowed = {x: 1 << idx for idx, x in enumerate(words)
                   if all(a != b for a, b in zip(label, base[x]))
                   and all(fable.drop(x, i) not in illegal[i] for i in range(q))}
        places = []
        single = 0
        line_tasks = Counter()
        occupied = {(i, fable.drop(x, i)) for i in range(q) for x in allowed}
        for ij in families:
            def rest(x):
                return tuple(v for i, v in enumerate(x) if i not in ij)
            hit = {rest(x) for x in present}
            candidates = Counter()
            for x, bit in allowed.items():
                candidates[rest(x)] += bit
            missing = set(product(range(q), repeat=q-2)) - hit
            holes[ij] += len(missing)
            single = max(single, len(missing))
            places.extend(candidates[y] for y in missing)
            for x in words:
                if rest(x) in missing:
                    for i in ij:
                        if x[i] == 0:  # jede Gerade genau einmal
                            line_tasks[i, fable.drop(x, i)] += 1
        val = max(single, packing(places, limited))
        for line, size in line_tasks.items():
            if size >= 2 and line not in occupied:
                val = max(size, val)
                block += 1
                max_star = max(max_star, size)
        pack += val
    assert max(holes.values()) <= pack <= len(proj) - len(base)
    return max(holes.values()), pack, block, max_star


def joint(rows, q):
    words = fable.all_words(q)
    d = len(rows) - len(words)
    stats = dict(kerne=0, minA=10**9, maxS2=0, minS=10**9, min2=10**9, mech=0)
    counts = []
    for u, v in permutations(range(q + 2), 2):
        proj = [(tuple(x for i, x in enumerate(r) if i not in (u, v)), r[u], r[v])
                for r in rows]
        if u < v:
            limited = q == 5 and (u != 0 or v == 6)
            counts.append(stars(q, proj, words, limited))
            if q == 5:
                print(f"  anchors={u},{v} one,pack,blocked,max_star={counts[-1]}")
        for a in range(q):
            stripe = [(x, b) for x, y, b in proj if y == a]
            adj = fable.conflict_masks([x + (b,) for x, b in stripe])
            mask = fable.greedy_kernel(adj, range(len(adj)))
            core = dict(stripe[i] for i in fable.bits(mask))
            tag = f"{u},{v},{a}"
            kz = fable.check_core(q, d, core, words, stats, tag)
            fable.stripe_checks(q, d, len(stripe) - q**(q-1), kz, stats, tag)
            fable.mechanik(q, d, proj, stripe, mask, words, stats, tag)
    one, pack, block, size = zip(*counts)
    print(f"  cores={stats['mech']} one={max(one)} pack={min(pack)}..{max(pack)}"
          f" wins={sum(x>y for x,y in zip(pack,one))}/{len(counts)}"
          f" blocked={sum(block)} max_star={max(size)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions erforderlich")
    for path in [fable.ARRAYS[i] for i in (0, 4, 5, 6)] + ["results/phase7/CA_4250_5_7_5.txt"]:
        print(path)
        rows = fable.read_array(ROOT / path)
        q = len(rows[0]) - 2
        spectral(rows, q)
        joint(rows, q)
