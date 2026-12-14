#!/usr/bin/env python3
"""Sternmodell (Bericht §4): C = {0} u Delta*w_1 u ... u Delta*w_t in F_q^2,
Delta = Untergruppe vom Index n in F_q^*, t = n + 1 Segmente, jedes w_s
parallel zu einer Richtung u_i - u_j von P.  Dann ist |C| - q = (q-1)/n = m,
und {0} u Delta*w_s ist eine Clique der Groesse m + 1 im Konfliktgraphen.

C trifft jede Gerade mit Richtung d in D(P) genau dann, wenn die Klassen von
det(w_s, d) (ueber die s mit det != 0) alle n Nebenklassen von Delta treffen.

  suche(q, r, n, anzahl)   P = (0,0), (1,0), (0,1), weitere Punkte frei
                           (nur Differenzen von P zaehlen; GL_2 normiert)
  vc_ebene(K, P, C)        exaktes vc des Konfliktgraphen von C in der Ebene
                           (CP-SAT); zusammen mit der Cliquenschranke und
                           Lemma Q ergibt das vc(S(C)) / e.

  kegel(q, r, anzahl)      Kegelstellung P = {(1,0)} u {(0, y_k) : k < r}:
                           nur r Richtungen (0,1) und (1, -y_k); t = r Segmente
                           auf allen Richtungen, n = r - 1.  Tiefensuche ueber
                           y_3.. (y_1 = 0, y_2 = 1) und die Klassen der c_k.

Aufruf: stern.py q r n [anzahl] [huelle]
        huelle = 1: zusaetzlich volle Huelle mit huelle.bericht (exaktes alpha)
        huelle = c: zusaetzlich Zeilen "VOLL q r 0 a1 b1 .." und "C x y" als
                    Eingabe fuer voll.c (q prim)
        stern.py kegel q r [anzahl] [huelle]
"""
import sys
import time
from itertools import combinations, product

from koerper import Koerper
import ebene
import huelle


def modell(K, n, W):
    q = K.q
    delta = [K.pot[i] for i in range(0, q - 1, n)]
    C = {(0, 0)}
    for w in W:
        for d in delta:
            C.add(K.skal(d, w))
    return C


def blockt(K, n, D, W):
    for d in D:
        kl = set()
        for w in W:
            v = K.det(w, d)
            if v:
                kl.add(K.log[v] % n)
        if len(kl) < n:
            return False
    return True


def konfliktgraph_ebene(K, P, C):
    """Kanten {c, c'} mit c - c' parallel zu einer Richtung von P."""
    D = set(ebene.richtungen(K, P))
    C = sorted(C)
    kanten = []
    for a, b in combinations(range(len(C)), 2):
        d = K.vsub(C[a], C[b])
        lead = next(c for c in d if c)
        if K.skal(K.inv[lead], d) in D:
            kanten.append((a, b))
    return C, kanten


def vc_ebene(K, P, C, zeit=60.0):
    from ortools.sat.python import cp_model
    C, kanten = konfliktgraph_ebene(K, P, C)
    M = cp_model.CpModel()
    x = [M.NewBoolVar("") for _ in C]
    for a, b in kanten:
        M.AddBoolOr([x[a], x[b]])
    M.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = zeit
    s.parameters.num_search_workers = 4
    s.parameters.random_seed = 1
    st = s.StatusName(s.Solve(M))
    return round(s.ObjectiveValue()), st, len(kanten)


def n2_ebene(K, P, C):
    """#{(z, delta) : delta != 0, mindestens zwei der Punkte z - delta u_i in C}.
    Nach Lemma Q ist N_{>=2}(S(C)) = q^(r-3) mal dieser Zahl (P spannt die
    Ebene affin auf).  Zusaetzlich die Zahl der vollen Homothetien."""
    q = K.q
    C = set(C)
    n2 = voll = 0
    for d in range(1, q):
        dP = [K.skal(d, u) for u in P]
        for z in product(range(q), repeat=2):
            k = 0
            for v in dP:
                if K.vsub(z, v) in C:
                    k += 1
            if k >= 2:
                n2 += 1
                if k == len(P):
                    voll += 1
    return n2, voll


def suche(q, r, n, anzahl=1):
    K = Koerper(q)
    assert (q - 1) % n == 0
    t = n + 1
    reps = [K.pot[i] for i in range(n)]
    out = []
    frei = [(a, b) for a in range(q) for b in range(q)]
    for rest in combinations(frei, r - 3):
        P = [(0, 0), (1, 0), (0, 1)] + list(rest)
        if len(set(P)) < r:
            continue
        D = sorted(ebene.richtungen(K, P))
        if len(D) < t:
            continue
        for auswahl in combinations(D, t):
            # erstes Segment ohne Einschraenkung mit Vertreter 1 (Skalierung)
            for cs in product(reps, repeat=t - 1):
                W = [auswahl[0]] + [K.skal(c, d) for c, d in zip(cs, auswahl[1:])]
                if blockt(K, n, D, W):
                    out.append((P, W))
                    if len(out) >= anzahl:
                        return K, out
    return K, out


