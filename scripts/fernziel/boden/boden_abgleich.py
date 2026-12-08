#!/usr/bin/env python3
"""BODEN-ABGLEICH: eigene bewiesene Untergrenzen (Status A/B) gegen ca-tools table/lower_bounds.csv.

Aufruf:  python3 scripts/fernziel/boden/boden_abgleich.py <pfad_zu_ca-tools> [--out <ordner>]

Nur Auswertung bekannter, abgenommener Formeln; keine neuen Beweise. Alle Entscheidungen exakt
(ganze Zahlen, fractions.Fraction), kein Gleitkomma.

Quellen (Fundstellen im Repo):
  R1-D   R1-Manuskript Theorem D (docs/manuskript/r1_manuskript.tex, Abschnitt "small"),
         FERNZIEL R1 "Untergrenze, neu"/"Zusatz"; Bemerkung "Order seven" (q = 7: Delta >= 14).
  R2-K   docs/fernziel/R2_R3_KOPPLUNG.md (R2-K), FERNZIEL R2 "Untergrenze R2-K".
  B2     docs/fernziel/R2_R3_KOPPLUNG.md (B2-e) und R3_DIAGONALE.md (D2/D3); Lean b2_bound (A).
  D2     docs/fernziel/R3_DIAGONALE.md (D1)+(D2): d_t >= ceil(q^t (q-1)/(2q^2-q+1)), t >= 2q-2.
  D9     docs/fernziel/R3_DIAGONALE.md (D9b), Kreuzungsschranke.
  K3D    docs/fernziel/K3D_KOPPLUNG.md (K3D-fin), q >= 3.
Fortpflanzung: ca-tools Regel R2  CAN(t,k,v) >= v*CAN(t-1,k-1,v)  und Monotonie in k.
"""
import argparse
import csv
import hashlib
import math
import os
import subprocess
import sys
from fractions import Fraction

OUT_HEADER = ["t", "k", "v", "eigener_wert", "ca_tools_boden", "differenz", "satz", "fundstelle",
              "status", "direkt_oder_abgeleitet", "ca_tools_commit"]

FUND = {
    "R1-D": "docs/manuskript/r1_manuskript.tex Thm. D; docs/fernziel/R1_TABELLE.md (S1)",
    "R1-D/BR": "docs/manuskript/r1_manuskript.tex Thm. D (no plane => 2q, Bruck-Ryser); R1_TABELLE.md (S2)",
    "R1-D/q7": "docs/manuskript/r1_manuskript.tex Remark 'Order seven' (Hall; BBFT Thm. 6)",
    "R2-K": "docs/fernziel/R2_R3_KOPPLUNG.md (R2-K); FERNZIEL R2 'Untergrenze R2-K'",
    "B2": "docs/fernziel/R2_R3_KOPPLUNG.md (B2-e); R3_DIAGONALE.md (D2)/(D3); FERNZIEL R3 'Untergrenze B2'",
    "D2": "docs/fernziel/R3_DIAGONALE.md (D1)+(D2); FERNZIEL R3 'Untergrenze, grosse t' / 'Ordnung, k = t + r'",
    "D9": "docs/fernziel/R3_DIAGONALE.md (D9b); FERNZIEL R3 'Untergrenze, grosse t'",
    "K3D": "docs/fernziel/K3D_KOPPLUNG.md (K3D-fin); K3D_GEGENLESE_CLAUDE.md",
}
STATUS = {"R1-D": "B", "R1-D/BR": "B", "R1-D/q7": "B", "R2-K": "B", "B2": "A", "D2": "B", "D9": "B", "K3D": "B"}


# ---------------------------------------------------------------- Formeln (exakt)

def is_prime_power(n):
    if n < 2:
        return False
    for p in range(2, n + 1):
        if n % p == 0:
            while n % p == 0:
                n //= p
            return n == 1
    return False


def sum_two_squares(n):
    a = 0
    while a * a <= n:
        b = math.isqrt(n - a * a)
        if b * b == n - a * a:
            return True
        a += 1
    return False


