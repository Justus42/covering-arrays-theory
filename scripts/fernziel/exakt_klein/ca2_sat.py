#!/usr/bin/env python3
"""EXAKT-KLEIN Teil B: SAT-Kodierung "gibt es CA(N; 2, k, v)?" mit Symmetriebrechung.

Variablen x[r][c][s] (Zeile r, Spalte c, Symbol s), genau eins je Zelle; Abdeckung je
Spaltenpaar und Symbolpaar ueber Hilfsvariablen z (z -> beide Eintraege).

Symmetriebrechung (Herleitung als kanonisches Verfahren, Reihenfolge 1-4):
  1. Spaltenpermutation: Jede Spalte hat einen Haeufigkeitsvektor (absteigend sortiert).
     Spalte 0 traegt einen lex-groessten Vektor, Spalten 1..k-1 sind lex nicht steigend
     (Spalte c+1 <=lex Spalte c fuer c >= 1; Spalte c <=lex Spalte 0 fuer alle c).
  2. Symbole von Spalte 0: Haeufigkeiten nicht steigend (n0 >= n1 >= n2 >= n3).
  3. Symbole von Spalte c >= 1: nach dem Schluessel
        (Gesamthaeufigkeit, Anzahl im Block Spalte0=0, Block 1, ..., Block v-2)
     lex nicht steigend. Der Schluessel haengt nur von der Zeilenmultimenge und den schon
     festgelegten Bezeichnungen von Spalte 0 ab, nicht von der Zeilenreihenfolge.
  4. Zeilenpermutation: Zeilen lexikographisch nicht fallend (als Wertefolge c = 0..k-1).
     Mit 2. folgt: Spalte 0 = 0^n0 1^n1 ... (Einheitsklauseln je Fall).
  Jedes CA laesst sich durch 1-4 (in dieser Reihenfolge angewandt) in eine Form bringen, die
  alle Bedingungen erfuellt: 1 haengt nur an Spaltenvektoren (invariant unter 2-4), 2 und 3 nur
  an Zeilenmultimengen (invariant unter 4), und 4 aendert keine Haeufigkeit.

Fallaufteilung: Fall = (Vektor V0 von Spalte 0, Vektor V1 von Spalte 1) mit V1 <=lex V0;
Spalte 0 per Einheitsklauseln, V1 per Zaehler-Einheitsklauseln. Die Vereinigung aller Faelle
deckt jede kanonische Form ab.
"""
from __future__ import annotations

import argparse
import itertools
import sys


