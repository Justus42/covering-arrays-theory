"""Untere Schranken fuer delta_pseudo und delta_echt in A_q aus dem symmetrisierten LP
(Shor + paarweise Produkte der Nebenbedingungen = Sherali-Adams Stufe 2 mit PSD, gemittelt
ueber Translationen x S_(q+1) x A Gamma L(1,q)).  Mit exakter (rationaler) Dualpruefung.

Aufruf: python3 lp_schranke.py q

Fassungen:
  P   (Fable): 0 <= E_v <= q-1, sum F = delta, ||F||^2 >= (1-1/q)A
  P+          : wie P, aber ||F||^2 >= S(delta) = (1-1/q)A + (1-2/q)delta  (Wert fuer echte W)
  R   (echt) : zusaetzlich -1/q <= F <= 1-1/q und ||F||^2 = S(delta) (0/1-Relaxation)

Zeilen: coef . y <= b0 + b1*delta + b2*delta^2, y = (X_O)_(O != 0) >= 0.
Ziel:   E X = (delta^2 + sum_O |O| X_O)/q^d.
Dual:   lam >= 0, sum lam_i coef_i >= c  ==>  E X <= (delta^2 + sum lam_i b_i(delta))/q^d fuer jedes delta.
"""
import sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
import aq
import lp_rows


def build(a, kinds):
    q, d, A = a.q, a.d, a.A
    Q = Fr(q) ** (2 * d)
    R = lp_rows.rows(a, kinds)
    rows = []   # (coef(np int over O!=0), b0, b1, b2, name)

    def add(r, sign, b0, b1, b2_extra, name):
        # sign*(r0 d^2 + r.y) <= b0 + b1 d  ==>  sign*r.y <= b0 + b1 d - sign*r0 d^2
        rows.append((sign * r[1:], Fr(b0), Fr(b1), Fr(-sign * int(r[0])) + b2_extra, name))

    qq = Fr(q)
    for r in R.get("LL", []):
        add(r, +1, 0, Q * (q - 1) / A, 0, "LL<=(q-1)mu")
        add(r, -1, 0, 0, 0, "LL>=0")
        add(r, -1, Q * (q - 1) ** 2, -Q * 2 * (q - 1) / A, 0, "LL>=2(q-1)mu-(q-1)^2")
    for r in R.get("PL", []):
        add(r, -1, 0, Q / (qq * A), 0, "PL>=-mu/q")
        add(r, +1, 0, Q * (1 - 1 / qq) / A, 0, "PL<=(1-1/q)mu")
        add(r, +1, Q * (q - 1) / qq, Q * (Fr(q - 1) / qq ** d - 1 / (qq * A)), 0, "PL<=..")
        add(r, -1, Q * (1 - 1 / qq) * (q - 1), -Q * ((1 - 1 / qq) / A + Fr(q - 1) / qq ** d), 0, "PL>=..")
    for r in R.get("PP", []):
        if (r[1:] == a.orb_size[1:]).all():
            continue   # z = 0 ist das Ziel selbst
        add(r, -1, Q / qq ** 2, Q * 2 / (qq * qq ** d), 0, "PP>=-2mu_p/q-1/q^2")
        add(r, -1, Q * (1 - 1 / qq) ** 2, -Q * 2 * (1 - 1 / qq) / qq ** d, 0, "PP>=..")
        add(r, +1, Q * (1 / qq) * (1 - 1 / qq), Q * (1 - 2 / qq) / qq ** d, 0, "PP<=G(0)")
    return rows


def lp_max(a, rows, delta, sense=-1):
    """sense=-1: max E X, sense=+1: min E X.  Rueckgabe (EX, duals) oder (None, None)."""
    C = np.array([r[0] for r in rows], dtype=float)
    b = np.array([float(r[1] + r[2] * Fr(delta) + r[3] * Fr(delta) ** 2) for r in rows])
    c = a.orb_size[1:].astype(float)
    res = linprog(sense * c, A_ub=C, b_ub=b, bounds=(0, None), method="highs")
    if res.status != 0:
        return None, None
    EX = (delta ** 2 + c @ res.x) / a.n
    return EX, -res.ineqlin.marginals


