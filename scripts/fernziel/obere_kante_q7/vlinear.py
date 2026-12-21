#!/usr/bin/env python3
"""Radius 1 ohne Lemma T, dazu die 36 Gewicht-5-Woerter auf V = {0..5} (Nullen auf
{6,7,8}) als Einheitsklauseln in RS-Gestalt (Netz aus 6 der 8 Parallelklassen von
AG(2,7), Auswertungsstellen 0..5).  Schreibt die DIMACS-Formel fuer Kissat/drat-trim.

Kontrolle: dieselbe Festlegung bei n = 8 (t = 4) ist erfuellbar (dort existiert der
RS-Code [8,4,5]_7); geloest mit CaDiCaL, Zeuge mit check.py geprueft.

Aufruf: python3 vlinear.py <ausgabe.cnf> <zeuge_n8.txt>
"""
import sys
import time

import controls
import encode


def v_units(E, code, V):
    """Einheitsliterale: Schale-5-Traeger K subset V bekommen genau die Woerter von code."""
    U = []
    for K, c in E.cont.items():
        if len(K) != 5 or not set(K) <= set(V):
            continue
        words = {tuple(w[p] for p in c['idx']): w for w in code
                 if tuple(p for p in range(E.n) if w[p]) == K}
        for r in c['rows']:
            w = words[r]
            for p in c['free']:
                for s in E.SYM:
                    U.append(c['X'][(r, p, s)] if w[p] == s else -c['X'][(r, p, s)])
    return U


def main(cnf_path, wit_path):
    rs8 = controls.rs_code()           # [8,4,5]_7, Stellen 0..6 und Unendlich (Stelle 7)
    V = range(6)
    # n = 9: Codewoerter mit Nullen auf 6, 7 (und 8) -> Schale 5 auf V
    t0 = time.time()
    E = encode.Enc(7, 9, 5, 1, rule=False, symbreak=False, cnf_out=cnf_path + '.body')
    for l in v_units(E, [w + (0,) for w in rs8], V):
        E.add([l])
    E.cnf.close()
    with open(cnf_path, 'w') as f:
        f.write(f"p cnf {E.top} {E.ncl}\n")
        with open(cnf_path + '.body') as g:
            for line in g:
                f.write(line)
    r9 = E.sol.solve()
    print(f"n=9, Radius 1, ohne Lemma T, V linear: {'SAT' if r9 else 'UNSAT'} "
          f"({E.top} Var., {E.ncl} Kl., {time.time()-t0:.1f} s)")
    # n = 8: Kontrolle
    t0 = time.time()
    E8 = encode.Enc(7, 8, 4, 1, rule=False, symbreak=False, log=lambda *a: None)
    for l in v_units(E8, rs8, V):
        E8.add([l])
    r8 = E8.sol.solve()
    print(f"n=8, Radius 1, V linear (Kontrolle): {'SAT' if r8 else 'UNSAT'} ({time.time()-t0:.1f} s)")
    if r8:
        cws, _ = E8.decode(E8.sol.get_model())
        with open(wit_path, 'w') as f:
            f.write("# q=7 n=8 t=4 R=1 rule=False ansatz=False\n")
            for w in cws:
                f.write(''.join(map(str, w)) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
