#!/usr/bin/env python3
"""Gegenlese Nachtrag 332, §§4-5 (Opus, unabhaengig von Dots geometry.py).

K = Graph(x^13 + 6x^5) ueber F_17. Rechnet nach:
  * Sekantenregister (Typen, m_k), Normalen -> normals17.txt fuer quadrik17.c;
  * Zertifikate A, B aus Nachtrag 332 §5.3: Summe, Maximum, Lastverteilung h;
  * vollstaendige Fallanalyse von (RD) fuer d = 1, 2: jeder negative Punkt x
    (Vielfachheit m_x der Geister in x, 1_W(x)), jede Lage der uebrigen Geister
    (alle 307 Richtungen), Minimum der Ueberschreitung ueber {A, B};
  * Gegenproben: A allein, B allein, und d = 3 (zeigt, wo die Zertifikate enden).
(RD): (1+a) sum(lambda) + sum_{z_i != x} h([z_i - x]) <= c (p + d - 1_W(x)).
"""
from itertools import combinations, product
from collections import Counter


def nrm(v, p):
    v = [x % p for x in v]
    for a in v:
        if a:
            ia = pow(a, -1, p)
            return tuple(x * ia % p for x in v)


def join(a, b, p):
    return nrm((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]), p)


def on(l, x, p):
    return (l[0] * x[0] + l[1] * x[1] + l[2] * x[2]) % p == 0


p = 17
PTS = [nrm(v, p) for v in product(range(p), repeat=3) if any(v)]
PTS = sorted(set(PTS))
assert len(PTS) == p * p + p + 1
K = [(1, x, (pow(x, 13, p) + 6 * pow(x, 5, p)) % p) for x in range(p)]
S = sorted({join(a, b, p) for a, b in combinations(K, 2)})
typ = {l: sum(on(l, k, p) for k in K) for l in S}
k0 = (1, 0, 0)


def loads(lam):
    return {P: sum(lam[l] for l in S if on(l, P, p)) for P in PTS}


def worst(certs, d):
    """kleinste Ueberschreitung LHS - RHS ueber alle Faelle (muss > 0 sein)."""
    res = []
    for mx in range(1, d + 1):
        for inW in (0, 1):
            a = mx - inW
            if a < 1:
                continue
            rest = d - mx
            # uebrige Geister: Multimenge von rest Richtungen; je Zertifikat additiv,
            # Minimum je Zertifikat ueber alle Lagen, aber Wahl des Zertifikats
            # haengt von der ganzen Lage ab -> volle Aufzaehlung der Lagen.
            best_case = None
            for dirs in (product(PTS, repeat=rest) if rest else [()]):
                m = max((1 + a) * sum(lam.values()) + sum(h[P] for P in dirs)
                        - max(h.values()) * (p + d - inW) for lam, h in certs)
                if best_case is None or m < best_case[0]:
                    best_case = (m, dirs)
            res.append(((mx, inW), best_case[0], best_case[1]))
    return res


def main():
    print("Sekanten", len(S), "Typen", sorted(Counter(typ.values()).items()),
          "m_k", sorted(Counter(sum(on(l, k, p) for l in S) for k in K).items()))
    with open("normals17.txt", "w") as f:
        for l in S:
            print(*l, file=f)
    neg4 = [(1, 1, 15), (1, 4, 9), (1, 13, 8), (1, 16, 2)]
    assert all(typ[l] == 4 for l in neg4)
    # Struktur der vier negativen Vierer: gemeinsamer Punkt?
    common = [P for P in PTS if all(on(l, P, p) for l in neg4)]
    four = [l for l in S if typ[l] == 4]
    common_all4 = Counter(P for P in PTS for l in four if on(l, P, p))
    print("die 8 Vierer: Punkte auf >=4 davon", sorted((P, n) for P, n in common_all4.items() if n >= 4))
    print("B-Vierer gemeinsamer Punkt", common, "in K:", [P in K for P in common])
    A = {l: {2: 1, 4: 0, 5: -2}[typ[l]] for l in S}
    B = {l: 1 if typ[l] == 2 else (-2 if l in neg4 else 0) for l in S}
    hA, hB = loads(A), loads(B)
    for name, lam, h in (("A", A, hA), ("B", B, hB)):
        neg = sorted(P for P in PTS if h[P] == -8)
        print(f"Zertifikat {name}: sum={sum(lam.values())} c={max(h.values())} "
              f"h-Verteilung {sorted(Counter(h.values()).items())} h(k0)={h[k0]} h=-8 bei {neg} "
              f"min h ausser k0={min(v for P, v in h.items() if P != k0)}")
    both = [(lam, h) for lam, h in ((A, hA), (B, hB))]
    for d in (1, 2):
        cases = worst(both, d)
        print(f"d={d} (A,B):", [(c, m) for c, m, _ in cases])
        assert all(m > 0 for _, m, _ in cases)
    for name, cert in (("A allein", [(A, hA)]), ("B allein", [(B, hB)])):
        cases = worst(cert, 2)
        print(f"Gegenprobe d=2 {name}:", [(c, m, dirs) for c, m, dirs in cases if m <= 0] or "alle Faelle zu")
    # d = 3 (nur Gegenprobe: Zerfall von G ist fuer d = 3 nicht gezeigt). Exakt ueber alle
    # 307^2 Lagen zweier weiterer Geister, mit A, B und dem Spiegelbild B' (die vier
    # Vierer durch (0,1,8)).
    negB2 = [l for l in S if typ[l] == 4 and on(l, (0, 1, 8), p)]
    B2 = {l: 1 if typ[l] == 2 else (-2 if l in negB2 else 0) for l in S}
    hB2 = loads(B2)
    assert sum(B2.values()) == 40 and max(hB2.values()) == 4 and hB2[(0, 1, 8)] == -8
    three = both + [(B2, hB2)]
    print("d=2 mit B' statt B:", [(c, m) for c, m, _ in worst([(A, hA), (B2, hB2)], 2)])
    cases = worst(three, 3)
    print("d=3 (A,B,B'): kleinster Ueberschuss je Fall", [(c, m, dirs) for c, m, dirs in cases])
    bad = 0
    for P1, P2 in product(PTS, repeat=2):
        if max(80 + h[P1] + h[P2] - 4 * 20 for _, h in three) <= 0:
            bad += 1
    print("d=3, x nicht in W, m_x=1: Lagen (P1,P2) ohne Widerspruch:", bad, "von", len(PTS) ** 2)

if __name__ == "__main__":
    main()
