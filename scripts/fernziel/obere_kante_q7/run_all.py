#!/usr/bin/env python3
"""Alle schnellen Rechnungen des Berichts R4_OBERE_KANTE_Q7_OPUS.md in einem Lauf.
Ausgabe: output.txt (deterministisch bis auf die Zeitangaben, die hier fehlen).
Die langen Kissat-Laeufe und die DRAT-Pruefungen stehen in laeufe.txt.

Aufruf: python3 run_all.py > output.txt   (Arbeitsverzeichnis: dieses Verzeichnis)
"""
import hashlib
import io
import os
import random
import re
import sys
import tempfile
from contextlib import redirect_stdout
from itertools import combinations, product

import check
import controls
import encode
import vlinear

QUIET = lambda *a: None
V = (0, 1, 2, 3, 4, 5)
U = (1, 2, 3, 5)


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def only(fam, *args, **kw):
    """Enc nur mit den Schale-5-Traegern aus fam."""
    orig = encode.Enc._container

    def cont(self, K):
        if K in fam:
            orig(self, K)
    encode.Enc._container = cont
    try:
        return encode.Enc(*args, **kw)
    finally:
        encode.Enc._container = orig


def rs9():
    return [w + (0,) for w in controls.rs_code()]


def teil_kontrollen():
    print("== Teil 1: Positivkontrollen (controls.py) ==")
    controls.main()


def teil_q5(tmp):
    print("\n== Teil 2: q = 5, Radius 1 ==")
    for rule in (True, False):
        p = os.path.join(tmp, f"q5_{rule}.cnf")
        E = encode.Enc(5, 7, 3, 1, rule=rule, cnf_out=p + '.body', log=QUIET)
        E.cnf.close()
        with open(p, 'w') as f:
            f.write(f"p cnf {E.top} {E.ncl}\n" + open(p + '.body').read())
        r = E.sol.solve()
        print(f"  Lemma T {'an ' if rule else 'aus'}: {'SAT' if r else 'UNSAT'}, {E.top} Var., {E.ncl} Kl., "
              f"CNF sha256 {sha(p)}")


def teil_vlinear(tmp):
    print("\n== Teil 3: q = 7, Radius 1, V = {0..5} linear (vlinear.py) ==")
    cnf = os.path.join(tmp, 'vlin.cnf')
    wit = os.path.join(tmp, 'vlin_n8.txt')
    buf = io.StringIO()
    with redirect_stdout(buf):
        vlinear.main(cnf, wit)
    for line in buf.getvalue().splitlines():
        if not line.startswith('  eager'):
            line = re.sub(r', [0-9.]+ s\)', ')', line)
            print('  ' + re.sub(r' \([0-9.]+ s\)', '', line))
    print(f"  CNF n=9 sha256 {sha(cnf)}")
    print("  Pruefung des n=8-Zeugen mit check.py:")
    with redirect_stdout(buf := io.StringIO()):
        rc = check.main(wit)
    for line in buf.getvalue().splitlines()[1:]:
        print('  ' + line)


def teil_ablation():
    print("\n== Teil 4: Welche Klauseln braucht der Widerspruch (V linear)? ==")
    fam9 = set(combinations(range(9), 5))
    for mode in ('s4', 's3', 's3+s4', 's4+LemmaT'):
        orig = encode.Enc._shell5_distance
        S5full = orig

        def patched(self, mode=mode):
            n = self.n
            S5 = [K for K in self.cont if len(K) == 5]
            if 's4' in mode:
                for p, p2 in combinations(range(n), 2):
                    rest = [x for x in range(n) if x not in (p, p2)]
                    for U2 in combinations(rest, 2):
                        UU = set((p, p2) + U2)
                        Ss = [S for S in S5 if UU <= set(S)]
                        for s in self.SYM:
                            for s2 in self.SYM:
                                self.amo([self.pair5(S, p, s, p2, s2) for S in Ss])
            if 's3' in mode:
                for Q in combinations(range(n), 3):
                    Ss = [S for S in S5 if set(Q) <= set(S)]
                    prs = [(S, T) for S, T in combinations(Ss, 2) if len(set(S) & set(T)) == 3]
                    q1, q2, q3 = Q
                    for v in product(self.SYM, repeat=3):
                        for S, T in prs:
                            self.add([-self.pair5(S, q1, v[0], q2, v[1]), -self.pair5(S, q1, v[0], q3, v[2]),
                                      -self.pair5(T, q1, v[0], q2, v[1]), -self.pair5(T, q1, v[0], q3, v[2])])
        encode.Enc._shell5_distance = patched
        try:
            E = encode.Enc(7, 9, 5, 1, rule='LemmaT' in mode, symbreak=False, log=QUIET)
        finally:
            encode.Enc._shell5_distance = orig
        for l in vlinear.v_units(E, rs9(), V):
            E.add([l])
        r = E.sol.solve()
        print(f"  nur {mode:10s}: {'SAT' if r else 'UNSAT'}")


