"""Gate 0: Solver-Incumbent im Orbitmodell expandieren, pruefen, mit beiden Verifiern abnehmen.
Fall (2,1,1,1,1), Richtungen (0,1,2,3,4,0); CP-SAT-Minimierung 30 s, Seed 0, 4 Worker."""
import orbit, subprocess, sys
pts = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 1)]
U = orbit.gf4_subspace([pts[d] for d in (0, 1, 2, 3, 4, 0)])
M = orbit.Model(U)
st, sel, obj, bd, wt = orbit.minimize(M, 30, seed=0)
rows = M.expand(sel)
print(f"status={st} orbits={len(sel)} bound={bd} rows={len(rows)} missing={orbit.check_rows(rows)}")
orbit.write_rows(rows, f"out/gate0_pos_{len(rows)}.txt")
neg = rows[:-1]
miss = orbit.check_rows(neg)
# Negativkontrolle: so lange Zeilen streichen, bis ein Tupel fehlt (eigene Pruefung > 0)
k = 1
while miss == 0:
    k += 1; neg = rows[:-k]; miss = orbit.check_rows(neg)
print(f"negativ: {len(neg)} Zeilen, missing={miss}")
orbit.write_rows(neg, f"out/gate0_neg_{len(neg)}.txt")
