#!/usr/bin/env python3
"""Nachtrag IDEEN-FERN (08.12.2026): kleinstes q mit S b S = G fuer alle b in der vollen affinen Gruppe AGL(1, s), exakt.

Fuer jedes s und q = ceil(sqrt(|G|)), ... wird gruppen_exakt.c aufgerufen (vollstaendige Tiefensuche, 1 in S), bis eine
Loesung existiert. Unterhalb von q_min ist die Suche vollstaendig (Nichtexistenz exakt); bei q_min wird die erste Loesung
in Python nachgeprueft. Laeuft ein Paar ins Zeitlimit, so sucht Bergsteigen eine Loesung bei q, q+1, ... (obere Schranke fuer q_min). Kontrolle: SL(2,3), q = 7 muss 28 Loesungen geben (gruppen_satz_check.txt, Teil 3).
Aufruf: python3 scripts/fernziel/fern/gruppen_exakt.py [sekunden je Paar, Standard 900] [s-Liste, Standard 3,4,5,7,8,9,11]
In der s-Liste steht "A5" fuer A_5 = PSL(2, 5) (Ordnung 60) statt einer affinen Gruppe.
"""
import math
import os
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gruppen_sonde import affine2, check_group, matgroup, metacyclic, table_from, verify  # noqa: E402


def agl9():
    """AGL(1, 9), F_9 = F_3[i], i^2 = -1; Elemente (c, a) mit x -> a x + c."""
    el9 = [(x, y) for x in range(3) for y in range(3)]
    add = lambda u, v: ((u[0] + v[0]) % 3, (u[1] + v[1]) % 3)
    mul = lambda u, v: ((u[0] * v[0] - u[1] * v[1]) % 3, (u[0] * v[1] + u[1] * v[0]) % 3)
    one, zero = (1, 0), (0, 0)
    el = [(zero, one)] + [(c, a) for a in el9 if a != zero for c in el9 if (c, a) != (zero, one)]
    return table_from(el, lambda x, y: (add(x[0], mul(x[1], y[0])), mul(x[1], y[1])))


def a5():
    """A_5 = PSL(2, 5): gerade Permutationen von 5 Punkten, Element 0 = Identitaet."""
    import itertools
    even = [p for p in itertools.permutations(range(5)) if sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5)) % 2 == 0]
    return table_from(even, lambda x, y: tuple(x[y[i]] for i in range(5)))


def agl(s):
    if s == "A5":
        return a5()
    if s in (4, 8, 16):
        return affine2({4: 2, 8: 3, 16: 4}[s], s - 1)
    if s == 9:
        return agl9()
    g = next(g for g in range(1, s) if len({pow(g, i, s) for i in range(s - 1)}) == s - 1)
    return metacyclic(s, s - 1, g)


def run(binary, T, q, limit, seconds):
    inp = "%d %d %d\n" % (len(T), q, limit) + "\n".join(" ".join(map(str, r)) for r in T) + "\n"
    t0 = time.time()
    try:
        out = subprocess.run([binary], input=inp, capture_output=True, text=True, timeout=seconds).stdout.strip()
    except subprocess.TimeoutExpired:
        return None, time.time() - t0
    return out, time.time() - t0


def climb(T, q, seed):
    import random
    m, rng = len(T), random.Random(seed)
    f = lambda S: sum(m - len({T[T[x][b]][y] for x in S for y in S}) for b in range(m))
    best = None
    for _ in range(40):
        S = [0] + rng.sample(range(1, m), q - 1)
        c = f(S)
        for _ in range(400):
            S2 = S[:]
            S2[rng.randrange(1, q)] = rng.choice([g for g in range(1, m) if g not in S])
            c2 = f(S2)
            if c2 <= c:
                S, c = S2, c2
            if c == 0:
                break
        best = c if best is None else min(best, c)
        if c == 0:
            assert verify(T, S)
            return sorted(S), 0
    return None, best


def main():
    seconds = int(sys.argv[1]) if len(sys.argv) > 1 else 900
    slist = [x if x == "A5" else int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [3, 4, 5, 7, 8, 9, 11]
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gruppen_exakt.c")
    binary = os.path.join(tempfile.gettempdir(), "gruppen_exakt_bin")
    subprocess.run(["gcc", "-O2", "-o", binary, src], check=True)
    T = matgroup(3, True)
    out, dt = run(binary, T, 7, 0, seconds)
    print("Kontrolle SL(2,3) |G|=24 q=7: %s | %.1f s (erwartet 28)" % (out, dt), flush=True)
    for s in slist:
        T = agl(s)
        check_group(T)
        m = len(T)
        name = "A_5" if s == "A5" else "AGL(1,%d)" % s
        s = 60 if s == "A5" else s  # nur fuer Seed und Spalte q-s (bei A_5 ohne Bedeutung)
        assert m == (60 if name == "A_5" else s * (s - 1))
        sq = [0] * m
        for h in range(m):
            sq[T[h][h]] += 1
        q = math.isqrt(m - 1) + 1
        while True:
            out, dt = run(binary, T, q, 1, seconds)
            head = "%s |G|=%d q=%d (q-s=%d, q(q+1)/2=%d, q^2-|G|=%d, rho(1)=%d)" % (name, m, q, q - s, q * (q + 1) // 2, q * q - m, sq[0])
            if out is None:
                print("%s: OFFEN nach %.0f s (Zeitlimit)" % (head, dt), flush=True)
                for q2 in range(q, q + 6):  # obere Schranke fuer q_min: Bergsteigen auf f = sum_b |G ohne S b S|
                    S, best = climb(T, q2, 1000 * s + q2)
                    print("%s |G|=%d q=%d Bergsteigen (40 Starts x 400 Zuege, Seed %d): bestes f=%d%s" % (
                        name, m, q2, 1000 * s + q2, best, " => Loesung %s, nachgeprueft; q_min <= %d" % (S, q2) if S else ""), flush=True)
                    if S:
                        break
                break
            if out.startswith("Loesungen=0"):
                print("%s: %s | %.1f s => keine Loesung (exakt)" % (head, out, dt), flush=True)
                q += 1
                continue
            S = [int(x) for x in out.split("erste=")[1].split(",")]
            assert len(S) == q and verify(T, S)
            print("%s: %s | %.1f s => Loesung, in Python nachgeprueft; q_min = %d" % (head, out, dt, q), flush=True)
            break


if __name__ == "__main__":
    main()
