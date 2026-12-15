"""Bestwerte je Familie als Array ausschreiben (Belege, keine Kandidaten: alle > 328).
Aufruf: python3 bestwert.py  -> out/best_*.txt; danach dualverify.sh."""
import json, orbit, fam1_gf4 as F, hybrid as H

S = "/tmp/claude-0/s/382751443115/scratchpad"
jobs = [("fam1_fall2_B22", orbit.gf4_subspace(F.cols_of(*F.cases()[2])), f"{S}/f1_2.txt", 22, 7),
        ("fam2_d3n0_B43", json.load(open("out/fam2_d3_U.json"))[0]["U"], f"{S}/f2/f2_d3_0.txt", 43, 5),
        ("fam2_d2n0_B85", json.load(open("out/fam2_d2_U.json"))[0]["U"], f"{S}/f2/f2_d2_0.txt", 85, 5)]
for tag, U, inst, B, sd in jobs:
    M = orbit.Model(U)
    c, sel = H.tabu3_sel(inst, B, 0, 400000, sd)
    rows = M.expand(sel)
    miss = orbit.check_rows(rows)
    print(tag, "tabu", c, "orbits", len(sel), "rows", len(rows), "missing", miss)
    if miss == 0:
        orbit.write_rows(rows, f"out/best_{tag}_{len(rows)}.txt")
