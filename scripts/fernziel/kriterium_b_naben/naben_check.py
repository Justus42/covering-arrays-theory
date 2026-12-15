#!/usr/bin/env python3
"""Kontrollrechnung zu docs/fernziel/R3_TQ_KRITERIUM_B_NABEN_OPUS.md.

Nur Standardbibliothek, ganzzahlig, kein Zufall.  Liest ein Covering Array
CA(N; q, q+2, q) als Menge S in [q]^n, n = q+2, und prueft:

  N1  Symmetrisierung: Zeile x liegt im Kern P_col (Definition #379/Fable)
      genau dann, wenn col nicht in K*(x).  K*(x) = [n], falls x einen
      Nachbarn im Abstand 1 hat, sonst Vereinigung der Traeger supp(x-y)
      ueber Nachbarn y im Abstand 2.  a(x) = |K*(x)|.
  N1' Summe_col |S \\ P_col| = Summe_x a(x) <= (q+2)(2q+2)d.
  N2  Spaltenwechsel: fuer jede Ueberschussflaeche F (u_F >= 2) ist
      Summe_{col nicht in o(F)} kappa_col(F) = Summe_{x in F} (n - a(x)),
      kappa_col(F) = Zahl der Kernpunkte von P_col in F.
      Kernmasse Gamma_ker = Summe_col Summe_c Gamma_col(X_c)
                          = Summe_F Summe_col kappa_col(F)(kappa_col(F)-1)
      (gegen die direkte Zaehlung nach Fable, Satz 4(b), geprueft) und
      Gamma_ker >= Summe_F [kappa(F)^2/q - kappa(F)].
  N3  Symmetrische Bilanz (Lemma N in [q]^n):
      Pi := Summe_F (rho_F gamma_F - u_F) >= (q-1)B + (q^2+q-1)d - q*eps.
      Aufteilung von Pi auf Naben-Flaechen (Mittel von a ueber F > theta*n)
      und Kern-Flaechen.
  N4  Faerbungsform: m_o(X_c,X_c') <= m_o(T_c,T_c') <= s_c+s_c' (markierte
      Flaechen der natuerlichen Faerbung) und Kompression
      2 m_o <= Gamma_o(X_c)+Gamma_o(X_c') <= 2q(q-1) m_o je Orientierung.

Aufruf:  python3 naben_check.py <array> <q>
"""
import sys
from collections import Counter, defaultdict
from itertools import combinations
from fractions import Fraction


def load(path, q):
    S = sorted({tuple(map(int, l.split())) for l in open(path) if l.strip()})
    assert all(len(r) == q + 2 and all(0 <= v < q for v in r) for r in S)
    return S


def drop2(x, i, j):
    return x[:i] + x[i + 1:j] + x[j + 1:]


def drop(x, j):
    return x[:j] + x[j + 1:]


