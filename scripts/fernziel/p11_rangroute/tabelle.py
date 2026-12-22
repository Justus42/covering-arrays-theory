#!/usr/bin/env python3
"""Tabellen zum Bericht (reine Arithmetik, keine Netze).

1  Satz R, Satz R+ und erzwungene Relationen fuer p = 7, 11, 13.
2  Hypothetische nichtdesarguessche Ebene der Ordnung 11: Raenge der Teilnetze aus der Komplement-Identitaet
   d_k = d_{p+1-k} + (2k - p - 1) p / 2.
3  Kopplungslemma: ab wie vielen Zweierschnitten durch eine Gerade sind die Relationen abhaengig?
4  Gram-bestimmte Systeme im Code: Familien von a-Mengen mit paarweiser Vereinigung <= t; noetig fuer
   erzwungene Relationen ist |F| * p^a > p^t / 2 (grob) bzw. die genaue Sternrechnung.
"""
from math import comb
import netz as N


def teil1():
    print("== 1: Rangschranken ==")
    print("p | k | frei | R | R+ | erzwungen (R+) | Moorhouse zyklenfrei >= | Luft")
    for p in (7, 11, 13):
        for k in range(4, p + 1):
            free = k * (p - 1) + 1
            r, rp = N.bound_R(p, k), N.bound_Rplus(p, k)
            moor = k * p - comb(k, 2) + 1
            print(f"{p} | {k} | {free} | {r} | {rp} | {max(0, free - rp)} | {moor} | {rp - moor}")


def teil2():
    print("== 2: Teilnetze einer hypothetischen nichtdesarguesschen Ebene der Ordnung 11 ==")
    p = 11
    print("k | Komplement k' | d_k | v_k | erzwungen (R+)")
    for k in range(7, 11):
        kc = p + 1 - k
        shift = (2 * k - p - 1) * p // 2
        freec = kc * (p - 1) + 1
        free = k * (p - 1) + 1
        if kc == 2:
            d = f"{2 * p - 1 + shift}"; v = f"{free - (2 * p - 1 + shift)}"
        elif kc == 3:
            d = f"{3 * p - 2 + shift}"; v = f"{free - (3 * p - 2 + shift)}"
        else:
            d = f"{freec + shift} - v_{kc}'"; v = f"{free - freec - shift} + v_{kc}'"
        print(f"{k} | {kc} | {d} | {v} | {max(0, free - N.bound_Rplus(p, k))}")


def teil3():
    print("== 3: Kopplung durch eine Gerade (p = 11, n = 13) ==")
    p, n = 11, 13
    print("t | k | Relationen je Netz >= | dim Lambda = (k-2)(p-2) | Netze durch die Gerade | kleinstes m mit m*r > dim Lambda | Ueberschuss bei m")
    for t in (4, 5, 6, 7):
        k = n - t + 2
        free = k * (p - 1) + 1
        r = free - N.bound_Rplus(p, k)
        lam = (k - 2) * (p - 2)
        m = next(m for m in range(1, 50) if m * r > lam)
        print(f"{t} | {k} | {r} | {lam} | {t - 1} | {m} | {m * r - lam}")


def ak_max(n, a, tau):
    """Ahlswede-Khachatrian: groesste Familie von a-Mengen aus [n] mit paarweisem Schnitt >= tau (tau >= 1)."""
    best = 0
    r = 0
    while tau + 2 * r <= n and tau + r <= a:
        m = tau + 2 * r
        size = sum(comb(m, i) * comb(n - m, a - i) for i in range(tau + r, min(a, m) + 1))
        best = max(best, size)
        r += 1
    return best


def teil4():
    print("== 4: Gram-bestimmte Systeme (p = 11, n = 13) ==")
    p, n = 11, 13
    print("-- Sterne: Kern t-2s, Blaetter s; je Schnitt n' = n-t+2s Spalten --")
    print("t | s | n' | Q-Dimension | Schranke (p^(2s) + C(n',s))/2 | erzwungen")
    for t in (4, 5, 6, 7):
        for s in (1, 2, 3):
            if 2 * s > t:
                continue
            m = n - t + 2 * s
            qdim = sum(comb(m, i) * (p - 1) ** i for i in range(s + 1))
            b = (p ** (2 * s) + comb(m, s)) // 2
            print(f"{t} | {s} | {m} | {qdim} | {b} | {max(0, qdim - b)}")
    print("-- gleichmaessige Familien: a-Mengen, Schnitt >= 2a-t; noetig |F| > p^(t-a)/2 --")
    print("t | a | groesste Familie (AK) | p^(t-a)/2 | moeglich")
    for t in (4, 5, 6, 7):
        for a in range(1, t):
            tau = 2 * a - t
            size = comb(n, a) if tau <= 0 else ak_max(n, a, tau)
            need = p ** (t - a) / 2
            print(f"{t} | {a} | {size} | {need:.1f} | {'ja' if size > need else 'nein'}")


if __name__ == "__main__":
    teil1(); teil2(); teil3(); teil4()
