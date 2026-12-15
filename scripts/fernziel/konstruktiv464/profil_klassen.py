"""Familie 2: Rohprofile aus profil_enum.c unter S6 kanonisieren; fuer d = 2, 3 zusaetzlich exakte
Klassen unter GL(d,2) x S6. Schreibt out/klassen_d<d>.json: Liste von
{profil(kanonisch), beispiel(R-Indizes), anzahl_rohprofile, exakte_klassen:[...] (nur d<=3)}."""
import sys, json, itertools as it
import numpy as np

d = int(sys.argv[1])
lines = open(f"out/profiles_raw_d{d}.txt").read().split("\n")
SUB = [int(v) for v in lines[0].split()[1:]]
raw, ex = [], []
for ln in lines[1:]:
    if not ln:
        continue
    a, b = ln[2:].split("|")
    raw.append([int(v) for v in a.split()]); ex.append([int(v) for v in b.split()])
P = np.array(raw, dtype=np.int64)            # Spalte T-1 fuer T = 1..63
perms = list(it.permutations(range(6)))
best = None
for p in perms:
    mp = [0] * 63
    for T in range(1, 64):
        T2 = 0
        for i in range(6):
            if T >> i & 1:
                T2 |= 1 << p[i]
        mp[T2 - 1] = T - 1                   # permutiertes Profil: Q[T2] = P[T]
    Q = P[:, mp]
    w = 5 ** np.arange(26, -1, -1, dtype=np.int64)
    key = np.stack([Q[:, 0:27] @ w, Q[:, 27:54] @ w, Q[:, 54:63] @ w[-9:]], axis=1)
    if best is None:
        best = key.copy(); continue
    less = (key[:, 0] < best[:, 0]) | ((key[:, 0] == best[:, 0]) & ((key[:, 1] < best[:, 1]) | ((key[:, 1] == best[:, 1]) & (key[:, 2] < best[:, 2]))))
    best[less] = key[less]
groups = {}
for r in range(len(raw)):
    groups.setdefault(tuple(best[r]), []).append(r)


def dims_of_R(ixs):
    return sorted(bin(SUB[i]).count("1").bit_length() - 1 for i in ixs)


out = []
for key, rs in sorted(groups.items()):
    out.append(dict(key=[int(v) for v in key], beispiel=ex[rs[0]], beispiele=[ex[r] for r in rs[:8]],
                    anzahl_rohprofile=len(rs), dimR=dims_of_R(ex[rs[0]])))
print(f"d={d}: Rohprofile {len(raw)}, Profilklassen (S6) {len(out)}")
json.dump(dict(d=d, SUB=SUB, klassen=out), open(f"out/klassen_d{d}.json", "w"))
