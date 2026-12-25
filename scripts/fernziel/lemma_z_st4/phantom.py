#!/usr/bin/env python3
"""Reine W-Phantome (SAT): gibt es W in F_q^4 mit |W cap K| = 1 + |P cap K| fuer jede Nebenklasse K
jeder Ebene U_st (Normkurve) und W cap P = leer?

Aufruf: phantom.py q P [--solver cadical195] [--zeit 3600] [--enc seqcounter] [--r 4]
  --r: Korang (Punkte in F_q^r, Normkurve (1,t,...,t^{r-1})); Standard 4.
  P: kommagetrennte Punktindizes, oder 'bahn:i' (delta = 2, P = {0, u_i}, u_i Vertreter der i-ten
     G0-Bahn ausserhalb B2, siehe sym.py), oder 'zufall:delta:saat' (wie pick_P aus lemma_z_st).
Ausgabe: UNSAT / SAT (Zeuge wird ohne Loeser geprueft und abgelegt).  Zeitgrenze nur von aussen
(timeout T python3 phantom.py ...; Exit 124 = offen): CaDiCaL 1.9.5 in python-sat ignoriert interrupt()."""
import sys, time, argparse, random, threading
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
import geom, sym

ENC = {'seqcounter': EncType.seqcounter, 'totalizer': EncType.totalizer,
       'sortnetwrk': EncType.sortnetwrk, 'cardnetwrk': EncType.cardnetwrk,
       'kmtotalizer': EncType.kmtotalizer, 'mtotalizer': EncType.mtotalizer}


def resolve_P(G, spec):
    q = G['q']; N = len(G['pts'])
    if spec.startswith('bahn:'):
        assert G['r'] == 4
        i = int(spec.split(':')[1])
        B2 = sym.in_B2(G)
        reps, _ = sym.orbits(N, sym.generators(G), [w for w in range(N) if not B2[w]])
        return [0, reps[i][0]]
    if spec.startswith('zufall:'):
        _, d, seed = spec.split(':'); d, seed = int(d), int(seed)
        rnd = random.Random(seed); P = [0]
        while len(P) < d:
            w = rnd.randrange(N)
            if all(all(cs[w] != cs[p] for cs in G['coset']) for p in P): P.append(w)
        return P
    return [int(z) for z in spec.split(',')]


def build(G, P, enc):
    q = G['q']; N = len(G['pts']); nc = G['ncos']
    pool = IDPool(start_from=N + 1)
    clauses = [[-(p + 1)] for p in set(P)]
    for cs in G['coset']:
        cl = [[] for _ in range(nc)]
        for w in range(N): cl[cs[w]].append(w + 1)
        pc = [0] * nc
        for p in P: pc[cs[p]] += 1
        for K in range(nc):
            lits = [l for l in cl[K] if (l - 1) not in P]
            e = CardEnc.equals(lits=lits, bound=1 + pc[K], vpool=pool, encoding=ENC[enc])
            clauses.extend(e.clauses)
    return clauses


def verify(G, W, P):
    assert not set(W) & set(P)
    for cs in G['coset']:
        cnt = [0] * G['ncos']
        for w in W: cnt[cs[w]] += 1
        for p in P: cnt[cs[p]] -= 1
        assert all(c == 1 for c in cnt)
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument('q', type=int); ap.add_argument('P')
    ap.add_argument('--solver', default='cadical195'); ap.add_argument('--zeit', type=float, default=None)  # ohne Wirkung; Zeitgrenze von aussen (timeout)
    ap.add_argument('--enc', default='seqcounter'); ap.add_argument('--r', type=int, default=4)
    a = ap.parse_args()
    G = geom.setup(a.q, a.r); N = len(G['pts'])
    P = resolve_P(G, a.P)
    cl = build(G, P, a.enc)
    t0 = time.time()
    with Solver(name=a.solver, bootstrap_with=cl) as s:
        r = s.solve()
        dt = time.time() - t0
        tag = f"q={a.q} r={a.r} delta={len(P)} P={P} solver={a.solver} enc={a.enc}"
        if r is True:
            W = [v - 1 for v in s.get_model() if 0 < v <= N]
            verify(G, W, P)
            Mw, _ = geom.w_matching(G, W)
            fn = f"phantom_q{a.q}_r{a.r}_P{'-'.join(map(str, P))}.txt"
            open(fn, 'w').write(' '.join(map(str, W)) + '\n')
            print(f"{tag}: REINES PHANTOM |W|={len(W)} M_W={Mw} -> {fn} [{dt:.0f}s]")
        elif r is False:
            print(f"{tag}: UNSAT [{dt:.0f}s]")
        else:
            print(f"{tag}: offen nach {dt:.0f}s")