def bruck_ryser_excludes(q):
    """Bruck-Ryser: keine projektive Ebene der Ordnung q, falls q = 1,2 mod 4 und q keine Summe zweier Quadrate."""
    return q % 4 in (1, 2) and not sum_two_squares(q)


def r1_theorem_d(q):
    """Theorem D: Delta_q >= min{2q, ceil(q^2(q-1)L/(C(q+1,3)-L))}, L = ceil(q/4); q ungerade >= 3."""
    L = -(-q // 4)
    B = math.comb(q + 1, 3)
    Q = q * q * (q - 1)
    return min(2 * q, -(-(Q * L) // (B - L)))


def pi_q(x, q):
    s = q - 1
    r = x % s
    return r * (s - r)


def first_hit(pred, lo, hi):
    """kleinstes x in [lo, hi] mit pred(x), pred monoton (False...True); pred(hi) muss gelten."""
    if not pred(hi):
        raise ValueError("kein Treffer bis hi")
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def r2k_excess(q):
    """R2-K: q ungerade >= 3, t = q-1, k = q+2: (V + k q^4) x - k q^2 (q+1) pi_q(x) >= q^t (q^3 - V)."""
    t, k = q - 1, q + 2
    V = q * q + q - 1
    rhs = q ** t * (q ** 3 - V)
    lhs = lambda x: (V + k * q ** 4) * x - k * q * q * (q + 1) * pi_q(x, q)
    x = first_hit(lambda x: lhs(x) >= rhs, 0, rhs)
    assert x == 0 or lhs(x - 1) < rhs
    return x


def b2_excess(q, t):
    """B2 (B2-e mit e -> y = floor(x/q)): t x + (qJ - n s) y - J pi_q(y) >= q^(t-1) s (n - q),
    n = t+1, s = q-1, J = C(n,2); t >= q >= 2, k = t+2."""
    n, s = t + 1, q - 1
    J = math.comb(n, 2)
    rhs = q ** (t - 1) * s * (n - q)

    def lhs(x):
        y = x // q
        return t * x + (q * J - n * s) * y - J * (pi_q(y, q) if s > 0 else 0)
    x = first_hit(lambda x: lhs(x) >= rhs, 0, rhs)
    assert x == 0 or lhs(x - 1) < rhs
    return x


def d2_excess(q, t):
    """(D1)+(D2): d_t >= ceil(q^t (q-1)/(2q^2-q+1)) fuer t >= 2q-2."""
    return -(-(q ** t * (q - 1)) // (2 * q * q - q + 1))


def psi(z):
    f = z.numerator // z.denominator
    return Fraction(math.comb(f, 2)) + f * (z - f)


def d9_holds(q, t, d):
    """(D9b): q C(n,2) d >= ((q^2-1)B - d) psi(n((q-1)B - d)/((q^2-1)B - d)), n = t+2, B = q^t."""
    n, B = t + 2, q ** t
    if d >= (q - 1) * B:
        return True
    V = (q * q - 1) * B - d
    return q * math.comb(n, 2) * d >= V * psi(Fraction(n * ((q - 1) * B - d), V))


def k3d_holds(q, t, d):
    """(K3D-fin), q >= 3: q delta >= v psi(n p0)/J + v r0/120."""
    n, B = t + 2, q ** t
    if d >= (q - 1) * B:
        return True
    J = math.comb(n, 2)
    delta = Fraction(d, B)
    v = q * q - 1 - delta
    p0 = (q - 1 - delta) / v
    pmax = (q - 1) * (1 + delta) / v
    a = max(Fraction(0), (q - 1 - (q + 1) * delta) / v)
    r0 = max(Fraction(0), ((n - 1) * a * a / (1 - p0) - pmax) / (n - 2))
    return q * delta >= v * psi(n * p0) / J + v * r0 / 120


def excess_by(holds, q, t):
    hi = (q - 1) * q ** t
    d = first_hit(lambda d: holds(q, t, d), 0, hi)
    assert d == 0 or not holds(q, t, d - 1)
    return d


# ---------------------------------------------------------------- ca-tools

def load_floors(path):
    """(t,v) -> Liste von (k_min, k_max, bound, rule)."""
    rows = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.setdefault((int(r["t"]), int(r["v"])), []).append(
                (int(r["k_min"]), int(r["k_max"]), int(r["bound"]), r["rule"]))
    for key in rows:
        rows[key].sort()
    return rows


def load_upper(path):
    """(t,v) -> dict k -> kleinstes N (ca_frame.csv)."""
    up = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            key = (int(r["t"]), int(r["v"]))
            k, n = int(r["k"]), int(r["N"])
            d = up.setdefault(key, {})
            d[k] = min(n, d.get(k, n))
    return up


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- Hauptlauf

def own_direct(tv_keys, tmax):
    """Direkte eigene Schranken: (t, v) -> Liste (k0, wert, satz). Gilt fuer alle k >= k0 (Monotonie)."""
    out = {}

    def add(t, v, k0, val, satz):
        if (t, v) in tv_keys:
            out.setdefault((t, v), []).append((k0, val, satz))

    for q in range(3, 26, 2):                                    # R1 Theorem D, t = 3
        d = r1_theorem_d(q)
        add(3, q, q + 2, q ** 3 + d, "R1-D")
        if bruck_ryser_excludes(q):
            add(3, q, q + 2, q ** 3 + 2 * q, "R1-D/BR")
        if q == 7:
            add(3, 7, 9, 7 ** 3 + 14, "R1-D/q7")
    for q in (3, 5, 7):                                          # R2-K, t = q-1 <= 6
        add(q - 1, q, q + 2, q ** (q - 1) + r2k_excess(q), "R2-K")
    for q in range(2, 26):
        for t in range(2, tmax(q) + 1):
            if (t, q) not in tv_keys:
                continue
            if t >= q:                                           # B2
                add(t, q, t + 2, q ** t + b2_excess(q, t), "B2")
            if t >= 2 * q - 2:                                   # D1/D2
                add(t, q, t + 2, q ** t + d2_excess(q, t), "D2")
            add(t, q, t + 2, q ** t + excess_by(d9_holds, q, t), "D9")
            if q >= 3:
                add(t, q, t + 2, q ** t + excess_by(k3d_holds, q, t), "K3D")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("catools")
    ap.add_argument("--out", default=os.path.join("docs", "fernziel", "boden"))
    args = ap.parse_args()

    lb_path = os.path.join(args.catools, "table", "lower_bounds.csv")
    fr_path = os.path.join(args.catools, "table", "ca_frame.csv")
    commit = subprocess.run(["git", "-C", args.catools, "rev-parse", "HEAD"], capture_output=True,
                            text=True, check=True).stdout.strip()
    floors = load_floors(lb_path)
    upper = load_upper(fr_path)
    tv_keys = set(floors)
    tmax = lambda q: 10 if q == 2 else 6
    log = []
    say = lambda s="": (print(s), log.append(s))
    say("BODEN-ABGLEICH")
    say("ca-tools commit: %s" % commit)
    say("lower_bounds.csv sha256: %s" % sha256(lb_path))
    say("ca_frame.csv sha256: %s" % sha256(fr_path))
    say("(t,v)-Paare in lower_bounds.csv: %d; Zeilen: %d" % (len(tv_keys), sum(len(x) for x in floors.values())))

    direct = own_direct(tv_keys, tmax)
    say()
    say("Direkte eigene Werte (alle, auch ohne Gewinn): t k0 v wert satz")
    for (t, v) in sorted(direct):
        for k0, val, satz in sorted(direct[(t, v)]):
            say("  %d %d %d %d %s" % (t, k0, v, val, satz))

    # Kontrolle: keine Schranke darf Delta > 0 geben, wo ein OA vom Index 1 existiert (q Primzahlpotenz:
    # k <= q+1 bei t <= q; k <= t+1 bei t >= q (Bush); t = 3, q gerade: k <= q+2 (Hyperoval));
    # keine direkte Schranke darf eine bekannte Obergrenze (ca_frame, k' >= k) uebersteigen.
    bad = []
    for (t, v), lst in direct.items():
        for k0, val, satz in lst:
            oa = is_prime_power(v) and ((t <= v and k0 <= v + 1) or (t >= v and k0 <= t + 1)
                                        or (t == 3 and v % 2 == 0 and k0 <= v + 2))
            if oa and val > v ** t:
                bad.append(("OA existiert", t, k0, v, val, satz))
            ups = [n for k, n in upper.get((t, v), {}).items() if k >= k0]
            if ups and val > min(ups):
                bad.append(("ueber Obergrenze %d" % min(ups), t, k0, v, val, satz))
    say()
    say("Kontrolle OA-Existenz / Obergrenzen ca_frame: %s" % ("bestanden" if not bad else "VERLETZT %r" % bad))

    # Fortpflanzung je (t, v) aufsteigend in t, je k aufsteigend.
    # new(t,k,v) = max(boden, eigen_direkt, v*new(t-1,k-1,v), new(t,k-1,v)); Herkunft wird mitgefuehrt.
    rows_out = []
    best = {}   # (t,v) -> dict k -> (wert, herkunft) nur wo eigener Wert > Boden
    n_cells = 0
    for t in range(2, 11):
        for v in range(2, 26):
            if (t, v) not in tv_keys:
                continue
            rngs = floors[(t, v)]
            dlist = sorted(direct.get((t, v), []))
            prev_floor = floors.get((t - 1, v))
            cur = {}
            run_val, run_src = None, None      # laufender eigener Wert (Monotonie in k)
            for (kmin, kmax, bound, rule) in rngs:
                for k in range(kmin, kmax + 1):
                    n_cells += 1
                    cand = []                  # (wert, satz, herkunft, art)
                    for k0, val, satz in dlist:
                        if k0 == k:
                            cand.append((val, satz, (t, k, v), "direkt"))
                    if run_val is not None:
                        cand.append((run_val, run_src[0], run_src[1], "abgeleitet (Monotonie k)"))
                    lower = best.get((t - 1, v), {}).get(k - 1)
                    if lower is not None and t >= 3:
                        cand.append((v * lower[0], lower[1], lower[2], "abgeleitet (R2)"))
                    if not cand:
                        if run_val is not None and run_val <= bound:
                            run_val = None
                        continue
                    top = max(c[0] for c in cand)
                    if top <= bound:
                        run_val = None         # Boden holt ein; weiter traegt der Boden selbst
                        continue
                    winners = [c for c in cand if c[0] == top]
                    direct_w = [c for c in winners if c[3] == "direkt"]
                    pick = direct_w if direct_w else winners[:1]
                    satz = " = ".join(dict.fromkeys(c[1] for c in pick))
                    origin = pick[0][2]
                    art = pick[0][3]
                    cur[k] = (top, satz, origin)
                    run_val, run_src = top, (satz, origin)
                    rows_out.append((t, k, v, top, bound, top - bound, satz, origin, art, rule))
            best[(t, v)] = {k: (val, satz, origin) for k, (val, satz, origin) in cur.items()}

    os.makedirs(args.out, exist_ok=True)
    main_csv = os.path.join(args.out, "BODEN_ABGLEICH.csv")
    with open(main_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(OUT_HEADER)
        for (t, k, v, val, bound, diff, satz, origin, art, rule) in rows_out:
            first = satz.split(" = ")[0]
            fund = "; ".join(FUND[s] for s in satz.split(" = "))
            status = "/".join(dict.fromkeys(STATUS[s] for s in satz.split(" = ")))
            if art != "direkt":
                art = "%s aus CAN(%d,%d,%d)" % (art, origin[0], origin[1], origin[2])
            w.writerow([t, k, v, val, bound, diff, satz, fund, status, art, commit])

    say()
    say("Zellen im ca-tools-Bereich durchlaufen: %d" % n_cells)
    n_dir = sum(1 for r in rows_out if r[8] == "direkt")
    say("Zeilen mit differenz > 0: %d (direkt %d, abgeleitet %d)" % (len(rows_out), n_dir, len(rows_out) - n_dir))
    say()
    say("Direkte Verbesserungen: t k v eigen boden(regel) diff satz")
    for r in rows_out:
        if r[8] == "direkt":
            say("  %d %d %d %d %d(%s) +%d %s" % (r[0], r[1], r[2], r[3], r[4], r[9], r[5], r[6]))
    say()
    say("Abgeleitete Verbesserungen: t k v eigen boden(regel) diff satz art herkunft")
    for r in rows_out:
        if r[8] != "direkt":
            say("  %d %d %d %d %d(%s) +%d %s %s %s" % (r[0], r[1], r[2], r[3], r[4], r[9], r[5], r[6], r[8], r[7]))

    # Gegenkontrolle (Sollwerte aus dem Auftrag und den Quelldokumenten)
    say()
    say("Gegenkontrolle: zelle soll ist befund")
    lookup = {(r[0], r[1], r[2]): r[3] for r in rows_out}

    def theorem_at(t, k, v, satz):
        return max(val for k0, val, s in direct.get((t, v), []) if k0 <= k and s == satz)

    def own_at(t, k, v):
        vals = [val for k0, val, s in direct.get((t, v), []) if k0 <= k]
        return max([lookup.get((t, k, v), 0)] + vals)
    checks = [((3, 11, 9), 746, "Auftrag"), ((4, 7, 5), 640, "Auftrag"), ((4, 6, 4), 278, "Auftrag"),
              ((5, 7, 5), 3125 + 170, "B2 t=q (UEBERGANG_TQ §1)"), ((6, 9, 7), 119214, "R2-K (R2_R3_KOPPLUNG §0)"),
              ((6, 8, 4), 4096 + 428, "B2 t=6 (R3_DIAGONALE D3)"),
              ((3, 9, 7), 357, "Remark Order seven"), ((3, 23, 21), 9303, "R1_TABELLE S2"), ((3, 27, 25), 15666, "R1_TABELLE S1"),
              ((3, 15, 13), 2220, "R1_TABELLE S1")]
    for (t, k, v), soll, src in checks:
        ist = own_at(t, k, v)
        say("  CAN(%d,%d,%d) soll %d ist %d %s [%s]" % (t, k, v, soll, ist, "gleich" if ist == soll else "ABWEICHUNG", src))
    d2v = theorem_at(6, 8, 4, "D2")
    say("  D2 allein bei CAN(6,8,4): %d (soll 4520) %s; Maximum dort B2 = %d"
        % (d2v, "gleich" if d2v == 4520 else "ABWEICHUNG", theorem_at(6, 8, 4, "B2")))
    say("  B2 (R3_DIAGONALE D3): q=3 t=3 %d (soll 5), q=5 t=8 %d (soll 33975), q=7 t=12 %d (soll 902692644)"
        % (b2_excess(3, 3), b2_excess(5, 8), b2_excess(7, 12)))
    say("  B2 t=q: q=4 %d, q=5 %d, q=7 %d (soll 22, 170, 25095; q=7 ausserhalb Bereich t<=6)"
        % (b2_excess(4, 4), b2_excess(5, 5), b2_excess(7, 7)))
    say("  R2-K: q=5 %d, q=7 %d (soll 15, 1565)" % (r2k_excess(5), r2k_excess(7)))
    say("  D9 q=2 t=2..10: %s (soll 1 1 2 4 7 14 27 57 114)" % " ".join(str(excess_by(d9_holds, 2, t)) for t in range(2, 11)))
    say("  D9/K3D q=3 t=3..6: %s / %s (soll 2 7 22 65 / 2 7 22 65)"
        % (" ".join(str(excess_by(d9_holds, 3, t)) for t in range(3, 7)),
           " ".join(str(excess_by(k3d_holds, 3, t)) for t in range(3, 7))))
    say("  K3D q=3 t=12: %d (soll 62226), D9 q=3 t=12: %d (soll 61916)"
        % (excess_by(k3d_holds, 3, 12), excess_by(d9_holds, 3, 12)))
    say("  Theorem D q=9,13,25: %d %d %d (soll 17 23 41)" % (r1_theorem_d(9), r1_theorem_d(13), r1_theorem_d(25)))

    log_path = os.path.join(args.out, "lauf.txt")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n")
    print()
    print("sha256 %s  %s" % (sha256(main_csv), main_csv))
    print("sha256 %s  %s" % (sha256(log_path), log_path))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
