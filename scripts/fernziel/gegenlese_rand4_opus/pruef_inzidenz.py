"""Gegenlese Rand 4 (Opus): Inzidenzschritte aus Nachtrag 403, §2, und 406, §§2-3.

Unabhaengige Implementierung auf dem vollen Raum [q]^n (q = 4, 5), nur
Standardbibliothek. Endliche Schwellen ersetzen die asymptotischen Fenster:
schwer heisst m_F >= c, behalten heisst mindestens kappa brauchbare besetzte
Geraden je Richtung. "Regulaer" (endlich) heisst: jeder der drei
Orientierungen des Dreierschnitts hat genau eine schwere Flaeche.

403, §2:  exakte Formel fuer sum_y t_L(y), (1) in beiden Teilen,
          sum_{L besetzt} s_L = 2 sum_{F schwer} m_F,
          Verlust an Paaren <= 2q * #verworfen, R_* <= Verlust + sum binom(a_L,2).
406, §§2-3: P = sum_y C(W,2) = sum_F u_F v_F, sum_F (u_F+v_F) = (n-1)|M|,
          Achsbenutzung <= 1 + s, C_y <= sum binom(1+s,2), erklaerte Wege <= K h,
          Zaehlung der Paare, Paare mit gemeinsamer Achse, 2x2-Gitter, disjunkte Gitter.
"""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def read(path):
    return [tuple(map(int, l.split())) for l in (ROOT / path).read_text().splitlines()
            if l.strip() and not l.startswith("#")]


def drop(w, *idx):
    return tuple(a for k, a in enumerate(w) if k not in idx)


