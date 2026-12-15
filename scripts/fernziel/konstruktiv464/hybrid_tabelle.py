"""Kompakte Hybrid-Tabelle (Markdown) aus out/hybrid_r1.jsonl: bester Gesamtwert je Unterraum, B, Kappe."""
import json, collections
best = collections.defaultdict(lambda: None); tags = []; w = {}
for l in open("out/hybrid_r1.jsonl"):
    r = json.loads(l)
    if "best_total" in r:
        continue
    if r["tag"] not in tags:
        tags.append(r["tag"])
    w[r["tag"]] = r["w"]
    k = (r["tag"], r["B"], "0" if r["cap"] == 0 else "K")
    if r.get("missing_check") == 0 and (best[k] is None or r["total"] < best[k]):
        best[k] = r["total"]
print("| Unterraum | `|U|` | `B` | Kappe 0 | Quadrupel-Kappe | bester Gesamtwert |")
print("|---|---|---|---|---|---|")
for t in tags:
    Bs = sorted({k[1] for k in best if k[0] == t} | {k[1] for k in list(best) if k[0] == t}, reverse=True)
    for B in Bs:
        a, b = best[(t, B, "0")], best[(t, B, "K")]
        m = min(v for v in (a, b) if v is not None)
        print(f"| {t} | {w[t]} | {B} | {a} | {b} | {m} |")
