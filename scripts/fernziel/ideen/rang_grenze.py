#!/usr/bin/env python3
"""Rang-Bauart in den R2-Zellen t = q-1: Zufallsstichprobe, lokale Suche, Pruefung (F1)-(F3).

Nur Standardbibliothek + C-Kern rang_grenze_core.c (wird mit gcc in --scratch uebersetzt).
Aufruf (vom Repo-Wurzelverzeichnis):
  python3 scripts/fernziel/ideen/rang_grenze.py --out docs/fernziel/ideen/rang_grenze.txt \
      [--scratch DIR]

Mathematik. s Primzahlpotenz, K = F_s, q = s+1, Symbole = Punkte von PG(1,s):
Symbol a in {0..s-1} <-> u = (1,a), Symbol s <-> u = (0,1). t = q-1, n = t+3, D = t+5.
T = (T_1..T_n), T_i in K^{D x 2}.
  A_T   = {a in Q^n : T_1 u_{a_1}, ..., T_n u_{a_n} linear abhaengig}
  B_j   = {b in Q^{[n] \\ j} : die n-1 Vektoren T_i u_{b_i}, i != j, abhaengig}
  (F1) A_T ist CA der Staerke t.  (F2) |B_j| >= q^(t-2) (zusaetzlich: B_j ist CA der Staerke t-2).
  (F3) x := |A_T| - q^t >= (q-1) max_j |B_j|.
  G3 := (q-1) min_{|I|=3} sum_{j in I} |B_j|;  O := max_{j<j'} #{a : a\\j in B_j und a\\j' in B_j'}.
Koerper: s prim -> Z/s; s = 4 -> F_2[z]/(z^2+z+1), Elementcode b0 + 2 b1 <-> b0 + b1 z.

Zufall (deterministisch):
  * Ziehung eines T aus rng: for i in 0..n-1: for r in 0..D-1: for c in 0..1: T_i[r][c] = rng.randrange(s).
  * Stichprobe: rng = random.Random(1000 + q), NSAMP Ziehungen nacheinander.
  * Lokale Suche Lauf r = 0..3: rng = random.Random(2000 + 10 q + r). Lauf 0 startet beim besten
    Stichproben-T (kleinstes |A|, bei Gleichstand das frueheste); Laeufe 1..3 ziehen zuerst ein T aus rng.
    Zug: k = rng.randrange(10); i = rng.randrange(n);
      k < 8: r = rng.randrange(D), c = rng.randrange(2), neuer Code = (alt + 1 + rng.randrange(s-1)) mod s;
      k >= 8: c = rng.randrange(2), Spalte c von T_i neu: D-mal rng.randrange(s) (r = 0..D-1).
    Annahme, falls |A| nicht steigt. Feste Zugzahl, keine Zeitgrenze.
Pruefungen: jedes Stichproben-T voll (F1 mit exakter Abdeckungspruefung, F2 inkl. Abdeckung von B_j, F3);
in der lokalen Suche (F2),(F3) auf jedem angenommenen Zug, (F1)-(F3) voll auf dem Laufbesten.
"""
import argparse
import hashlib
import itertools
import os
import random
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CORE_SRC = Path(__file__).resolve().parent / "rang_grenze_core.c"
DEFAULT_SCRATCH = "/tmp/claude-0/s/276591524752/scratchpad/rang_grenze"

CELLS = [(2, 3, 2, 5, 7), (3, 4, 3, 6, 8), (4, 5, 4, 7, 9), (5, 6, 5, 8, 10)]
# Budget je q: Stichprobengroesse, Zuege je Lauf der lokalen Suche (4 Laeufe)
BUDGET = {3: (2000, 20000), 4: (2000, 20000), 5: (2000, 10000), 6: (200, 1000)}

