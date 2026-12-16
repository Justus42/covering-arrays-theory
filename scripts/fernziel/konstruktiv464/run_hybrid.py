"""Familie 3: zerlegter Hybrid ueber ausgewaehlte Unterraeume.
Je Unterraum (|U| = w) und B: Tabu (quot_tabu3) waehlt B Orbits (Kappe 0 = wenigste ungedeckte Klassen,
Kappe floor(327/w)-B = Quadrupel-Kappe), dann exakte Reparatur der fehlenden Tupel mit minimal vielen
Einzelzeilen (CP-SAT, 20 s). Treffer (<= 327 Zeilen) -> out/HIT_hybrid_*.txt.
Aufruf: python3 run_hybrid.py <spec.json> <log.jsonl>
spec: Liste {tag, U, inst, Bs, seeds}"""
import sys, json, orbit, hybrid as H

spec = json.load(open(sys.argv[1])); log = open(sys.argv[2], "a")
for sp in spec:
    M = orbit.Model(sp["U"]); w = len(sp["U"]); best = None
    for B in sp["Bs"]:
        for cap in sorted({0, max(0, 327 // w - B)}):
            for sd in sp["seeds"]:
                c, sel = H.tabu3_sel(sp["inst"], B, cap, 200000, sd)
                rows, miss = H.missing_tuples(M, sel)
                st, rr, bd = H.repair(miss, 400, 20, workers=2, seed=sd)
                rec = dict(tag=sp["tag"], w=w, B=B, cap=cap, seed=sd, tabu_cost=c, miss=len(miss), rep_status=st,
                           rep_rows=None if rr is None else len(rr), rep_bound=bd)
                if rr is not None:
                    allrows = sorted(set(rows) | set(rr)); rec["total"] = len(allrows)
                    rec["missing_check"] = orbit.check_rows(allrows)
                    if rec["missing_check"] == 0 and (best is None or len(allrows) < best):
                        best = len(allrows)
                        if best <= 327:
                            orbit.write_rows(allrows, f"out/HIT_hybrid_{sp['tag']}_{best}.txt")
                print(json.dumps(rec), file=log, flush=True)
    print(json.dumps(dict(tag=sp["tag"], best_total=best)), file=log, flush=True)
