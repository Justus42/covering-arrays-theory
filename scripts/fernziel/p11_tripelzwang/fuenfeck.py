#!/usr/bin/env python3
"""Fuenfeck-Code: ein (5, p^3, 3)-MDS-Code ohne zyklisches Tripel (p = 1 mod 5).

C_p = { c in F_p^5 : sum c_i = 0, A*B = 0, A in {0} u Quadrate, B in {0} u Nichtquadrate },
A = sum z^i c_i, B = sum z^(-i) c_i, z von Ordnung 5 in F_p.

Geprueft wird ohne Rueckgriff auf die Herleitung:
  1. |C| = p^3, jede 3-Spalten-Projektion bijektiv (OA der Staerke 3, Index 1);
  2. alle 5*p*4 Tripel der Zweierschnitte: Gruppentest (Zeilenabbildungen bilden Gruppe)
     und Rang der 3-Netz-Inzidenzmatrix ueber F_p (3p-3 = zyklisch, 3p-2 sonst);
  3. Rang der 4-Netze (Zweierschnitte) ueber F_p;
  4. Kontrollen: linearer Code (alle Tripel zyklisch), Code C_theta (gemischt).
Aufruf: fuenfeck.py [p ...]   (ohne Argument: 11 31)
Mit Argument 'schreibe' werden fuer p = 11 die Dateien fuenfeck_11.txt und
fuenfeck_plus_11.txt (sechste Spalte A + B = Nebenklassenindex) erzeugt.
"""
import itertools
import sys


def order5(p):
    for z in range(2, p):
        if pow(z, 5, p) == 1:
            return z
    raise ValueError("p != 1 mod 5")


def squares(p):
    return {x * x % p for x in range(1, p)}


def fuenfeck(p):
    z = order5(p)
    zi = pow(z, p - 2, p)
    sq = squares(p)
    a = [pow(z, i, p) for i in range(5)]
    b = [pow(zi, i, p) for i in range(5)]
    code = []
    for c in itertools.product(range(p), repeat=4):
        c = c + ((-sum(c)) % p,)
        A = sum(x * y for x, y in zip(a, c)) % p
        B = sum(x * y for x, y in zip(b, c)) % p
        if A * B % p:
            continue
        if A and A not in sq:
            continue
        if B and B in sq:
            continue
        code.append(c)
    return code


def fuenfeck_plus(p):
    """Erweiterung um die Spalte A + B (Nebenklasse von U): ein (6, p^3, 4)-Code."""
    z = order5(p)
    zi = pow(z, p - 2, p)
    out = []
    for c in fuenfeck(p):
        A = sum(pow(z, i, p) * c[i] for i in range(5)) % p
        B = sum(pow(zi, i, p) * c[i] for i in range(5)) % p
        out.append(c + ((A + B) % p,))
    return out


def linear(p):
    """Kontrolle: [5,3]-MDS-Code mit Generatorpunkten 1, x, x^2 an 0..4."""
    return [tuple((u + v * x + w * x * x) % p for x in range(5))
            for u in range(p) for v in range(p) for w in range(p)]


def theta_code(p, A, B, beta):
    """Kontrolle: (x1, x2, x3, x1+x2+x3, x1+theta(x2)+beta*x3), theta = [A, B]."""
    sq = squares(p)
    th = [0] + [(A if x in sq else B) * x % p for x in range(1, p)]
    return [(x1, x2, x3, (x1 + x2 + x3) % p, (x1 + th[x2] + beta * x3) % p)
            for x1 in range(p) for x2 in range(p) for x3 in range(p)]


def is_oa3(code, p):
    n = len(code[0])
    if len(code) != p ** 3:
        return False
    for T in itertools.combinations(range(n), 3):
        if len({tuple(c[i] for i in T) for c in code}) != p ** 3:
            return False
    return True


def rank_mod(rows, p):
    """Rang ueber F_p; rows: Liste von Listen."""
    rows = [r[:] for r in rows]
    rank = 0
    ncol = len(rows[0])
    for col in range(ncol):
        piv = None
        for i in range(rank, len(rows)):
            if rows[i][col] % p:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][col], p - 2, p)
        rows[rank] = [x * inv % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def net_rank(words, cols, p):
    """Rang der Wort-Symbol-Inzidenzmatrix eines Netzes auf den Spalten cols."""
    rows = []
    for w in words:
        r = [0] * (len(cols) * p)
        for k, j in enumerate(cols):
            r[k * p + w[j]] = 1
        rows.append(r)
    # transponiert eliminieren ist billiger: p*len(cols) Zeilen
    tr = [list(x) for x in zip(*rows)]
    return rank_mod(tr, p)


def group_isotopic(words, cols, p):
    """3-Netz auf cols = (u, v, w): Quadrat (u, v) -> w gruppenisotop?"""
    u, v, w = cols
    L = [[None] * p for _ in range(p)]
    for c in words:
        L[c[u]][c[v]] = c[w]
    inv0 = [0] * p
    for y in range(p):
        inv0[L[0][y]] = y
    Q = {tuple(L[x][inv0[s]] for s in range(p)) for x in range(p)}
    for f in Q:
        for g in Q:
            if tuple(f[g[s]] for s in range(p)) not in Q:
                return False
    return True


def analyse(code, p, name, full=True):
    n = len(code[0])
    print(f"{name}: p = {p}, Woerter = {len(code)}, OA(3) = {is_oa3(code, p)}")
    cyc = tot = 0
    bad = 0
    ranks4 = {}
    for i in range(n):
        rest = [j for j in range(n) if j != i]
        for a in range(p):
            words = [c for c in code if c[i] == a]
            if full:
                r4 = net_rank(words, rest, p)
                ranks4[r4] = ranks4.get(r4, 0) + 1
            for T in itertools.combinations(rest, 3):
                tot += 1
                g = group_isotopic(words, T, p)
                if full:
                    r = net_rank(words, T, p)
                    if (r == 3 * p - 3) != g or r not in (3 * p - 3, 3 * p - 2):
                        bad += 1
                cyc += g
    print(f"  Tripel in Zweierschnitten: {tot}, zyklisch: {cyc}, "
          f"Widerspruch Gruppentest/Rang: {bad if full else 'nicht geprueft'}")
    if full:
        print(f"  Rang der 4-Netze (frei waere {4 * p - 3}): "
              + ", ".join(f"{r}: {m}x" for r, m in sorted(ranks4.items())))
    return cyc, tot


def main():
    args = sys.argv[1:]
    if args == ["schreibe"]:
        for name, code in (("fuenfeck_11.txt", fuenfeck(11)),
                           ("fuenfeck_plus_11.txt", fuenfeck_plus(11))):
            with open(name, "w") as f:
                for c in sorted(code):
                    f.write(" ".join(map(str, c)) + "\n")
            print(name, "geschrieben:", len(code), "Zeilen")
        return
    ps = [int(x) for x in args] or [11, 31]
    for p in ps:
        analyse(fuenfeck(p), p, "Fuenfeck-Code", full=(p <= 11))
    p = 11
    analyse(fuenfeck_plus(p), p, "Fuenfeck-plus (6 Spalten)", full=False)
    analyse(linear(p), p, "Kontrolle linear", full=True)
    analyse(theta_code(p, 2, 6, 7), p, "Kontrolle C_theta [2,6], beta = 7", full=True)


if __name__ == "__main__":
    main()
