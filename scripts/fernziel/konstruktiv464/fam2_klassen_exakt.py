"""Familie 2, d = 2, 3: exakte Klassen additiver d-dim. U <= GF(2)^12 mit injektiven Viererprojektionen,
bis auf GL(d,2) x S6 x (affine Symbolpermutationen je Spalte = alle S4).
U wird durch die Zeilenraeume R_i <= GF(2)^d (dim <= 2) der 6 Koordinatenabbildungen beschrieben.
Schreibt out/exakt_d<d>.json."""
import sys, json, itertools as it

d = int(sys.argv[1]); n = 1 << d


def span(vs):
    S = {0}
    for v in vs:
        S |= {s ^ v for s in S}
    return frozenset(S)


subs = sorted({span(c) for r in range(0, 3) for c in it.combinations(range(1, n), r)}, key=lambda s: (len(s), sorted(s)))
subs = [s for s in subs if len(s) <= 4]
idx = {s: i for i, s in enumerate(subs)}
full = frozenset(range(n))


def apply(g, v):  # g: Liste der Bilder der Basisvektoren
    w = 0
    for b in range(d):
        if v >> b & 1:
            w ^= g[b]
    return w


GL = []
for g in it.product(range(1, n), repeat=d):
    if len(span(g)) == n:
        GL.append(g)
perm_of = [[idx[frozenset(apply(g, v) for v in s)] for s in subs] for g in GL]
classes = {}
for ms in it.combinations_with_replacement(range(len(subs)), 6):
    ok = all(span([v for i in Q for v in subs[ms[i]]]) == full for Q in it.combinations(range(6), 4))
    if not ok:
        continue
    can = min(tuple(sorted(p[i] for i in ms)) for p in perm_of)
    classes.setdefault(can, 0)
    classes[can] += 1
out = [dict(R=[sorted(subs[i]) for i in can], dimR=[len(subs[i]).bit_length() - 1 for i in can]) for can in sorted(classes)]
print(f"d={d}: |GL|={len(GL)}, gueltige Multimengen={sum(classes.values())}, exakte Klassen={len(out)}")
json.dump(out, open(f"out/exakt_d{d}.json", "w"))
