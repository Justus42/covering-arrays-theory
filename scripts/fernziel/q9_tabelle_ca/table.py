"""Teil A: Klassifikationstabelle der (n, 9^k, n-k+1)_9-MDS-Codes, k >= 2, d >= 5 (classes.json aus gen_classes.py).
Je Klasse: |Aut| (Traces), linear (Vergleich mit den linearen Klassen aus Bögen/Dualcodes, Glynns 10-Bogen),
additiv über GF(3) (additive.py bzw. Ausschlussregeln), Verkürzungen/Punktierungen (Abschluss in der Tabelle),
Abgleich der Namen mit Nr. 330. Ausgabe: Text auf stdout, table.json."""
import json, itertools, time
from species import code_graph
from nautyutil import canon_hash, grpsize_traces
from gf9lin import linear_reps, rs, glynn
from additive import additive, v3

q = 9
T0 = time.time()
C = json.load(open("classes.json"))
for e in C: e["words"] = [tuple(w) for w in e["words"]]
cells = {}
for e in C: cells.setdefault((e["n"], e["k"]), []).append(e)
byhash = {(e["n"], e["k"], e["hash"]): e for e in C}

# ---------- lineare Klassen je Zelle
lin = {}
for (n, k) in sorted(cells):
    if (n, k) == (10, 5):
        reps = {}
        for W in (rs(5), glynn()[0]):
            reps[canon_hash(*code_graph(W, 10, q))] = W
    else:
        reps = linear_reps(n, k)
    lin[(n, k)] = set(reps)
    print(f"lineare Klassen [{n},{k},{n-k+1}]_9: {len(reps)}  [{time.time()-T0:.0f} s]", flush=True)
gw, eta = glynn()
hg = canon_hash(*code_graph(gw, 10, q)); hn = canon_hash(*code_graph(rs(5), 10, q))
print(f"Glynns 10-Bogen (eta={eta}) ist ein Bogen; Code [10,5,6]_9 Klasse {hg[:10]}, Normkurve {hn[:10]}, verschieden: {hg != hn}")

# ---------- |Aut|, linear
for e in C:
    e["aut"] = int(float(grpsize_traces(*code_graph(e["words"], e["n"], q))))
    e["linear"] = e["hash"] in lin[(e["n"], e["k"])]
for key in sorted(cells):
    miss = lin[key] - {e["hash"] for e in cells[key]}
    print(f"Zelle {key}: lineare Klassen nicht in der Tabelle: {len(miss)}")
print(f"[|Aut|, linear: {time.time()-T0:.0f} s]", flush=True)

# ---------- Abgleich mit Nr. 330 (Namen = Hash-Präfix)
n330 = {(7, 3): ["t3c4c2c6cb2c2", "t3c236078658c", "t3c06a1b1c960", "t3c0f6fbdb114", "t3c3ff6542536", "t3cb24fb89843"],
        (8, 4): ["t4ce68ea12511", "t4cf1c48b3667", "t4c0cc8a0c61c", "t4cc28013f45b", "t4c67d405aab9", "t4cee4ce6bf15"],
        (9, 5): ["t5cce80e9a6f3", "t5c78bca9ec02", "t5c94850ae1a9"], (10, 6): ["t6c1d2b903cac"]}
for key, names in n330.items():
    mine = sorted(e["hash"][:10] for e in cells[key]); ref = sorted(x[3:] for x in names)
    print(f"Abgleich Nr. 330 {key}: {'gleich' if mine == ref else 'VERSCHIEDEN ' + str(mine)}")

# ---------- Verkürzen und Punktieren
def shorten(W, i, s): return [w[:i] + w[i + 1:] for w in W if w[i] == s]
def puncture(W, i): return [w[:i] + w[i + 1:] for w in W]
def lookup(W, n, k):
    h = canon_hash(*code_graph(W, n, q))
    return byhash.get((n, k, h))
