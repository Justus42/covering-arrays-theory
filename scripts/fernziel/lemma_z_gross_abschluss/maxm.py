"""Ebenes Modell, Ueberschuss delta: grosses Matching M_W einer W-Schicht (untere Schranke und CP-SAT-Schranke).

  python3 maxm.py q typ delta [zeitlimit]     typ wie in phantom1.py (frobE, spurS, sq)

Modell: x_p (Punkt in W), je Gerade l mit Richtung in D eine Zahl m_l von Matchingkanten auf l,
u_{p,l} (p ist Endpunkt einer Kante auf l), Summe_l u_{p,l} <= x_p, Summe_{p in l} u_{p,l} = 2 m_l.
Zwei Punkte auf einer Geraden mit Richtung in D sind genau die Konfliktpaare. Maximiert Summe m_l.
Der Zeuge wird ohne Loeser nachgezaehlt (Schicht, Ueberschuss, Kantenzahl, gieriges Matching als Kontrolle;
Schalter -v druckt beides, -t die Zeit, -w den Zeugen)."""
import sys, time
from ff import GF
from ortools.sat.python import cp_model
from phantom1 import richtungen

def solve(q, typ, delta, tl=600.0):
    F = GF(q); add, mul = F.add, F.mul
    D = richtungen(F, typ)
    m = cp_model.CpModel()
    x = {(a, b): m.NewBoolVar("") for a in range(q) for b in range(q)}
    m.Add(sum(x.values()) == q + delta)
    ms = []; use = {p: [] for p in x}
    for d in D:
        for c in range(q):
            pts = [(a, add[mul[d][a]][c]) for a in range(q)]
            m.Add(sum(x[p] for p in pts) >= 1)
            ml = m.NewIntVar(0, (delta + 1) // 2, ""); ms.append(ml)
            us = []
            for p in pts:
                u = m.NewBoolVar(""); us.append(u); use[p].append(u)
            m.Add(sum(us) == 2 * ml)
    for p in x:
        m.Add(sum(use[p]) <= x[p])
    m.Maximize(sum(ms))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    s.parameters.random_seed = 1
    t = time.time(); r = s.Solve(m); dt = time.time() - t
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(f"q={q} typ={typ} |D|={len(D)} delta={delta}: kein Zeuge ({s.StatusName(r)})"); return
    W = sorted(p for p in x if s.Value(x[p]))
    # Nachpruefung ohne Loeser
    assert len(W) == q + delta
    kanten = set()
    for d in D:
        fas = {}
        for (a, b) in W: fas.setdefault(F.sub[b][mul[d][a]], []).append((a, b))
        assert len(fas) == q
        for pts in fas.values():
            for i in range(len(pts)):
                for j in range(i): kanten.add((pts[j], pts[i]))
    frei = set(W); gier = 0
    for (u, v) in sorted(kanten):
        if u in frei and v in frei: frei -= {u, v}; gier += 1
    zeit = f" t={dt:.0f}s" if "-t" in sys.argv else ""
    opt = "optimal" if r == cp_model.OPTIMAL else f"CP-SAT-Schranke {int(s.BestObjectiveBound())}"
    assert gier <= int(s.ObjectiveValue()) <= len(kanten)
    mehr = f"; Konfliktkanten {len(kanten)}, gieriges Matching {gier}" if "-v" in sys.argv else ""
    print(f"q={q} typ={typ} |D|={len(D)} delta={delta}: M_W >= {int(s.ObjectiveValue())} ({opt}){mehr}{zeit}")
    if "-w" in sys.argv: print("W =", W)

if __name__ == "__main__":
    q = int(sys.argv[1]); typ = sys.argv[2]; delta = int(sys.argv[3])
    tl = float(sys.argv[4]) if len(sys.argv) > 4 and not sys.argv[4].startswith("-") else 600
    solve(q, typ, delta, tl)