REFS = {
    (2, 5, 3): [("docs/extern/GUTACHTEN_CHATGPT_2026-12-03.md", "| (2,5,3) | 11 | 11 | 11 |",
                 "CAN(2,5,3) = 11 (Untergrenze 11 = Obergrenze 11)"),
                ("docs/fernziel/R2_GEGENLESE_CLAUDE.md", "bekannten Wert 11",
                 "CAN(2,5,3): bekannter Wert 11")],
    (3, 6, 4): [("docs/fernziel/R1_OBEN.md", "| hyperoval | (3,6,4) | 64 |",
                 "CA(64;3,6,4) (Hyperoval-OA), also CAN(3,6,4) = 64 = q^t")],
    (4, 7, 5): [("docs/PHASE7_T2_REDUCTION.md", "| `(4, 7, 5)` | `825` (`VERIFIED`, Sitjar)",
                 "CAN(4,7,5) <= 825 (Tabelle, Sitjar)"),
                ("docs/extern/GUTACHTEN_CHATGPT_2026-12-03.md", "| (4,7,5) | 626 | **640** | 825 |",
                 "CAN(4,7,5): Untergrenze 640 (formal), Obergrenze 825")],
    (5, 8, 6): [],
}


def dec(fr, d=3):
    """Deterministische Dezimaldarstellung eines Bruchs, kaufmaennisch gerundet."""
    fr = Fraction(fr)
    neg = fr < 0
    a = abs(fr) * 10 ** d
    m = (a.numerator * 2 + a.denominator) // (2 * a.denominator)
    sgn = "-" if neg and m else ""
    return f"{sgn}{m // 10 ** d}.{m % 10 ** d:0{d}d}"


class Field:
    def __init__(self, s):
        self.s = s
        if s == 4:
            def mul(a, b):
                a0, a1, b0, b1 = a & 1, a >> 1, b & 1, b >> 1
                c0 = (a0 & b0) ^ (a1 & b1)
                c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1)
                return c0 | (c1 << 1)
            self.add = [[a ^ b for b in range(s)] for a in range(s)]
            self.mul = [[mul(a, b) for b in range(s)] for a in range(s)]
        else:
            self.add = [[(a + b) % s for b in range(s)] for a in range(s)]
            self.mul = [[(a * b) % s for b in range(s)] for a in range(s)]
        self.inv = [next((b for b in range(s) if self.mul[a][b] == 1), 0) for a in range(s)]
        self.neg = [next(b for b in range(s) if self.add[a][b] == 0) for a in range(s)]

    def rank(self, vecs):
        rows = [list(v) for v in vecs]
        rk, D = 0, len(rows[0]) if rows else 0
        for col in range(D):
            p = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
            if p is None:
                continue
            rows[rk], rows[p] = rows[p], rows[rk]
            iv = self.inv[rows[rk][col]]
            rows[rk] = [self.mul[iv][x] for x in rows[rk]]
            for i in range(len(rows)):
                if i != rk and rows[i][col]:
                    c = self.neg[rows[i][col]]
                    rows[i] = [self.add[x][self.mul[c][y]] for x, y in zip(rows[i], rows[rk])]
            rk += 1
        return rk


class Core:
    def __init__(self, exe, s, q, t, n, D):
        self.p = subprocess.Popen([exe, str(s), str(q), str(t), str(n), str(D)], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, text=True)

    def _ask(self, line):
        self.p.stdin.write(line + "\n")
        self.p.stdin.flush()
        r = self.p.stdout.readline()
        if not r:
            raise RuntimeError("core died")
        return [int(x) for x in r.split()]

    def a(self, T):
        return self._ask("A " + " ".join(map(str, T)))[0]

    def full(self, T, cov, n):
        v = self._ask(("F " if cov else "G ") + " ".join(map(str, T)))
        res = {"A": v[0], "B": v[1:1 + n], "uncA": v[1 + n], "uncB": v[2 + n], "O": v[3 + n]}
        cl = v[4 + n:]
        res["cells"] = [(cl[2 * k], cl[2 * k + 1]) for k in range(5)]
        return res

    def write(self, path, T):
        return self._ask(f"W {path} " + " ".join(map(str, T)))[0]

    def close(self):
        self.p.stdin.close()
        self.p.wait()


def draw_T(rng, s, n, D):
    return [rng.randrange(s) for _ in range(n * D * 2)]


