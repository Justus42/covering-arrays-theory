#!/usr/bin/env python3
"""LUECKEN: Abstand zwischen Boden und bester bekannter Obergrenze je Zelle CAN(t, k, v).

Aufruf:  python3 scripts/fernziel/luecken/luecken.py <pfad_zu_ca-tools> [--out <ordner>]

Auftrag: docs/fernziel/AUFTRAG_LUECKEN.md. Nur Rechnung und Abgleich, keine Suche, keine neuen Beweise.

Boden(t,k,v)   = max(ca-tools table/lower_bounds.csv, eigener Wert aus
                     docs/fernziel/boden/BODEN_ABGLEICH.csv, Nachtrag A3/M6 in BODEN_ABGLEICH.md).
                 Eigene Werte werden genau so genommen, wie sie dort stehen (keine neue Fortpflanzung).
Obergrenze     = min N ueber alle Zeilen (t, v, k', N) von table/ca_frame.csv mit k' >= k
                 (ein CA mit k' Spalten liefert durch Streichen eines fuer k Spalten).
abstand        = obergrenze - boden;  rel_abstand = abstand / (boden - v^t)  ("inf" bei boden = v^t).
Familien       = t=2, t=3, k=t+2 (Diagonale), t=v-1 (t = q - 1, q = v), uebrige (keine der vier).
                 Eine Zelle kann mehreren der ersten vier Familien angehoeren.
Alle Rechnungen ganzzahlig bzw. mit fractions.Fraction.
"""
import argparse
import csv
import hashlib
import os
import subprocess
import sys
from fractions import Fraction

