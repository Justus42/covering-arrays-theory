"""Simultane LP-Tests mit fester Grundauswahl, Spaltennummern ab null."""
import sys
from itertools import combinations, product

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

sys.dont_write_bytecode = True
from check import ROOT, fable


def test(rows, u, v):
    q = len(rows[0]) - 2
    P, Q = q**(q-1), q**(q-2)
    words = fable.all_words(q)
    base = {}
    for r in rows:
        x = tuple(t for j, t in enumerate(r) if j not in (u, v))
        base.setdefault(x, (r[u], r[v]))
    assert len(base) == len(words)
    old = list(combinations(range(q), 2))

    def face(x, ij):
        return tuple(t for j, t in enumerate(x) if j not in ij)

    # Spalten 0 für d, 1..2q für die Streifenüberschüsse, danach Zeilen.
    cols = []
    holes = {}
    for label in product(range(q), repeat=2):
        layer = [x for x in words if base[x] == label]
        illegal = [{fable.drop(x, j) for x in layer} for j in range(q)]
        for ij in old:
            hit = {face(x, ij) for x in layer}
            for y in product(range(q), repeat=q-2):
                if y not in hit:
                    holes[label, ij, y] = []
        for x in words:
            if any(a == b for a, b in zip(label, base[x])):
                continue
            if any(fable.drop(x, j) in illegal[j] for j in range(q)):
                continue
            idx = 1 + 2*q + len(cols)
            cols.append((x, label))
            for ij in old:
                key = label, ij, face(x, ij)
                if key in holes:
                    holes[key].append(idx)
    assert all(holes.values())
    n = 1 + 2*q + len(cols)
    eq = np.zeros((1 + 2*q, n))
    eq[0, 0] = 1
    eq[0, 1+2*q:] = -1
    rhs = np.zeros(1 + 2*q)
    cuts = []
    for side, a in product(range(2), range(q)):
        i = 1 + q*side + a
        eq[i, i] = 1
        eq[i, 1+2*q:] = [-int(y[side] == a) for x, y in cols]
        stripe = [(x, y[1-side]) for x, y in base.items() if y[side] == a]
        rhs[i] = len(stripe) - P
        adj = fable.conflict_masks([x + (b,) for x, b in stripe])
        mask = fable.greedy_kernel(adj, range(len(adj)))
        K = dict(stripe[j] for j in fable.bits(mask))
        z = fable.Kern(q, K, words)
        assert z.bilanz_ok
        # Dot (3), Fable A, Fable 2, jeweils als untere Schranke.
        cuts.append(({0: q}, q*(q-1)*(Q-z.h) + z.E))
        cuts.append(({0: q}, z.G + z.S2))
        cuts.append(({0: 2*q, i: 2*q*(q-1)+2}, q*(q-1)*(2*Q-z.h)))
    tasks = [(dict.fromkeys(ids, 1), 1) for ids in holes.values()]
    # Alte Translationen, die beide Anker des Vertreters erhalten.
    # Mittelung lässt d und sämtliche c unverändert.
    def shift(x, t):
        return tuple((a+b) % q for a, b in zip(x, t))

    zero = words[0]
    group = [t for t in words if base[t] == base[zero]
             and all(base[shift(x, t)] == base[x] for x in words)]
    rep = {}
    for x in words:
        if x not in rep:
            for t in group:
                rep[shift(x, t)] = x
    m = 1 + 2*q
    orbit = {}
    ids = list(range(m))
    for x, label in cols:
        ids.append(orbit.setdefault((rep[x], label), m+len(orbit)))
    assert len(orbit) * len(group) == len(cols)
    lift = coo_matrix((np.ones(n), (np.arange(n), ids)), shape=(n, m+len(orbit))).tocsr()
    eq = eq @ lift
    n = lift.shape[1]
    objective = np.zeros(n)
    objective[0] = 1
    bounds = [(0, None)] * (1 + 2*q) + [(0, 1)] * len(orbit)

    def solve(cons):
        ii, jj, vv = zip(*((i, j, -val) for i, (row, _) in enumerate(cons)
                           for j, val in row.items()))
        A = coo_matrix((vv, (ii, jj)), shape=(len(cons), lift.shape[0])).tocsr() @ lift
        b = -np.array([t for _, t in cons])
        lp = linprog(objective, A, b, eq, rhs, bounds, method="highs")
        assert lp.success and lp.fun <= len(rows) - q**q + 1e-6
        assert np.max(A @ lp.x - b) < 1e-6
        assert np.max(abs(eq @ lp.x - rhs)) < 1e-6
        return lp.fun

    a, b, c = map(solve, [cuts, tasks, cuts + tasks])
    assert c + 1e-6 >= max(a, b)
    print(f"N={len(rows)} anchors={u},{v} rows={len(cols)} tasks={len(tasks)}"
          f" group={len(group)} cuts={a:.6f} cover={b:.6f} joint={c:.6f} joint/Q={c/Q:.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions erforderlich")
    for idx in (0, 4, 5, 6):
        rows = fable.read_array(ROOT / fable.ARRAYS[idx])
        for u, v in combinations(range(5), 2):
            test(rows, u, v)
    rows = fable.read_array(ROOT / "results/phase7/CA_4250_5_7_5.txt")
    for v in range(1, 7):
        test(rows, 0, v)
    test(rows, 5, 6)
