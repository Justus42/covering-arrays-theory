"""Messung 4: Hochrechnung aus den Protokollen von m1_natbench.sh, m2_checker.sh und m3_sweep.sh.
Aufruf: hochrechnung.py M1.txt M2.txt SWEEP.tsv M3.txt
Feste Eingaben (nicht hier gemessen, Quelle je Zeile):
  T6_CONRON_CPU = 3211 s, T6_CONRON_WALL = 1621 s  (PALOMAR_PREFLIGHT_MDS_Q9_OPUS §Ergebnis, Lauf 51141232477)
  T6_COMPARATOR = 8071 s, T6_SUM = 15046 s, BUDGET = 19800 s (ebd.)
  CAP = 3600 s Wand bei --jobs=2 (verify_submission.py @ e54accd, ebd. §5.2)
  M5B1 = 11.9 h lokale Modulzeit K7.2 + K7.3 + Zählschritt (LEAN_MDS_Q9_STUFE5B1_OPUS §5.2)
  RULE = 0.29-0.34 con-ron-CPU je Lean-Modulzeit (PALOMAR_PREFLIGHT §Ergebnis), 0.6 Lean-Replay je Modulzeit
  K71_TODAY: 88 Ausschlüsse 81 281 335, 7 Überlebende 10 558 028 Knoten (dlx3-Zählung, Wurzel-Symmetrie; K71_SCHLANK §5)
  MATHLIB = 1.2-1.35 (Kernel mit/ohne Mathlib, LEAN_MDS_Q9_STUFE5A §1)
  GLUE01 = 0.1-0.3 h (Satz G, K71_SCHLANK §1.5, Schätzung C)"""
import re, sys
m1, m2, sw, m3 = sys.argv[1:5]
T6_CONRON_CPU, T6_CONRON_WALL, T6_COMPARATOR, T6_SUM, BUDGET, CAP = 3211, 1621, 8071, 15046, 19800, 3600
M5B1_H, RULE = 11.9, (0.29, 0.34)
K71_88, K71_7 = 81281335, 10558028
MATHLIB = (1.2, 1.35)
def cpu(line):
    m = re.search(r"user_s=([\d.]+) sys_s=([\d.]+)", line); return float(m.group(1)) + float(m.group(2))
# ---- 1: Kosten je Nat-Operation
print("== (1) Nat.land/Nat.lor-Kette: Kosten je Operation (3 Operationen je Schritt), aus längster minus kürzester Kette")
ths = open(m1).read()
ext = {}
fail = set()
for l in ths.splitlines():
    m = re.match(r"(NB\.t(\d+)_(\d+)) (con-ron|nanoda|leanchecker): TIMED exit=(-?\d+)", l)
    if m:
        key = (int(m.group(2)), int(m.group(3)), m.group(4))
        if m.group(5) == "0": ext[key] = cpu(l)
        else: fail.add(key)
LK = {}
for b, i, x, u in re.findall(r"^NB\.t(\d+)_(\d+) lean-kernel: ([\d.]+)(ms|s)", ths, re.M):
    LK[(int(b), int(i))] = float(x) / (1000 if u == "ms" else 1)
bits = sorted({b for b, _ in LK})
print("Bits\tLean-Kernel µs/Op\tcon-ron µs/Op\tNanoDa µs/Op\tleanchecker µs/Op")
def slope(get, its):
    lo, hi = its[0], its[-1]
    return (get(hi) - get(lo)) / ((hi - lo) * 3) * 1e6
for b in bits:
    its = sorted(i for bb, i in LK if bb == b)
    row = [f"{slope(lambda i: LK[(b, i)], its):.1f}"]
    for k in ("con-ron", "nanoda", "leanchecker"):
        ok = [i for i in its if (b, i, k) in ext]
        row.append(f"{slope(lambda i: ext[(b, i, k)], ok):.1f}" + ("" if ok == its else f" (bis {ok[-1]} Schritte)"))
    print(f"{b}\t" + "\t".join(row))
