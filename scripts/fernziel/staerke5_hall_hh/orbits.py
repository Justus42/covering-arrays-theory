r"""Bahnen verborgener Steigungen unter PGammaL(2,p) (Moebius mit Koeffizienten in F_p, Frobenius),
das ist der Stabilisator der Baer-Teilgeraden b = PG(1,p) auf l0 = PG(1,q).  Nach Normierung V_inf in K
(Abschnitt 4 des Berichts) ist das allgemeine Problem
   "k-Bogen K in PG(2,q), kein Punkt von b auf einer Sekante"
mit k = q-p+1-h genau das Rang-1-Problem mit h verborgenen geerbten Steigungen.
Aufruf: orbits.py p h            -> Liste der Bahnen (Groesse, Vertreter)
        orbits.py p h i          -> Eingabe fuer bfrei (Bahn i): Kopf 'p c0 c1 k', dann k Steigungen
        orbits.py p first K       -> die ersten K geerbten Steigungen (lexikographisch)"""
import sys
from itertools import combinations
from ff import GF

p = int(sys.argv[1]); F = GF(p); q = F.q
H = [z for z in range(q) if not F.inFp(z)]


def moeb(a, b, c, d, z):
    return F.div(F.add[F.mul[a][z]][b], F.add[F.mul[c][z]][d])


G = [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p)
     if (a * d - b * c) % p]
maps = []
for g in G:
    for fr in (0, 1):
        maps.append({z: moeb(*g, F.frob(z) if fr else z) for z in H})


def out(M):
    print(p, F.c0, F.c1, len(M)); print(' '.join(str(m) for m in M))


if sys.argv[2] == 'first':
    out(H[:int(sys.argv[3])]); sys.exit()
h = int(sys.argv[2]); seen = set(); orbs = []
for S in combinations(H, h):
    S = frozenset(S)
    if S in seen: continue
    orb = {frozenset(mp[z] for z in S) for mp in maps}
    seen |= orb; orbs.append((len(orb), sorted(S)))
if len(sys.argv) > 3:
    S = orbs[int(sys.argv[3])][1]; out([z for z in H if z not in S])
else:
    print('p=%d h=%d: %d Bahnen, Groessen %s, Summe %d (=C(%d,%d))' % (
        p, h, len(orbs), [o[0] for o in orbs], sum(o[0] for o in orbs), len(H), h))
