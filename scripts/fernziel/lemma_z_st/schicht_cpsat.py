#!/usr/bin/env python3
"""Maximale Matchingzahl M einer Schicht S in [q]^q, |S| = q^(q-2) + c (CP-SAT).

Schicht: jede Projektion pi_I (Weglassen eines Spaltenpaares I) ist surjektiv.
Konflikt: Hamming-Abstand <= 2.  M = groesstes Matching im Konfliktgraphen.

Modell (exakt fuer M): x_w = [w in S]; m_{I,w} = [w ist ueber Richtung I gematcht].
Zwei Zeilen derselben I-Faser haben Abstand <= 2, also ist jede gerade Teilmenge
einer Faser perfekt paarbar.  Umgekehrt liegt jede Konfliktkante {x,y} in einer
Faser jeder Richtung I, die den Unterschiedstraeger enthaelt.  Daher
  M = max sum m / 2  unter  sum_I m_{I,w} <= x_w,  sum_{w in Faser} m_{I,w} gerade.
Aufruf: [HINT=datei] schicht_cpsat.py q c [zeit_s] [threads] [seed] [ausgabe]
"""
import sys, itertools, os
from ortools.sat.python import cp_model

def main():
    q = int(sys.argv[1]); c = int(sys.argv[2])
    T = float(sys.argv[3]) if len(sys.argv) > 3 else 60.0
    th = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    n = q; Q = q ** (n - 2)
    words = list(itertools.product(range(q), repeat=n))
    pairs = list(itertools.combinations(range(n), 2))
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{i}") for i in range(len(words))]
    m = {}
    exc = {}
    for I in pairs:
        fib = {}
        for i, w in enumerate(words):
            key = tuple(w[j] for j in range(n) if j not in I)
            fib.setdefault(key, []).append(i)
        for key, lst in fib.items():
            md.AddBoolOr([x[i] for i in lst])          # Surjektivitaet
            e = md.NewIntVar(0, c, "")
            md.Add(sum(x[i] for i in lst) == 1 + e); exc.setdefault(I, []).append(e)
            ms = []
            for i in lst:
                v = md.NewBoolVar("")
                m[(I, i)] = v; ms.append(v)
            k = md.NewIntVar(0, q * q // 2, "")
            md.Add(sum(ms) == 2 * k)
            md.Add(k <= e)                             # floor(cnt/2) <= cnt-1
    for i in range(len(words)):
        md.Add(sum(m[(I, i)] for I in pairs) <= x[i])
    md.Add(sum(x) == Q + c)
    for I in pairs: md.Add(sum(exc[I]) == c)
    # Symmetriebruch: Nullwort in S (Translation in jeder Spalte)
    md.Add(x[0] == 1)
    hint = os.environ.get("HINT")
    if hint:
        H = set(tuple(map(int, l.split())) for l in open(hint) if l.strip())
        for i, w in enumerate(words): md.AddHint(x[i], 1 if w in H else 0)
    obj = sum(m.values())
    md.Maximize(obj)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = T
    s.parameters.num_workers = th
    s.parameters.random_seed = seed
    st = s.Solve(md)
    Mv = int(round(s.ObjectiveValue())) // 2
    bound = int(s.BestObjectiveBound()) // 2
    S = [words[i] for i in range(len(words)) if s.Value(x[i])]
    status = s.StatusName(st)
    print(f"q={q} c={c}: status={status} M={Mv} obere_Schranke={bound} "
          f"M/(q^2 c)={Mv/(q*q*c):.4f} trivial=min(C(q,2)c,(Q+c)//2)={min(q*(q-1)//2*c,(Q+c)//2)}")
    return S, Mv

if __name__ == "__main__":
    S, Mv = main()
    if len(sys.argv) > 6:
        with open(sys.argv[6], "w") as f:
            for w in S: f.write(" ".join(map(str, w)) + "\n")