A3 = {(4, 6, 4): 285, (5, 7, 5): 3372, (6, 8, 6): 49410}   # BODEN_ABGLEICH.md, Nachtrag A3/M6
FAMS = ["t=2", "t=3", "k=t+2", "t=v-1", "uebrige"]
TOP_LIST, TOP_CSV = 10, 50
HEADER = ["t", "k", "v", "boden", "quelle_boden", "obergrenze", "quelle_ob", "abstand", "rel_abstand",
          "familie", "ca_tools_commit"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def families(t, k, v):
    f = []
    if t == 2:
        f.append("t=2")
    if t == 3:
        f.append("t=3")
    if k == t + 2:
        f.append("k=t+2")
    if t == v - 1:
        f.append("t=v-1")
    return f or ["uebrige"]


def load_floors(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append((int(r["t"]), int(r["v"]), int(r["k_min"]), int(r["k_max"]), int(r["bound"]), r["rule"]))
    return rows


def load_frame(path):
    """(t, v) -> Liste (k, N, quelle) mit dem kleinsten N je k."""
    best = {}
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f)
        cols = rd.fieldnames
        src_cols = [c for c in ("basis", "tier", "id") if c in cols]
        for r in rd:
            key = (int(r["t"]), int(r["v"]))
            k, n = int(r["k"]), int(r["N"])
            src = "/".join(r[c] for c in src_cols if r.get(c))
            d = best.setdefault(key, {})
            if k not in d or n < d[k][0]:
                d[k] = (n, src)
    return {key: sorted((k, n, s) for k, (n, s) in d.items()) for key, d in best.items()}, cols


def suffix_min(entries):
    """entries sortiert nach k: Liste (k, N_min ueber k' >= k, kleinstes k' mit diesem N, quelle)."""
    out = []
    cur = None
    for k, n, s in reversed(entries):
        if cur is None or n <= cur[0]:
            cur = (n, k, s)
        out.append((k, cur[0], cur[1], cur[2]))
    out.reverse()
    return out


def load_own(path):
    own = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            key = (int(r["t"]), int(r["k"]), int(r["v"]))
            art = r["direkt_oder_abgeleitet"]
            own[key] = (int(r["eigener_wert"]), "eigen %s (%s; BODEN_ABGLEICH.csv)" % (r["satz"], art))
    for key, val in A3.items():
        if key not in own or val > own[key][0]:
            own[key] = (val, "eigen A3/M6 (BODEN_ABGLEICH.md Nachtrag)")
    return own


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("catools")
    ap.add_argument("--own", default=os.path.join("docs", "fernziel", "boden", "BODEN_ABGLEICH.csv"))
    ap.add_argument("--out", default=os.path.join("docs", "fernziel", "luecken"))
    args = ap.parse_args()

    lb_path = os.path.join(args.catools, "table", "lower_bounds.csv")
    fr_path = os.path.join(args.catools, "table", "ca_frame.csv")
    commit = subprocess.run(["git", "-C", args.catools, "rev-parse", "HEAD"], capture_output=True,
                            text=True, check=True).stdout.strip()
    log = []
    say = lambda s="": (print(s), log.append(s))
    say("LUECKEN")
    say("ca-tools commit: %s" % commit)
    say("lower_bounds.csv sha256: %s" % sha256(lb_path))
    say("ca_frame.csv sha256: %s" % sha256(fr_path))
    say("BODEN_ABGLEICH.csv sha256: %s" % sha256(args.own))

    floors = load_floors(lb_path)
    frame, frame_cols = load_frame(fr_path)
    own = load_own(args.own)
    say("ca_frame.csv Spalten: %s" % ",".join(frame_cols))
    say("lower_bounds.csv Zeilen: %d; ca_frame (t,v)-Paare: %d; eigene Zellen: %d"
        % (len(floors), len(frame), len(own)))

    # Obergrenze je (t, v, k): Suffix-Minimum ueber k' >= k
    up = {}
    for key, entries in frame.items():
        for k, n, k_src, s in suffix_min(entries):
            up[key + (k,)] = (n, k_src, s)
    kmax_frame = {key: entries[-1][0] for key, entries in frame.items()}

    def upper(t, k, v):
        """kleinstes N ueber k' >= k; None, falls kein Eintrag mit k' >= k."""
        entries = frame.get((t, v))
        if not entries or k > entries[-1][0]:
            return None
        # naechster Eintrag mit k' >= k
        lo, hi = 0, len(entries) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if entries[mid][0] >= k:
                hi = mid
            else:
                lo = mid + 1
        return up[(t, v, entries[lo][0])]

    n_cells = n_noup = 0
    solved = {"OA Index 1": 0, "t=2": 0, "v=2": 0, "sonstige": 0}
    solved_tv = {}
    conflicts = []
    unsolved = []
    own_used = set()
    for (t, v, kmin, kmax, bound, rule) in floors:
        for k in range(kmin, kmax + 1):
            n_cells += 1
            u = upper(t, k, v)
            if u is None:
                n_noup += 1
                continue
            ob, k_src, s_ob = u
            boden, qb = bound, "ca-tools %s" % rule
            o = own.get((t, k, v))
            if o is not None:
                own_used.add((t, k, v))
                if o[0] > boden:
                    boden, qb = o
            qob = "ca_frame k=%d%s" % (k_src, (" " + s_ob) if s_ob else "")
            if boden > ob:
                conflicts.append((t, k, v, boden, qb, ob, qob))
                continue
            if boden == ob:
                cat = ("OA Index 1" if ob == v ** t else "t=2" if t == 2 else "v=2" if v == 2 else "sonstige")
                solved[cat] += 1
                solved_tv.setdefault((t, v, cat), []).append(k)
                continue
            gap = ob - boden
            base = boden - v ** t
            rel = Fraction(gap, base) if base > 0 else None
            unsolved.append((t, k, v, boden, qb, ob, qob, gap, rel, families(t, k, v)))

    say()
    say("Zellen in lower_bounds.csv: %d; ohne Obergrenze in ca_frame (k > k_max): %d" % (n_cells, n_noup))
    say("Eigene Zellen nicht im Bereich mit Obergrenze: %s" % sorted(set(own) - own_used))
    say("Konflikte (Boden > Obergrenze): %d %s" % (len(conflicts), conflicts[:10]))
    say("Geloest (Boden = Obergrenze): %d" % sum(solved.values()))
    for cat in solved:
        say("  %-10s %d" % (cat, solved[cat]))
    say("Geloeste 'sonstige' Zellen (t, v: k-Liste):")
    for (t, v, cat), ks in sorted(solved_tv.items()):
        if cat == "sonstige":
            say("  t=%d v=%d: %s" % (t, v, ks))
    say("Ungeloest: %d" % len(unsolved))

    def key_sort(r):
        rel = r[8] if r[8] is not None else Fraction(10 ** 18)
        return (r[7], rel, r[0], r[2], r[1])

    in_csv = {}
    say()
    for fam in FAMS:
        rows = sorted((r for r in unsolved if fam in r[9]), key=key_sort)
        say("Familie %s: %d ungeloeste Zellen; 10 kleinste Abstaende:" % (fam, len(rows)))
        say("  t k v boden [quelle] ob [quelle] abstand rel")
        for r in rows[:TOP_LIST]:
            say("  %d %d %d %d [%s] %d [%s] %d %s" % (r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7],
                                                    "inf" if r[8] is None else "%.4f" % float(r[8])))
        # Schwelle: Abstand des 50. Eintrags; alle Zellen mit abstand < ... genau die 50 ersten (Sortierung)
        for r in rows[:TOP_CSV]:
            in_csv[(r[0], r[1], r[2])] = r
        if len(rows) >= TOP_CSV:
            say("  (50. Abstand: %d; gleich grosse Abstaende danach: %d)"
                % (rows[TOP_CSV - 1][7], sum(1 for x in rows[TOP_CSV:] if x[7] == rows[TOP_CSV - 1][7])))

    # Gegenkontrolle
    say()
    say("Gegenkontrolle:")
    look = {(r[0], r[1], r[2]): r for r in unsolved}
    for (t, k, v) in [(3, 5, 3)]:
        st = [c for (tt, vv, c), ks in solved_tv.items() if (tt, vv) == (t, v) and k in ks]
        say("  CAN(%d,%d,%d): %s" % (t, k, v, ("geloest (%s)" % st[0]) if st else "NICHT geloest: %r" % (look.get((t, k, v)),)))
    for (t, k, v), (sb, so) in [((4, 6, 4), (285, 340)), ((5, 7, 5), (3372, 4250))]:
        r = look.get((t, k, v))
        if r is None:
            say("  CAN(%d,%d,%d): nicht unter den ungeloesten Zellen" % (t, k, v))
        else:
            say("  CAN(%d,%d,%d): boden %d (soll %d) ob %d (soll %d) %s"
                % (t, k, v, r[3], sb, r[5], so, "gleich" if (r[3], r[5]) == (sb, so) else "ABWEICHUNG"))

    os.makedirs(args.out, exist_ok=True)
    csv_path = os.path.join(args.out, "LUECKEN.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(HEADER)
        for r in sorted(in_csv.values(), key=lambda r: (r[0], r[2], r[1])):
            rel = "inf" if r[8] is None else "%.6f" % float(r[8])
            w.writerow([r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], rel, ";".join(r[9]), commit])
    say()
    say("LUECKEN.csv Zeilen: %d" % len(in_csv))
    log_path = os.path.join(args.out, "lauf.txt")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n")
    print("sha256 %s  %s" % (sha256(csv_path), csv_path))
    print("sha256 %s  %s" % (sha256(log_path), log_path))


if __name__ == "__main__":
    main()