def selftest(F, core, s, q, t, n, D):
    """Python-Bruteforce fuer |A|, |B_j| und (F1) gegen den C-Kern."""
    rng = random.Random(7)
    for _ in range(2):
        T = draw_T(rng, s, n, D)

        def vec(i, a):
            c0 = [T[(i * D + r) * 2] for r in range(D)]
            c1 = [T[(i * D + r) * 2 + 1] for r in range(D)]
            if a == s:
                return c1
            return [F.add[x][F.mul[a][y]] for x, y in zip(c0, c1)]
        A = [a for a in itertools.product(range(q), repeat=n) if F.rank([vec(i, a[i]) for i in range(n)]) < n]
        B = []
        for j in range(n):
            cols = [i for i in range(n) if i != j]
            B.append(sum(1 for b in itertools.product(range(q), repeat=n - 1)
                         if F.rank([vec(cols[k], b[k]) for k in range(n - 1)]) < n - 1))
        unc = 0
        for sub in itertools.combinations(range(n), t):
            seen = {tuple(a[c] for c in sub) for a in A}
            unc += q ** t - len(seen)
        r = core.full(T, True, n)
        if r["A"] != len(A) or r["B"] != B or r["uncA"] != unc:
            return False
    return True


def stats_line(r, q, t, n):
    x = r["A"] - q ** t
    unit = (q - 1) * q ** (t - 2)
    mb = max(r["B"])
    g3 = (q - 1) * min(sum(r["B"][j] for j in I) for I in itertools.combinations(range(n), 3))
    return x, unit, mb, g3


def check(r, q, t, n, viol, cov):
    x, unit, mb, g3 = stats_line(r, q, t, n)
    viol["checked"] += 1
    if cov:
        viol["checked_cov"] += 1
        if r["uncA"] != 0:
            viol["F1"] += 1
        if r["uncB"] != 0:
            viol["F2cov"] += 1
    if min(r["B"]) < q ** (t - 2):
        viol["F2"] += 1
    if x < (q - 1) * mb:
        viol["F3"] += 1


def fmt_T(T, n, D):
    out = []
    for i in range(n):
        rows = " | ".join(f"{T[(i * D + r) * 2]} {T[(i * D + r) * 2 + 1]}" for r in range(D))
        out.append(f"    T_{i + 1} = [ {rows} ]")
    out.append("    flach (i,r,c): " + " ".join(map(str, T)))
    return out


CLS = ["leer", "1 Zeile", "volle Gerade", "perm3", "sonst"]


