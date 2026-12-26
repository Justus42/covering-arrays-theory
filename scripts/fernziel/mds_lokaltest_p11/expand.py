"""Entwickelt die drei Ziffernfolgen in die vollständige Wortliste."""
from itertools import combinations
from pathlib import Path


def rotate(T, h):
    return tuple(sorted((i + 2*h) % 10 if i < 10 else i for i in T))


def decode(keys, digits):
    return dict(zip(keys, map(int, digits), strict=True))


def expand(seed):
    triples = sorted(combinations(range(11), 3), key=lambda T: sum(1 << i for i in T))
    shifts, *links = seed.split()
    d = decode(triples, shifts)
    e = {}
    for u, digits in zip((0, 10), links, strict=True):
        base = decode((T for T in triples if u in T), digits)
        for h in range(1 if u == 10 else 5):
            i = u + 2*h
            for T, value in base.items():
                U = rotate(T, h)
                if d[U] != (d[T] + 2*h) % 10:
                    raise ValueError((T, U))
                e[i, U] = value
    for T in sorted(triples):
        for s in range(10):
            yield (*T, s, (s + d[T]) % 10, *((s + e[i, T]) % 10 if i % 2 == 0 else -1 for i in T))


if __name__ == '__main__':
    for row in expand(Path(__file__).with_name('teilmodell.txt').read_text()):
        print(*row)
