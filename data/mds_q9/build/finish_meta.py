"""Zweiter Erzeugungsschritt: berechnet mit den Funktionen des Prüfers die abgelegten Invarianten und sucht die
Zertifikate (Zeugenpaare, Verkürzungsfolgen), ergänzt Literaturangaben und schreibt classes.json und classes.csv.
Der Prüfer rechnet alles neu; hier wird nur gesucht. Aufruf: finish_meta.py <data/mds_q9>."""
import sys, os, json, csv, itertools
D = os.path.abspath(sys.argv[1]); sys.path.insert(0, D)
import check_mds_q9 as CK

meta = json.load(open(f"{D}/build/meta_raw.json"))

def lit(e):
    n, k, nm, st = e["n"], e["k"], e["table_name"], e["status"]
    plane = {"desarg": "desarguessche Ebene AG(2,9)", "hall": "Hall-Ebene", "dualhall": "duale Hall-Ebene",
             "hughes": "Hughes-Ebene"}
    out = []
    if k == 2:
        base = nm.split(":")[0]
        if base in plane:
            out.append(f"Netz aus {n} Parallelklassen der {plane[base]} (Ebenen der Ordnung 9: Lam-Kolesova-Thiel 1991)")
        if base.startswith("EWmax"):
            out.append(f"maximale {'5' if 'max5' in base else '4'}-MOLS(9) nach Egan-Wanless (Datei maxMOLS9.{'5' if 'max5' in base else '4'}.txt)"
                       + (", Netz nach Streichen einer Klasse" if "/-" in nm else ""))
        if st == "linear": out.append("linear: n Punkte von PG(1,9)")
        elif st == "additiv": out.append("additiv nicht linear: partielle Spreizung von PG(3,3) (BGL 2020, Tab. 4)")
    else:
        if st == "linear":
            out.append(f"linear: {n}-Bogen in PG({k-1},9) bzw. Dualcode (Hirschfeld-Storme; BGL 2020, Tab. 3)")
            if n == 10: out.append({3: "RS [10,3,8], Kegelschnitt", 4: "RS [10,4,7], Normkurve in PG(3,9)",
                                    6: "Dual der Normkurve in PG(3,9)"}.get(k, "Normkurve bzw. Glynns 10-Bogen (Glynn 1986)"))
        elif st == "additiv":
            out.append(f"additiv nicht linear: BGL 2020 §6 nennen genau den ({n},9^3,{n-2})_9-Code dieser Art (k >= 3, d >= 4)")
        else:
            out.append("nicht additiv: keine externe Fundstelle bekannt (Literaturwachen 324/325, 330)")
    return "; ".join(out)

for e in meta:
    raw, W = CK.load(os.path.join(D, e["file"]))
    n, k = e["n"], e["k"]
    e["literature"] = lit(e)
    if e["status"] in ("linear", "additiv"):
        e["invariant"] = CK.global_inv(W, n, k, True)
    else:
        if len(W) <= 729:
            Ls = [CK.local_inv(W, n, k, x) for x in W]
            from collections import Counter
            import hashlib
            e["invariant"] = hashlib.sha256(repr(sorted(Counter(Ls).items())).encode()).hexdigest()[:24]
            j = next(j for j in range(len(W)) if Ls[j] != Ls[0])
        else:
            e["invariant"] = None
            L0 = CK.local_inv(W, n, k, W[0])
            j = next(j for j in range(1, len(W)) if CK.local_inv(W, n, k, W[j]) != L0)
        e["cert_nonadditive"] = {"ops": [], "words": [0, j]}
    if e["status"] == "additiv":
        found = None
        for cols in itertools.product(*[range(n - i) for i in range(k - 2)]):
            ops = [f"S {c} 0" for c in cols]
            V = CK.translate(CK.derive(W, ops)); m = n - len(ops)
            if CK.global_inv(V, m, 2, True) not in CK.desarg_invariants(m): found = ops; break
        assert found is not None, e["id"]
        e["cert_nonlinear"] = {"ops": found}
    print(e["id"], e["status"], e["invariant"], e.get("cert_nonadditive"), e.get("cert_nonlinear"), flush=True)

json.dump(meta, open(f"{D}/classes.json", "w"), indent=1, ensure_ascii=False)
keys = ["id", "n", "k", "d", "N", "status", "linear", "additive", "aut_traces", "traces_hash", "table_name",
        "invariant", "origin", "representative", "literature", "shortenings", "punctures", "file", "sha256_words"]
with open(f"{D}/classes.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(keys)
    for e in meta:
        w.writerow([json.dumps(e[x], ensure_ascii=False) if isinstance(e[x], dict) else e[x] for x in keys])
print("classes.json, classes.csv:", len(meta))
