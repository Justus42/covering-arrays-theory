"""Abgleich Gemini-Bericht „RS-Vorarbeiten" (08.12.2026) mit RS-RATIONAL/-GERADE (Claude).

Teil G: Gieriges Augmentieren (CKRS 2010, Gl. (5)) eines Bush-OA(s^t; t, t+2, s), s prim,
        um ein Symbol; Array wirklich gebaut, Stärke t geprüft, Zeilenzahl gegen
        RS-Formel F und gegen q^n/s^2 (obere Schranke aus RS Lemma 7).
Teil Z: Zahlenangaben des Berichts nachgerechnet.
Aufruf: python3 r3r4_gemini_rs_abgleich.py <ausgabedatei>
"""
import itertools, sys
from math import comb
import numpy as np


def f_odd(s, t):            # RS-RATIONAL, t = 2m-1, n = t+2
    m, n = (t + 1) // 2, t + 2
    return sum(comb(n, e) * s**e * (s**(t - 2 * e) + 1) for e in range(m))


def f_even(s, t):           # RS-GERADE, t = 2k, n = t+2
    k, n = t // 2, t + 2
    return sum(comb(n, j) * s**j * (s**(t - 2 * j) + 1) for j in range(k)) + comb(n, k) * s**k


def f_rs(s, t):
    return f_odd(s, t) if t % 2 else f_even(s, t)


def bush(s, t):
    """OA(s^t; t, s+1, s) über F_s (s prim): Spalten x = 0..s-1 und Unendlich."""
    coeffs = np.array(list(itertools.product(range(s), repeat=t)))   # c_0..c_{t-1}
    cols = []
    for x in range(s):
        pw = np.array([pow(x, i, s) for i in range(t)])
        cols.append((coeffs @ pw) % s)
    cols.append(coeffs[:, t - 1])                                      # Leitkoeffizient
    return np.stack(cols, axis=1)


def greedy_augment(A, s):
    """CKRS Gl. (5): Spalte für Spalte seltenstes altes Symbol duplizieren, Kopie = s."""
    for g in range(A.shape[1]):
        cnt = np.bincount(A[:, g], minlength=s + 1)[:s]
        sig = int(np.argmin(cnt))
        dup = A[A[:, g] == sig].copy()
        dup[:, g] = s
        A = np.vstack([A, dup])
    return A


def strength_ok(A, t, q):
    for S in itertools.combinations(range(A.shape[1]), t):
        idx = np.zeros(A.shape[0], dtype=np.int64)
        for c in S:
            idx = idx * q + A[:, c]
        if np.unique(idx).size != q**t:
            return False
    return True


def main(out):
    L = ["Teil G: gieriges Augmentieren von Bush-OA(s^t; t, t+2, s), q = s+1"]
    L.append("s t q | N_greedy Stärke | F_RS | q^n/s^2 | Überschuss/q^(t-1): greedy, RS")
    for s in (3, 5, 7):
        q = s + 1
        for t in range(2, s):
            n = t + 2
            A = bush(s, t)[:, :n]
            G = greedy_augment(A, s)
            ok = strength_ok(G, t, q)
            F = f_rs(s, t)
            L.append(f"{s} {t} {q} | {G.shape[0]} {'ok' if ok else 'FEHLER'} | {F} | "
                     f"{q**n / s**2:.1f} | {(G.shape[0]-q**t)/q**(t-1):.3f}, {(F-q**t)/q**(t-1):.3f}")
            print(L[-1], flush=True)
    L.append("")
    L.append("Teil Z: Zahlen aus dem Bericht")
    for (t, v, N) in [(4, 20, 176000), (5, 14, 614656), (5, 22, 5622144), (4, 6, 1620)]:
        L.append(f"Syndrom ({t},{t+2},{v}) N={N}: v^t+2v^(t-1)={v**t+2*v**(t-1)}")
    for v, N in [(5, 4375), (6, 10368), (10, 120000), (15, 860625), (18, 1955178), (21, 4473063)]:
        L.append(f"JLY2012 (5,7,{v}) N={N}: v^5+2v^4={v**5+2*v**4}, Überschuss/v^4={(N-v**5)/v**4:.4f}")
    L.append(f"LJY2009 CAN(3,5,2v)<=2v^2(4v+1) = V^3+V^2/2 (V=2v): "
             f"{all(2*v*v*(4*v+1) == (2*v)**3 + (2*v)**2 // 2 for v in range(1, 50, 2))}")
    L.append(f"LJY2009 CAN(4,6,2p)<=16p^4+5p^3 = V^4+(5/8)V^3: "
             f"{all(16*p**4+5*p**3 == (2*p)**4 + 5*(2*p)**3 // 8 for p in range(2, 60))}")
    L.append(f"Kampel: 37*6^(t-2) = 6^t+6^(t-2): {[37*6**(t-2) for t in range(2,7)]}, "
             f"{all(37*6**(t-2) == 6**t+6**(t-2) for t in range(2,7))}")
    for (t, v, tab) in [(5, 20, 3542088), (6, 18, 38120409), (5, 18, 1955178),
                        (4, 20, 176000), (5, 14, 614656), (4, 14, 41160)]:
        L.append(f"RS ({t},{t+2},{v}): F={f_rs(v-1, t)}, Tabelle laut Bericht {tab}, Differenz {f_rs(v-1, t)-tab}")
    open(out, "w").write("\n".join(L) + "\n")
    print("\n".join(L[-20:]))


if __name__ == "__main__":
    main(sys.argv[1])
