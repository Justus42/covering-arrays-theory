"""Ruft pfad_b (C) für jede Klasse auf und vergleicht die Zähler mit Prüfweg A (pfad_a.json).
Aufruf: pfad_b_run.py q pfad_a.json klassen.json [...]"""
import json, sys, subprocess, time
from multiprocessing import Pool

def run(e):
    q = e["q"]
    inp = f"{q} {e['n']} {e['k']} {len(e['words'])}\n" + "\n".join(" ".join(map(str, w)) for w in e["words"]) + "\n"
    out = subprocess.run(["./pfad_b"], input=inp, capture_output=True, text=True, check=True).stdout.split()
    r = {}
    i = 0
    while i < len(out):
        key, val = out[i], out[i + 1]
        r[key] = [int(x) for x in val.split(",")] if "," in val else int(val)
        i += 2
    return e["hash"][:10], r

def main(q, fa, files):
    T0 = time.time()
    C = []
    for f in files: C += json.load(open(f))
    for e in C: e["q"] = q
    with Pool(4) as P:
        B = dict(P.map(run, C, chunksize=1))
    A = json.load(open(fa))
    bad = 0
    for a in A:
        b = B[a["hash"]]
        typesB = {k: v for k, v in b.items() if k in ("keine", "Zp", "Z8", "Z4xZ2", "Z2^3", "D4", "Q8", "Z9", "Z3^2")}
        if "Zp" in typesB: typesB[f"Z{q}"] = typesB.pop("Zp")
        checks = {"schnitte": a["schnitte"] == b["schnitte"], "quadrate": a["quadrate"] == b["quadrate"],
                  "typen": a["typen"] == typesB, "interkalate": a["interkalate_nichtgruppe"] == b["interkalate_nichtgruppe"],
                  "vier": a["vier"] == b["vier"], "desarg": a["desarg"] == b["desarg"],
                  "ea_vert": a["ea_vert"] == b["ea_vert"], "desarg_nach_ea": a["desarg_nach_ea"] == b["desarg_nach_ea"],
                  "grp_vert": a["grp_vert"] == b["grp_vert"], "transl": a["transl"] == b["transl"]}
        ok = all(checks.values())
        bad += not ok
        print(f"  q={q} ({a['n']}, {q}^{a['k']}) {a['hash']}: Pfad A = Pfad B: {'ja' if ok else 'NEIN ' + str([k for k, v in checks.items() if not v])}")
    json.dump(B, open(f"pb{q}.json", "w"))
    print(f"q={q}: {len(A)} Klassen verglichen, Abweichungen: {bad}  [{time.time()-T0:.0f} s]")
    assert bad == 0

if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3:])
