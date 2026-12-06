#!/usr/bin/env python3
"""Aufgabe 5 (UEBERGANG-TQ): gierige Ausduennung der Rang-Arrays A_T (r=2, q=s+1, n=q+2, t=q).

Aufruf (aus dem Repo-Wurzelverzeichnis):
  python3 scripts/fernziel/uebergang/ausduennen.py > docs/fernziel/uebergang/ausduennen.txt

Regel: Zeilen in fester Reihenfolge durchgehen; eine Zeile wird geloescht, wenn jede 2-Flaeche durch sie
noch einen weiteren Punkt hat (Ergebnis bleibt CA(N; n-2, n, q)).  Reihenfolgen: lexikographisch (orderseed 0)
und drei Zufallsreihenfolgen (Fisher-Yates mit splitmix64, Startzustand 11, 12, 13).  T wie in rang_tq.py
(random.Random(seed)).  Verifiziert werden die lexikographisch ausgeduennten Arrays (q=3,4,5) mit beiden
Repo-Verifizierern.
"""
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rang_tq import (compile_core, gen_T, run_core, derived, run_verifiers, sha256, fmt, f6,  # noqa: E402
                     SCRATCH, CORE_SRC, CORE, REPO, rel)

CMD = "python3 scripts/fernziel/uebergang/ausduennen.py > docs/fernziel/uebergang/ausduennen.txt"


def line(q, n, label, d, x, d0):
    return (f"  {label:>10}: N={d['N']} d={d['d']} d/q^(q-1)={fmt(F(d['d'], q ** (q - 1)))} "
            f"d/d_vorher={fmt(F(d['d'], d0)) if d0 else '-'} unbedeckt={d['uncovered_faces']} C={d['C']}(=Cface {'ja' if x['Cagree'] else 'NEIN'}) "
            f"open={d['open']} L={d['L']} open/L={f6(x['openL'])} (open/L)/(q/2)={f6(x['openL'] / F(q, 2) if x['openL'] is not None else None)} "
            f"K3D-1 {'ok' if x['k3d'] else 'VERLETZT'} theta={fmt(x['theta'])} ni<=(n-1)d {'ok' if x['ni_bound_ok'] else 'VERLETZT'} "
            f"volle Linien={d['full_lines']} m_F-Hist={' '.join(f'{k}:{v}' for k, v in enumerate(d['mF_hist']) if v)}")


def main():
    T0 = time.time()
    compile_core()
    out = []
    P = out.append
    P(CMD)
    P("")
    P(f"Kern: gcc -O2 -std=c99 -o {rel(CORE)} scripts/fernziel/uebergang/rang_tq_core.c (Quelle SHA-256 {sha256(CORE_SRC)})")
    P("Gierige Ausduennung (Modus thin): Reihenfolge lex = aufsteigender Wortindex (Spalte 0 hoechstwertig); r11/r12/r13 = Zufallsreihenfolge, splitmix64-Startzustand 11/12/13.")
    P("")
    allok = True
    summary = []
    for q in (3, 4, 5, 6):
        s = q - 1
        n = q + 2
        T = gen_T(s, n, 1)
        t0 = time.time()
        d0 = run_core(["enum", s, n], T)
        x0 = derived(d0, q, n)
        P(f"q={q} (s={s}, n={n}, t={q}), T-Seed 1:")
        P(line(q, n, "vorher", d0, x0, None))
        for order in (0, 11, 12, 13):
            args = ["thin", s, n, order]
            path = None
            if order == 0 and q in (3, 4, 5):
                path = os.path.join(SCRATCH, f"thin_q{q}_s1_lex.txt")
                args.append(path)
            d = run_core(args, T)
            x = derived(d, q, n)
            assert d["N_before"] == d0["N"] and d["N_before"] - d["thin_deleted"] == d["N"]
            ok = x["covered"] and x["Cagree"] and x["k3d"] and d["L"] >= 0 and x["ni_bound_ok"]
            allok &= ok
            lab = "lex" if order == 0 else f"r{order}"
            P(line(q, n, lab, d, x, d0["d"]))
            summary.append((q, lab, d0["N"], d["N"], d0["d"], d["d"], x["openL"]))
            if path:
                P(f"      Datei {rel(path)}  SHA-256 {sha256(path)}")
                for cmd, rc, dt, last in run_verifiers(path, q, q, d["N"], n):
                    P(f"      $ {rel(cmd)}\n        exit={rc}  letzte Zeile: {rel(last)}")
                    allok &= rc == 0
        print(f"  (Zeit q={q}: {time.time() - t0:.1f}s)", file=sys.stderr)
        P("")
    # Zusatz: Tabellen-Array
    q, n = 5, 7
    tab = os.path.join(REPO, "results/phase7/CA_4250_5_7_5.txt")
    P("Zusatz: Tabellen-Array results/phase7/CA_4250_5_7_5.txt durch dieselbe gierige Ausduennung (lex und r11):")
    for order in (0, 11):
        d = run_core(["thinfile", q, n, tab, order])
        x = derived(d, q, n)
        P(line(q, n, "lex" if order == 0 else f"r{order}", d, x, 1125) + f" geloescht={d['thin_deleted']}")
    P("")
    P("Zusammenfassung (q, Reihenfolge, N vorher -> N nachher, d vorher -> d nachher, d_nachher/q^(q-1), d_nachher/d_vorher, open/L nachher):")
    for q, lab, N0, N1, dv, dn, oL in summary:
        P(f"  q={q} {lab:>4}: {N0} -> {N1}, d {dv} -> {dn}, d/q^(q-1) {fmt(F(dv, q ** (q - 1)))} -> {fmt(F(dn, q ** (q - 1)))}, "
          f"Verh. {fmt(F(dn, dv))}, open/L {f6(oL)}")
    P("")
    P(f"GESAMT: alle Pruefungen (Ueberdeckung nach Ausduennung, C beidseitig, L>=0, K3D-1, ni<=(n-1)d, Verifizierer exit 0) "
      f"{'BESTANDEN' if allok else 'NICHT ALLE BESTANDEN'}")
    print(f"Laufzeit gesamt: {time.time() - T0:.1f}s", file=sys.stderr)
    sys.stdout.write("\n".join(rel(x) for x in out) + "\n")


if __name__ == "__main__":
    main()
