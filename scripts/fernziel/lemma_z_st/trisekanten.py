#!/usr/bin/env python3
"""T(u) = #{3-Mengen {s,t,r} in GF(q): u in <v_s,v_t,v_r>} fuer die Normkurve v_t=(1,t,t^2,t^3).
u liegt in der Ebene durch v_s,v_t,v_r genau dann, wenn u3 - e1 u2 + e2 u1 - e3 u0 = 0
(e_i elementarsymmetrisch in s,t,r).  Ausgabe: min/mittel/max von T(u) ueber u ausserhalb aller
U_st, verglichen mit q^2/6 und mit dem Bedarf q(q-1)/3 eines Zentrums ohne Achsenpunkte (Abschnitt 3)."""
import sys, itertools, random
import gf
for q in [int(z) for z in sys.argv[1:]]:
    A, M, neg, inv = gf.field(q)
    sub = lambda a, b: A[a][neg[b]]
    trip = []
    for s, t, r in itertools.combinations(range(q), 3):
        e1 = A[A[s][t]][r]; e2 = A[A[M[s][t]][M[s][r]]][M[t][r]]; e3 = M[M[s][t]][r]
        trip.append((e1, e2, e3))
    cols = [(1, t, M[t][t], M[M[t][t]][t]) for t in range(q)]
    # u in U_st  <=>  u3 - e1' u2 + e2' u1 - e3' u0 = 0 fuer alle Ebenen durch v_s,v_t: hier direkt:
    def in_U(u):
        for s, t in itertools.combinations(range(q), 2):
            # Loese u = a v_s + b v_t ueber die ersten beiden Koordinaten
            det = sub(t, s)
            b = M[sub(u[1], M[s][u[0]])][inv[det]]; a = sub(u[0], b)
            if all(A[M[a][cols[s][i]]][M[b][cols[t][i]]] == u[i] for i in range(4)): return True
        return False
    rnd = random.Random(q); vals = []
    pts = list(itertools.product(range(q), repeat=4)) if q <= 9 else [tuple(rnd.randrange(q) for _ in range(4)) for _ in range(3000)]
    for u in pts:
        if not any(u) or in_U(u): continue
        cnt = 0
        for e1, e2, e3 in trip:
            if A[A[sub(u[3], M[e1][u[2]])][M[e2][u[1]]]][neg[M[e3][u[0]]]] == 0: cnt += 1
        vals.append(cnt)
    print(f"q={q:2d}: T(u) min={min(vals)} mittel={sum(vals)/len(vals):.1f} max={max(vals)}  "
          f"q^2/6={q*q/6:.1f}  Bedarf q(q-1)/3={q*(q-1)/3:.1f}  ({'alle' if q<=9 else 'Stichprobe 3000'})")
