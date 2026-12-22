#!/usr/bin/env python3
"""Nebenklassencodes C = { c in F_p^n : H c in S }.

U = ker H ist ein linearer MDS-Code [n, t-1], die Spalten g_1..g_n von H bilden einen
n-Bogen in PG(r-1, p), r = n-t+1, und S ist eine p-Menge in F_p^r. C ist genau dann ein
(n, p^t, n-t+1)-MDS-Code, wenn jedes Funktional, das auf r-1 der g_j verschwindet,
auf S injektiv ist (Satz T). nebenklassen.c zaehlt alle solchen S mit 0 in S.

Teile:
  A  t = 3, n = 5, p = 5, 7, 11, 13: alle Klassen von U (5-Mengen in PG(1, p) bis auf PGL(2, p))
  B  p = 11, t = 3, n = 6 und n = 7 (r = 4, 5)
  C  p = 11, t = 4, n = 6 (r = 3): alle normierten 6-Boegen in PG(2, 11)
  D  Probe des Kriteriums fuer zyklische Tripel an expliziten Codes (rohe Pruefung)
Aufruf: familie.py [A] [B] [C] [D]   (ohne Argument: alle)
"""
import itertools
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "nebenklassen")


# ---------- lineare Algebra ueber F_p ----------
def rref(rows, p):
    rows = [list(r) for r in rows]
    piv = []
    rank = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        k = next((i for i in range(rank, len(rows)) if rows[i][col] % p), None)
        if k is None:
            continue
        rows[rank], rows[k] = rows[k], rows[rank]
        inv = pow(rows[rank][col], p - 2, p)
        rows[rank] = [x * inv % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rank])]
        piv.append(col)
        rank += 1
    return rows[:rank], piv


def rank(rows, p):
    return len(rref(rows, p)[1]) if rows else 0


def nullspace(rows, p):
    ncol = len(rows[0])
    red, piv = rref(rows, p)
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncol
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-red[i][f]) % p
        basis.append(v)
    return basis


# ---------- Instanzen ----------
def functionals(H, p):
    """Je (r-1)-Menge T von Spalten das Funktional mit Kern <g_T>. None, falls kein Bogen."""
    r, n = len(H), len(H[0])
    cols = [[H[i][j] for i in range(r)] for j in range(n)]
    out = []
    for T in itertools.combinations(range(n), r - 1):
        ns = nullspace([cols[j] for j in T], p)
        if len(ns) != 1:
            return None
        lam = ns[0]
        if any(sum(a * b for a, b in zip(lam, cols[j])) % p == 0
               for j in range(n) if j not in T):
            return None
        out.append((T, lam))
    return out


def run(p, r, fun):
    inp = f"{p} {r} {len(fun)}\n" + "\n".join(" ".join(map(str, lam)) for _, lam in fun) + "\n"
    res = subprocess.run([BIN], input=inp, capture_output=True, text=True, check=True)
    sols, counts = [], None
    for line in res.stdout.splitlines():
        w = line.split()
        if w[0] == "S":
            sols.append((int(w[1]), [int(x) for x in w[2:]]))
        elif w[0] == "ZAHL":
            counts = [int(x) for x in w[1:]]
    return sols, counts


def digits(x, p, r):
    out = []
    for _ in range(r):
        out.append(x % p)
        x //= p
    return out


def cyclic_free(S, H, p):
    """Kriterium aus Satz T: fuer jede (r-2)-Menge T ist <S> + <g_T> der ganze Raum."""
    r, n = len(H), len(H[0])
    cols = [[H[i][j] for i in range(r)] for j in range(n)]
    pts = [digits(x, p, r) for x in S]
    for T in itertools.combinations(range(n), r - 2):
        if rank(pts + [cols[j] for j in T], p) < r:
            return False
    return True


def code_from(S, H, p):
    """C = { c : H c in S } explizit (S ohne den Punkt 0 gegeben)."""
    r, n = len(H), len(H[0])
    U = nullspace(H, p)
    # Rechtsinverse auf den ersten r Spalten
    cols = [[H[i][j] for i in range(r)] for j in range(n)]
    lifts = []
    for x in [0] + list(S):
        s = digits(x, p, r)
        # loese sum_{j<r} a_j g_j = s
        aug = [[cols[j][i] for j in range(r)] + [s[i]] for i in range(r)]
        red, piv = rref(aug, p)
        assert piv == list(range(r))
        lifts.append([red[i][r] for i in range(r)] + [0] * (n - r))
    code = []
    for coeff in itertools.product(range(p), repeat=len(U)):
        u = [sum(c * U[k][j] for k, c in enumerate(coeff)) % p for j in range(n)]
        for l in lifts:
            code.append(tuple((a + b) % p for a, b in zip(u, l)))
    return code


def group_isotopic(words, cols, p):
    u, v, w = cols
    L = [[None] * p for _ in range(p)]
    for c in words:
        L[c[u]][c[v]] = c[w]
    inv0 = [0] * p
    for y in range(p):
        inv0[L[0][y]] = y
    Q = {tuple(L[x][inv0[s]] for s in range(p)) for x in range(p)}
    return all(tuple(f[g[s]] for s in range(p)) in Q for f in Q for g in Q)


def brute(code, p, t):
    """(MDS?, Zahl zyklischer Tripel, Zahl aller Tripel) durch rohe Pruefung."""
    n = len(code[0])
    mds = len(code) == p ** t and all(
        len({tuple(c[i] for i in T) for c in code}) == p ** t
        for T in itertools.combinations(range(n), t))
    cyc = tot = 0
    for I in itertools.combinations(range(n), t - 2):
        rest = [j for j in range(n) if j not in I]
        buckets = {}
        for c in code:
            buckets.setdefault(tuple(c[i] for i in I), []).append(c)
        for words in buckets.values():
            for T in itertools.combinations(rest, 3):
                tot += 1
                cyc += group_isotopic(words, T, p)
    return mds, cyc, tot


