#!/usr/bin/env python3
"""phantom_grid_sat.py -- Phantom mit Exzess e = 1 (bzw. Doppelphantom, --double) in Gitterkodierung.

--double: Nulltupel je t-Menge genau dreimal, x = 0 keine Zeile (Exzessmuster {x, x}).

Ein CA(q^t + 1; t, k, q), dessen einzige doppelte t-Tupel die Projektionen des
Nullworts x = 0 sind, und in dem x keine Zeile ist (Ein-Zeilen-Phantom).
Kodierung: Die ersten t Spalten sind die Gitterkoordinaten. Jede Zelle von [q]^t
traegt genau eine Zeile, die Nullzelle genau zwei (Zeilen r0, r1). Variablen
v[r][l][s] fuer Spalte l >= t. Bedingungen: fuer jede t-Spaltenmenge T und jedes
Tupel tau hoechstens 1 + [tau = 0] Zeilen (wegen Summe der Kontingente = Zeilenzahl
gleichbedeutend mit 'genau'); x keine Zeile.
Symmetriebruch: optional --pat, siehe unten; patterns.py liefert die
Vertreter, ueber die man alle Faelle abdeckt.
Aufruf: phantom_grid_sat.py t k q [--solver NAME] [--drat DATEI] [--pat r2,...,r_{k-1}]
"""
import sys, itertools, time
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver

def main():
    t, k, q = map(int, sys.argv[1:4])
    drat = sys.argv[sys.argv.index('--drat')+1] if '--drat' in sys.argv else None
    pat = tuple(map(int, sys.argv[sys.argv.index('--pat')+1].split(','))) if '--pat' in sys.argv else None
    cells = list(itertools.product(range(q), repeat=t))
    mult = 2 if '--double' in sys.argv else 1         # Vielfachheit des Phantoms x = 0
    rows = [c for c in cells] + [tuple([0]*t)]*mult  # Nullzelle (1 + mult)-fach
    R = len(rows)
    free = list(range(t, k))
    pool = IDPool(); cnf = CNF()
    V = {(r, l, s): pool.id(('v', r, l, s)) for r in range(R) for l in free for s in range(q)}
    for r in range(R):
        for l in free:
            lits = [V[r, l, s] for s in range(q)]
            cnf.extend(CardEnc.equals(lits=lits, bound=1, vpool=pool, encoding=EncType.pairwise).clauses)
    # x = 0 ist keine Zeile: die beiden Zeilen der Nullzelle haben nicht ueberall 0
    for r in [i for i in range(R) if rows[i] == tuple([0]*t)]:
        cnf.append([-V[r, l, 0] for l in free])
    def lit_eq(r, l, s):
        # Literal 'Zeile r hat Symbol s in Spalte l' (fuer Gitterspalten konstant)
        if l < t:
            return True if rows[r][l] == s else False
        return V[r, l, s]
    for T in itertools.combinations(range(k), t):
        fT = [l for l in T if l >= t]
        gT = [l for l in T if l < t]
        for tau in itertools.product(range(q), repeat=t):
            quota = 1 + mult if not any(tau) else 1
            lits = []
            for r in range(R):
                ok = all(rows[r][l] == tau[T.index(l)] for l in gT)
                if not ok: continue
                fl = [V[r, l, tau[T.index(l)]] for l in fT]
                if len(fl) == 0:
                    lits.append(None)  # konstant wahr
                elif len(fl) == 1:
                    lits.append(fl[0])
                else:
                    a = pool.id(('and', r, T, tau))
                    for f in fl: cnf.append([-a, f])
                    cnf.append([a] + [-f for f in fl])
                    lits.append(a)
            const = sum(1 for z in lits if z is None)
            lits = [z for z in lits if z is not None]
            b = quota - const
            if b < 0:
                print("Kodierungsfehler", T, tau); sys.exit(1)
            if len(lits) > b:
                cnf.extend(CardEnc.atmost(lits=lits, bound=b, vpool=pool, encoding=EncType.seqcounter).clauses)
    if pat is not None:
        # Normierung: die Faser (1, beta, ...) (t = 2) bzw. (1, 1, beta, ...) (t = 3) traegt in
        # Spalte l >= 2 die Permutation beta -> tau_{r_l}(beta), tau_0 = id,
        # tau_r = Transposition (0 r). Zulaessig per Symbolpermutation von Spalte l, die 0
        # festhaelt; r = (r_2..r_{k-1}) laeuft ueber Vertreter unter S_{q-1} (Umbenennung
        # der Nicht-Null-Symbole von Spalte 1) und Permutation der Spalten 2..k-1.
        # Fuer t >= 2: Faser ueber (1, ..., 1) auf den Spalten 0..t-2 (kein Phantomtupel),
        # indiziert durch Spalte t-1; je freie Spalte eine Permutation, normiert wie oben.
        for idx, l in enumerate(free):
            rl = pat[idx]
            for beta in range(q):
                val = beta if beta not in (0, rl) else (rl if beta == 0 else 0)
                r = rows.index(tuple([1]*(t-1)) + (beta,))
                cnf.append([V[r, l, val]])
    t0 = time.time()
    sname = sys.argv[sys.argv.index('--solver')+1] if '--solver' in sys.argv else 'cadical153'
    s = Solver(name=sname, bootstrap_with=cnf.clauses, with_proof=bool(drat))
    res = s.solve(); dt = time.time() - t0
    print(f"t={t} k={k} q={q} mult={mult} pat={pat} vars={pool.top} clauses={len(cnf.clauses)} -> {'SAT' if res else 'UNSAT'} ({dt:.1f}s)", flush=True)
    if res:
        m = set(l for l in s.get_model() if l > 0)
        for r in range(R):
            w = list(rows[r]) + [next(s_ for s_ in range(q) if V[r, l, s_] in m) for l in free]
            print("  ", ''.join(map(str, w)))
    if drat and not res:
        cnf.to_file(drat + '.cnf')
        with open(drat, 'w') as f: f.write('\n'.join(s.get_proof()) + '\n')
        print("  DRAT:", drat, flush=True)

if __name__ == '__main__':
    main()