def certify(a, rows, lam, digits=10 ** 9):
    """Rationalisiere lam, pruefe Dualzulaessigkeit exakt; gib Polynom B(delta)*q^d = c0 + c1 d + c2 d^2."""
    # leicht hochskaliert (Faktor 1 + 1e-6), damit Rundungsfehler die Dualzulaessigkeit nicht verletzen
    lamF = [Fr(int(round(max(l, 0.0) * (1 + 1e-6) * digits)), digits) for l in lam]
    c = [Fr(int(s)) for s in a.orb_size[1:]]
    nO = len(c)
    agg = [Fr(0)] * nO
    for l, r in zip(lamF, rows):
        if l:
            for j in range(nO):
                agg[j] += l * int(r[0][j])
    # Fehlbetrag durch Rundung: Zeilen nur verstaerken, nie schwaechen -> Fehlbetrag pruefen
    short = [c[j] - agg[j] for j in range(nO)]
    if any(s > 0 for s in short):
        return None, short
    c0 = sum(l * r[1] for l, r in zip(lamF, rows))
    c1 = sum(l * r[2] for l, r in zip(lamF, rows))
    c2 = 1 + sum(l * r[3] for l, r in zip(lamF, rows))
    return (c0, c1, c2), None


def threshold(a, rows, target, lo, hi, it=60):
    """kleinstes delta in [lo,hi] mit max E X >= target(delta) (Bisektion; Monotonie wird gemessen)."""
    for _ in range(it):
        mid = (lo + hi) / 2
        EX, _ = lp_max(a, rows, mid)
        if EX is not None and EX >= target(mid) - 1e-9:
            hi = mid
        else:
            lo = mid
    return hi


def poly_min_root(cs, target_c, lo=Fr(0)):
    """kleinste Nullstelle >= 0 von  c0 + c1 d + c2 d^2 - target(d)*q^d  (target linear: t0 + t1 d)."""
    import math
    c0, c1, c2 = cs[0] - target_c[0], cs[1] - target_c[1], cs[2]
    # Bisektion exakt auf Fractions: Vorzeichenwechsel von negativ (Schranke < Ziel) zu >= 0
    f = lambda d: c0 + c1 * d + c2 * d * d
    return f


