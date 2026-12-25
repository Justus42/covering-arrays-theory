# Prueft das Gegenbeispiel zu (Lin_q) aus GDR_LINEARITAET_MDS_PRIM.pdf fuer q = 11:
# C = {(x, y, z, x+y+z, x+3y+theta(z))}, theta(z) = 6z + 7z^6 mod 11.
from itertools import product, combinations
q = 11; a = 3
th = [(6*z + 7*pow(z, 6, q)) % q for z in range(q)]
C = [(x, y, z, (x+y+z) % q, (x+a*y+th[z]) % q) for x, y, z in product(range(q), repeat=3)]
mds = all(len({tuple(c[i] for i in S) for c in C}) == q**3 for S in combinations(range(5), 3))
add = all(th[(u+v) % q] == (th[u]+th[v]) % q for u in range(q) for v in range(q))
print("theta =", th)
print("OA(11^3; 3, 5, 11), alle 10 Dreierprojektionen bijektiv:", mds)
print("theta additiv:", add)
