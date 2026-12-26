"""Instanzpruefung zu Satz 6 (q = p prim, zwei reiche Spalten): Raummodell, CP-SAT.

K = p Punkte von PG(2,p) (paarweise verschieden, erzeugend), W in F_p^3, |W| = p + delta.
  (B) jede Ebene parallel zu jeder Sekante von K trifft W,  (G) keine Differenz in einer K-Richtung.
Satz 6: Gibt es zwei reiche Spalten (2 m_k >= p + 2 delta), so enthaelt W mindestens p - delta kollineare Punkte.
Test: mit der Zusatzbedingung "jede affine Gerade traegt hoechstens p - delta - 1 Punkte von W" muss das
Modell unloesbar sein; ohne sie (Positivkontrolle) loesbar.

Aufruf: python3 prim.py <p> <delta> <ktyp> [zeitlimit]      ktyp: kegel
"""
import itertools
import sys

from ortools.sat.python import cp_model


def norm(v, p):
    """Projektive Normierung: erster Eintrag != 0 wird 1."""
    for a in v:
        if a % p:
            inv = pow(a, p - 2, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError


def spalten(p, ktyp):
    if ktyp == "kegel":
        return [(1, t, t * t % p) for t in range(p)]
    raise ValueError


def kreuz(a, b, p):
    return ((a[1] * b[2] - a[2] * b[1]) % p, (a[2] * b[0] - a[0] * b[2]) % p, (a[0] * b[1] - a[1] * b[0]) % p)


def lauf(p, delta, ktyp, tl, kollinear_verboten):
    K = [norm(k, p) for k in spalten(p, ktyp)]
    sek = {norm(kreuz(a, b, p), p) for a, b in itertools.combinations(K, 2)}
    # Sekantengrad m_k = Zahl der Sekanten durch k
    m_k = [sum(1 for n in sek if sum(x * y for x, y in zip(n, k)) % p == 0) for k in K]
    reich = sum(1 for v in m_k if 2 * v >= p + 2 * delta)
    pts = list(itertools.product(range(p), repeat=3))
    mod = cp_model.CpModel()
    x = {w: mod.NewBoolVar("") for w in pts}
    mod.Add(sum(x.values()) == p + delta)
    for n in sek:                                       # (B)
        cls = {}
        for w in pts:
            cls.setdefault(sum(a * b for a, b in zip(n, w)) % p, []).append(x[w])
        for vs in cls.values():
            mod.Add(sum(vs) >= 1)
    richtungen = {norm(v, p) for v in pts if any(v)}
    for d in richtungen:                                # Geraden der Richtung d
        gesehen = set()
        for w in pts:
            if w in gesehen:
                continue
            g = [tuple((w[i] + c * d[i]) % p for i in range(3)) for c in range(p)]
            gesehen.update(g)
            if d in K:                                  # (G)
                mod.Add(sum(x[u] for u in g) <= 1)
            elif kollinear_verboten:
                mod.Add(sum(x[u] for u in g) <= p - delta - 1)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 4
    st = s.StatusName(s.Solve(mod))
    return st, len(sek), sorted(m_k), reich


if __name__ == "__main__":
    p, delta, ktyp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 600.0
    st0, ns, mk, reich = lauf(p, delta, ktyp, tl, False)
    st1, _, _, _ = lauf(p, delta, ktyp, tl, True)
    print("p=%d delta=%d K=%s |Sec|=%d m_k=[%d..%d] reiche Spalten %d | W-Schicht existiert: %s | ohne %d kollineare Punkte: %s"
          % (p, delta, ktyp, ns, mk[0], mk[-1], reich, st0, p - delta, st1), flush=True)
