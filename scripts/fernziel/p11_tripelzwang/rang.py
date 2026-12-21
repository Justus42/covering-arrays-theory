#!/usr/bin/env python3
"""Rangzwang: Schranke rang_p(N_k) <= (p^2 + k) / 2 fuer k-Netze der Ordnung p.

Teil 1: Tabelle fuer p = 7, 11, 13: frei k(p-1)+1, Schranke, erzwungene Relationen,
        desarguesscher Rang kp - C(k,2), Moorhouse-Untergrenze ohne zyklisches Tripel.
Teil 2: Schranke an echten Netzen: AG(2, p) fuer p = 7, 11; das 6-Netz aus Fable Satz 5
        (p = 11, [A, B] = [2, 6], C = {7, 8}); Zweierschnitte des Fuenfeck-Codes und
        seiner Erweiterung.
Teil 3: Paarfunktionen auf einem OA der Staerke 4: Rang ueber F_p hoechstens
        (p^4 + C(n,2)) / 2; Probe am OA(81; 4, 5, 3) (Pruefsumme null).
"""
import itertools
from math import comb

import fuenfeck as F


def bound(p, k):
    return (p * p + k - (1 if k % p == 1 else 0)) // 2


def teil1():
    print("== Teil 1: Rangschranke und erzwungene Relationen ==")
    print("p | k | frei | Schranke | erzwungen | desarguessch | Moorhouse ohne zykl. Tripel | Luft")
    for p in (7, 11, 13):
        for k in range(3, p + 2):
            free = k * (p - 1) + 1
            b = bound(p, k)
            des = k * p - comb(k, 2)
            moor = des + 1
            print(f"{p} | {k} | {free} | {b} | {max(0, free - b)} | {des} | {moor} | {b - moor}")


def ag_net(p, k):
    """k Klassen von AG(2, p): x, y, y + m x fuer m = 1..k-2."""
    words = []
    for x in range(p):
        for y in range(p):
            w = [x, y] + [(y + m * x) % p for m in range(1, k - 1)]
            words.append(tuple(w[:k]))
    return words


def fable_net(p=11, A=2, B=6, extra=(7, 8)):
    sq = F.squares(p)
    th = [0] + [(A if x in sq else B) * x % p for x in range(1, p)]
    words = []
    for x in range(p):
        for y in range(p):
            words.append((x, y, (y - x) % p, (y - th[x]) % p) + tuple((y - c * x) % p for c in extra))
    return words


def check(name, words, p, k):
    r = F.net_rank(words, list(range(k)), p)
    b = bound(p, k)
    print(f"  {name}: k = {k}, Rang = {r}, Schranke = {b}, frei = {k * (p - 1) + 1} "
          f"-> {'OK' if r <= b else 'VERLETZT'}")
    return r


def teil2():
    print("== Teil 2: Schranke an Netzen ==")
    for p in (7, 11):
        for k in range(3, p + 2):
            r = check(f"AG(2,{p})", ag_net(p, k), p, k)
            assert r == k * p - comb(k, 2)
    words = fable_net()
    for k in (4, 5, 6):
        check("Fable Satz 5, p = 11", [w[:k] for w in words], 11, k)
    code = F.fuenfeck(11)
    sec = [tuple(c[1:]) for c in code if c[0] == 0]
    check("Fuenfeck-Code, Schnitt c_0 = 0", sec, 11, 4)
    z = F.order5(11)
    zi = pow(z, 9, 11)
    plus = []
    for c in code:
        A = sum(pow(z, i, 11) * c[i] for i in range(5)) % 11
        B = sum(pow(zi, i, 11) * c[i] for i in range(5)) % 11
        plus.append(c + ((A + B) % 11,))
    check("Fuenfeck-plus, Schnitt c_0 = 0", [tuple(c[1:]) for c in plus if c[0] == 0], 11, 5)
    check("Fuenfeck-plus, Schnitt c_5 = 0", [tuple(c[:5]) for c in plus if c[5] == 0], 11, 5)


def teil3():
    print("== Teil 3: Paarfunktionen bei Staerke 4 ==")
    print("p | n | Q-Rang 1+n(p-1)+C(n,2)(p-1)^2 | Schranke (p^4+C(n,2))/2 | erzwungene Relationen")
    for p in (3, 5, 7, 11, 13):
        for n in (p + 1, p + 2):
            q = 1 + n * (p - 1) + comb(n, 2) * (p - 1) ** 2
            b = (p ** 4 + comb(n, 2)) // 2
            print(f"{p} | {n} | {q} | {b} | {max(0, q - b)}")
    p, n = 3, 5
    code = [c + ((-sum(c)) % p,) for c in itertools.product(range(p), repeat=4)]
    rows = []
    for i, j in itertools.combinations(range(n), 2):
        for a in range(p):
            for b in range(p):
                rows.append([1 if (c[i] == a and c[j] == b) else 0 for c in code])
    r = F.rank_mod(rows, p)
    print(f"  Probe OA(81; 4, 5, 3): Rang der Paarfunktionen ueber F_3 = {r}, "
          f"Schranke = {(81 + 10) // 2}, Q-Rang = 51 -> {'OK' if r <= 45 else 'VERLETZT'}")


if __name__ == "__main__":
    teil1()
    teil2()
    teil3()
