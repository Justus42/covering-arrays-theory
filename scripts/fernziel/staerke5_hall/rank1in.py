r"""Eingabe fuer rank1: alle geerbten Klassen m=(a,b), b!=0, ohne die angegebenen Indizes (Index = a*(p-1)+(b-1),
wie in hall.py).  Aufruf: rank1in.py p [i j ...]   oder   rank1in.py p first K  (die ersten K Klassen)."""
import sys
p = int(sys.argv[1]); H = [(a, b) for a in range(p) for b in range(1, p)]
if len(sys.argv) > 2 and sys.argv[2] == 'first':
    M = H[:int(sys.argv[3])]
else:
    drop = set(map(int, sys.argv[2:])); M = [m for i, m in enumerate(H) if i not in drop]
print(p, len(M)); print('\n'.join('%d %d' % m for m in M))