# ---------- Klassen von Punktmengen in PG(1, p) ----------
def pgl2_classes(p, n):
    pts = list(range(p)) + [p]            # p steht fuer unendlich

    def act(m, x):
        a, b, c, d = m
        if x == p:
            return a * pow(c, p - 2, p) % p if c % p else p
        den = (c * x + d) % p
        return (a * x + b) * pow(den, p - 2, p) % p if den else p

    mats = [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p)
            if (a * d - b * c) % p and (c == 1 or (c == 0 and d == 1))]
    perms = {tuple(act(m, x) for x in pts) for m in mats}
    seen, reps = set(), []
    for T in itertools.combinations(pts, n):
        if T in seen:
            continue
        orb = {tuple(sorted(g[x] for x in T)) for g in perms}
        seen |= orb
        reps.append((T, len(orb)))
    return reps


def H_from_points(tau, p):
    """Pruefmatrix des [n, 2]-Codes der Auswertungen linearer Polynome an tau."""
    G = [[1 if x != p else 0 for x in tau], [x if x != p else 1 for x in tau]]
    return nullspace(G, p)


def summarize(sols, H, p):
    planar = sum(1 for d, _ in sols if d == 2)
    free = sum(1 for d, S in sols if cyclic_free(S, H, p))
    return planar, len(sols) - planar, free


# ---------- Teile ----------
def teil_A():
    print("== A: t = 3, n = 5 (r = 3): alle S je Klasse von U ==")
    print("p | Klasse tau | Bahn | Geraden | eben | nicht eben | ohne zykl. Tripel | Knoten")
    for p in (5, 7, 11, 13):
        for tau, orb in pgl2_classes(p, 5):
            H = H_from_points(tau, p)
            fun = functionals(H, p)
            sols, cnt = run(p, 3, fun)
            planar, nonpl, free = summarize(sols, H, p)
            print(f"{p} | {tau} | {orb} | {cnt[0]} | {planar} | {nonpl} | {free} | {cnt[-1]}")


def teil_B():
    p = 11
    for n in (6, 7):
        r = n - 2
        print(f"== B: p = 11, t = 3, n = {n} (r = {r}) ==")
        print("Klasse tau | Bahn | Geraden | Loesungen der Dimension 2.. | ohne zykl. Tripel | Knoten")
        for tau, orb in pgl2_classes(p, n):
            H = H_from_points(tau, p)
            fun = functionals(H, p)
            sols, cnt = run(p, r, fun)
            free = sum(1 for d, S in sols if cyclic_free(S, H, p))
            print(f"{tau} | {orb} | {cnt[0]} | {cnt[1:-1]} | {free} | {cnt[-1]}", flush=True)


def arcs6(p):
    frame = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    cand = [(1, a, b) for a in range(2, p) for b in range(2, p) if a != b]
    for P, Q in itertools.combinations(cand, 2):
        pts = frame + [P, Q]
        if all(rank([list(x) for x in T], p) == 3 for T in itertools.combinations(pts, 3)):
            yield pts


def teil_C():
    p = 11
    print("== C: p = 11, t = 4, n = 6 (r = 3): alle normierten 6-Boegen ==")
    tot = nl = fr = 0
    lines = {}
    for pts in arcs6(p):
        H = [[q[i] for q in pts] for i in range(3)]
        fun = functionals(H, p)
        sols, cnt = run(p, 3, fun)
        tot += 1
        lines[cnt[0]] = lines.get(cnt[0], 0) + 1
        if sols:
            nl += 1
            free = sum(1 for d, S in sols if cyclic_free(S, H, p))
            fr += free
            print(f"  Bogen {pts[4:]}: nichtlineare S: {len(sols)}, ohne zykl. Tripel: {free}")
    print(f"Boegen: {tot}, mit nichtlinearem S: {nl}, S ohne zyklisches Tripel insgesamt: {fr}")
    print("Zahl der Geraden je Bogen (Wert: Haeufigkeit):", dict(sorted(lines.items())))


def teil_D():
    print("== D: Kriterium gegen rohe Pruefung, t = 3, n = 5, p = 11 und 13 ==")
    done = 0
    for p in (11, 13):
        for tau, orb in pgl2_classes(p, 5):
            H = H_from_points(tau, p)
            fun = functionals(H, p)
            sols, cnt = run(p, 3, fun)
            seen = set()
            for d, S in sols:
                key = (d, cyclic_free(S, H, p))
                if key in seen:
                    continue
                seen.add(key)
                mds, cyc, tot = brute(code_from(S, H, p), p, 3)
                ok = mds and ((cyc == 0) == key[1])
                print(f"  p = {p}, tau = {tau}, dim S = {d}, Kriterium zyklenfrei = {key[1]}: "
                      f"MDS = {mds}, zyklisch {cyc}/{tot} -> {'OK' if ok else 'FEHLER'}")
                done += 1
    print(f"geprueft: {done}")


if __name__ == "__main__":
    teile = sys.argv[1:] or ["A", "B", "C", "D"]
    if not os.path.exists(BIN):
        subprocess.run(["gcc", "-O2", "-o", BIN, os.path.join(HERE, "nebenklassen.c")], check=True)
    for x in teile:
        {"A": teil_A, "B": teil_B, "C": teil_C, "D": teil_D}[x]()