def kegel(q, r, anzahl=1):
    """Segmente w_0 = c_0 (0,1), w_k = c_k (1, -y_k).  Bedingungen:
    Richtung (0,1):     Klassen der c_k paarweise verschieden;
    Richtung (1,-y_l):  Klassen von -c_0 und c_k (y_k - y_l), k != l,
                        paarweise verschieden.
    Am Ende wird jede Loesung mit blockt() unabhaengig nachgeprueft."""
    K = Koerper(q)
    n = r - 1
    assert (q - 1) % n == 0
    kl = [None] + [K.log[v] % n for v in range(1, q)]
    out = []
    knoten = [0]

    def rec(ys, cs, belegt, a0):
        if len(out) >= anzahl:
            return
        if len(ys) == n:
            c0 = K.neg[K.pot[a0]]
            W = [(0, c0)] + [K.skal(K.pot[c], (1, K.neg[y])) for y, c in zip(ys, cs)]
            P = [(1, 0)] + [(0, y) for y in ys]
            D = sorted(ebene.richtungen(K, P))
            assert blockt(K, n, D, W)
            out.append((P, W))
            return
        start = ys[-1] + 1 if len(ys) >= 2 else len(ys)
        for y in ([len(ys)] if len(ys) < 2 else range(start, q)):
            for c in range(n):
                if c in cs or (not ys and c):
                    continue
                knoten[0] += 1
                neu = {a0}
                ok = True
                zus = []
                for l, (yl, cl) in enumerate(zip(ys, cs)):
                    a = (c + kl[K.sub(y, yl)]) % n       # c_k (y_k - y_l), k neu
                    if a in belegt[l]:
                        ok = False
                        break
                    zus.append(a)
                    b = (cl + kl[K.sub(yl, y)]) % n      # c_l (y_l - y), l neu
                    if b in neu:
                        ok = False
                        break
                    neu.add(b)
                if not ok:
                    continue
                for l, a in enumerate(zus):
                    belegt[l].add(a)
                rec(ys + [y], cs + [c], belegt + [neu], a0)
                for l, a in enumerate(zus):
                    belegt[l].discard(a)
                if len(out) >= anzahl:
                    return

    for a0 in range(n):
        rec([], [], [], a0)
        if len(out) >= anzahl:
            break
    return K, out, knoten[0]


def main():
    if sys.argv[1] == "kegel":
        q, r = int(sys.argv[2]), int(sys.argv[3])
        n = r - 1
        anzahl = int(sys.argv[4]) if len(sys.argv) > 4 else 1
        mit_huelle = len(sys.argv) > 5 and sys.argv[5] == "1"
        mit_c = len(sys.argv) > 5 and sys.argv[5] == "c"
        t0 = time.time()
        K, sols, knoten = kegel(q, r, anzahl)
        print(f"# Kegelsuche q={q} r={r}: {knoten} Knoten, Suche "
              f"{'vollstaendig' if len(sols) < anzahl else 'nach Treffer beendet'}")
    else:
        q, r, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
        anzahl = int(sys.argv[4]) if len(sys.argv) > 4 else 1
        mit_huelle = len(sys.argv) > 5 and sys.argv[5] == "1"
        mit_c = len(sys.argv) > 5 and sys.argv[5] == "c"
        t0 = time.time()
        K, sols = suche(q, r, n, anzahl)
    m = (q - 1) // n
    print(f"# Sternmodell q={q} r={r} Index n={n}, t={n + 1} Segmente der "
          f"Laenge m={m}: {len(sols)} Loesung(en), {time.time() - t0:.1f} s")
    for P, W in sols:
        C = modell(K, n, W)
        ok = ebene.blockiert(K, P, C)[0]
        vc, st, kanten = vc_ebene(K, P, C)
        eps = len(C) - q
        print(f"P={P} W={W}")
        print(f"  |C|={len(C)} eps=|C|-q={eps} blockiert={ok} Kanten={kanten} "
              f"vc(Gamma_C)={vc} ({st}) Cliquenschranke t(m-1)+1={(n + 1) * (m - 1) + 1} "
              f"vc/eps={vc / eps:.4f}")
        n2, voll = n2_ebene(K, P, C)
        print(f"  Ebene: #(z,delta) mit k>=2: {n2}, N_>=2/e = {n2 / eps:.4f}, "
              f"r(q+r-2)/2 = {r * (q + r - 2) / 2}, volle Homothetien: {voll}")
        assert ok and eps == m
        if mit_c:
            print(f"VOLL {q} {r} 0 " + " ".join(f"{a} {b}" for a, b in P))
            for x, y in sorted(C):
                print(f"C {x} {y}")
        if mit_huelle:
            S = ebene.hebe(K, P, C)
            b = huelle.bericht(K, r, S, zeit=300.0)
            assert b["N_ge2"] == q ** (r - 3) * n2
            assert b["e"] == q ** (r - 3) * eps
            if b["status"] == "OPTIMAL" and st == "OPTIMAL":
                assert b["vc"] == q ** (r - 3) * vc
            print("  Huelle: " + ", ".join(f"{k}={v}" for k, v in b.items()
                                           if k not in ("name", "u_hist", "N")))
            print(f"  Huelle: u_hist={b['u_hist']} N={dict(b['N'])}")


if __name__ == "__main__":
    main()
