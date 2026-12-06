#!/usr/bin/env python3
"""R1-VIER-SPALTEN Stufe 1, Teil 1: der Zeuge woertlich.

Zeuge aus R1_EXPONENT_32 Abschnitt 2.1: M = ceil(4 sqrt q),
L in {isqrt(9q)//4, 2 isqrt(q), 12 isqrt(q)}, Gewichte aus den Momenten.
Ausgewiesen werden getrennt:
  (B)+(F): kleinstes C (exakte Einschliessung), (U_1) je Zeilentyp;
  (L) bei freiem g (K_2): notwendige Summenbedingungen O1-O4 (exakt),
      sonst exakte Loesung im Feinklassenmodell;
  (B)+(F)+(L) im Klassenmodell (g konstant je (L,L',t)): obere Schranke
      fuer C, exakt bestaetigt.
Aufruf: python3 stufe1_zeuge.py  (scipy nur fuer die Kandidatensuche).
"""
import sys
from fractions import Fraction as F
from einblock import (literal, check_member, omega, K, cstar_F, dec)
from einblock_lp import (outer, Modell, k2_system, k2_float, k2_exakt)


def run(q):
    k = q + 2
    M, Ls, p = literal(q)
    N = check_member(q, M, Ls, p)
    w = omega(q, M, Ls, p)
    print(f"q={q} k={k} M={M} N={N} d={q*M} d/q^1.5={q*M/q**1.5:.4f} L={Ls}")
    print("  p=" + " ".join(dec(x, 8) for x in p)
          + "  omega=" + " ".join(dec(x, 4) for x in w)
          + "  Projektionen<=3 exakt: True")
    # (B)+(F)
    clo, _, av_hi = cstar_F(q, M, Ls, p, 1)
    chi, G, av_lo = cstar_F(q, M, Ls, p, 0)
    for i, L in enumerate(Ls):
        ok = av_lo[i] >= M
        no = av_hi[i] < M
        print(f"  (U_1) Typ L={L}: w(F_J ohne U_r) in [{dec(av_lo[i],6)}, "
              f"{dec(av_hi[i],6)}]  noetig M={M}  "
              f"{'erfuellt' if ok else 'VERLETZT' if no else 'offen'}"
              f"  Faktor M/w={dec(M/av_lo[i],6)}")
    print(f"  (B)+(F): C* in [{dec(clo,10)}, {dec(chi,10)}]  "
          f"Breite<{float(chi-clo):.1e}  K_1 (C=1): "
          f"{'verletzt' if clo > 1 else 'erfuellt' if chi <= 1 else 'offen'}")
    # (L) bei freiem g
    oks = True
    for L in Ls:
        o = outer(q, M, L)
        good = all(x is None or x <= 1 for x in o)
        oks = oks and good
        print(f"  (L) notwendig, Typ L={L}: O1..O4 = "
              + " ".join('-' if x is None else dec(x, 4) for x in o)
              + f"  {'ok' if good else 'VERLETZT'}")
    if not oks:
        print("  (F)+(L), g frei (K_2): VERLETZT (exakt, Summenbedingung)")
    else:
        sysm = k2_system(q, M, Ls, p)
        xf = k2_float(*sysm)
        sol = None
        if xf is not None:
            keep = [j for j, x in enumerate(xf) if x > 1e-12 * max(xf)]
            sol = k2_exakt(*sysm, keep)
        if sol is None:
            print("  (F)+(L), g frei (K_2): nicht entschieden")
        else:
            cl = sorted(sysm[0][j][1:] for j in sol)
            print(f"  (F)+(L), g frei (K_2): ERFUELLT (exakt), "
                  f"{len(sol)} Feinklassen (a,b,t,d,e,e'):")
            print("    " + " ".join(str(c).replace(' ', '') for c in cl))
    # Klassenmodell
    md = Modell(q, M, Ls, p)
    st, val, zf = md.lp('minC')
    if st != 0:
        print(f"  (B)+(F)+(L) im Klassenmodell: keine Loesung gefunden "
              f"(HiGHS-Status {st}; Gleitkomma, kein Beleg)")
    else:
        Cv = F(val).limit_denominator(10 ** 9) * F(10001, 10000)
        st2, s2, z2 = md.lp('slack', C=val * (1 + 1e-6))
        ok, worst, nz, txt = (False, None, 0, 'kein Kandidat')
        if st2 == 0:
            ok, worst, nz, txt = md.exact(z2, C=Cv)
        print(f"  (B)+(F)+(L) im Klassenmodell: C <= {dec(Cv,8)} "
              f"{'exakt bestaetigt' if ok else 'NICHT bestaetigt: ' + txt}"
              f" ({nz} Klassen, {len(md.var)} Variablen); "
              f"Verhaeltnis zu C*_(B)+(F): {dec(Cv/chi,6)}")
    sys.stdout.flush()


def main():
    print("R1-VIER-SPALTEN Stufe 1, Zeuge woertlich")
    for q in (151, 1001, 10001, 100001):
        run(q)
    # Grenzwert: K(L,L') -> 1/e gliedweise (Glieder <= 1/j!), also
    # C*_(B)+(F) -> e * M/(1+M) -> e.
    print("Grenzwert (B)+(F): C* -> e = 2.718281...")
    print("GESAMT FERTIG")


if __name__ == '__main__':
    main()
