"""Test der Wuerfelungleichung (Q): fuer geradeneinfache Mengen im Wuerfel [q]^3, die alle 3q Flaechen treffen,
    (q+2) X_C - 3q T_C <= (3/2)(q+1)(q+2) k_C ?
X_C = sum m_F(m_F-1), T_C = Aussenpunkte mit drei besetzten Achsen, k_C = |S| - q.
q = 2, 3: alle Mengen. Ergebnis: bei q = 3 verletzt (Gegenbeispiel in der Ausgabe).
"""
import sys
from itertools import product

sys.dont_write_bytecode = True


def measure(S, q):
    S = set(S)
    rows = [[0] * q for _ in range(3)]
    for p in S:
        for a in range(3):
            rows[a][p[a]] += 1
    if min(min(r) for r in rows) == 0:
        return None
    X = sum(m * (m - 1) for r in rows for m in r)
    line = [set(), set(), set()]
    for p in S:
        for a in range(3):
            line[a].add(p[:a] + p[a + 1:])
    T = sum(1 for w in product(range(q), repeat=3) if w not in S
            and all(w[:a] + w[a + 1:] in line[a] for a in range(3)))
    k = len(S) - q
    return 3 * (q + 1) * (q + 2) * k - 2 * (q + 2) * X + 6 * q * T, X, T, k   # Schlupf mal 2


def exhaustive(q):
    pts = list(product(range(q), repeat=3))
    used = [set(), set(), set()]
    cur, res = [], []

    def rec(i):
        if i == len(pts):
            r = measure(cur, q)
            if r is not None:
                res.append((r, tuple(cur)))
            return
        rec(i + 1)
        p = pts[i]
        keys = [p[:a] + p[a + 1:] for a in range(3)]
        if all(keys[a] not in used[a] for a in range(3)):
            for a in range(3):
                used[a].add(keys[a])
            cur.append(p)
            rec(i + 1)
            cur.pop()
            for a in range(3):
                used[a].remove(keys[a])

    rec(0)
    res.sort()
    (slack, X, T, k), S = res[0]
    neg = sum(1 for r, _ in res if r[0] < 0)
    print(f"q={q}: {len(res)} Mengen, kleinster Schlupf (mal 2) {slack}, verletzt {neg} mal, "
          f"Gleichheit {sum(1 for r, _ in res if r[0] == 0)} mal")
    print(f"  Minimierer: k={k} X={X} T={T} S={list(S)}")


if __name__ == "__main__":
    exhaustive(2)
    exhaustive(3)
