"""Symmetrien der Normkurve v_t = (1,t,t^2,t^3), t in GF(q), auf F_q^4.

G0 = < Substitution t -> a t + b (lineare Abbildung M_ab mit M_ab v_t = v_{at+b}),
       Skalare lambda*I, Frobenius (koordinatenweise x -> x^p) >.
G0 permutiert die Geraden <v_t>, also die Ebenen U_st, und erhaelt damit W-Schichten,
Korrekturmultisets und den Konfliktgraphen.  Mit den Translationen erhaelt man die volle Gruppe.
Ausgabe als Permutationen der Punktindizes (Index = Basis-q-Ziffern von (m0,m1,m2,m3))."""
import itertools
import gf

CHAR = {4: 2, 8: 2, 9: 3}


def field_char(q):
    return CHAR.get(q, q)


def generators(G):
    q, A, M = G['q'], G['A'], G['M']
    pts, idx = G['pts'], G['idx']
    p = field_char(q)

    def nat(k):  # ganze Zahl k als Koerperelement
        r = 0
        for _ in range(k % p): r = A[r][1]
        return r

    def mat_apply(Mt, x):
        return tuple(_dot(A, M, row, x) for row in Mt)

    gens = []
    # Erzeuger der multiplikativen Gruppe
    def order(a):
        o, b = 1, a
        while b != 1: b = M[b][a]; o += 1
        return o
    prim = next(a for a in range(2, q) if order(a) == q - 1) if q > 2 else 1
    for (a, b) in [(prim, 0), (1, 1)]:
        a2, a3, b2, b3 = M[a][a], M[M[a][a]][a], M[b][b], M[M[b][b]][b]
        Mt = [(1, 0, 0, 0), (b, a, 0, 0), (b2, M[nat(2)][M[a][b]], a2, 0),
              (b3, M[nat(3)][M[a][b2]], M[nat(3)][M[a2][b]], a3)]
        gens.append([idx[mat_apply(Mt, x)] for x in pts])
    # Skalar
    gens.append([idx[tuple(M[prim][c] for c in x)] for x in pts])
    # Frobenius
    if p != q:
        def fr(c):
            r = 1
            for _ in range(p): r = M[r][c]
            return r if c else 0
        gens.append([idx[tuple(fr(c) for c in x)] for x in pts])
    # Pruefung: jede Erzeugerin permutiert die Ebenen U_st
    for g in gens:
        for cs in G['coset']:
            img = {}
            for w in range(len(pts)): img.setdefault(cs[w], set()).add(g[w])
            # Bild einer Nebenklasse muss eine Nebenklasse einer (anderen) Richtung sein
            K = next(iter(img.values()))
            assert any(len({cs2[x] for x in K}) == 1 for cs2 in G['coset']), "keine Symmetrie"
    return gens


def _dot(A, M, row, x):
    s = 0
    for r, c in zip(row, x): s = A[s][M[r][c]]
    return s


def orbits(n, gens, subset=None):
    """Bahnen der von gens erzeugten Gruppe auf {0..n-1} (oder Teilmenge)."""
    seen = [-1] * n
    reps = []
    todo = range(n) if subset is None else subset
    for s in todo:
        if seen[s] >= 0: continue
        orb = [s]; seen[s] = s
        for x in orb:
            for g in gens:
                y = g[x]
                if seen[y] < 0: seen[y] = s; orb.append(y)
        reps.append((s, len(orb)))
    return reps, seen


def in_B2(G):
    """Markiert Punkte in der Vereinigung der U_st (Gewicht <= 2), inkl. 0."""
    zero = [cs[0] for cs in G['coset']]
    N = len(G['pts'])
    return [any(G['coset'][k][w] == zero[k] for k in range(len(G['coset']))) for w in range(N)]


if __name__ == "__main__":
    import sys, wlift
    for q in [int(z) for z in sys.argv[1:]]:
        G = wlift.setup(q)
        gens = generators(G)
        B2 = in_B2(G)
        N = len(G['pts'])
        reps, _ = orbits(N, gens, [w for w in range(N) if not B2[w]])
        print(f"q={q}: |G0|-Erzeuger={len(gens)}, Bahnen von u ausserhalb B2: {len(reps)}; "
              f"Groessen {sorted(l for _, l in reps)}")
