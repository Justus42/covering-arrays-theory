"""Gegenlese MF2 §3 (Opus): Wuerfelmodell explizit aufbauen und P(F) zaehlen.

Punkte als (x_i, x_j, c, t): c = Aussenrichtung (0..q-1), t = Wert dort;
F-Punkte haben c = None. Alle Flaechen innerhalb der Wuerfel Q_c(F) werden
gezaehlt (Klasse-(a)-Bedingung, Treffer), D_g, lambda_g, P(F), M, v-Typen.
"""
from fractions import Fraction
from collections import Counter

for s in (3, 4, 5):
    q, L = s ** 3, s * s + 1
    I = list(range(s))
    J0 = [0] + list(range(s + 1, 2 * s))
    cube = {}   # c -> Liste (xi, xj, t)
    c = 0
    for b in I:                      # Schnitt i=b: j-Gerade x_i=b wird voll
        for _ in range(s):
            cube[c] = [(b, (b + t) % q, t) for t in range(1, q)]; c += 1
    for b in J0:                     # Schnitt j=b: i-Gerade x_j=b wird voll
        for _ in range(s):
            cube[c] = [((b + t) % q, b, t) for t in range(1, q)]; c += 1
    while c < q:
        cube[c] = [(t % s, J0[(t // s) % s], t) for t in range(1, q)]; c += 1
    Fpts = [(a, a) for a in range(q)]
    ok = True
    D_i = Counter(); D_j = Counter()          # i-Geraden nach x_j, j-Geraden nach x_i
    lam_i = Counter(); lam_j = Counter()
    Mline = 1
    E = 0; k = 0
    proj = set()
    for c, pts in cube.items():
        # Schichten t != 0: Singletons?
        lay = Counter(t for _, _, t in pts)
        ok &= all(lay[t] == 1 for t in range(1, q))
        # c-Geraden
        cl = Counter((x, y) for x, y, _ in pts)
        Mline = max(Mline, max(cl[(a, a)] + 1 for a in range(q)), max(cl.values()))
        proj |= set(cl)
        latin = False
        # {i,c}-Flaechen bei x_j = v (enthalten F-Punkt (v,v))
        for v in range(q):
            P = [(x, t) for x, y, t in pts if y == v] + [(v, 0)]
            m = len(P)
            full = m == q and len({x for x, _ in P}) == q and len({t for _, t in P}) == q
            ok &= full or m <= L
            if full:
                D_i[v] += 1; E += 1
            else:
                lam_i[v] += m - 1
        for u in range(q):
            P = [(y, t) for x, y, t in pts if x == u] + [(u, 0)]
            m = len(P)
            full = m == q and len({y for y, _ in P}) == q and len({t for _, t in P}) == q
            ok &= full or m <= L
            if full:
                D_j[u] += 1; E += 1
            else:
                lam_j[u] += m - 1
    PF = sum(Fraction(lam_i[v], 1 + D_i[v]) for v in range(q)) + \
         sum(Fraction(lam_j[u], 1 + D_j[u]) for u in range(q))
    V = q - s + Fraction(s, s + 1)
    formula = (q - 2 * s * s) * Fraction(2 * (q - 1), s + 1) + \
              2 * s * (s * V - (s - 1) - Fraction(1, s + 1))
    marked_D = sorted(set(D_i[v] + 1 for v in J0) | set(D_j[u] + 1 for u in I))
    other_D = sorted(set(D_i[v] + 1 for v in range(q) if v not in J0) |
                     set(D_j[u] + 1 for u in range(q) if u not in I))
    typ2 = sum(1 for x in range(q) for y in range(q)
               if x != y and (x, y) not in proj)
    outside = sum(1 for x in range(q) for y in range(q)
                  if x not in I and y not in J0 and x != y)
    print(f"s={s} q={q} L={L} ok={ok} M={Mline} E={E} (2s^2={2*s*s}) "
          f"D markiert={marked_D} sonst={other_D} P==Formel:{PF == formula} "
          f"P/(qL)={float(PF/(q*L)):.3f} leere Typ-2-Zellen={typ2} "
          f"(ausserhalb Rechteck {outside}, q^2={q*q}) ML/q={s*L/q:.3f}")
