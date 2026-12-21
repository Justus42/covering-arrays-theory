#!/usr/bin/env python3
"""Radius 1 (Schale 5, Abstand; optional Lemma T) plus OA-Vervollstaendigung der
Verkuerzung auf die Nullen {6,7,8}: die 49 Woerter auf V = {0..5} bilden einen
(6, 7^2, 5)-Code (Schale-6-Zeilen fuer V, je Stellenpaar jedes Wertepaar genau einmal).
Das ist eine Teilmenge der Radius-2-Bedingungen.  Schreibt DIMACS.

Aufruf: python3 oa_v.py <ausgabe.cnf> [--rule]
"""
import sys
import time

import encode


def build(path, rule):
    t0 = time.time()
    E = encode.Enc(7, 9, 5, 1, rule=rule, cnf_out=path + '.body')
    V = (0, 1, 2, 3, 4, 5)
    E._container(V)
    for p, p2 in [(a, b) for i, a in enumerate(V) for b in V[i + 1:]]:
        others = [x for x in V if x not in (p, p2)]
        for s in E.SYM:
            for s2 in E.SYM:
                lits = [E.pair5(tuple(y for y in V if y != x), p, s, p2, s2) for x in others]
                lits += E.rowpair6(V, p, s, p2, s2)
                E.exactly_one(lits)
    E.cnf.close()
    with open(path, 'w') as f:
        f.write(f"p cnf {E.top} {E.ncl}\n")
        with open(path + '.body') as g:
            for line in g:
                f.write(line)
    print(f"{path}: {E.top} Var., {E.ncl} Kl., {time.time()-t0:.1f} s")


if __name__ == '__main__':
    build(sys.argv[1], '--rule' in sys.argv)