def teil_muster():
    print("\n== Teil 5: Traeger durch U = {1,2,3,5} ausserhalb von V (V linear) ==")
    def mk(outs):
        fam = set(combinations(V, 5)) | {tuple(sorted(U + (y,))) for y in outs}
        E = only(fam, 7, 9, 5, 1, rule=False, symbreak=False, log=QUIET)
        for l in vlinear.v_units(E, rs9(), V):
            E.add([l])
        return E
    E = mk((6,))
    K = tuple(sorted(U + (6,)))
    c = E.cont[K]
    pats = []
    while E.sol.solve():
        m = set(l for l in E.sol.get_model() if l > 0)
        pat = []
        for r in c['rows']:
            w = {K[0]: r[0]}
            for p in U[1:]:
                w[p] = [s for s in E.SYM if c['X'][(r, p, s)] in m][0]
            pat.append(tuple(w[p] for p in U))
        pats.append(frozenset(pat))
        E.add([-c['X'][(r, p, dict(zip(U, pat[i]))[p])] for i, r in enumerate(c['rows']) for p in U[1:]])
    print(f"  zulaessige Muster eines Traegers U+y auf U: {len(pats)}")
    adj = {i: set() for i in range(len(pats))}
    for i, j in combinations(range(len(pats)), 2):
        if all(sum(a[k] == b[k] for k in range(4)) <= 1 for a in pats[i] for b in pats[j]):
            adj[i].add(j)
            adj[j].add(i)
    col, bip = {}, True
    for s0 in adj:
        if s0 in col:
            continue
        col[s0] = 0
        st = [s0]
        while st:
            u = st.pop()
            for w in adj[u]:
                if w not in col:
                    col[w] = 1 - col[u]
                    st.append(w)
                elif col[w] == col[u]:
                    bip = False
    tri = sum(1 for i, j, k in combinations(range(len(pats)), 3)
              if j in adj[i] and k in adj[i] and k in adj[j])
    print(f"  Vertraeglichkeitsgraph: {sum(len(v) for v in adj.values()) // 2} Kanten, {tri} Dreiecke, "
          f"bipartit: {bip}, isolierte Muster: {sum(1 for v in adj.values() if not v)}")
    for outs in ((6, 7), (6, 7, 8)):
        print(f"  V linear + Traeger U+y fuer y in {outs}: {'SAT' if mk(outs).sol.solve() else 'UNSAT'}")
    fam = set(combinations(V, 5)) | {tuple(sorted(U + (y,))) for y in (6, 7, 8)}
    E = only(fam, 7, 9, 5, 1, rule=False, log=QUIET)
    print(f"  dieselben 9 Traeger, V frei (nicht linear festgelegt): {'SAT' if E.sol.solve() else 'UNSAT'}")


def teil_stichprobe(N=12, seed=1):
    print(f"\n== Teil 6: {N} zufaellige V-Strukturen (Radius-1-Daten von (6,7^2,5)), Fortsetzung auf n = 9 ==")
    rnd = random.Random(seed)
    res = {}
    for it in range(N):
        Ev = encode.Enc(7, 6, 2, 1, rule=False, symbreak=False, log=QUIET)
        lits = list(range(2, Ev.top + 1))
        rnd.shuffle(lits)
        Ev.sol.set_phases([l if rnd.random() < 0.15 else -l for l in lits])
        assert Ev.sol.solve()
        cws, _ = Ev.decode(Ev.sol.get_model())
        Ev2 = encode.Enc(7, 6, 2, 2, rule=False, symbreak=False, log=QUIET)
        oa = Ev2.sol.solve(assumptions=vlinear.v_units(Ev2, cws, range(6)))
        E = encode.Enc(7, 9, 5, 1, rule=False, symbreak=False, log=QUIET)
        E.sol.conf_budget(200000)
        r = E.sol.solve_limited(assumptions=vlinear.v_units(E, [w + (0, 0, 0) for w in cws], V))
        key = ('zu OA(49) ergaenzbar' if oa else 'nicht zu OA(49) ergaenzbar',
               {True: 'SAT', False: 'UNSAT', None: 'offen'}[r])
        res[key] = res.get(key, 0) + 1
    for k, v in sorted(res.items()):
        print(f"  {k[0]}, Fortsetzung {k[1]}: {v}")


def teil_stufe0():
    print("\n== Teil 7: Stufe 0 (ein Spaltenpaar allein, 35 Permutationen, Lemma F + Lemma T) ==")
    from pysat.solvers import Solver
    from pysat.card import CardEnc, EncType
    q, m = 7, 6
    Ts = list(combinations(range(q), 3))
    top = [0]

    def new():
        top[0] += 1
        return top[0]
    y = {(T, a, b): new() for T in Ts for a in range(m) for b in range(m)}
    S = Solver(name='cadical195')
    for T in Ts:
        for a in range(m):
            S.add_clause([y[T, a, b] for b in range(m)])
            S.add_clause([y[T, b, a] for b in range(m)])
            for b, b2 in combinations(range(m), 2):
                S.add_clause([-y[T, a, b], -y[T, a, b2]])
                S.add_clause([-y[T, b, a], -y[T, b2, a]])
    for a in range(m):
        for b in range(m):
            for T, T2 in combinations(Ts, 2):
                if len(set(T) & set(T2)) >= 2:
                    S.add_clause([-y[T, a, b], -y[T2, a, b]])
            for p in range(q):
                enc = CardEnc.atleast([y[T, a, b] for T in Ts if p in T], 2, top_id=top[0],
                                      encoding=EncType.seqcounter)
                top[0] = max(top[0], enc.nv)
                for cl in enc.clauses:
                    S.add_clause(cl)
    for a in range(m):
        S.add_clause([y[Ts[0], a, a]])
    print(f"  {'SAT' if S.solve() else 'UNSAT'} (die Familien R_ab eines Paars allein sind realisierbar)")


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        teil_kontrollen()
        teil_q5(tmp)
        teil_vlinear(tmp)
        teil_ablation()
        teil_muster()
        teil_stichprobe()
        teil_stufe0()
