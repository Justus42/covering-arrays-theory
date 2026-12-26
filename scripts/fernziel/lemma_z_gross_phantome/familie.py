"""Untergruppen-Familie reiner 1-Phantome (Satz 3, Korollar 4), nur Standardbibliothek.

Ebenes Modell: W in F_q^2 ohne 0, |W| = q + 1.  Fuer eine Untergruppe H von F_q^* (Steigungen) und
rho != rho' mit tau = rho'/rho nicht in R(H) = {(1-e)/(1-e') : e, e' in H ohne 1}:
    W = {(rho/d, rho), (rho'/d, rho') : d in H}  vereinigt  {(0, y) : y in F_q^* ohne {rho, rho'} (1 - H ohne 1)}.
Behauptung: jede Gerade y = d x + c mit d in H trifft W genau einmal, fuer c = 0 genau zweimal.

Aufruf:  python3 familie.py tabelle q1 q2 ...     (alle Untergruppen, |R(H)|, Pruefung)
         python3 familie.py baer r1 r2 ...        (q = r^2, H = Einheitskreis, Raummodell)
"""
import sys

from ff import GF, line_id


def erzeuger(F):
    q = F.q
    for g in range(1, q):
        o, x = 1, g
        while x != 1:
            x = F.mul[x][g]
            o += 1
        if o == q - 1:
            return g
    raise ValueError


def untergruppe(F, b):
    assert (F.q - 1) % b == 0
    h = F.pw(erzeuger(F), (F.q - 1) // b)
    H, x = [], 1
    for _ in range(b):
        H.append(x)
        x = F.mul[x][h]
    assert len(set(H)) == b
    return H


def R_von(F, H):
    om = [F.sub[1][e] for e in H if e != 1]
    return {F.mul[a][F.inv[c]] for a in om for c in om}


def baue(F, H, rho, rho2):
    om = [F.sub[1][e] for e in H if e != 1]
    X = {F.mul[r][o] for r in (rho, rho2) for o in om}
    assert len(X) == 2 * (len(H) - 1)
    return [(F.mul[r][F.inv[d]], r) for d in H for r in (rho, rho2)] + [(0, y) for y in range(1, F.q) if y not in X]


def pruefe_eben(F, D, W):
    """Jede Gerade mit Steigung in D: durch 0 genau 2 Punkte, sonst genau 1; 0 nicht in W; Summe = 0."""
    q = F.q
    if len(set(W)) != q + 1 or (0, 0) in W:
        return False
    s0 = s1 = 0
    for a, b in W:
        s0, s1 = F.add[s0][a], F.add[s1][b]
    if (s0, s1) != (0, 0):
        return False
    for d in D:
        cnt = [0] * q
        for p in W:
            cnt[line_id(F, d, p)] += 1
        if cnt[0] != 2 or any(c != 1 for c in cnt[1:]):
            return False
    return True


def tabelle(qs):
    print("Tabelle: q | je Untergruppe H der Ordnung b <= (q+1)/2: |R(H)|, 'ok' = Phantom gebaut und geprueft, '-' = R(H) = F_q^*")
    for q in qs:
        F = GF(q)
        out, bmax = [], 0
        for b in range(2, (q + 1) // 2 + 1):
            if (q - 1) % b:
                continue
            H = untergruppe(F, b)
            R = R_von(F, H)
            frei = [t for t in range(2, q) if t not in R]
            if frei:
                assert pruefe_eben(F, H, baue(F, H, 1, frei[0]))
                bmax = b
            out.append("%d:%d%s" % (b, len(R), ",ok" if frei else ",-"))
        print("q=%d  groesstes b mit Phantom: %d  (sqrt(q)+1 = %.2f)  | %s" % (q, bmax, q ** 0.5 + 1, "  ".join(out)))


def baer(rs, C_liste=(3, 4, 5, 6)):
    print("Baer-Familie: q = r^2, K = {(1, x, x^r)}, H = {d : d^(r+1) = 1}, W wie oben mit rho = 1, rho' in F_r ohne {0,1}")
    for r in rs:
        q = r * r
        F = GF(q)
        H = untergruppe(F, r + 1)
        assert all(F.pw(d, r + 1) == 1 for d in H)
        sub = [x for x in range(q) if F.pw(x, r) == x]
        rho2 = next(x for x in sub if x not in (0, 1))
        R = R_von(F, H)
        assert all(t == 1 or t not in R for t in sub if t)      # R(H) trifft F_r^* nur in 1
        W = baue(F, H, 1, rho2)
        assert pruefe_eben(F, H, W)
        # Raummodell: Spalten k_x = (1, x, x^r); W~ = {(0, a, b)}.  Sekante <k_x, k_y>, Normale n = k_x x k_y,
        # n . (0, a, b) = (x^r - y^r) a + (y - x) b.  (B): die Werte ueberdecken F_q.  (G) gilt, weil W~ in w0 = 0 liegt.
        fr = [F.pw(x, r) for x in range(q)]
        DK = set()
        for x in range(q):
            for y in range(x):
                c1, c2 = F.sub[fr[x]][fr[y]], F.sub[y][x]
                vals = {F.add[F.mul[c1][a]][F.mul[c2][b]] for a, b in W}
                assert len(vals) == q, "(B) verletzt"
                DK.add(F.mul[F.sub[fr[y]][fr[x]]][F.inv[F.sub[y][x]]])   # Steigung der Sekantenrichtung
        assert DK == set(H), "D_K != H"
        # Konfliktgraph: Paare mit Richtung auf einer Sekante, also Steigung in D_K
        kanten = []
        for i, p in enumerate(W):
            for j in range(i):
                d1, d2 = F.sub[p[0]][W[j][0]], F.sub[p[1]][W[j][1]]
                if d1 and F.mul[d2][F.inv[d1]] in DK:
                    kanten.append((j, i))
        ecken = [v for e in kanten for v in e]
        assert len(kanten) == r + 1 and len(set(ecken)) == 2 * (r + 1)   # r+1 disjunkte Kanten: M_W = tau_W = r+1
        verletzt = [C for C in C_liste if (r + 1) * 7 * (C - 2) >= q]
        print("r=%d q=%d |W|=%d |D_K|=%d |Sec|=%d: (B) ok, Konfliktkanten %d, paarweise disjunkt -> M_W = tau_W = %d; "
              "(St_1/q) verletzt fuer C in %s" % (r, q, len(W), len(DK), q + r, len(kanten), r + 1, verletzt or "-"))


if __name__ == "__main__":
    if sys.argv[1] == "tabelle":
        tabelle([int(a) for a in sys.argv[2:]])
    else:
        baer([int(a) for a in sys.argv[2:]])