for b, i, k in sorted(fail):
    print(f"nicht angenommen (Abbruch, siehe Log): {k} bei {b} Bit, {i} Schritten")
# ---- 2: Kosten je K7.1-Knoten
print("\n== (2) K7.1-Segment n06k2-21, 4 000 Records: ms je Knoten (Segment minus Basisexport)")
t2 = open(m2).read(); NODES = 4000
kern = {p: float(x) for p, x in re.findall(r"^(\w21) Kernel.*type checking ([\d.]+)s", t2, re.M)}
rep = {}
for l in t2.splitlines():
    m = re.match(r"(\w21)(base)? (con-ron|nanoda|leanchecker): TIMED", l)
    if m: rep[(m.group(1), bool(m.group(2)), m.group(3))] = cpu(l)
per = {}
print("Kodierung\tLean-Kernel\tcon-ron\tNanoDa\tleanchecker")
for p, nm in (("U21", "ungepackt"), ("P21", "gepackt (heute)"), ("Z21", "ein Nat je Zustand")):
    per[p] = {"lean": kern[p] / NODES * 1e3}
    for k in ("con-ron", "nanoda", "leanchecker"):
        per[p][k] = (rep[(p, False, k)] - rep[(p, True, k)]) / NODES * 1e3
    print(f"{nm}\t{per[p]['lean']:.2f}\t{per[p]['con-ron']:.2f}\t{per[p]['nanoda']:.2f}\t{per[p]['leanchecker']:.2f}")
print(f"Faktor gepackt/ungepackt (Lean-Kernel): {per['U21']['lean'] / per['P21']['lean']:.2f}; "
      f"ein Nat/gepackt: {per['P21']['lean'] / per['Z21']['lean']:.2f} (Lean), {per['P21']['con-ron'] / per['Z21']['con-ron']:.2f} (con-ron)")
# ---- 3: Knoten
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import subprocess
tab = subprocess.run([sys.executable, __file__.rsplit("/", 1)[0] + "/sweep_table.py", sw], capture_output=True, text=True).stdout
S = {g: int(x.replace(",", "")) for g, x in re.findall(r"SUMME (\d+) [^:]+:.*min\(heute, dyn, stable\) ([\d,]+)", tab)}
T = {g: int(x.replace(",", "")) for g, x in re.findall(r"SUMME (\d+) [^:]+:.*heute\(Records\) ([\d,]+)", tab)}
n_dlx = K71_88 + K71_7; n_today = T["88"] + T["7"]; n_of = S["88"] + S["7"]
print(f"\n== (3) K7.1-Knoten (95 Spezies ohne n06k2-01): heute als dlx3-Zählung {n_dlx:,}, in Checker-Zählweise {n_today:,}; "
      f"mit Orbital-Fixing an der Wurzel (je Spezies Minimum aus heute, dyn, stable) {n_of:,}; Faktor {n_today / n_of:.2f}")
# Decke jeder Symmetriebehandlung auf den 6 Spezies von m3_orbital.sh: Knoten ohne Symmetrie / |Aut(X)|
k71 = dict(l.split() for l in open(sw.rsplit("/", 1)[0] + "/k71_sym.txt"))
cur = None; res = {}
for l in open(m3):
    m = re.match(r"== (n06k2-\d+) sel=(\w+) D=(\d)", l)
    if m: cur = m.groups(); continue
    m = re.search(r"\|Aut\|=(\d+) D=\d nodes=(\d+)", l)
    if m and cur: res[cur] = (int(m.group(1)), int(m.group(2))); cur = None
