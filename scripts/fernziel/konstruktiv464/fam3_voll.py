"""Familie 3, Schritt B: volles gewichtetes Set-Cover (Orbits Kosten 16, Zeilen Kosten 1), Ziel <= 327,
Hint aus dem zerlegten Hybrid (Fall 2, B = 19, Kappe 1, Seed 1: 19 Orbits + 48 Zeilen = 352).
Aufruf: python3 fam3_voll.py <zeit_s> <workers>"""
import sys, json, orbit, fam1_gf4 as F, hybrid as H

tl = float(sys.argv[1]); wk = int(sys.argv[2])
S = "/tmp/claude-0/s/382751443115/scratchpad"
M = orbit.Model(orbit.gf4_subspace(F.cols_of(*F.cases()[2])))
c, sel = H.tabu3_sel(f"{S}/f1_2.txt", 19, 1, 200000, 1)
rows, miss = H.missing_tuples(M, sel)
st, rr, bd = H.repair(miss, 400, 20, workers=wk, seed=1)
start = len(set(rows) | set(rr))
print(json.dumps(dict(hint_total=start, hint_orbits=len(sel), hint_rows=len(rr))), flush=True)
# erst Machbarkeit <= 327 (mit Hint), dann Minimierung ohne Ziel-Schranke
for target in (327, 351):
    st, ys, zs, obj, bnd, wt = H.full_hybrid(M, tl, hint_sel=sel, hint_rows=rr, target=target, workers=wk, seed=1)
    rec = dict(target=target, status=st, obj=obj, bound=bnd, wall=round(wt, 1))
    if ys is not None:
        allrows = sorted(set(M.expand(ys)) | set(zs))
        rec.update(orbits=len(ys), rows=len(zs), total=len(allrows), missing=orbit.check_rows(allrows))
        if rec["missing"] == 0 and len(allrows) <= 327:
            orbit.write_rows(allrows, f"out/HIT_hybrid_voll_{len(allrows)}.txt")
    print(json.dumps(rec), flush=True)