def main(path, q):
    n = q + 2
    B, b = q ** q, q ** (q - 1)
    S = load(path, q)
    N = len(S)
    d = N - B
    idx = {x: t for t, x in enumerate(S)}
    O = list(combinations(range(n), 2))
    # Flaechen aller Orientierungen
    flats = {}
    for (i, j) in O:
        g = defaultdict(list)
        for t, x in enumerate(S):
            g[drop2(x, i, j)].append(t)
        assert len(g) == q ** q, "keine Staerke q"        # jede 2-Flaeche getroffen
        assert sum(len(v) - 1 for v in g.values()) == d
        flats[(i, j)] = g
    # Nachbarn im Abstand <= 2, Traeger
    K = [set() for _ in S]
    d1 = [False] * N
    for (i, j), g in flats.items():
        for pts in g.values():
            if len(pts) < 2:
                continue
            for a, c in combinations(pts, 2):
                x, y = S[a], S[c]
                sup = [h for h in (i, j) if x[h] != y[h]]
                if len(sup) == 1:
                    d1[a] = d1[c] = True
                K[a].update(sup); K[c].update(sup)
    Kstar = [set(range(n)) if d1[t] else K[t] for t in range(N)]
    a_ = [len(k) for k in Kstar]
    # --- N1: Kern je Spalte direkt nach Definition
    budget = 0
    gam_direct = 0
    for col in range(n):
        T = defaultdict(set)
        for x in S:
            T[x[col]].add(drop(x, col))
        A = Counter(drop(x, col) for x in S)          # Vielfachheit = Farbenzahl
        lineA = [Counter(drop(w, j) for w in A) for j in range(n - 1)]
        P = {w for w in A if A[w] == 1 and all(lineA[j][drop(w, j)] == 1 for j in range(n - 1))}
        Psym = {drop(S[t], col) for t in range(N) if col not in Kstar[t]}
        assert P == Psym, ("N1 verletzt", col)
        assert len(P) >= B - (2 * q + 1) * d
        budget += N - len(P)
        # Gamma(X_c) direkt: Summe ueber Flaechen in W von u(u-1)
        for c in range(q):
            X = T[c] & P
            for (i, j) in combinations(range(n - 1), 2):
                cnt = Counter(drop2(w, i, j) for w in X)
                gam_direct += sum(u * (u - 1) for u in cnt.values())
    assert budget == sum(a_) <= (q + 2) * (2 * q + 2) * d
    # Schichtmasse aller Spalten: Summe_col Summe_c Gamma_col(T_c), direkt
    gam_layers = 0
    for col in range(n):
        for c in range(q):
            Tc = [drop(x, col) for x in S if x[col] == c]
            for (i, j) in combinations(range(n - 1), 2):
                rows, cols, cnt = defaultdict(set), defaultdict(set), Counter()
                for w in Tc:
                    key = drop2(w, i, j)
                    rows[key].add(w[i]); cols[key].add(w[j]); cnt[key] += 1
                gam_layers += sum(len(rows[f]) * len(cols[f]) - cnt[f] for f in cnt)
    # --- N2, N3
    gam_ker = 0
    cs_low = Fraction(0)
    Pi = 0
    Pi_hub = {Fraction(1, 2): 0, Fraction(3, 4): 0}
    eps = 0
    e_ = [0] * N
    exflats = 0
    full = 0
    full_hub = 0
    for (i, j), g in flats.items():
        for pts in g.values():
            u = len(pts)
            rows = {S[t][i] for t in pts}; cols = {S[t][j] for t in pts}
            Pi += len(rows) * len(cols) - u
            if u < 2:
                continue
            exflats += 1
            for t in pts:
                e_[t] += 1
            kap = 0
            for col in range(n):
                if col in (i, j):
                    continue
                kc = sum(1 for t in pts if col not in Kstar[t])
                gam_ker += kc * (kc - 1)
                kap += kc
            assert kap == sum(n - a_[t] for t in pts)                 # N2 exakt
            cs_low += Fraction(kap * kap, q) - kap
            mean_a = Fraction(sum(a_[t] for t in pts), u)
            for th in Pi_hub:
                if mean_a > th * n:
                    Pi_hub[th] += len(rows) * len(cols) - u
            if len(rows) == len(cols) == u == q:
                full += 1
                if all(a_[t] == n for t in pts):
                    full_hub += 1
    assert gam_ker == gam_direct                                       # N2 gegen Fable 4(b)
    assert gam_ker >= cs_low
    for j in range(n):
        eps += sum(v - 1 for v in Counter(drop(x, j) for x in S).values() if v > 1)
    lowPi = (q - 1) * B + (q * q + q - 1) * d - q * eps
    assert Pi >= lowPi                                                 # N3
    assert Pi <= q * len(O) * d
    assert gam_layers == q * Pi                                        # Summe der Schichtmassen = q*Pi
    assert gam_ker <= q * Pi
    # --- N4: Faerbungsform (Kriterium F) und Kompression
    coll = []
    for col in range(n):
        T = defaultdict(set)
        for x in S:
            T[x[col]].add(drop(x, col))
        Pcol = {drop(S[t], col) for t in range(N) if col not in Kstar[t]}
        X = {c: T[c] & Pcol for c in range(q)}
        Wo = list(combinations(range(n - 1), 2))
        mT = mX = 0
        ss = 0
        for c, c2 in combinations(range(q), 2):
            for (i, j) in Wo:
                fT1 = Counter(drop2(w, i, j) for w in T[c]); fT2 = Counter(drop2(w, i, j) for w in T[c2])
                fX1 = Counter(drop2(w, i, j) for w in X[c]); fX2 = Counter(drop2(w, i, j) for w in X[c2])
                MT = {f for f in fT1 if fT1[f] >= 2} | {f for f in fT2 if fT2[f] >= 2}
                MX = {f for f in fX1 if fX1[f] >= 2} | {f for f in fX2 if fX2[f] >= 2}
                assert MX <= MT                                       # Kernmarken sind Schichtmarken
                gX = sum(u * (u - 1) for u in fX1.values()) + sum(u * (u - 1) for u in fX2.values())
                assert 2 * q * (q - 1) * len(MX) >= gX                # Kompression N6
                assert 2 * len(MX) <= gX                              # obere Seite N6
                mT = max(mT, len(MT)); mX = max(mX, len(MX))
            ss = max(ss, len(T[c]) + len(T[c2]) - 2 * b)
        assert mT <= ss
        coll.append((mX, mT, ss))
    # --- Ausgabe
    hist_a = Counter(a_)
    hub = [t for t in range(N) if 2 * a_[t] > n]
    print(f"Datei {path}  q={q}  n={n}  N={N}  B={B}  d={d}  d/q^(q-2)={Fraction(d, q**(q-2))}")
    print(f"N1  Kern = {{x: col nicht in K*(x)}} fuer alle {n} Spalten: ok")
    print(f"N1' Summe_x a(x) = {sum(a_)} <= (q+2)(2q+2)d = {(q+2)*(2*q+2)*d};  Abstand-1-Zeilen: {sum(d1)}")
    print(f"    Verteilung a(x): {sorted(hist_a.items())}")
    print(f"    Naben fuer mehr als die Haelfte der Spalten (2a > n): {len(hub)} Zeilen")
    print(f"N2  Gamma_ker (alle Spalten) = {gam_ker} (= direkte Zaehlung), Cauchy-Schwarz-Schranke {float(cs_low):.1f}")
    print(f"N3  Pi = {Pi} >= {lowPi} (Lemma N symmetrisch), obere Schranke q*C(n,2)*d = {q*len(O)*d}")
    print(f"    Summe_col Summe_c Gamma_col(T_c) = {gam_layers} = q*Pi; Kernanteil Gamma_ker/(q*Pi) = {gam_ker/(q*Pi):.4f}")
    for th, v in Pi_hub.items():
        print(f"    Anteil von Pi auf Flaechen mit mittlerem a > {th}*n: {v}/{Pi} = {v/Pi:.4f}")
    ehub = [e_[t] for t in hub]; erest = [e_[t] for t in range(N) if 2 * a_[t] <= n]
    print(f"    Ueberschussflaechen: {exflats}; mittleres e(x): Naben-Zeilen {sum(ehub)/max(1,len(ehub)):.2f}, uebrige {sum(erest)/max(1,len(erest)):.2f}")
    print(f"    volle Flaechen (u = q, Permutation): {full}, davon nur aus Zeilen mit a = n: {full_hub}")
    print(f"N4  je Spalte (max_o m_o(X_c,X_c'), max_o m_o(T_c,T_c'), max s_c+s_c') ueber alle Paare: {coll}")
    print("PASS")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
