"""Erzeugt die Ergebnistabellen fuer KONSTRUKTIV_464_OPUS.md aus den Logs in out/."""
import json, collections

print("## Familie 1 (GF(4)-linear, 10 Faelle)\n")
cp = {json.loads(l)["case"]: json.loads(l) for l in open("out/fam1_cpsat.jsonl")}
tb = collections.defaultdict(lambda: 99)
for fn in ("out/fam1_tabu.txt", "out/fam1_tabu_b22.txt"):
    for l in open(fn):
        p = l.split(); k, B = int(p[1]), int(p[3]); v = int(p[p.index("best") + 1])
        tb[(k, B)] = min(tb[(k, B)], v)
print("| Fall | Nullspalten | Partition | CP-SAT <= 20 | Tabu B=20 | B=21 | B=22 | B=23 |")
print("|---|---|---|---|---|---|---|---|")
for k in range(10):
    r = cp.get(k, {})
    cell = lambda B: "—" if tb[(k, B)] == 99 else str(tb[(k, B)])
    print(f"| {k} | {r.get('zeros','?')} | {tuple(r.get('part',[]))} | {r.get('status','nicht gelaufen')} ({r.get('wall','')} s) | {cell(20)} | {cell(21)} | {cell(22)} | {cell(23)} |")

print("\n## Familie 2 (additiv, Tabu Runde 1: beste ungedeckte Klassen beim Budget)\n")
for fn, lab in (("out/fam2_tabu_r1.txt", "Runde 1 (150k Iter., Seed 1)"), ("out/fam2_tabu_r2.txt", "Runde 2 (600k Iter., Seeds 2, 3, nur beste Klassen)")):
    try:
        L = [l.split() for l in open(fn)]
    except FileNotFoundError:
        continue
    print(f"{lab}:\n")
    print("| d | Budget | Klassen | Verteilung (ungedeckte Klassen: Anzahl Klassen) | Minimum |")
    print("|---|---|---|---|---|")
    for d in (2, 3, 4):
        best = collections.defaultdict(lambda: 10**9)
        for p in L:
            if int(p[1]) == d:
                best[int(p[3])] = min(best[int(p[3])], int(p[p.index("best") + 1]))
        if not best:
            continue
        c = collections.Counter(best.values())
        B = {2: 81, 3: 40, 4: 20}[d]
        print(f"| {d} | {B} | {len(best)} | " + ", ".join(f"{v}: {c[v]}" for v in sorted(c)) + f" | {min(c)} |")
    print()
try:
    print("CP-SAT (Familie 2):\n")
    print("| d | Klasse | dim R_i | Budget | Status | Zeit |")
    print("|---|---|---|---|---|---|")
    for l in open("out/fam2_cpsat.jsonl"):
        r = json.loads(l)
        print(f"| {r['d']} | {r['n']} | {r['dimR']} | {r['budget']} | {r['status']} | {r['wall']} s |")
except FileNotFoundError:
    pass

print("\n## Familie 3 (Hybrid)\n")
print("| Unterraum | w | B | Kappe | Seed | Tabu-Kosten | fehlende Tupel | Reparatur | Zeilen gesamt | Eigenpruefung fehlend |")
print("|---|---|---|---|---|---|---|---|---|---|")
for l in open("out/hybrid_r1.jsonl"):
    r = json.loads(l)
    if "best_total" in r:
        continue
    print(f"| {r['tag']} | {r['w']} | {r['B']} | {r['cap']} | {r['seed']} | {r['tabu_cost']} | {r['miss']} | {r['rep_status']} {r.get('rep_rows')} | {r.get('total','—')} | {r.get('missing_check','—')} |")
print()
for l in open("out/hybrid_r1.jsonl"):
    r = json.loads(l)
    if "best_total" in r:
        print(f"- {r['tag']}: bester Gesamtwert {r['best_total']}")
