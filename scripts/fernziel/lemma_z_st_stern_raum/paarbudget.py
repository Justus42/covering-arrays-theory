"""Satz 2 (Paarbudget und Spaltenzaehlung) und Lemma 3 (Struktur) an Stichproben.

Fuer K mit zwei reichen Spalten (2 m_k >= p + 2d) werden geprueft:
 (i)   |Sec| > (d+1)(p-1)
 (ii)  n(2d) := #{k : m_k > 2d} >= d + 2
 (iii) beta(K) > 2d  (kein Satz von 2d Punkten trifft jede Sekante)
und fuer Spaltenmengen, an denen (ii) scheitert, die Struktur aus Lemma 3
(Gerade mit >= p - d - 1 Punkten).  Python 3, Standardbibliothek."""
import itertools
import random
from gemein import norm, cross, dot, secant_data


def rand_K(p, rng):
    """p verschiedene projektive Punkte (affin z = 1 bevorzugt), spannend."""
    while True:
        pts = set()
        while len(pts) < p:
            pts.add(norm((rng.randrange(p), rng.randrange(p), 1), p))
        K = sorted(pts)
        a, b = K[0], K[1]
        n = cross(a, b, p)
        if any(dot(n, c, p) for c in K):
            return K


def near_collinear(p, b, rng):
    A = [norm((1, t, 0), p) for t in rng.sample(range(p), p - b)]
    X = set()
    while len(X) < b:
        X.add(norm((rng.randrange(p), rng.randrange(p), 1), p))
    return A + sorted(X)


def beta_le(K, secs, s, p, bound):
    """Gibt es <= bound Punkte, die jede Sekante treffen?"""
    # erzwungene Punkte: K-Punkte mit m_k > bound
    forced = [k for k in K if s[k] > bound]
    if len(forced) > bound:
        return False
    rest = [n for n in secs if all(dot(n, f, p) for f in forced)]
    budget = bound - len(forced)

    def rec(rem, b):
        if not rem:
            return True
        if b == 0:
            return False
        n0 = rem[0]
        # ein Deckpunkt muss auf der Sekante n0 liegen
        cands = [P for P in s if dot(n0, P, p) == 0]
        for P in cands:
            if rec([n for n in rem if dot(n, P, p)], b - 1):
                return True
        return False
    return rec(rest, budget)


def max_line(K, p):
    best = 0
    for a, b in itertools.combinations(K, 2):
        n = norm(cross(a, b, p), p)
        best = max(best, sum(1 for c in K if dot(n, c, p) == 0))
    return best


def main():
    rng = random.Random(4711)
    print("Satz 2 / Lemma 3 an Stichproben (zwei reiche Spalten)")
    print("Familie p d | #K mit 2 reichen | (i) (ii) (iii) erfuellt | (ii) verletzt: fast kollinear?")
    for p in (11, 13, 17, 19, 23):
        for d in (2, 3):
            for fam in ("zufall", "fastkoll_b2", "fastkoll_b3", "fastkoll_b4"):
                cnt = ci = cii = ciii = 0
                bad_struct = []
                for _ in range(40 if fam == "zufall" else 10):
                    if fam == "zufall":
                        K = rand_K(p, rng)
                    else:
                        K = near_collinear(p, int(fam[-1]), rng)
                    m, secs, s, Z = secant_data(K, p)
                    if sum(1 for mk in m if 2 * mk >= p + 2 * d) < 2:
                        continue
                    cnt += 1
                    ci += len(secs) > (d + 1) * (p - 1)
                    nii = sum(1 for mk in m if mk > 2 * d)
                    cii += nii >= d + 2
                    b3 = not beta_le(K, secs, s, p, 2 * d)
                    ciii += b3
                    if nii < d + 2:
                        bad_struct.append(max_line(K, p) >= p - d - 1)
                st = ("-" if not bad_struct else
                      f"{sum(bad_struct)}/{len(bad_struct)}")
                print(f"{fam:11s} {p:2d} {d} | {cnt:3d} | {ci:3d} {cii:3d} {ciii:3d} | {st}")


if __name__ == "__main__":
    main()