print("\nRichtwert (Argument, kein Beweis): Symmetrie kürzt denselben Baum (Musterwahl wie D = 0) höchstens etwa um |Aut|, also Knoten(D=0)/|Aut|")
print("Spezies\t|Aut|\tD=0\theute (dlx3)\theute (Records)\tnur Überspringen an der Wurzel\tbestes Orbital-Fixing (D, Wahl)\tRichtwert D=0/|Aut|")
A = B = Cc = A2 = 0
for sid in sorted({k[0] for k in res}):
    a, d0 = res[(sid, "dyn", "0")]
    bst = min((v[1], k[2], k[1]) for k, v in res.items() if k[0] == sid and k[2] != "0" and k[1] in ("dyn", "stable"))
    td = res.get((sid, "today", "0"), (0, 0))[1]; sk = res.get((sid, "skip", "1"), (0, 0))[1]
    print(f"{sid}\t{a}\t{d0:,}\t{int(k71[sid]):,}\t{td:,}\t{sk:,}\t{bst[0]:,} ({bst[1]}, {bst[2]})\t{d0 // a:,}")
    A += td; A2 += int(k71[sid]); B += min(bst[0], td); Cc += d0 // a
print(f"Summe: heute (Records) {A:,} (dlx3-Zählung {A2:,}); bestes Orbital-Fixing (heute als Rückfall) {B:,} (Faktor {A / B:.2f}); "
      f"Richtwert {Cc:,} (Faktor {A / Cc:.1f})")
# ---- 4: Hochrechnung
print("\n== (4) Hochrechnung K7.1 (95 Spezies; dazu Satz G 0,1-0,3 h)")
print("Variante\tKnoten\tLean-Kernel h (ohne Mathlib / mit Faktor 1,2-1,35)\tcon-ron CPU-h\tleanchecker h")
rows = [("heute (dlx3-Zählung, wie K71_SCHLANK): gepackt", n_dlx, "P21"), ("heute (Records): gepackt, Wurzel-Symmetrie", n_today, "P21"), ("gepackt + Orbital-Fixing", n_of, "P21"),
        ("ein Nat je Zustand + Orbital-Fixing", n_of, "Z21")]
for nm, n, p in rows:
    L = n * per[p]["lean"] / 3.6e6
    print(f"{nm}\t{n:,}\t{L:.1f} / {L * MATHLIB[0]:.1f}-{L * MATHLIB[1]:.1f}\t{n * per[p]['con-ron'] / 3.6e6:.1f}\t{n * per[p]['leanchecker'] / 3.6e6:.1f}")
avail = 2 * CAP - T6_CONRON_CPU
c5 = [r * M5B1_H * 3600 for r in RULE]
cr = min(per["P21"]["con-ron"], per["Z21"]["con-ron"]) / 1000   # s je Knoten
print(f"\ncon-ron-Kappe palomar-standard-v1: {CAP} s Wand bei --jobs=2, also höchstens {2 * CAP} CPU-s; t <= 6 braucht "
      f"{T6_CONRON_CPU} CPU-s ({T6_CONRON_WALL} s Wand). Rest für t = 7: {avail} CPU-s.")
print(f"  5b-1 (K7.2, K7.3, Zählschritt; Regel 0,29-0,34 × {M5B1_H} h Modulzeit): {c5[0]:.0f}-{c5[1]:.0f} CPU-s")
print(f"  K7.1 mit Orbital-Fixing, bester con-ron-Checker ({cr * 1000:.2f} ms/Knoten): {n_of * cr:.0f} CPU-s")
print(f"  Summe t = 7: {c5[0] + n_of * cr:.0f}-{c5[1] + n_of * cr:.0f} CPU-s gegen {avail} CPU-s: "
      f"Faktor {(c5[0] + n_of * cr) / avail:.1f}-{(c5[1] + n_of * cr) / avail:.1f} zu viel")
print(f"  K7.1 allein dürfte (bei 5b-1 = 0) höchstens {avail / cr:,.0f} Knoten haben; gemessen {n_of:,} "
      f"(Faktor {n_of * cr / avail:.1f})")
lc = n_of * per["P21"]["leanchecker"] / 1000
print(f"Comparator (einfädiger Lean-Replay): t <= 6 {T6_COMPARATOR} s; K7.1 mit Orbital-Fixing +{lc:.0f} s "
      f"(leanchecker, gepackt) gegen Gesamtbudget {BUDGET} s (t <= 6 alle Phasen {T6_SUM} s)")
