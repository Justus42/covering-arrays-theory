"""Teil B: Schranken CAN(t, 11, 9) >= 9^t + c, t = 4..7.

(1) Lemma 1' (exakte Schicht): (C(10,t) - mu)(d) >= mu (9^t - 9^(t-1)), mu aus mu1.json/mu2.json (Minimum über die Klassen).
(2) Satz B_j (exakte Faser über j Ankerspalten), j = 2, 3:
      d >= G_j - B_j * sum_{i in J} E_{alpha \\ i},
    G_j = 9^(t-j) + j (9^(t-j+1) - 9^(t-j)) - u_j,  B_j = C(11-j, t-j+1) - 1,
    u_j = max über die Klassen Y der (11-j, 9^(t-j), 12-t)_9-Codes von min_S |U_S|, U = Y u Cand(Y),
    Cand(Y) = Wörter mit <= t-j Übereinstimmungen mit jedem Wort von Y, S eine t-Menge der 11-j Spalten.
(3) Gegenspieler: j = 2 exakt (Reduktion auf die Minima, s. Dokument §5), j = 3 verfeinerte Mittelung:
    zulässig nur, wenn (729 - m) s(d) <= 24 d - 2 e_min(m) für ein m <= d (m = Zahl der nicht exakten Fasern),
    s(d) = ceil((G_3 - d)/B_3); zum Vergleich auch die einfache Form (729 - d) s(d) <= 24 d.
Ausgabe: Tabelle der Größen und Schranken."""
import json, itertools, time
from math import comb
from step import run_cand2

q = 9
C = json.load(open("classes.json"))
cells = {}
for e in C: cells.setdefault((e["n"], e["k"]), []).append(e)

def uvals(Y, n, T, t):
    """(|Cand|, |U|, min_S |U_S|) für Schwelle T (<= T Übereinstimmungen) und t-Mengen S."""
    cands, st = run_cand2([tuple(w) for w in Y], q, n, T)
    U = [tuple(w) for w in Y] + cands
    best = None
    for S in itertools.combinations(range(n), t):
        sz = len({tuple(w[i] for i in S) for w in U})
        best = sz if best is None else min(best, sz)
    return len(cands), len(U), best

def adv2_feasible(d, G, B, D1):
    s = -(-(G - d) // B)
    if s <= 0: return True
    for x in range(0, d + 1):
        for y in range(0, d + 1):
            if (x == 0 or y == 0) and d < D1: continue     # exaktes Symbol: Lemma 1'
            def need(a, b):   # kleinste Summe eines Vektors mit Minimum a und >= 9-b Einträgen >= s-b
                if b >= 9 or a >= s - b: return 9 * a
                if b == 0: return None
                return b * a + (9 - b) * (s - b)
            E, F = need(x, y), need(y, x)
            if E is not None and F is not None and max(E, F) <= d: return True
            if 9 * y > d: break
        if 9 * x > d: break
    return False

def emin(m):
    """Mindestzahl der Kanten unter m Zellen von [9]^3 im Turmgraphen (gemeinsame Gerade): je Richtung 81 Geraden,
    Summe von C(c_l, 2) bei sum c_l = m ist bei gleichmäßiger Verteilung minimal (Konvexität)."""
    q0, r = divmod(m, 81)
    return 3 * ((81 - r) * comb(q0, 2) + r * comb(q0 + 1, 2))

def main():
    T0 = time.time()
    mu1 = json.load(open("mu1.json")); mu2 = json.load(open("mu2.json"))
    out = {}
    for t in (4, 5, 6, 7):
        mus = [v["mu"] for v in mu1.values() if v["t"] == t]
        mu = min(mus); Ct = comb(10, t)
        D1 = -(-mu * (9 ** t - 9 ** (t - 1)) // (Ct - mu))
        print(f"\n== t = {t}: Lemma 1': mu = {mu} (Klassen: {mus}), C(10,t) = {Ct}: exakte Schicht => d >= {D1}", flush=True)
        res = {"mu": mu, "D1": D1}
        for j in (2, 3):
            if t - j < 2: continue
            n, k = 11 - j, t - j
            rows = []
            for e in cells[(n, k)]:
                nc, nu, us = uvals(e["words"], n, t - j, t)
                rows.append((e["name"], nc, nu, us))
            u = max(r[3] for r in rows); need = 9 ** (t - j + 1) - 9 ** (t - j)
            G = 9 ** (t - j) + j * need - u; B = comb(11 - j, t - j + 1) - 1
            print(f"  j = {j}: Y = ({n}, 9^{k}, {12-t})_9, {len(rows)} Klassen; |Cand| (benötigt für Fortsetzung {need}): "
                  f"{sorted(set(r[1] for r in rows))}; max |U| = {max(r[2] for r in rows)}, u_j = max min_S |U_S| = {u}; "
                  f"G_{j} = {G}, B_{j} = {B}  [{time.time()-T0:.0f} s]", flush=True)
            for r in rows:
                if r[1]: print(f"     {r[0]}: |Cand| = {r[1]}, |U| = {r[2]}, min_S |U_S| = {r[3]}")
            if j == 2:
                d = 0
                while not adv2_feasible(d, G, B, D1): d += 1
                print(f"  j = 2: Gegenspieler (exakt) gewinnt erst ab d = {d}  =>  d >= {d}")
            else:
                d = 0
                while True:
                    sd = -(-(G - d) // B)
                    if sd <= 0 or (9 ** 3 - d) * sd <= 24 * d: break
                    d += 1
                print(f"  j = 3: einfache Mittelung (729 - d) s(d) <= 24 d erst ab d = {d}")
                d = 0
                while True:
                    sd = -(-(G - d) // B)
                    if sd <= 0 or any((729 - m) * sd <= 24 * d - 2 * emin(m) for m in range(min(d, 729) + 1)): break
                    d += 1
                print(f"  j = 3: verfeinerte Mittelung (729 - m) s(d) <= 24 d - 2 e_min(m) für ein m <= d erst ab d = {d}  =>  d >= {d}")
            res[f"j{j}"] = {"G": G, "B": B, "u": u, "d": d}
        c = max([res[k]["d"] for k in ("j2", "j3") if k in res])
        print(f"  ERGEBNIS t = {t}: CAN({t}, 11, 9) >= 9^{t} + {c} = {9**t + c}")
        res["c"] = c; out[t] = res
    json.dump(out, open("satzb.json", "w"), indent=1)

if __name__ == "__main__":
    main()
