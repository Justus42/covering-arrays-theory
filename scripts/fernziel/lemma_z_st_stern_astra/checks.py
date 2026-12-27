"""Deterministische Kontrollen der Formeln, keine Existenzsuche."""
from itertools import combinations
from math import comb


def require(test):
    if not test:
        raise AssertionError


def moments(p):
    def L(i, j):
        return pow(comb(2*i, i), -1, p) if i == j else 0

    for i in range(p-2):
        for j in range(p-2-i):
            require(((4*i-2)*L(i, j+1) - i*L(i-1, j)) % p == 0)
    previous = 1
    for k in range(1, (p-1)//2+1):
        value = sum(comb(k, j)*(-1)**(k-j)*4**j*L(j, j)
                    for j in range(k+1)) % p
        require(((2*k-1)*value + (2*k-3)*previous) % p == 0 and value)
        previous = value


def cubic(p):
    # K = (1,t,t³). W = z-Achse und zwei Punkte mit erster Koordinate 0.
    W = [(0, 0, t) for t in range(p)] + [(0, 1, 0), (0, 2, 1)]
    core = W[:-2]
    pencils = [set() for _ in range(p)]
    for s, t in combinations(range(p), 2):
        slope = (s*s+s*t+t*t) % p
        for u in (s, t):
            pencils[u].add(slope)
        intercept = (s**3-slope*s) % p
        values = [(z-slope*y-intercept*x) % p for x, y, z in W]
        require(len(set(values)) == p and len(set(values[:len(core)])) == p)
    sizes = list(map(len, pencils))
    require(min(sizes) >= (p-1)//2 and max(sizes) <= (p+1)//2)
    return min(sizes), max(sizes)


def norm_curve(p):
    # Test der Schnitte aus Lemma 8 über alle Sekanten, per Vandermonde.
    from math import prod
    for points in combinations(range(p), 4):
        require(prod(t-s for s, t in combinations(points, 2)) % p != 0)
    require(min([p//2] + [n+comb(p-n, 2) for n in range(p)]) == p//2)


for prime in (11, 13, 17, 29, 43):
    moments(prime)
    norm_curve(prime)
    print(f"p={prime}  Momente und Lemma 8 OK  Kubik min/max={cubic(prime)}")