def main():
    q = int(sys.argv[1])
    a = aq.Aq(q)
    a.K_matrix()
    A, n = a.A, a.n
    print(f"q={q} d={a.d} A={A} k={a.k} Formenbahnen={len(a.orb_reps)}")
    print("Bahnen (Groesse, m):", list(zip(a.orb_size.tolist(), a.orb_m.tolist())))
    nr78 = Fr(A, a.k)
    print(f"Nr. 78 fuer P: delta >= A/k = {nr78} = {float(nr78):.4f}")
    # Nr. 78 mit S(delta): (1-1/q)A + (1-2/q)delta <= k(q-1)delta/q
    nr78p = Fr(q - 1, q) * A / (Fr(a.k * (q - 1), q) - Fr(q - 2, q))
    print(f"Nr. 78 fuer P+/echt: delta >= {nr78p} = {float(nr78p):.4f}")
    tP = lambda dl: (1 - 1 / q) * A
    tPp = lambda dl: (1 - 1 / q) * A + (1 - 2 / q) * dl
    res = {}
    for name, kinds, tgt, tcoef in (("P", ("LL",), tP, (Fr(q - 1, q) * A * n, Fr(0))),
                                    ("P+", ("LL",), tPp, (Fr(q - 1, q) * A * n, Fr(q - 2, q) * n)),
                                    ("R", ("LL", "PL", "PP"), tPp, (Fr(q - 1, q) * A * n, Fr(q - 2, q) * n))):
        rows = build(a, kinds)
        th = threshold(a, rows, tgt, 0.0, float(A))
        # Zertifikat knapp unter der Schwelle
        d0 = th * (1 - 1e-4)
        EX, lam = lp_max(a, rows, d0)
        cs, short = certify(a, rows, lam)
        print(f"\n[{name}] Zeilen={len(rows)}  LP-Schwelle delta* = {th:.6f}")
        if cs is None:
            print("  Zertifikat: Rundung verletzt Dualzulaessigkeit, max Fehlbetrag", float(max(short)))
            continue
        f = poly_min_root(cs, tcoef)
        # exakt: groesstes rationales delta (Raster 1e-6) mit f(d) < 0 auf [0, d] (f konvex/konkav quadratisch)
        lo, hi = Fr(0), Fr(int(th * 10 ** 6) + 1, 10 ** 6)
        assert f(lo) < 0
        for _ in range(80):
            mid = (lo + hi) / 2
            if f(mid) < 0:
                lo = mid
            else:
                hi = mid
        # f quadratisch: auf [0, lo] negativ pruefen ueber Scheitel
        c0, c1, c2 = f(Fr(0)), None, None
        neg_on = f(lo) < 0 and f(Fr(0)) < 0
        cc2 = cs[2]
        if cc2 < 0:   # konkav: Scheitel pruefen
            cc1 = cs[1] - tcoef[1]
            v = -cc1 / (2 * cc2)
            if 0 < v < lo:
                neg_on = neg_on and f(v) < 0
        print(f"  Dualschranke  q^d*E X <= {float(cs[0]):.6g} + {float(cs[1]):.6g} d + {float(cs[2]):.6g} d^2")
        print(f"  exakt geprueft: Schranke < Ziel fuer alle delta in [0, {float(lo):.6f}]  (Endpunkte {neg_on}, "
              f"Leitkoeffizient {float(cs[2]):.3g})")
        res[name] = (th, lo)
    print("\nZusammenfassung q=%d: A/k=%.4f  " % (q, float(nr78)) +
          "  ".join(f"{k}: LP {v[0]:.4f} (zertifiziert >= {float(v[1]):.4f})" for k, v in res.items()))
    # Monotonie-Stichprobe und Spektrum an der Schwelle
    for name, kinds in (("P", ("LL",)), ("R", ("LL", "PL", "PP"))):
        rows = build(a, kinds)
        th = res[name][0] * (1 + 1e-6)
        C = np.array([r[0] for r in rows], dtype=float)
        b = np.array([float(r[1] + r[2] * Fr(th) + r[3] * Fr(th) ** 2) for r in rows])
        cvec = a.orb_size[1:].astype(float)
        sol = linprog(-cvec, A_ub=C, b_ub=b, bounds=(0, None), method="highs")
        print(f"\n[{name}] Optimum an delta = {th:.5f}: E X = {(th**2 + cvec @ sol.x)/n:.4f}; Energie je Bahn (m, |O|, Anteil):")
        tot = th ** 2 + cvec @ sol.x
        print(f"   O=0: m={a.orb_m[0]} Anteil {th**2/tot:.4f}")
        for j in range(1, len(a.orb_reps)):
            if sol.x[j - 1] * cvec[j - 1] / tot > 1e-6:
                print(f"   O={j}: m={a.orb_m[j]} |O|={a.orb_size[j]} X={sol.x[j-1]:.4f} Anteil {sol.x[j-1]*cvec[j-1]/tot:.4f}"
                      f" (X/delta^2={sol.x[j-1]/th**2:.4f})")
    for dl in np.linspace(0.5, 3, 6) * res["P"][0]:
        rows = build(a, ("LL",))
        EX, _ = lp_max(a, rows, dl)
        print(f"  P: delta={dl:9.4f}  max E X = {EX:.4f}  Ziel {(1-1/q)*A:.4f}")


if __name__ == "__main__":
    main()