class CNF:
    def __init__(self) -> None:
        self.n = 0
        self.cl: list[list[int]] = []

    def var(self) -> int:
        self.n += 1
        return self.n

    def add(self, c: list[int]) -> None:
        self.cl.append(c)

    def write(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(f"p cnf {self.n} {len(self.cl)}\n")
            for c in self.cl:
                fh.write(" ".join(map(str, c)) + " 0\n")


def counter(f: CNF, xs: list[int], K: int) -> list[int]:
    """Sequenzieller Zaehler mit voller Aequivalenz: out[j] <-> (sum xs >= j), j = 1..K.
    out[0] ist None (immer wahr)."""
    T = f.var()
    f.add([T])
    F = f.var()
    f.add([-F])
    prev = [T] + [F] * K  # prev[j] <-> count of first 0 vars >= j
    for x in xs:
        cur = [T]
        for j in range(1, K + 1):
            if prev[j] == F and prev[j - 1] == F:
                cur.append(F)
                continue
            s = f.var()
            # s <-> prev[j] or (prev[j-1] and x)
            f.add([-prev[j], s])
            f.add([-prev[j - 1], -x, s])
            f.add([-s, prev[j], prev[j - 1]])
            f.add([-s, prev[j], x])
            cur.append(s)
        prev = cur
    return prev  # index j: count >= j


def ge_unary(f: CNF, a: list[int], b: list[int], cond: list[int]) -> None:
    """cond -> (a >= b) fuer Unaerdarstellungen gleicher Laenge (Index j: >= j)."""
    for j in range(1, len(a)):
        f.add([-c for c in cond] + [-b[j], a[j]])


def eq_unary_var(f: CNF, a: list[int], b: list[int]) -> int:
    """Hilfsvariable e mit e <-> (a == b)."""
    e = f.var()
    ds = []
    for j in range(1, len(a)):
        d = f.var()  # d <-> (a[j] == b[j])
        f.add([-d, -a[j], b[j]])
        f.add([-d, a[j], -b[j]])
        f.add([d, a[j], b[j]])
        f.add([d, -a[j], -b[j]])
        ds.append(d)
        f.add([-e, d])
    f.add([e] + [-d for d in ds])
    return e


def lex_ge(f: CNF, A: list[list[int]], B: list[list[int]], cond: list[int]) -> None:
    """cond -> A >=lex B, A und B Listen von Unaerzahlen."""
    pref: list[int] = []
    for i in range(len(A)):
        ge_unary(f, A[i], B[i], cond + pref)
        if i + 1 < len(A):
            pref = pref + [eq_unary_var(f, A[i], B[i])]


def partitions(N: int, v: int, lo: int) -> list[tuple[int, ...]]:
    """Absteigend sortierte Vektoren der Laenge v, Summe N, Teile >= lo."""
    out = []

    def rec(rem: int, k: int, mx: int, pre: tuple[int, ...]) -> None:
        if k == 0:
            if rem == 0:
                out.append(pre)
            return
        for a in range(min(mx, rem - lo * (k - 1)), lo - 1, -1):
            rec(rem - a, k - 1, a, pre + (a,))

    rec(N, v, N, ())
    return out


def atmost_seq(f: CNF, xs: list[int], K: int) -> None:
    """sum xs <= K (sequenzieller Zaehler, nur eine Richtung)."""
    if K >= len(xs):
        return
    if K == 0:
        for x in xs:
            f.add([-x])
        return
    s = [[f.var() for _ in range(K)] for _ in xs]
    for i, x in enumerate(xs):
        f.add([-x, s[i][0]])
        if i > 0:
            for j in range(K):
                f.add([-s[i - 1][j], s[i][j]])
            for j in range(1, K):
                f.add([-x, -s[i - 1][j - 1], s[i][j]])
            f.add([-x, -s[i - 1][K - 1]])


def build(N: int, k: int, v: int, V0: tuple[int, ...] | None, V1: tuple[int, ...] | None,
          implied: bool = False):
    f = CNF()
    x = [[[f.var() for _ in range(v)] for _ in range(k)] for _ in range(N)]
    for r in range(N):
        for c in range(k):
            f.add(x[r][c][:])
            for a, b in itertools.combinations(range(v), 2):
                f.add([-x[r][c][a], -x[r][c][b]])
    # Abdeckung
    for c1, c2 in itertools.combinations(range(k), 2):
        for a in range(v):
            for b in range(v):
                zs = []
                for r in range(N):
                    z = f.var()
                    f.add([-z, x[r][c1][a]])
                    f.add([-z, x[r][c2][b]])
                    zs.append(z)
                f.add(zs)
    K = N - v * (v - 1) + 1  # groesste moegliche Haeufigkeit N - v(v-1) plus 1 als Reserve
    K = min(K, N)
    # Gesamthaeufigkeiten (unaer) je Spalte und Symbol
    tot = [[counter(f, [x[r][c][s] for r in range(N)], K) for s in range(v)] for c in range(k)]
    for c in range(k):
        for s in range(v):
            f.add([tot[c][s][v]])  # Haeufigkeit >= v (impliziert)
    # 2. Spalte 0: Haeufigkeiten nicht steigend
    for s in range(v - 1):
        ge_unary(f, tot[0][s], tot[0][s + 1], [])
    # Spalte 0 Bloecke: Zeilen mit Spalte 0 = b. Nach 4. sind das zusammenhaengende Bloecke,
    # bei festem V0 also bekannte Zeilenmengen.
    if V0 is not None:
        assert sum(V0) == N and len(V0) == v
        r = 0
        blocks = []
        for b, n in enumerate(V0):
            blocks.append(list(range(r, r + n)))
            for rr in range(r, r + n):
                f.add([x[rr][0][b]])
            r += n
        for s in range(v):
            for j in range(1, K + 1):
                f.add([tot[0][s][j]] if j <= V0[s] else [-tot[0][s][j]])
        if implied:
            # Implizierte Klauseln (v2): Im Block der Groesse n von Spalte 0 muss jede andere
            # Spalte alle v Symbole zeigen, also jedes Symbol hoechstens n - (v - 1) mal.
            for bl in blocks:
                for c in range(1, k):
                    for s in range(v):
                        atmost_seq(f, [x[rr][c][s] for rr in bl], len(bl) - (v - 1))
        # 3. Spalten c >= 1: Schluessel (Gesamt, Block 0, ..., Block v-2) lex nicht steigend
        for c in range(1, k):
            keys = []
            for s in range(v):
                key = [tot[c][s]]
                for b in range(v - 1):
                    bl = blocks[b]
                    key.append(counter(f, [x[rr][c][s] for rr in bl], len(bl)) + [])
                keys.append(key)
            for s in range(v - 1):
                # Bloeckzaehler haben unterschiedliche Laengen je Block, aber gleiche je Symbol
                lex_ge(f, keys[s], keys[s + 1], [])
    else:
        for c in range(1, k):
            for s in range(v - 1):
                ge_unary(f, tot[c][s], tot[c][s + 1], [])
    # 1. Spaltenvektoren: Spalte c <=lex Spalte 0, Spalte c+1 <=lex Spalte c (c >= 1)
    for c in range(1, k):
        lex_ge(f, tot[0], tot[c], [])
    for c in range(1, k - 1):
        lex_ge(f, tot[c], tot[c + 1], [])
    if V1 is not None:
        for s in range(v):
            for j in range(1, K + 1):
                f.add([tot[1][s][j]] if j <= V1[s] else [-tot[1][s][j]])
    # 4. Zeilen lex nicht fallend
    for r in range(N - 1):
        e = None  # Praefix gleich (None = wahr)
        for c in range(k):
            cond = [] if e is None else [-e]
            for a in range(v):
                for b in range(a):
                    f.add(cond + [-x[r][c][a], -x[r + 1][c][b]])
            if c + 1 < k:
                e2 = f.var()
                for a in range(v):
                    f.add(cond + [-x[r][c][a], -x[r + 1][c][a], e2])
                # e2 -> Praefix gleich (nur fuer Strenge der Hilfsvariable)
                if e is not None:
                    f.add([-e2, e])
                for a in range(v):
                    f.add([-e2, -x[r][c][a], x[r + 1][c][a]])
                e = e2
    return f, x


def decode(model: set[int], x, N: int, k: int, v: int) -> list[list[int]]:
    A = []
    for r in range(N):
        row = []
        for c in range(k):
            vals = [s for s in range(v) if x[r][c][s] in model]
            assert len(vals) == 1
            row.append(vals[0])
        A.append(row)
    return A


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("N", type=int)
    ap.add_argument("k", type=int)
    ap.add_argument("v", type=int)
    ap.add_argument("--v0", default=None, help="Vektor Spalte 0, z. B. 6,5,5,5")
    ap.add_argument("--v1", default=None, help="Vektor Spalte 1")
    ap.add_argument("--cnf", required=True)
    ap.add_argument("--list-cases", action="store_true")
    ap.add_argument("--implied", action="store_true", help="v2: implizierte Blockklauseln")
    a = ap.parse_args()
    if a.list_cases:
        P = partitions(a.N, a.v, a.v)
        for V0 in P:
            for V1 in P:
                if V1 <= V0:
                    print(",".join(map(str, V0)), ",".join(map(str, V1)))
        return
    V0 = tuple(int(t) for t in a.v0.split(",")) if a.v0 else None
    V1 = tuple(int(t) for t in a.v1.split(",")) if a.v1 else None
    f, _ = build(a.N, a.k, a.v, V0, V1, implied=a.implied)
    f.write(a.cnf)
    print(f"vars={f.n} clauses={len(f.cl)}", file=sys.stderr)


if __name__ == "__main__":
    main()
