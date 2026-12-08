#!/usr/bin/env python3
"""Abnahmerechnung zu PR #247 (R3R4-RECHNUNG, Claude Code), 08.12.2026, Claude (Orchestrator). Eigener Code, unabhaengig von scripts/fernziel/r3r4/.

  G  SL(2,3), q = 7: S b S = G fuer alle b (Matrizen ueber F_3 und Multiplikationstafel aus q7_24_3.json);
     Farbklassen auf [7]^n: kleinste Klasse per Faltung (n = 5, 6, 7, 9); alle 24 Klassen bei n = 5 als CA der Staerke 3;
     Wortmodell bis k = 4 mit eigener Familienerzeugung
  S  M_k(3): eigene Familien, eigene Wert-Praezedenz, CaDiCaL (python-sat): (3,4,6) loesbar, (3,5,5) loesbar, (3,5,6), (3,6,6) unloesbar
  B  zwei abgelegte T aus B2: |A_T| nachgezaehlt, Klassengrenze K4
Aufruf: python3 scripts/fernziel/ideen/r3r4_abnahme_247.py <Verzeichnis mit q7_24_3.json, rang2_s3_n6.txt.T, rang2_s2_n8.txt.T>
"""
import importlib.util
import itertools
import json
import os
import sys

_spec = importlib.util.spec_from_file_location("zeugen", os.path.join(os.path.dirname(os.path.abspath(__file__)), "r3r4_zeugen.py"))
Z = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(Z)


def families(q, k):
    words = [w for j in range(k + 1) for w in itertools.product(range(1, q), repeat=j)]
    opts = [()] + [(a,) for a in range(1, q)]
    fams = set()
    for tot in range(k - 1):
        for la in range(tot + 1):
            for lb in range(tot - la + 1):
                for al in itertools.product(range(1, q), repeat=la):
                    for be in itertools.product(range(1, q), repeat=lb):
                        for ga in itertools.product(range(1, q), repeat=tot - la - lb):
                            fams.add(frozenset(al + x + be + y + ga for x in opts for y in opts))
    return words, fams


