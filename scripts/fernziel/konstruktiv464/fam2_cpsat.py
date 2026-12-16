"""Familie 2: CP-SAT-Machbarkeit 'hoechstens Budget Orbits' (Nullorbit fixiert) fuer ausgewaehlte Klassen.
Budget: d=2 -> 81, d=3 -> 40, d=4 -> 20 (Orbitgroesse 4, 8, 16; 324, 320, 320 Zeilen).
Aufruf: python3 fam2_cpsat.py <zeit_s> <seed> <workers> d:n [d:n ...]"""
import sys, json, orbit

BUD = {2: 81, 3: 40, 4: 20}
tl = float(sys.argv[1]); seed = int(sys.argv[2]); wk = int(sys.argv[3])
cache = {}
for a in sys.argv[4:]:
    d, n = map(int, a.split(":"))
    if d not in cache:
        cache[d] = json.load(open(f"out/fam2_d{d}_U.json"))
    rec0 = cache[d][n]
    M = orbit.Model(rec0["U"])
    st, sel, wt = orbit.solve(M, BUD[d], tl, seed=seed, workers=wk)
    rec = dict(d=d, n=n, dimR=rec0["dimR"], budget=BUD[d], status=st, wall=round(wt, 1), seed=seed, workers=wk, tl=tl)
    if sel:
        rows = M.expand(sel)
        rec.update(orbits=len(sel), rows=len(rows), missing=orbit.check_rows(rows))
        orbit.write_rows(rows, f"out/HIT_fam2_d{d}_{n}_{len(rows)}.txt")
    print(json.dumps(rec), flush=True)
