"""Gibt fuer eine Spreizung und ein Klassenpaar {a,b} die normierte partielle Spreizmenge aus
(a -> x=0, b -> y=0): Zeile 'p m', dann m Zeilen 'j m11 m12 m21 m22'.
Aufruf: python3 mkpair.py p <quelle> a b [ext], quelle = 'fable:<datei>:<id>' oder ein Name aus spreads49.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z2lib import *
p = int(sys.argv[1]); src = sys.argv[2]; a = int(sys.argv[3]); b = int(sys.argv[4])
ext = len(sys.argv) > 5 and sys.argv[5] == 'ext'   # b sichtbar (nur a verborgen)
if src.startswith('fable:'):
    _, path, pid = src.split(':')
    comps = spread_from_set(dict(read_fable(path))[pid], p)
else:
    import spreads49
    comps = spreads49.get(src)
assert is_spread(comps, p)
rows = normalize_pair(comps, a, b, p)
if ext:
    rows = [(b, [[0, 0], [0, 0]])] + rows
print(p, len(rows))
for j, M in rows:
    print(j, M[0][0], M[0][1], M[1][0], M[1][1])
