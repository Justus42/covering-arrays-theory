"""Minimal CNF builder (std-lib only) used by f3_gen.py and f4a_gen.py."""
from itertools import combinations, product

class CNF:
    def __init__(self):
        self.nv = 0
        self.cl = []
    def new(self):
        self.nv += 1
        return self.nv
    def add(self, c):
        self.cl.append(list(c))
    def at_most_k_seq(self, xs, k):
        """Sinz sequential counter: sum(xs) <= k. Auxiliary s[i][j] <=> 'at least j+1 of xs[0..i] true' (one direction)."""
        n = len(xs)
        if k >= n:
            return
        if k == 0:
            for x in xs:
                self.add([-x])
            return
        s = [[self.new() for _ in range(k)] for _ in range(n - 1)]
        self.add([-xs[0], s[0][0]])
        for j in range(1, k):
            self.add([-s[0][j]])
        for i in range(1, n - 1):
            self.add([-xs[i], s[i][0]])
            self.add([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.add([-xs[i], -s[i - 1][j - 1], s[i][j]])
                self.add([-s[i - 1][j], s[i][j]])
            self.add([-xs[i], -s[i - 1][k - 1]])
        self.add([-xs[n - 1], -s[n - 2][k - 1]])
    def at_least_k_seq(self, xs, k):
        """sum(xs) >= k  <=>  sum(not xs) <= n-k."""
        self.at_most_k_seq([-x for x in xs], len(xs) - k)
    def even_parity(self, xs):
        """Direct encoding: forbid every odd-weight assignment of xs (2^(n-1) clauses)."""
        n = len(xs)
        for bits in product((0, 1), repeat=n):
            if sum(bits) % 2 == 1:
                # clause excluding exactly this assignment
                self.add([(-x if b else x) for x, b in zip(xs, bits)])
    def write(self, path, comments=()):
        with open(path, 'w') as f:
            for c in comments:
                f.write('c ' + c + '\n')
            f.write('p cnf %d %d\n' % (self.nv, len(self.cl)))
            for c in self.cl:
                f.write(' '.join(map(str, c)) + ' 0\n')
