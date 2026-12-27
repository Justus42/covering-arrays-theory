"""Lemma A (Abschluss mit Ueberschuss) und Lemma T (Twist) an zufaelligen W-Schichten nachzaehlen.

  python3 lemma_a.py q typ delta versuche [seed]

Eine W-Schicht wird als exakte Schicht (eine Gerade mit unbestimmter Steigung oder eine konfliktfreie
Untergruppe) plus delta zufaellige Punkte gebaut, danach werden zufaellig Punkte getauscht, solange
die Schicht eine bleibt. Fuer jede Untergruppe V (wie in phantom1.untergruppen) und jede Nebenklasse:
  |W n (v+V)| == 1 + (delta + Summe_{d in D_V} (m_d E_d(v) - delta)) / q.
Bei typ frobE / sq zusaetzlich Lemma T: fuer delta <= s - 1 ist keine Nebenklasse leer.
Nur Standardbibliothek."""
import sys, random
from fractions import Fraction
from ff import GF
from phantom1 import richtungen, untergruppen

def ist_schicht(F, W, D):
    q, mul, sub = F.q, F.mul, F.sub
    for d in D:
        if len({sub[b][mul[d][a]] for (a, b) in W}) != q: return False
    return True

def zufall_schicht(F, D, delta, rnd, schritte=400):
    q, mul = F.q, F.mul
    frei = [m for m in range(q) if m not in set(D)]
    m0 = rnd.choice(frei) if frei else None
    W = {(a, mul[m0][a]) for a in range(q)} if m0 is not None else {(0, b) for b in range(q)}
    assert ist_schicht(F, W, D)
    while len(W) < q + delta: W.add((rnd.randrange(q), rnd.randrange(q)))
    for _ in range(schritte):
        p = rnd.choice(sorted(W)); n = (rnd.randrange(q), rnd.randrange(q))
        if n in W: continue
        W2 = (W - {p}) | {n}
        if ist_schicht(F, W2, D): W = W2
    return W

def pruefe(F, W, D, subs, delta, s_twist=None):
    q, mul, sub, add = F.q, F.mul, F.sub, F.add
    # e_d je Gerade
    e = {d: [0] * q for d in D}
    for d in D:
        for (a, b) in W: e[d][sub[b][mul[d][a]]] += 1
        for c in range(q): e[d][c] -= 1
    leer = 0
    for V in subs:
        Vl = sorted(V)
        md = {}
        for (a, b) in Vl:
            if a: md[mul[b][F.inv[a]]] = md.get(mul[b][F.inv[a]], 1) + 1
        assert sum(m - 1 for m in md.values()) == q - 1
        # Nebenklassen von V; Vertreter v
        seen = set()
        for a0 in range(q):
            for b0 in range(q):
                if (a0, b0) in seen: continue
                cos = {(add[a0][va], add[b0][vb]) for (va, vb) in Vl}
                seen |= cos
                links = len(W & cos)
                summe = Fraction(delta)
                for d, m in md.items():
                    # Geraden der Steigung d in v + V + l_d: Achsenabschnitte der Punkte von v + V
                    cs = {sub[y][mul[d][x]] for (x, y) in cos}
                    summe += m * sum(e[d][c] for c in cs) - delta
                assert links == 1 + summe / q, (links, summe)
                leer += (links == 0)
    return leer

if __name__ == "__main__":
    q = int(sys.argv[1]); typ = sys.argv[2]; delta = int(sys.argv[3]); versuche = int(sys.argv[4])
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    F = GF(q); D = richtungen(F, typ); subs = untergruppen(F, typ, D)
    rnd = random.Random(seed); leer = 0; fern = 0
    for _ in range(versuche):
        W = zufall_schicht(F, D, delta, rnd)
        leer += pruefe(F, W, D, subs, delta)
    print(f"q={q} typ={typ} |D|={len(D)} delta={delta}: {versuche} Schichten, {len(subs)} Untergruppen, "
          f"Formel (A) in allen Nebenklassen ok; leere Nebenklassen insgesamt: {leer}")
