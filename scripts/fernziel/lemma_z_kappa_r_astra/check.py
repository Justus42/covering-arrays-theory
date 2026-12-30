"""Finite checks for the cube construction. No asymptotic inference."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, prod
from random import Random

import numpy as np


class Bits:
    def __init__(self, r, extra=0):
        self.axes = set(range(r))
        self.pairs = list(combinations(range(r), 2))
        self.slot = {}
        self.d = 3 * comb(r - 1, 3) + extra
        for ell in self.axes:
            slots = [(T, i) for T in combinations(sorted(self.axes - {ell}), 3)
                     for i in T]
            for bit, (T, i) in enumerate(slots):
                self.slot[ell, T, i] = bit

    def labels(self, x, A, k):
        T = tuple(sorted((*A, k)))
        out = {}
        for i, j in (A, A[::-1]):
            u = int(j > k)
            for ell in self.axes.difference(T):
                u ^= (x[ell] >> self.slot[ell, T, i]) & 1
            out[i] = u
        return out

    @cache
    def rest(self, A, ell):
        reserved = {self.slot[ell, tuple(sorted((*A, k))), i]
                    for i in A for k in self.axes.difference(A, (ell,))}
        return sorted(set(range(self.d)) - reserved)

    def complete(self, x, A, ell):
        """Fill one missing fine symbol by the construction in section 2."""
        y = dict(x)
        y[ell] = 0
        target = self.labels(y, A, ell)
        for k in self.axes.difference(A, (ell,)):
            current = self.labels(y, A, k)
            T = tuple(sorted((*A, k)))
            for i in A:
                y[ell] |= (current[i] ^ target[i]) << self.slot[ell, T, i]
        for j in self.axes.difference(A, (ell,)):
            for a, b in zip(self.rest(A, j), self.rest(A, ell), strict=True):
                y[ell] ^= ((y[j] >> a) & 1) << b
        return y

    def check_tuple(self, x, A):
        outside = sorted(self.axes.difference(A))
        assert set(x) == set(outside)
        for ell in outside:
            assert self.labels(x, A, ell) == self.labels(x, A, outside[0])
        for bits in zip(*(self.rest(A, j) for j in outside), strict=True):
            assert sum((x[j] >> b) & 1 for j, b in zip(outside, bits)) % 2 == 0


def local():
    rng = Random(449)
    for r in (4, 5, 6, 8, 12):
        model = Bits(r, extra=2)
        checks = 0
        for T in combinations(range(r), 3):
            x = {j: rng.getrandbits(model.d) for j in model.axes.difference(T)}
            halves = Counter()
            for A in combinations(T, 2):
                k, = set(T).difference(A)
                y = model.complete(x, A, k)
                model.check_tuple(y, A)
                for ell in (y if r <= 8 else [k, min(x)]):
                    assert model.complete(y, A, ell) == y
                    checks += 1
                halves.update(model.labels(y, A, k).items())
            assert halves == Counter(product(T, range(2)))
        print(f"bits r={r} d={model.d} triples={comb(r, 3)} completions={checks}")


def nibble():
    # Enumerate activations and extra vertex deletions independently.
    edges = [0b000111, 0b001011, 0b110100, 0b111000, 0b100101]
    w = [Fraction(t, 12) for t in (3, 5, 2, 4, 4)]
    eta = Fraction(1, 5)
    s = 1 - eta
    vertices = [1 << j for j in range(6)]
    keep = []
    for v in vertices:
        assert sum(t for e, t in zip(edges, w) if e & v) <= 1
        keep.append(s / prod(1-eta*t for e, t in zip(edges, w) if e & v))

    def cases(probs):
        for mask in range(1 << len(probs)):
            yield mask, prod(p if mask & (1 << j) else 1-p
                             for j, p in enumerate(probs))

    survivor = Counter()
    accepted = 0
    for mask, a in cases([eta*t for t in w]):
        active = [e for j, e in enumerate(edges) if mask & (1 << j)]
        accepted += a * sum(sum(bool(e & f) for f in active) == 1 for e in active)
        for live, c in cases(keep):
            for e in active:
                live &= ~e
            survivor[live] += a*c
    assert accepted >= eta*(1-3*eta)*sum(w)
    for U in range(64):
        empirical = sum(t for live, t in survivor.items() if live & U == U)
        predicted = s**U.bit_count()
        for e, t in zip(edges, w):
            predicted *= (1-eta*t)**min(0, 1-(e & U).bit_count())
        assert empirical == predicted
    print(f"nibble outcomes={2**(len(edges)+6)} subsets=64 expected_accepted={accepted}")


def full():
    # r=4, C={0}. Enumerate J by testing all pairs of fine symbols.
    model = Bits(4)
    rng = Random(387)
    p, L = 5, 1 << model.d
    q = p * L
    m, N = q // 2, q ** 2
    pairs = model.pairs
    outside = {A: tuple(sorted(model.axes.difference(A))) for A in pairs}

    def projection(x, A):
        return tuple(x[j] for j in outside[A])

    def lift(matrix, A):
        return matrix.reshape(tuple(1 if j in A else q for j in range(4)))

    def marginal(array, A):
        return array.sum(axis=A, dtype=np.int64)

    planted = []
    J = {A: np.zeros((q, q), dtype=np.int64) for A in pairs}
    for A in pairs:
        k, ell = outside[A]
        for a, b in product(range(L), repeat=2):
            x = {k: a, ell: b}
            labels = model.labels(x, A, k)
            if labels != model.labels(x, A, ell):
                continue
            bit_a = (a >> model.rest(A, k)[0]) & 1
            bit_b = (b >> model.rest(A, ell)[0]) & 1
            if bit_a != bit_b:
                continue
            assert model.complete(x, A, ell) == x
            J[A][a, b] = 1
            i, j = A
            right = list(range(labels[j], q, 2))
            rng.shuffle(right)
            for u, v in zip(range(labels[i], q, 2), right, strict=True):
                x[i], x[j] = u, v
                planted.append((A, tuple(x[t] for t in range(4))))
        assert np.all(J[A].sum(axis=0) == (np.arange(q) < L))
        assert np.all(J[A].sum(axis=1) == (np.arange(q) < L))
    assert len(planted) == 6 * N // (2*p)

    # All projection counts are computed from the actual list with multiplicity.
    g = {}
    Z = np.zeros((q,) * 4, dtype=np.int16)
    I = (np.arange(q) < L).astype(np.int64)
    for j in range(4):
        Z += I.reshape(tuple(q if t == j else 1 for t in range(4)))
    S = 1 - Z.astype(np.int64)
    for B in pairs:
        counts = np.zeros((q, q), dtype=np.int64)
        X = np.zeros_like(counts)
        for A, x in planted:
            counts[projection(x, B)] += 1
            if A == outside[B]:
                X[projection(x, B)] += 1
        assert np.array_equal(counts, m*J[B] + I[:, None] + I[None, :] + X)
        g[B] = 1 + m*J[B] - counts
        Z += lift(X, B)
    print(f"full r=4 p={p} q={q} points={q**4} plant={len(planted)} "
          f"Z_hist={np.bincount(Z.ravel()).tolist()}")

    # Exact inclusion-exclusion with denominator N, from all six marginals.
    F = S * N
    small = {}
    for B in pairs:
        a = N*g[B] - marginal(S, B)
        F += lift(a, B)
        for ax, j in enumerate(outside[B]):
            one = a.sum(axis=1-ax)
            assert np.all(one % q == 0)
            assert np.array_equal(small.setdefault(j, one//q), one//q)
        assert a.sum() % N == 0
        assert small.setdefault(None, a.sum()//N) == a.sum()//N
    for j in range(4):
        F -= 2 * small[j].reshape(tuple(q if t == j else 1 for t in range(4)))
    F += 3 * small[None]
    for B in pairs:
        assert np.array_equal(marginal(F, B), N*N*g[B])
    mass = Fraction(int(F.sum()), N*N)
    assert mass == N + N//(2*p) - len(planted)
    W = np.where(Z == 0, F, 0)
    assert W.min() >= 0 and W.max() <= 2*N
    before = Fraction(int(W.sum()), N*N)

    # Trim overweight projections, in lexicographic order, using integers.
    for B in pairs:
        loads = marginal(W, B)
        for i, j in zip(*np.where(loads > N*N)):
            idx = [slice(None)] * 4
            a, b = outside[B]
            idx[a], idx[b] = i, j
            face = W[tuple(idx)]
            excess = loads[i, j] - N*N
            take = np.clip(excess - face.cumsum().reshape(q, q) + face, 0, face)
            assert take.sum() == excess
            face -= take
    for B in pairs:
        loads = marginal(W, B)
        assert loads.max() <= N*N
        assert all(loads[projection(x, B)] == 0 for _, x in planted)
    print(f"signed_mass={mass} cut_mass={before} trimmed_mass={Fraction(int(W.sum()), N*N)}")

    # A finite smoke test using greedy choices instead of the asymptotic nibble.
    words, used, lines = [], set(), set()

    def keys(x):
        return [(i, x[:i] + x[i+1:]) for i in range(4)]

    def add(x):
        if not lines.isdisjoint(keys(x)):
            return False
        words.append(x)
        lines.update(keys(x))
        used.update((A, projection(x, A)) for A in pairs)
        return True

    kept = [(A, x) for A, x in planted if add(x)]
    start = rng.randrange(q**4)
    for t in range(q**4):
        z = (start + t*104729) % q**4
        if W.flat[z] == 0:
            continue
        x = tuple((z // q**i) % q for i in reversed(range(4)))
        if all((A, projection(x, A)) not in used for A in pairs):
            assert add(x)
    packed = len(words) - len(kept)
    for A in pairs:
        for proj in product(range(q), repeat=2):
            if (A, proj) in used:
                continue
            x = [0]*4
            x[outside[A][0]], x[outside[A][1]] = proj
            for x[A[0]], x[A[1]] in product(range(q), repeat=2):
                if add(tuple(x)):
                    break
            else:
                raise AssertionError("repair failed")
    assert len(used) == 6*N and len(lines) == 4*len(words)
    assert all(len({projection(x, B) for x in words}) == N for B in pairs)
    h = np.zeros((q,) * 4, dtype=np.int16)
    for x in words:
        for j in range(4):
            h[x[:j] + (slice(None),) + x[j+1:]] += 1
        h[x] -= 3
    assert h.sum() == len(words)*(1+4*(q-1))
    assert all(h[x] == 1 for x in words)
    D = int(np.maximum(h-1, 0).sum())
    pairs_at_y = int((h*(h-1)//2).sum())
    pairs_in_faces = 0
    for A in pairs:
        sizes = Counter(projection(x, A) for x in words)
        assert len(sizes) == N
        pairs_in_faces += sum(n*(n-1) for n in sizes.values())
    assert pairs_in_faces == pairs_at_y
    crosses = set()
    for A, x in kept:
        for B, y in kept:
            if A == B and x != y and projection(x, A) == projection(y, A):
                z = list(x)
                z[A[0]] = y[A[0]]
                crosses.add(tuple(z))
    assert all(h[x] >= 2 for x in crosses)
    assert D >= len(crosses)
    print(f"greedy kept={len(kept)} packed={packed} repaired={len(words)-packed-len(kept)} "
          f"epsilon={len(words)-N} crosses={len(crosses)} D={D} h_hist={np.bincount(h.ravel()).tolist()}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    local()
    nibble()
    full()
