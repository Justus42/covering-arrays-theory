"""Direktprüfung ohne Symmetrieannahmen. Eingabe: i j k s t c_i c_j c_k."""
from collections import Counter, defaultdict
from itertools import combinations
from expand import expand
from pathlib import Path

P = range(11)
S = range(10)
triples = set(combinations(P, 3))


def require(ok, where):
    if not ok:
        raise ValueError(where)


def check(lines):
    cells = defaultdict(list)
    by_s, by_t = Counter(), Counter()
    cliques = defaultdict(list)
    for line in lines:
        i, j, k, s, t, *colors = map(int, line.split())
        T = i, j, k
        require(T in triples and s in S and t in S, line)
        require(len(colors) == 3, line)
        cells[s, t].append(T)
        by_s[T, s] += 1
        by_t[T, t] += 1
        for u, c in zip(T, colors):
            if u % 2:
                require(c == -1, line)
                continue
            require(c in S, line)
            cliques['T', u, T].append(c)
            for v in T:
                if u != v:
                    cliques['s', u, v, s].append(c)
                    cliques['t', u, v, t].append(c)

    expected = Counter((T, z) for T in triples for z in S)
    require(by_s == by_t == expected, 'Partitionen oder Permutationen')
    profile = Counter()
    for s in S:
        for t in S:
            blocks = cells[s, t]
            pairs = [p for T in blocks for p in combinations(T, 2)]
            require(len(pairs) == len(set(pairs)), (s, t, 'Paar'))
            deg = Counter(i for T in blocks for i in T)
            require(all(deg[i] in (4, 5) for i in P), (s, t, 'Grad'))
            profile[len(blocks)] += 1
    for key, values in cliques.items():
        size = 10 if key[0] == 'T' else 9
        require(len(values) == len(set(values)) == size, key)
    counts = Counter(key[0] for key in cliques)
    require(counts == dict(T=270, s=600, t=600), counts)
    return dict(sorted(profile.items()))


if __name__ == '__main__':
    seed = Path(__file__).with_name('teilmodell.txt').read_text()
    data = [' '.join(map(str, row)) for row in expand(seed)]
    print('OK 1650 Knoten (T,s), Zellgrößen mit Häufigkeit', check(data))
    print('OK 6 x 450 Farbangaben, Cliquen T/s/t = 270/600/600')
    for bad in (data[1:], [data[0], *data], [data[0][:-1] + data[1][-1], *data[1:]]):
        try:
            check(bad)
        except ValueError:
            continue
        raise RuntimeError('Negativkontrolle akzeptiert')
    print('OK 3 Negativkontrollen')
