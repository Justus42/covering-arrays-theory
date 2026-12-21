"""Tabellen für DREITEILNETZE_DATEN_OPUS.md aus pa7/pa8/pa9.json (Pfad A, mit Pfad B abgeglichen) und
Loop-Invarianten der einzigen Nicht-Gruppen-Hauptklasse, die in Zweierschnitten mit k >= 3 vorkommt."""
import json, itertools
from species import code_graph
from nautyutil import canon_hash

ADD_NL = {"0f6fbdb114", "368be9f710"}                     # nichtlinear, additiv (MDS_Q9_TABELLE_CA_OPUS §2.3)
NONADD = {"3ff6542536", "b24fb89843", "40ad0649db", "11f69bd2b7", "ee4ce6bf15", "d846aec1a6", "94850ae1a9", "4b8418d2a1"}

def pct(a, b): return f"{100 * a / b:.1f} %" if b else "–"

def typ(h):
    return "nicht additiv" if h in NONADD else ("additiv, nichtlinear" if h in ADD_NL else "linear")

A9 = json.load(open("pa9.json"))
print("## Tabelle q = 9, k >= 3 (alle Klassen)\n")
print("| Zelle | Klasse | Typ | Schnitte | 3-Teilnetze | Z3² | Z9 | keine Gruppe | 4-Teilnetze | desarguessch | Translationsnetz | #Z3²-Teilnetze je 4-Netz (0/1/2/3/4) |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in sorted([r for r in A9 if r["k"] >= 3], key=lambda r: (r["k"], r["n"], typ(r["hash"]), r["hash"])):
    t = r["typen"]
    ng = t.get("keine", 0)
    ngk = ", ".join(f"`{h}`" for h in r["nichtgruppe_klassen"])
    print(f"| ({r['n']}, 9^{r['k']}, {r['n']-r['k']+1}) | `{r['hash']}` | {typ(r['hash'])} | {r['schnitte']} | {r['quadrate']} | "
          f"{pct(t.get('Z3^2', 0), r['quadrate'])} | {t.get('Z9', 0)} | {pct(ng, r['quadrate'])}{' (' + ngk + ')' if ngk else ''} | {r['vier']} | "
          f"{pct(r['desarg'], r['vier'])} | {pct(r['transl'], r['vier'])} | {'/'.join(map(str, r['ea_vert']))} |")

print("\n## Spezies (k = 2) je Zelle\n")
print("| n | Spezies | nur Gruppen | mit Z9 | ohne jede Gruppe | 4-Netz mit 4 Z3²-Teilnetzen, nicht Translationsnetz | in Zweierschnitten mit k >= 3 |")
print("|---|---|---|---|---|---|---|")
inslice = set()
for r in A9:
    if r["k"] >= 3: inslice |= set(r["spezies"])
for n in range(6, 11):
    S = [r for r in A9 if r["k"] == 2 and r["n"] == n]
    allg = [r for r in S if r["typen"].get("keine", 0) == 0]
    z9 = [r for r in S if "Z9" in r["typen"]]
    nog = [r for r in S if set(r["typen"]) == {"keine"}]
    ntr = [r for r in S if r["transl"] != r["ea_vert"][4]]
    sl = [r for r in S if r["hash"] in inslice]
    print(f"| {n} | {len(S)} | {len(allg)} | {len(z9)} | {len(nog)} | {len(ntr)} ({', '.join(r['name'] for r in ntr) or '–'}) | {len(sl)} ({', '.join(r['name'] for r in sl)}) |")

print("\n## Maximale MOLS-Spezies (EW): Kurzprofil\n")
print("| Spezies | n | 3-Teilnetze: Z3² / Z9 / keine | 4-Netze desarguessch | #Z3²-Teilnetze je 4-Netz (0/1/2/3/4) | #Gruppen-Teilnetze je 4-Netz (0/1/2/3/4) |")
print("|---|---|---|---|---|---|")
for r in sorted([r for r in A9 if r["k"] == 2 and r["name"].startswith("EWmax") and "/" not in r["name"]], key=lambda r: (r["n"], int(r["name"].split(":")[1]))):
    t = r["typen"]
    print(f"| {r['name']} | {r['n']} | {t.get('Z3^2', 0)} / {t.get('Z9', 0)} / {t.get('keine', 0)} | {r['desarg']}/{r['vier']} | "
          f"{'/'.join(map(str, r['ea_vert']))} | {'/'.join(map(str, r['grp_vert']))} |")

print("\n## Zusammenfassungen q = 9\n")
k2 = [r for r in A9 if r["k"] == 2]; k3 = [r for r in A9 if r["k"] >= 3]
print(f"- Klassen: {len(A9)} ({len(k2)} Spezies, {len(k3)} mit k >= 3).")
print(f"- 3-Teilnetze gesamt (mit Vielfachheit): {sum(r['quadrate'] for r in A9)}; 4-Teilnetze: {sum(r['vier'] for r in A9)}.")
print(f"- k >= 3: 3-Teilnetze {sum(r['quadrate'] for r in k3)}, davon gruppenisotop "
      f"{sum(r['quadrate'] - r['typen'].get('keine', 0) for r in k3)}; 4-Teilnetze {sum(r['vier'] for r in k3)}.")
for n in range(6, 11):
    s = set()
    for r in k2:
        if r["n"] == n: s |= set(r["nichtgruppe_klassen"])
    print(f"- k = 2, n = {n}: {len(s)} verschiedene Nicht-Gruppen-Hauptklassen")
print(f"- Z9 in Klassen mit k >= 3: {sum(r['typen'].get('Z9', 0) for r in k3)}; Spezies mit Z9: {sum('Z9' in r['typen'] for r in k2)}.")
print(f"- Zahl 2 zyklischer (Z3²) 3-Teilnetze in einem 4-Netz: {sum(r['ea_vert'][2] for r in A9)} mal (alle Klassen).")
print(f"- Zahl 2 gruppenisotoper 3-Teilnetze in einem 4-Netz: {sum(r['grp_vert'][2] for r in A9)} mal, nur in Spezies mit Z9: "
      f"{all('Z9' in r['typen'] for r in A9 if r['grp_vert'][2])}.")
alladd = {r["hash"] for r in A9 if r["typen"].get("keine", 0) == 0}
print(f"- Klassen, in denen alle 3-Teilnetze gruppenisotop sind: {len(alladd)} (k = 2: {sum(1 for r in k2 if r['hash'] in alladd)}, "
      f"k >= 3: {sum(1 for r in k3 if r['hash'] in alladd)}).")
ng = set()
for r in k3: ng |= set(r["nichtgruppe_klassen"])
print(f"- Nicht-Gruppen-Hauptklassen in Zweierschnitten mit k >= 3: {sorted(ng)}; mit Info {[r['sqinfo'] for r in k3 if r['sqinfo']][0]}.")
contain = [r["name"] for r in k2 if set(r["nichtgruppe_klassen"]) & ng]
print(f"- Schnitt-Spezies der Klassen mit k >= 3: {len(inslice)}: {', '.join(r['name'] for r in k2 if r['hash'] in inslice)}")
print(f"- Spezies, die diese Hauptklasse enthalten: {len(contain)}: {', '.join(contain)}")

print("\n## Kontrollen q = 7, 8\n")
print("| q | Zelle | Klasse | 3-Teilnetze | Typen | 4-Teilnetze | desarguessch |")
print("|---|---|---|---|---|---|---|")
for q in (7, 8):
    for r in json.load(open(f"pa{q}.json")):
        print(f"| {q} | ({r['n']}, {q}^{r['k']}, {r['n']-r['k']+1}) | `{r['hash']}` | {r['quadrate']} | {r['typen']} | {r['vier']} | {pct(r['desarg'], r['vier'])} |")

# ---- Loop-Invarianten der Hauptklasse in Zweierschnitten mit k >= 3
C = {e["hash"][:10]: e for e in json.load(open("classes.json"))}
target = sorted(ng)[0]
sp = C["e302e7f178"]   # dualhall:81:0-1-2 (Schnitt-Spezies von (8,9^3,6) 40ad...)
words = [tuple(w) for w in sp["words"]]
for T in itertools.combinations(range(len(words[0])), 3):
    w3 = [tuple(w[i] for i in T) for w in words]
    if canon_hash(*code_graph(w3, 3, 9))[:10] == target: break
L = {(a, b): c for a, b, c in w3}
props = {"kommutativ": 0, "links-IP": 0, "rechts-IP": 0, "flexibel": 0, "Bol(links)": 0, "Moufang": 0, "potenzassoziativ (x·x)·x = x·(x·x)": 0}
nuc = set()
for r0 in range(9):
    for c0 in range(9):
        f = {r: L[r, c0] for r in range(9)}; g = {s: L[r0, s] for s in range(9)}
        fi = {v: k for k, v in f.items()}; gi = {v: k for k, v in g.items()}
        op = lambda u, v: L[fi[u], gi[v]]
        e = L[r0, c0]; R = range(9)
        props["kommutativ"] += all(op(x, y) == op(y, x) for x in R for y in R)
        flex = all(op(op(x, y), x) == op(x, op(y, x)) for x in R for y in R)
        props["flexibel"] += flex
        lbol = all(op(x, op(y, op(x, z))) == op(op(x, op(y, x)), z) for x in R for y in R for z in R)
        props["Bol(links)"] += lbol
        props["Moufang"] += all(op(op(x, y), op(z, x)) == op(op(x, op(y, z)), x) for x in R for y in R for z in R)
        inv = {x: next(y for y in R if op(x, y) == e) for x in R}
        linv = {x: next(y for y in R if op(y, x) == e) for x in R}
        props["links-IP"] += all(op(linv[x], op(x, y)) == y for x in R for y in R)
        props["rechts-IP"] += all(op(op(y, x), inv[x]) == y for x in R for y in R)
        props["potenzassoziativ (x·x)·x = x·(x·x)"] += all(op(op(x, x), x) == op(x, op(x, x)) for x in R)
        ln = sum(all(op(op(a, x), y) == op(a, op(x, y)) for x in R for y in R) for a in R)
        mn = sum(all(op(op(x, a), y) == op(x, op(a, y)) for x in R for y in R) for a in R)
        rn = sum(all(op(op(x, y), a) == op(x, op(y, a)) for x in R for y in R) for a in R)
        nuc.add((ln, mn, rn))
print(f"\n## Hauptklasse `{target}`: Eigenschaften der 81 Hauptloops (Zahl der Loops mit Eigenschaft)\n")
print(f"- {props}")
print(f"- (|linker|, |mittlerer|, |rechter| Kern) über alle 81 Hauptloops: {sorted(nuc)}")