def part_G(d):
    print("## G  SL(2,3), q = 7, M = 24")
    mm = lambda A, B: ((A[0] * B[0] + A[1] * B[2]) % 3, (A[0] * B[1] + A[1] * B[3]) % 3, (A[2] * B[0] + A[3] * B[2]) % 3, (A[2] * B[1] + A[3] * B[3]) % 3)
    G = [m for m in itertools.product(range(3), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 3 == 1]
    S = [(1, 0, 0, 1), (0, 1, 2, 0), (0, 1, 2, 2), (0, 2, 1, 1), (1, 0, 1, 1), (1, 1, 1, 2), (2, 0, 2, 2)]
    assert len(G) == 24 and len(set(S)) == 7 and all(x in G for x in S)
    bad = sum(1 for b in G if len({mm(mm(x, b), y) for x in S for y in S}) != 24)
    print("Matrizen ueber F_3: |G| =", len(G), "| b mit S b S != G:", bad)
    J = json.load(open(os.path.join(d, "q7_24_3.json")))
    mult = J["mult"] if isinstance(J["mult"], list) else json.loads(J["mult"])
    SJ = [J["one"]] + list(J["S"])
    badj = sum(1 for b in range(24) if len({mult[mult[x][b]][y] for x in SJ for y in SJ}) != 24)
    print("Tafel aus q7_24_3.json: |S| =", len(SJ), "| b mit S b S != G:", badj)
    cnt = {(1, 0, 0, 1): 1}
    mins = {}
    for n in range(1, 10):
        new = {}
        for g, c in cnt.items():
            for x in S:
                h = mm(g, x)
                new[h] = new.get(h, 0) + c
        cnt = new
        if n in (5, 6, 7, 9):
            mins[n] = (min(cnt.values()), max(cnt.values()), 7**n // 24)
    print("kleinste / groesste Klasse / floor(7^n/24):", " | ".join("n=%d: %d / %d / %d" % ((n,) + v) for n, v in mins.items()), "| Bericht: 670, 4811, 34041, 1678940")
    classes = {}
    for b in itertools.product(range(7), repeat=5):
        g = (1, 0, 0, 1)
        for x in b:
            g = mm(g, S[x])
        classes.setdefault(g, []).append(b)
    ok = all(len({tuple(w[i] for i in I) for w in cl}) == 343 for cl in classes.values() for I in itertools.combinations(range(5), 3))
    print("n = 5: Klassen", len(classes), "| alle Klassen CA der Staerke 3:", "ja" if ok else "NEIN", "| kleinste", min(len(c) for c in classes.values()))
    words, fams = families(7, 4)
    col = {}
    for w in words:
        g = (1, 0, 0, 1)
        for x in w:
            g = mm(g, S[x])
        col[w] = g
    viol = sum(1 for f in fams if len({col[w] for w in f}) != 24)
    print("Wortmodell k = 4: Woerter", len(words), "Familien", len(fams), "| Familien ohne alle 24 Farben:", viol)


def part_S():
    print("\n## S  M_k(3) mit eigener Kodierung (Familien wie r3r4_polychrom.py, Wert-Praezedenz, CaDiCaL 1.5.3)")
    from pysat.solvers import Cadical153
    for q, k, M, expect in [(3, 4, 6, True), (3, 5, 5, True), (3, 5, 6, False), (3, 6, 6, False)]:
        words, fams = families(q, k)
        words.sort(key=lambda w: (len(w), w))
        idx = {w: i for i, w in enumerate(words)}
        var = lambda i, c: i * M + c + 1
        s = Cadical153()
        for i in range(len(words)):
            s.add_clause([var(i, c) for c in range(M)])
            for c in range(M):
                for e in range(c + 1, M):
                    s.add_clause([-var(i, c), -var(i, e)])
                if c > 0:
                    s.add_clause([-var(i, c)] + [var(j, c - 1) for j in range(i)])
        s.add_clause([var(0, 0)])
        for f in fams:
            for c in range(M):
                s.add_clause([var(idx[w], c) for w in f])
        s.conf_budget(5_000_000)
        res = s.solve_limited()
        s.delete()
        print("q=%d k=%d M=%d:" % (q, k, M), {True: "loesbar", False: "unloesbar", None: "offen"}[res], "| erwartet", "loesbar" if expect else "unloesbar",
              "|", "ok" if res == expect else "ABWEICHUNG")


def part_B(d):
    print("\n## B  abgelegte T aus B2 nachgezaehlt")
    for s, n, claim in [(3, 6, 466), (2, 8, 1809)]:
        D, q, t = n + 1, s + 1, n - 2
        nums = [int(x) for x in open(os.path.join(d, "rang2_s%d_n%d.txt.T" % (s, n))).read().split()]
        assert len(nums) == 2 * D * n
        res = {}
        for name in ("spaltenweise", "verschraenkt"):
            T = []
            for i in range(n):
                blk = nums[i * 2 * D:(i + 1) * 2 * D]
                T.append((tuple(blk[:D]), tuple(blk[D:])) if name == "spaltenweise" else (tuple(blk[0::2]), tuple(blk[1::2])))
            res[name] = Z.count_A(T, s, n, D)
        print("s=%d n=%d: Bericht %d | nachgezaehlt" % (s, n, claim), res, "| K4-Grenze q^t + 2(q-1)q^(t-2) =", q**t + 2 * (q - 1) * q ** (t - 2),
              "|", "ok" if claim in res.values() else "ABWEICHUNG")


if __name__ == "__main__":
    print("# r3r4_abnahme_247: Abnahmerechnung zu PR #247")
    part_G(sys.argv[1])
    part_B(sys.argv[1])
    part_S()
