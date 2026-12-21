#!/usr/bin/env python3
"""B4, Vorbereitung: Eingabedateien fuer b4.c.

1. Die 11 planaren lateinischen Quadrate (Spezies der 3-Netze aus den vier projektiven Ebenen der Ordnung 9,
   nets.net_species(9, 7) aus ../mds_q9_t7; das sind die Arten a-k von Owens-Preece).
   Je Quadrat P: Zellen r*9+c mit Symbol P[r][c] (Spalten 0, 1, 2 des Codes = Zeile, Spalte, Symbol).
2. Erzeuger der Autoparatopiegruppe G(P) (dreadnaut auf dem Code-Graphen), als Permutationen der 81 Zellen;
   |G(P)|. G(P) = alle Permutationen der 81 Woerter, die die Menge der drei Parallelklassen auf sich abbilden
   (Klassen duerfen vertauscht werden).
3. Die 96 Vertreter n06k2-* aus data/mds_q9/codes (Wortlisten, je 81 Woerter der Laenge 6).

Ausgabe: input/P<i>.txt (i = 0..10), input/reps.txt, input/planar.json (Namen, |G|).
"""
import gzip
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
T7 = os.path.join(HERE, '..', 'mds_q9_t7')
sys.path.insert(0, T7)
os.chdir(T7)
from nets import net_species          # noqa: E402
from species import code_graph        # noqa: E402
from nautyutil import aut, canon_hash  # noqa: E402

q = 9
out = os.path.join(HERE, 'input')
os.makedirs(out, exist_ok=True)

nets = net_species(q, 7, log=lambda *a: None)
assert len(nets) == 11
# Cayley-Tafel von Z3^2 zum Erkennen des elementar-abelschen Quadrats
z = [(r, c, 3 * ((r // 3 + c // 3) % 3) + (r % 3 + c % 3) % 3) for r in range(9) for c in range(9)]
hz = canon_hash(*code_graph(z, 3, q))
meta = []
for i, (name, X) in enumerate(nets):
    cells = {}
    for w in X:
        cells[w[0] * 9 + w[1]] = w[2]
    assert len(cells) == 81
    P = [cells[c] for c in range(81)]
    for r in range(9):
        assert sorted(P[r * 9:(r + 1) * 9]) == list(range(9))
        assert sorted(P[r::9]) == list(range(9))
    # Woerter in Zellreihenfolge
    W = [(c // 9, c % 9, P[c]) for c in range(81)]
    perms, grp = aut(*code_graph(W, 3, q))
    grp = int(round(float(grp)))
    gens = [p[:81] for p in perms]
    # Kontrolle: jeder Erzeuger bildet die drei Klassen auf Klassen ab
    for g in gens:
        assert sorted(g) == list(range(81))
        for k in range(3):
            imgs = set()
            for s in range(9):
                blk = [c for c in range(81) if W[c][k] == s]
                im = {g[c] for c in blk}
                ks = [kk for kk in range(3) if len({W[c][kk] for c in im}) == 1]
                assert len(ks) == 1
                imgs.add(ks[0])
            assert len(imgs) == 1
    is_z = canon_hash(*code_graph(W, 3, q)) == hz
    with open(os.path.join(out, f'P{i}.txt'), 'w') as f:
        f.write(' '.join(map(str, P)) + '\n')
        f.write(f'{len(gens)}\n')
        for g in gens:
            f.write(' '.join(map(str, g)) + '\n')
    meta.append({'i': i, 'name': name, 'aut': grp, 'z3z3': is_z})
    print(f'P{i:<2d} {name:40s} |G(P)| = {grp:6d}  Erzeuger {len(gens):2d}  {"Z3^2" if is_z else ""}')
json.dump(meta, open(os.path.join(out, 'planar.json'), 'w'), indent=1)

ids = sorted(x['id'] for x in json.load(open(os.path.join(ROOT, 'data/mds_q9/classes.json'))) if x['id'].startswith('n06k2'))
assert len(ids) == 96
with open(os.path.join(out, 'reps.txt'), 'w') as f:
    for rid in ids:
        words = [tuple(map(int, l.split())) for l in gzip.open(os.path.join(ROOT, 'data/mds_q9/codes', rid + '.txt.gz'), 'rt') if l.strip()]
        assert len(words) == 81 and all(len(w) == 6 for w in words)
        f.write(rid + '\n')
        for w in words:
            f.write(' '.join(map(str, w)) + '\n')
print('Vertreter: 96')
