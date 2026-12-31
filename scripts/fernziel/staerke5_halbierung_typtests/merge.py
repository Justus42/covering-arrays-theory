"""Fasst die Shard-Ausgaben von typtest zusammen: PASS-Blöcke und CAP-Zeilen sortiert, STATS summiert.
Aufruf: python3 merge.py <name> <shard1.out> ... (Ausgabe auf stdout, ohne Zeiten)"""
import sys
name, files = sys.argv[1], sys.argv[2:]
keys = None; tot = {}; caps = []; passes = []
for fn in files:
    cur = None
    for line in open(fn):
        if line.startswith('STATS'):
            t = line.split()[1:]
            k = t[0::2]; v = list(map(int, t[1::2]))
            keys = keys or k
            assert k == keys
            for a, b in zip(k, v): tot[a] = tot.get(a, 0) + b
        elif line.startswith('CAP'):
            caps.append(tuple(map(int, line.split()[1:])))
        elif line.startswith('PASS'):
            cur = [line.rstrip()]; passes.append(cur)
        elif line.startswith('FILTERBUG'):
            raise SystemExit('FILTERBUG ' + fn + ' ' + line)
        elif line.startswith(' '):
            cur.append(line.rstrip())
        else:
            raise SystemExit('unerwartete Zeile ' + line)
assert keys is not None and len(files) > 0
for b in sorted(passes): print('\n'.join(b))
for c in sorted(caps): print('CAP', *c)
print(name, ' '.join(f'{k} {tot[k]}' for k in keys))
