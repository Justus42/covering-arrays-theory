#!/usr/bin/env python3
"""treiber.py -- Bueschel |T| an allen Punkten P der Ferngeraden einer Translationsebene (STAERKE5-BUESCHEL).

Aufruf:  python3 treiber.py <ptsuche> <name> [P ...]       (ohne P: alle q+1 Punkte)
Fuer jedes P: Koordinaten (koord.py) mit Tangente S0 im Ursprung und einer Gruppe G von q-1 Kollineationen
(x,y) -> (A x, B y), die P, S0 und eine dritte Komponente C* festlaesst und auf C* \\ 0 regulaer wirkt.
Jede Abbildung von G wird an allen Komponenten als Kollineation geprueft, ebenso: P, S0, C* fest, |G| = q-1,
Bahn eines Punktes von C* \\ 0 hat q-1 Elemente.  Dann wirkt G halbregulaer auf T (Lemma G im Bericht), und
|T| = (q-1) N mit N = #{f in T : f(x*) = y*}, (x*, y*) fester Punkt von C* \\ 0.  ptsuche rechnet N.
Ohne Gruppe (Halbkoerper): ptsuche rechnet |T| direkt.
"""
import os
import subprocess
import sys
import tempfile
import ebenen
import koord


def andre_daten(name):
    """(q0, F, R-Normen) fuer pg/Andre-Ebenen; R leer fuer pg."""
    J = {'pg25': [], 'pg49': [], 'pg9': [], 'pg13': [], 'hall9': [0], 'hall25': [0], 'nf25': [0, 2],
         'andre25': [0, 1], 'hall49': [0], 'nf49': [0, 2, 4], 'andre49a': [0, 1], 'andre49b': [0, 3],
         'andre49c': [0, 1, 2]}.get(name)
    if name in ('pg27', 'gandre27a', 'gandre27b'):
        # verallgemeinerte Andre-Ebenen der Ordnung 27: N(m) = m^13, R = {-1} (pg27: R leer), Exponent 3^k
        F = ebenen.GF(27)
        R = set() if name == 'pg27' else {F.neg[1]}
        return (3 ** (1 if name != 'gandre27b' else 2), F, R, 13)
    if J is None:
        return None
    Q = ebenen.QUASI[name]()[0]
    q0 = int(round(Q ** 0.5))
    F = ebenen.GF(Q)
    g = next(a for a in range(2, Q) if len({F.pw(a, e) for e in range(Q - 1)}) == Q - 1)
    w = F.pw(g, q0 + 1)
    R = {F.pw(w, j) for j in J}
    return q0, F, R, q0 + 1


def gruppe(name, P):
    """Liefert (j, mstern, Abbildungen [(A, B)]) oder None."""
    Q, add, mul = ebenen.QUASI[name]()
    ad = andre_daten(name)
    if ad is not None:
        q0, F, R, ne = ad                # q0: Exponent der Verdrehung, ne: Normexponent
        verdreht = lambda m: m not in (0, 'inf') and F.pw(m, ne) in R
        U = [m for m in range(1, Q) if not verdreht(m)]
        W = [m for m in range(1, Q) if verdreht(m)]
        if P != 'inf' and P != 0 and verdreht(P):
            e = q0                      # H: (x, y) -> (x a, y a^q0), fixiert alle verdrehten Komponenten
            j, ms = 0, 'inf'
        else:
            e = 1                       # G0: (x, y) -> (x a, y a), fixiert alle unverdrehten Komponenten
            j = 0 if P != 0 else 'inf'
            ms = next(m for m in (['inf'] + U) if m != P and m != j)
        abb = [([F.mul[x][a] for x in range(Q)], [F.mul[y][F.pw(a, e)] for y in range(Q)]) for a in range(1, Q)]
        return j, ms, abb
    if name in ('anf25', 'anf49'):
        p = 5 if name == 'anf25' else 7
        G = ebenen.ausnahme_fastkoerper(p)
        I = (1, 0, 0, 1)
        Gs = [I] + [M for M in G if M != I]            # Steigung m <-> Gs[m-1] (wie q_matrix)

        def app(M, x):
            x0, x1 = x % p, x // p
            return (M[0] * x0 + M[1] * x1) % p + p * ((M[2] * x0 + M[3] * x1) % p)

        def inv(M):
            return next(N for N in Gs if ebenen.matmul(M, N, p) == I)
        if P in ('inf', 0):
            j = 0 if P == 'inf' else 'inf'
            ms = 1
            abb = [([app(g, x) for x in range(Q)], [app(g, y) for y in range(Q)]) for g in Gs]
        else:
            M0 = Gs[P - 1]
            j, ms = 0, 'inf'
            abb = [([app(g, x) for x in range(Q)],
                    [app(ebenen.matmul(ebenen.matmul(M0, g, p), inv(M0), p), y) for y in range(Q)]) for g in Gs]
        return j, ms, abb
    return None


def pruefe_gruppe(name, P, j, ms, abb):
    Q, add, mul = ebenen.QUASI[name]()
    comps = {'inf': frozenset((0, y) for y in range(Q))}
    for m in range(Q):
        comps[m] = frozenset((x, mul[x][m]) for x in range(Q))
    inv = {v: k for k, v in comps.items()}
    assert len(abb) == Q - 1 and len({(tuple(A), tuple(B)) for A, B in abb}) == Q - 1
    for A, B in abb:
        for k, c in comps.items():
            bild = frozenset((A[x], B[y]) for x, y in c)
            assert bild in inv, 'keine Kollineation'
            if k in (P, j, ms):
                assert inv[bild] == k, 'Komponente nicht fest'
    pkt = next(v for v in comps[ms] if v != (0, 0))
    bahn = {(A[pkt[0]], B[pkt[1]]) for A, B in abb}
    assert len(bahn) == Q - 1
    return True


def main():
    ps, name = sys.argv[1], sys.argv[2]
    Q = ebenen.QUASI[name]()[0]
    Ps = [a if a == 'inf' else int(a) for a in sys.argv[3:]] or ['inf'] + list(range(Q))
    for P in Ps:
        gr = gruppe(name, P)
        with tempfile.TemporaryDirectory() as d:
            inst = os.path.join(d, 'inst.txt')
            if gr is None:
                j = 0 if P != 0 else 'inf'
                Q_, addS, addP, phis, keys = koord.koordinaten(name, P, j)
                koord_schreiben(inst, Q_, addS, addP, phis)
                out = subprocess.run([ps, inst, '1', '5000'], capture_output=True, text=True, check=True).stdout
                print('%s P=%s j=%s (ohne Gruppe)' % (name, P, j))
            else:
                j, ms, abb = gr
                pruefe_gruppe(name, P, j, ms, abb)
                Q_, addS, addP, phis, keys = koord.koordinaten(name, P, j)
                koord_schreiben(inst, Q_, addS, addP, phis)
                ys = phis[keys.index(ms)][1]
                out = subprocess.run([ps, inst, '1', '5000', '1', str(ys)], capture_output=True, text=True,
                                     check=True).stdout
                print('%s P=%s j=%s C*=%s (Gruppe der Ordnung %d geprueft: |T| = %d N)' % (name, P, j, ms, Q - 1, Q - 1))
            sys.stdout.write(out)
            sys.stdout.flush()


def koord_schreiben(pfad, Q, addS, addP, phis):
    with open(pfad, 'w') as f:
        f.write('%d\n' % Q)
        for T in (addS, addP, phis):
            for row in T:
                f.write(' '.join(map(str, row)) + '\n')


if __name__ == '__main__':
    main()
