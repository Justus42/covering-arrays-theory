"""Fables Kernwerte kappa (Z-T rangunabhaengig, Par. 6, Schritt 2), numerisch.

kappa(z) = Mittel ueber bijektive Formen g: [q] -> F_q (modulo Konstanten) von chi(g(z)), z in
L_q = {z in F_q^q : sum z = 0}.  Behauptet: z = t(e_a - e_b), t != 0:  kappa = -1/(q-1);
z = t1 e_a + t2 e_b - (t1+t2) e_c, t1, t2 != 0:  kappa = (2 - q*[t1 = -t2]) / ((q-1)(q-2)).
Hier: alle z dieser beiden Formen werden mit der Formel verglichen (q = 4, 5, 7).
"""
import itertools
import numpy as np
import aq

for q in (4, 5, 7):
    F = aq.GF(q)
    if F.e == 1:
        chi = lambda v: np.exp(2j * np.pi * v / q)
    else:
        chi = lambda v: F.chi[v].astype(complex)
    perms = np.array(list(itertools.permutations(range(q))))      # g als Bijektion [q] -> F_q
    # Modulo Konstanten: jede Klasse hat q Vertreter, das Mittel aendert sich nicht (z hat Summe 0).
    def kappa(z):
        v = np.zeros(len(perms), dtype=np.int64)
        for i in range(q):
            v = F.add[v, F.mul[perms[:, i], z[i]]]
        return chi(v).mean()
    maxerr = 0.0
    nz = 0
    for t1 in range(1, q):
        for t2 in range(1, q):
            z = np.zeros(q, dtype=np.int64)
            z[0], z[1] = t1, t2
            z[2] = F.neg[F.add[t1, t2]]
            got = kappa(z)
            want = (2 - q * (F.add[t1, t2] == 0)) / ((q - 1) * (q - 2))
            maxerr = max(maxerr, abs(got - want)); nz += 1
        z = np.zeros(q, dtype=np.int64); z[0], z[1] = t1, F.neg[t1]
        maxerr = max(maxerr, abs(kappa(z) - (-1 / (q - 1)))); nz += 1
    print(f"q={q}: {nz} Vektoren mit Traeger <= 3 geprueft, max |kappa - Formel| = {maxerr:.2e}")