closure_ok = True
for e in C:
    n, k = e["n"], e["k"]; e["short"] = {}; e["punct"] = {}
    if n == 6: continue
    syms = range(q) if len(e["words"]) <= 6561 else [0]
    for i in range(n):
        if k >= 3:
            for s in syms:
                f = lookup(shorten(e["words"], i, s), n - 1, k - 1)
                if f is None: closure_ok = False; print("  FEHLER Verkürzung", e["name"], i, s)
                else: e["short"][f["name"]] = e["short"].get(f["name"], 0) + 1
        if n - k >= 5:
            f = lookup(puncture(e["words"], i), n - 1, k)
            if f is None: closure_ok = False; print("  FEHLER Punktierung", e["name"], i)
            else: e["punct"][f["name"]] = e["punct"].get(f["name"], 0) + 1
print(f"Abschluss: jede Verkürzung/Punktierung liegt in der Tabelle: {closure_ok}  [{time.time()-T0:.0f} s]", flush=True)

# ---------- Additivität
status = {}
order = sorted(C, key=lambda e: (e["k"], e["n"]))
for e in order:
    n, k = e["n"], e["k"]
    if e["linear"]: e["add"] = (True, "linear")
    elif v3(e["aut"]) < 2 * k: e["add"] = (False, f"3^{2*k} teilt |Aut| nicht")
    else:
        bad = [nm for nm in e["short"] if not status.get(nm, (True,))[0]] + [nm for nm in e["punct"] if not status.get(nm, (True,))[0]]
        if bad: e["add"] = (False, f"Verkürzung/Punktierung {bad[0]} nicht additiv")
        else:
            ok, why, oA, oP = additive(e["words"], n, k)
            e["add"] = (ok, f"Gruppentest: |A0|={oA}, {why}")
    status[e["name"]] = e["add"]
print(f"[Additivität: {time.time()-T0:.0f} s]", flush=True)

# ---------- Ausgabe
print("\nKlassen je Zelle (Klassen / linear / additiv):")
print("   n \\ k " + "".join(f"{k:>14}" for k in range(2, 8)))
for n in range(6, 12):
    row = f"  {n:>6} "
    for k in range(2, 8):
        d = n - k + 1
        if d < 5: row += f"{'':>14}"; continue
        L = cells.get((n, k), [])
        row += f"{len(L):>6} /{sum(e['linear'] for e in L):>2} /{sum(e['add'][0] for e in L):>2}" if L or n == 11 else f"{0:>6} /{0:>2} /{0:>2}"
    print(row)
for key in sorted(cells):
    n, k = key; L = sorted(cells[key], key=lambda e: -e["aut"])
    print(f"\n({n}, 9^{k}, {n-k+1})_9: {len(L)} Klassen, linear {sum(e['linear'] for e in L)}, additiv {sum(e['add'][0] for e in L)}")
    for e in L:
        sh = ", ".join(f"{a}×{b}" for a, b in sorted(e["short"].items()))
        pu = ", ".join(f"{a}×{b}" for a, b in sorted(e["punct"].items()))
        print(f"  {e['name']:<28} {e['hash'][:10]} |Aut|={e['aut']:<12} lin={'j' if e['linear'] else 'n'} add={'j' if e['add'][0] else 'n'} ({e['add'][1]})"
              + (f"; Verk.: {sh}" if sh else "") + (f"; Punkt.: {pu}" if pu else ""))
# Herkunft: aus welchen Klassen der Länge n+1 entsteht eine Klasse durch Verkürzen/Punktieren
print("\nKlassen, die weder Verkürzung noch Punktierung einer Klasse der Länge n+1 sind (maximal in der Tabelle):")
img = set()
for e in C: img |= set(e["short"]) | set(e["punct"])
for key in sorted(cells):
    m = [e["name"] for e in cells[key] if e["name"] not in img and key[0] < 10]
    if m: print(f"  {key}: {len(m)}: " + ", ".join(m[:12]) + (" …" if len(m) > 12 else ""))
json.dump([{k: v for k, v in e.items() if k != "words"} for e in C], open("table.json", "w"), indent=0, default=str)
print(f"[table.py {time.time()-T0:.0f} s]")