def run(name, q, rows, c, kappa, lift=1):
    n = q + 2
    S = set(rows)
    pts = None
    from itertools import product
    pts = list(product(range(q), repeat=n))
    # Flaechen: Schluessel (i, j, Rest), i < j.
    m = Counter()
    for w in rows:
        for i, j in combinations(range(n), 2):
            m[i, j, drop(w, i, j)] += 1

    def face(y, i, j):
        if i > j:
            i, j = j, i
        return (i, j, drop(y, i, j))

    heavy = {F for F, v in m.items() if v >= c}
    occ_line = {}                       # (i, Rest) -> Wort
    for w in rows:
        for i in range(n):
            key = (i, drop(w, i))
            assert key not in occ_line, "nicht geradeneinfach"
            occ_line[key] = w

    def line_s(i, y):
        return sum(face(y, i, j) in heavy for j in range(n) if j != i)

    s_line = {}
    for y in pts:
        for i in range(n):
            key = (i, drop(y, i))
            if key not in s_line:
                s_line[key] = line_s(i, y)
    usable = {L for L in occ_line if s_line[L] <= 2}
    # Identitaet: sum_{L besetzt} s_L = 2 sum_{F schwer} m_F.
    assert sum(s_line[L] for L in occ_line) == 2 * sum(m[F] for F in heavy)
    # Brauchbare besetzte Geraden je schwerer Flaeche und Richtung.
    ucount = Counter()
    for L in usable:
        i, rest = L
        w = occ_line[L]
        for j in range(n):
            if j != i and face(w, i, j) in heavy:
                ucount[face(w, i, j), i] += 1
    kept = {F for F in heavy if min(ucount[F, F[0]], ucount[F, F[1]]) >= kappa}
    disc = heavy - kept
    # t_L(y) und (1), zweiter Teil.
    h = {}
    t = defaultdict(int)
    for y in pts:
        if y in S:
            continue
        occ_dirs = [j for j in range(n) if (j, drop(y, j)) in occ_line]
        h[y] = len(occ_dirs)
        tot = Counter()
        for j in occ_dirs:
            if (j, drop(y, j)) not in usable:
                continue
            for l in range(n):
                if l != j and face(y, j, l) in kept:
                    tot[l] += 1
        for l, v in tot.items():
            t[l, drop(y, l), y] = v
        assert sum(tot.values()) <= 2 * h[y]
        assert all(v <= h[y] for v in tot.values())
        assert sum(v * v for v in tot.values()) <= 2 * h[y] ** 2
    for y in S:
        h[y] = 1
    # (1), erster Teil, als exakte Formel.
    tsum = Counter()
    for (l, rest, y), v in t.items():
        tsum[l, rest] += v
    a_line = {}
    checked = 0
    for L, sL in s_line.items():
        i, rest = L
        y0 = rest[:i] + (0,) + rest[i:]
        occupied = L in occ_line
        expect = 0
        a = 0
        for j in range(n):
            if j == i:
                continue
            F = face(y0, i, j)
            if F not in kept:
                continue
            a += 1
            expect += ucount[F, j]
            if occupied:
                w = occ_line[L]
                if (j, drop(w, j)) in usable:
                    expect -= 1
        a_line[L] = a
        assert tsum[L] == expect
        assert tsum[L] >= (kappa - occupied) * a
        checked += 1
    # Regulaere Paare (endliche Fassung) und Buchhaltung des Verwerfens.
    sec_heavy = Counter()
    for (i, j, rest) in heavy:
        for k in range(n):
            if k in (i, j):
                continue
            # Dreierschnitt: Achsen {i,j,k}, fester Rest ausserhalb.
            full = rest[:i] + (0,) + rest[i:]
            full = full[:j] + (0,) + full[j:]
            trip = tuple(sorted((i, j, k)))
            sec_heavy[trip, drop(full, *trip), (i, j)] += 1
    regular = set()
    by_sec = defaultdict(dict)
    for (trip, key, orient), v in sec_heavy.items():
        by_sec[trip, key][orient] = v
    for sec, d in by_sec.items():
        if len(d) == 3 and all(v == 1 for v in d.values()):
            regular.add(sec)
    Rstar = lost = lost_all = bound = 0
    for L, sL in s_line.items():
        i, rest = L
        y0 = rest[:i] + (0,) + rest[i:]
        hv = [j for j in range(n) if j != i and face(y0, i, j) in heavy]
        for j, k in combinations(hv, 2):
            trip = tuple(sorted((i, j, k)))
            if (trip, drop(y0, *trip)) not in regular:
                continue
            bad = face(y0, i, j) in disc or face(y0, i, k) in disc
            lost_all += bad
            if sL >= 3:
                Rstar += 1
                lost += bad
        if sL >= 3:
            bound += comb(a_line[L], 2)
    assert lost_all <= 2 * q * len(disc)
    assert Rstar <= lost + bound
    print(f"{name} c={c} kappa={kappa}: schwer={len(heavy)} behalten={len(kept)} "
          f"verworfen={len(disc)} regulaere Schnitte={len(regular)} R*={Rstar} "
          f"Verlust={lost_all}<=2q*{len(disc)} Schranke={lost}+{bound} "
          f"(1) an {checked} Geraden exakt")
    # ---- 406, §§2-3 ----
    Mset = {L for L, sL in s_line.items() if sL == 2 and L not in occ_line}
    path = {}
    for L in Mset:
        i, rest = L
        y0 = rest[:i] + (0,) + rest[i:]
        ends = [j for j in range(n) if j != i and face(y0, i, j) in heavy]
        path[L] = (i, frozenset([i] + ends), ends)
    W = Counter()
    at = defaultdict(list)
    for L in Mset:
        i, rest = L
        for a in range(q):
            y = rest[:i] + (a,) + rest[i:]
            at[y].append(L)
    P = sum(comb(len(v), 2) for v in at.values())
    u = Counter()
    for L in Mset:
        i, rest = L
        y0 = rest[:i] + (0,) + rest[i:]
        for j in range(n):
            if j != i:
                u[face(y0, i, j), i] += 1
    PF = 0
    for F in m.keys() | {F for F, _ in u}:
        PF += u[F, F[0]] * u[F, F[1]]
    assert P == PF
    assert sum(u.values()) == (n - 1) * len(Mset)
    clashes = 0
    for y, Ls in at.items():
        use = Counter()
        for L in Ls:
            for ax in path[L][1]:
                use[ax] += 1
        for ax, v in use.items():
            assert v <= 1 + s_line[ax, drop(y, ax)]
        Cy = sum(1 for L1, L2 in combinations(Ls, 2) if path[L1][1] & path[L2][1])
        assert Cy <= sum(comb(v, 2) for v in use.values())
        assert Cy <= sum(comb(1 + s_line[ax, drop(y, ax)], 2) for ax in use)
        clashes += Cy
        for K in (2, 3):
            expl = sum(1 for L in Ls if any(
                (j, drop(y, j)) in occ_line and s_line[j, drop(y, j)] <= K
                for j in path[L][2]))
            assert expl <= K * h[y]
    rect = disj = 0
    lines_in = defaultdict(list)
    for L in Mset:
        i, rest = L
        y0 = rest[:i] + (0,) + rest[i:]
        for j in range(n):
            if j != i:
                lines_in[face(y0, i, j), i].append(L)
    for F in {F for F, _ in lines_in}:
        A1, A2 = lines_in.get((F, F[0]), []), lines_in.get((F, F[1]), [])
        for a1, a2 in combinations(A1, 2):
            for b1, b2 in combinations(A2, 2):
                rect += 1
                if all(not (path[x][1] & path[z][1]) for x in (a1, a2) for z in (b1, b2)):
                    disj += 1
                    assert F not in heavy
    def sc(v):
        return f"{v}" if lift == 1 else f"{v} (= {v // lift} x {lift})"
    for v in (len(Mset), P, clashes, rect, disj):
        assert v % lift == 0
    print(f"  406: c={c} leere Grad-2-Geraden={sc(len(Mset))} Paare={sc(P)} "
          f"gemeinsame Achse={sc(clashes)} Gitter={sc(rect)} disjunkt={sc(disj)}")
    return (len(Mset) // lift, P // lift, clashes // lift, rect // lift, disj // lift)


ASTRA_406 = {  # aus scripts/fernziel/lemma_z_haeufung_astra/reference.txt
    ("344", 2): (736, 976, 928, 0, 0), ("344", 3): (64, 80, 80, 0, 0),
    ("352", 2): (800, 1072, 1008, 16, 0), ("352", 3): (32, 16, 16, 0, 0),
    ("4250", 2): (101, 135, 128, 9, 0), ("4250", 3): (2, 0, 0, 0, 0),
}


def main():
    if not __debug__:
        raise RuntimeError("ohne -O starten")
    data = [("344", 4, "scripts/fernziel/konstruktiv464/out/best_fam2_d3n0_B43_344.txt", 1),
            ("352", 4, "scripts/fernziel/konstruktiv464/out/best_fam1_fall2_B22_352.txt", 1),
            ("4250", 5, "results/phase7/CA_4250_5_7_5.txt", 125)]
    for name, q, path, lift in data:
        rows = read(path)
        for c, kappa in ((2, 1), (3, 2)):
            got = run(name, q, rows, c, kappa, lift)
            ref = ASTRA_406[name, c]
            print("  Vergleich mit Astra 406:", "gleich" if got == ref else f"ABWEICHUNG {ref}")


if __name__ == "__main__":
    main()