def run_cell(cell, exe, scratch, out):
    s, q, t, n, D = cell
    nsamp, nmoves = BUDGET[q]
    F = Field(s)
    core = Core(exe, s, q, t, n, D)
    unit = (q - 1) * q ** (t - 2)
    P = Fraction(1)
    for h in range(3, t + 6):
        P *= 1 - Fraction(1, s ** h)
    EA = q ** n * (1 - P)
    out.append(f"## Zelle (s,q,t,n,D) = {cell}: CA(N; {t}, {n}, {q})")
    out.append("")
    if q <= 4:
        out.append(f"Selbsttest C-Kern gegen Python-Bruteforce (2 T, Random(7)): "
                   f"{'ok' if selftest(F, core, s, q, t, n, D) else 'FEHLER'}")
    out.append(f"q^t = {q ** t};  (q-1) q^(t-2) = {unit};  RG-Schranke q^t + (q-1) q^(t-2) = {q ** t + unit};"
               f"  q^t + 3 (q-1) q^(t-2) = {q ** t + 3 * unit}")
    out.append(f"E|A_T| = q^n (1 - prod_(h=3..{t + 5}) (1 - s^-h)) = {dec(EA)}  (x-Erwartung {dec(EA - q ** t)},"
               f" in Einheiten (q-1)q^(t-2): {dec((EA - q ** t) / unit)})")
    out.append("")

    viol = {"checked": 0, "checked_cov": 0, "F1": 0, "F2": 0, "F2cov": 0, "F3": 0}
    # Stichprobe
    rng = random.Random(1000 + q)
    sizes, ratios = [], []
    best_T, best_A = None, None
    n_xg = 0
    min_xg = None
    for _ in range(nsamp):
        T = draw_T(rng, s, n, D)
        r = core.full(T, True, n)
        check(r, q, t, n, viol, True)
        x, _, mb, g3 = stats_line(r, q, t, n)
        sizes.append(r["A"])
        ratios.append(Fraction(x, unit))
        d = x - (g3 - 3 * r["O"])
        n_xg += d >= 0
        min_xg = d if min_xg is None else min(min_xg, d)
        if best_A is None or r["A"] < best_A:
            best_A, best_T = r["A"], T
    out.append(f"### Stichprobe: {nsamp} T aus Random({1000 + q})")
    out.append(f"|A_T|: min {min(sizes)}, max {max(sizes)}, Mittel {dec(Fraction(sum(sizes), nsamp))}")
    out.append(f"x/((q-1)q^(t-2)): min {dec(min(ratios))}, max {dec(max(ratios))}, "
               f"Mittel {dec(sum(ratios) / nsamp)}")
    out.append(f"x >= G3 - 3 O: {n_xg}/{nsamp};  min (x - G3 + 3 O) = {min_xg}")
    out.append(f"Pruefung Stichprobe: {viol['checked']} T, davon {viol['checked_cov']} mit voller Abdeckungspruefung;"
               f" Verletzungen F1 {viol['F1']}, F2 {viol['F2']}, F2-Abdeckung(B_j Staerke t-2) {viol['F2cov']},"
               f" F3 {viol['F3']}")
    out.append("")

    # Lokale Suche
    out.append(f"### Lokale Suche: 4 Laeufe x {nmoves} Zuege")
    lviol = {"checked": 0, "checked_cov": 0, "F1": 0, "F2": 0, "F2cov": 0, "F3": 0}
    overall = None
    for run in range(4):
        rng = random.Random(2000 + 10 * q + run)
        T = list(best_T) if run == 0 else draw_T(rng, s, n, D)
        cur = core.a(T)
        start = cur
        bestA, bestT, best_at = cur, list(T), 0
        acc = 0
        for mv in range(1, nmoves + 1):
            k = rng.randrange(10)
            i = rng.randrange(n)
            T2 = list(T)
            if k < 8:
                r_ = rng.randrange(D)
                c = rng.randrange(2)
                idx = (i * D + r_) * 2 + c
                T2[idx] = (T2[idx] + 1 + rng.randrange(s - 1)) % s
            else:
                c = rng.randrange(2)
                for r_ in range(D):
                    T2[(i * D + r_) * 2 + c] = rng.randrange(s)
            a2 = core.a(T2)
            if a2 <= cur:
                T, cur = T2, a2
                acc += 1
                rr = core.full(T, False, n)
                if rr["A"] != cur:
                    raise RuntimeError("inconsistent A")
                check(rr, q, t, n, lviol, False)
                if cur < bestA:
                    bestA, bestT, best_at = cur, list(T), mv
        rr = core.full(bestT, True, n)
        check(rr, q, t, n, lviol, True)
        x, _, mb, g3 = stats_line(rr, q, t, n)
        out.append(f"Lauf {run} (Random({2000 + 10 * q + run}), Start {'bestes Stichproben-T' if run == 0 else 'zufaellig'}):"
                   f" Start |A| = {start}, bestes |A| = {bestA} (Zug {best_at}), angenommen {acc},"
                   f" x = {x}, x/((q-1)q^(t-2)) = {dec(Fraction(x, unit))}, max_j|B_j| = {mb}, G3 = {g3},"
                   f" O = {rr['O']}, F1 unbedeckt = {rr['uncA']}")
        if overall is None or bestA < overall[0]:
            overall = (bestA, bestT, run)
    out.append(f"Pruefung lokale Suche: {lviol['checked']} T (F2,F3 auf jedem angenommenen Zug), "
               f"{lviol['checked_cov']} mit voller Abdeckungspruefung (Laufbeste); Verletzungen F1 {lviol['F1']},"
               f" F2 {lviol['F2']}, F2-Abdeckung {lviol['F2cov']}, F3 {lviol['F3']}")
    out.append("")

    bestA, bestT, brun = overall
    r = core.full(bestT, True, n)
    x, _, mb, g3 = stats_line(r, q, t, n)
    out.append(f"### Bestes T insgesamt (Lauf {brun}): |A_T| = {bestA}")
    out.append(f"x = {x}, x/((q-1)q^(t-2)) = {dec(Fraction(x, unit))}, |B_j| = {r['B']}, max_j |B_j| = {mb},"
               f" (q-1) max_j|B_j| = {(q - 1) * mb}")
    O_ = r['O']
    out.append(f"G3 = {g3}, O = {O_}, G3 - 3 O = {g3 - 3 * O_}")
    out.append(f"F1 unbedeckt = {r['uncA']}, B_j-Abdeckung (Staerke t-2) unbedeckt = {r['uncB']},"
               f" F3: x - (q-1) max|B_j| = {x - (q - 1) * mb}")
    out.append(f"Zelltypen fuer S = letzte drei Spalten (tau in Q^t auf den ersten t Spalten, {q ** t} Zellen):")
    for k in range(5):
        out.append(f"    {CLS[k]}: {r['cells'][k][0]} Zellen, Ueberschuss {r['cells'][k][1]}")
    out.append("  (volle Gerade: genau q Zeilen, zwei der drei S-Koordinaten konstant; perm3: >= 2 Zeilen,"
               " paarweise in allen drei S-Koordinaten verschieden; Ueberschuss = Zeilen - 1)")
    out.append("  T (Elementcodes, je Matrix D Zeilen 'c0 c1'):")
    out.extend(fmt_T(bestT, n, D))
    path = os.path.join(scratch, f"rang_grenze_q{q}.txt")
    nw = core.write(path, bestT)
    data = Path(path).read_bytes()
    h = hashlib.sha256(data).hexdigest()
    cp = subprocess.run(["./verifiers/ca_verify", path, str(t), str(q), "2"], cwd=ROOT,
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ci = subprocess.run([sys.executable, "-I", "verifiers/verify_independent.py", path, str(t), str(q)], cwd=ROOT,
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out.append(f"Array-Datei (rang_grenze_q{q}.txt, {nw} Zeilen, lexikographisch): sha256 {h};"
               f" ./verifiers/ca_verify FILE {t} {q} 2 -> Exit {cp.returncode};"
               f" verifiers/verify_independent.py FILE {t} {q} -> Exit {ci.returncode}")
    out.append("")
    out.append("### Referenzwerte im Repo")
    refs = REFS[(t, n, q)]
    found = False
    for f, needle, text in refs:
        p = ROOT / f
        if p.exists() and needle in p.read_text(encoding="utf-8"):
            out.append(f"{text}  [{f}]")
            found = True
    if not found:
        out.append(f"CAN({t},{n},{q}): not found in repo")
    out.append("")
    core.close()
    total = {k: viol[k] + lviol[k] for k in viol}
    return (cell, bestA, total)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--scratch", default=DEFAULT_SCRATCH)
    a = ap.parse_args()
    os.makedirs(a.scratch, exist_ok=True)
    exe = os.path.join(a.scratch, "rang_grenze_core")
    subprocess.run(["gcc", "-O2", "-std=c11", "-o", exe, str(CORE_SRC)], check=True)
    out = ["# rang_grenze: Rang-Bauart A_T in den R2-Zellen t = q-1 (erzeugt von "
           "scripts/fernziel/ideen/rang_grenze.py; nicht von Hand bearbeiten)", ""]
    out.append("Budget (Stichprobe, Zuege je Lauf): " +
               ", ".join(f"q={q}: ({b[0]}, {b[1]})" for q, b in sorted(BUDGET.items())))
    out.append("C-Kern: rang_grenze_core.c, sha256 " + hashlib.sha256(CORE_SRC.read_bytes()).hexdigest())
    out.append("")
    summ = []
    for cell in CELLS:
        summ.append(run_cell(cell, exe, a.scratch, out))
        print(f"done {cell}", file=sys.stderr, flush=True)
    out.append("## Zusammenfassung Verletzungen (Stichprobe + lokale Suche)")
    for cell, bestA, v in summ:
        out.append(f"q={cell[1]}: geprueft {v['checked']} (voll {v['checked_cov']}); F1 {v['F1']}, F2 {v['F2']},"
                   f" F2-Abdeckung {v['F2cov']}, F3 {v['F3']}; bestes |A| {bestA}")
    Path(a.out).write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
