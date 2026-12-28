"""Generate normal forms and check the link to Opus' covering sample."""
import itertools
import pathlib
import re
import sys


def canon(h):
    return min(tuple(sorted((a*x+b) % 11 for x in h))
               for a in range(1, 11) for b in range(11))


def encode(h):
    return ''.join('0123456789A'[x] for x in h)


def decode(s):
    assert len(s) == 11
    return tuple(int(c, 11) for c in s)


def types():
    for h in itertools.combinations_with_replacement(range(11), 11):
        if h[0] == 0 and h[-1] and sum(h) % 11 == 0 and canon(h) == h:
            print(*h)


def link(output):
    lines = pathlib.Path(output).read_text().splitlines()
    hits = {key for key, h, *_ in (line.split() for line in lines[:319]) if h != '-'}
    source = pathlib.Path('../mds_obere_kante_p11_rang7/ausgabe.txt').read_text()
    pairs = re.findall(r'DECKT ALLES: Stichprobe (\d+), .*? h = ([0-9A]{11})$', source, re.M)
    sample = {int(i): decode(h) for i, h in pairs}
    assert len(pairs) == len(sample) == 99
    seen = set()
    for line in pathlib.Path('triangles.txt').read_text().splitlines():
        i, h, x, y, z = line.split()
        i = int(i)
        assert i not in seen and sorted(decode(h)) == sorted(sample[i])
        seen.add(i)
    assert seen == sample.keys()
    keys = [encode(canon(h)) for h in sample.values()]
    print('Opus sample', len(keys), 'types', len(set(keys)),
          'pair hits', sum(key in hits for key in keys), 'triangles', len(seen))


if __name__ == '__main__':
    if len(sys.argv) == 1:
        types()
    else:
        link(sys.argv[1])
