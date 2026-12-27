"""Raummodell (Korang 3): Sekantenbedingung, Klebeschritt aus §4, Kegelschnitt,
Beispiel (1,t,t^3).  Python 3, Standardbibliothek, deterministisch."""
import itertools
import math
import random


def norm(v, p):
    for c in v:
        if c % p:
            inv = pow(c, -1, p)
            return tuple(x * inv % p for x in v)
    return None


def cross(a, b, p):
    return ((a[1] * b[2] - a[2] * b[1]) % p, (a[2] * b[0] - a[0] * b[2]) % p,
            (a[0] * b[1] - a[1] * b[0]) % p)


def all_points(p):
    return [v for v in itertools.product(range(p), repeat=3) if norm(v, p) == v]


def secant_data(K, p):
    """m_k je Spalte, Menge der Sekanten (Normalen), Z(K)."""
    m = []
    secs = set()
    for i, k in enumerate(K):
        lines = {norm(cross(k, l, p), p) for j, l in enumerate(K) if j != i}
        m.append(len(lines))
        secs |= lines
    Kset = set(K)
    on_sec = set()
    for n in secs:
        for v in all_points(p):
            if sum(a * b for a, b in zip(n, v)) % p == 0:
                on_sec.add(v)
    Z = [v for v in all_points(p) if v not in on_sec and v not in Kset]
    return m, secs, Z


def b_cond(p, D):
    if D <= 2:
        return math.ceil(p / 3 + 2 * D + 3)
    return math.ceil(p / 3 + 10 * (D + 1) ** 2 * math.sqrt(p))


def families(p):
    yield "Kegelschnitt (1,t,t^2)", [(1, t, t * t % p) for t in range(p)]
    yield "(1,t,t^3)", [(1, t, pow(t, 3, p)) for t in range(p)]
    yield "(1,t,t^((p+1)/2))", [(1, t, pow(t, (p + 1) // 2, p)) for t in range(p)]


def spanning(K, p):
    a = K[0]
    for b in K[1:]:
        n = cross(a, b, p)
        if any(n):
            return any(sum(x * y for x, y in zip(n, c)) % p for c in K)
    return False


def random_K(p, rng):
    pts = all_points(p)
    while True:
        K = rng.sample(pts, p)
        if spanning(K, p):
            return K


def stats():
    print("== (a) Sekantenbedingung: m_k = Zahl der Sekanten durch die Spalte k ==")
    print("   b(D) = ceil(p/3+2D+3) fuer D<=2, ceil(p/3+10(D+1)^2 sqrt p) sonst;")
    print("   Bedingung: mindestens b Spalten mit m_k >= b.")
    for p in (11, 13, 17):
        print(f" p={p}: b(1)={b_cond(p,1)} b(2)={b_cond(p,2)} b(3)={b_cond(p,3)}")
        for name, K in families(p):
            m, secs, Z = secant_data(K, p)
            good = {D: sum(x >= b_cond(p, D) for x in m) for D in (1, 2, 3)}
            ok = {D: good[D] >= b_cond(p, D) for D in (1, 2, 3)}
            print(f"   {name}: m_k min/max={min(m)}/{max(m)}, |Z(K)|={len(Z)}, "
                  f"reiche Spalten (2m_k>=p+4, d=2)={sum(2*x >= p+4 for x in m)}, "
                  f"Bedingung D=1/2/3: {ok[1]}/{ok[2]}/{ok[3]}")
        rng = random.Random(p)
        cnt = {1: 0, 2: 0}
        mins, maxs, rich, zs = [], [], 0, 0
        N = 200
        for _ in range(N):
            K = random_K(p, rng)
            m, secs, Z = secant_data(K, p)
            mins.append(min(m))
            maxs.append(max(m))
            rich += sum(2 * x >= p + 4 for x in m) >= 2
            zs += len(Z) > 0
            for D in (1, 2):
                cnt[D] += sum(x >= b_cond(p, D) for x in m) >= b_cond(p, D)
        print(f"   {N} zufaellige spannende K: m_k min {min(mins)}, max {max(maxs)}, "
              f"mittl. Minimum {sum(mins)/N:.1f}; Bedingung D=1: {cnt[1]}, D=2: {cnt[2]}; "
              f"zwei reiche Spalten (d=2): {rich}; Z(K) nicht leer: {zs}")
    print(" Groessere p, nur m_k (zufaellige K, je 3 Stichproben):")
    for p in (53, 101):
        rng = random.Random(p)
        for _ in range(3):
            K = random_K(p, rng)
            m = []
            for i, k in enumerate(K):
                m.append(len({norm(cross(k, l, p), p) for j, l in enumerate(K) if j != i}))
            print(f"   p={p}: m_k/p min={min(m)/p:.3f} mittel={sum(m)/p/p:.3f}; "
                  f"Spalten mit m_k>=b(2)={b_cond(p,2)}: {sum(x >= b_cond(p,2) for x in m)}")
    for D in (1, 2, 3, 4):
        # kleinste Primzahl-Schranke, ab der b(D) <= (1-1/e) p (typisches m_k zufaelliger K)
        p = 5
        while b_cond(p, D) > (1 - math.exp(-1)) * p:
            p += 1
        q = 5
        while b_cond(q, D) > (q - 1) // 2:
            q += 1
        print(f"   D={D}: b(D) <= 0.632p erst ab p ~ {p}; (1,t,t^3) (m_k >= (p-1)/2) erfuellt die Bedingung ab p ~ {q}")


def gluing():
    print("== (b) Klebeschritt §4: G = T^2 - (u2^2 - 4 u1 u3), Spalten (1,t,t^2) ==")
    for p in (11, 13, 17):
        K = [(1, t, t * t % p) for t in range(p)]
        Delta = lambda u: (u[1] * u[1] - 4 * u[0] * u[2]) % p

        def pencil_roots(t):
            # P_k = {u : u1 + t u2 + t^2 u3 = 0}, Basis e = (-t,1,0), f = (-t^2,0,1)
            # auf P_k gilt Delta = (u2 + 2 t u3)^2; Wurzeln T = +-(u2 + 2 t u3)
            return [lambda u, s=s, t=t: s * (u[1] + 2 * t * u[2]) % p for s in (1, -1)]
        # 1. Zerfall auf jedem Buesche P_k (alle u in P_k)
        for t in range(p):
            for a, b in itertools.product(range(p), repeat=2):
                u = ((-t * a - t * t * b) % p, a, b)
                for r in pencil_roots(t):
                    assert (r(u) ** 2 - Delta(u)) % p == 0
        # 2. Zerfall an jeder Sekantennormalen (Werte +-(s-t))
        for s, t in itertools.combinations(range(p), 2):
            u = (s * t % p, -(s + t) % p, 1)
            assert Delta(u) == (s - t) ** 2 % p
        # 3. G absolut irreduzibel: Delta hat Rang 3 (Determinante der Gram-Matrix)
        M = [[0, 0, -2], [0, 1, 0], [-2, 0, 0]]
        det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
               - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
               + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])) % p
        assert det
        # 4. Der Schluss aus §4: kompatible Wurzelpaare auf P_a, P_c -> Kandidaten z;
        #    trifft eine Kandidatenform eine Wurzel auf P_k fuer k ausserhalb ac?
        hits = 0
        trials = 0
        for ia, ic in itertools.combinations(range(p), 2):
            cands = set()
            # z ist Linearform auf dem Formenraum = Punkt z in F_p^3 (u -> u.z)
            for z in itertools.product(range(p), repeat=3):
                ok = True
                for t in (ia, ic):
                    f = pencil_roots(t)
                    vals = [tuple(f[i]((((-t * a - t * t * b) % p), a, b)) for a, b in ((1, 0), (0, 1)))
                            for i in range(2)]
                    zval = tuple(sum(x * y for x, y in zip(((-t * a - t * t * b) % p, a, b), z)) % p
                                 for a, b in ((1, 0), (0, 1)))
                    if zval not in vals:
                        ok = False
                        break
                if ok:
                    cands.add(z)
            for ik in range(p):
                if ik in (ia, ic):
                    continue
                trials += 1
                f = pencil_roots(ik)
                vals = [tuple(f[i]((((-ik * a - ik * ik * b) % p), a, b)) for a, b in ((1, 0), (0, 1)))
                        for i in range(2)]
                for z in cands:
                    zval = tuple(sum(x * y for x, y in zip(((-ik * a - ik * ik * b) % p, a, b), z)) % p
                                 for a, b in ((1, 0), (0, 1)))
                    if zval in vals:
                        hits += 1
                        break
            if ia >= 1:
                break  # zwei Startpaare genuegen
        print(f" p={p}: Zerfall auf allen {p} Bueschen und allen {p*(p-1)//2} Sekantennormalen, "
              f"G absolut irreduzibel; Kandidatenformen je Startpaar 4; "
              f"Bueschel ausserhalb ac mit passender Kandidatenwurzel: {hits}/{trials}")


def conic_search(p, d, j):
    """Vollstaendige Suche: W = (g ohne M) u E, g = {(0,0,z)}, 0 in M, |M| = j,
    |E| = d + j, (B) fuer alle Sekanten und Werte in M, (G).  Zaehlt Loesungen."""
    secs = list(itertools.combinations(range(p), 2))
    S = len(secs)
    sols = 0
    for Mrest in itertools.combinations(range(1, p), j - 1):
        M = (0,) + Mrest
        cands = []
        for e in itertools.product(range(p), repeat=3):
            if e[0] == 0 and e[1] == 0:
                continue
            # (G) gegen g: e - (0,0,z) Vielfaches von (1,a,a^2) nur fuer z = e2 - e1^2/e0 in M
            if e[0] and (e[2] - e[1] * e[1] * pow(e[0], -1, p)) % p not in M:
                continue
            cov = 0
            for mi, mu in enumerate(M):
                for si, (s, t) in enumerate(secs):
                    if (s * t * e[0] - (s + t) * e[1] + e[2] - mu) % p == 0:
                        cov |= 1 << (mi * S + si)
            cands.append((e, cov))
        full = (1 << (j * S)) - 1
        maxc = max(bin(c).count("1") for _, c in cands)

        def colin(a, b):
            v = [(x - y) % p for x, y in zip(a, b)]
            if v[0] == 0:
                return False
            inv = pow(v[0], -1, p)
            t = v[1] * inv % p
            return v[2] * inv % p == t * t % p

        def dfs(chosen, covered, k):
            nonlocal sols
            if covered == full:
                pts = [c for c, _ in chosen]
                if all(not colin(a, b) for a, b in itertools.combinations(pts, 2)):
                    sols += 1
                return
            if k == 0 or bin(full & ~covered).count("1") > k * maxc:
                return
            low = (~covered) & (covered + 1)
            for e, cov in cands:
                if cov & low and all(e != c for c, _ in chosen):
                    dfs(chosen + [(e, cov)], covered | cov, k - 1)
        dfs([], 0, d + j)
    return sols


def conic_budget():
    print("== (c) Kegelschnitt: reine W-Schichten nach Satz 6 und Paarbudget ==")
    print("   W = (g ohne M) u E, g Gerade der Richtung N=(0,0,1), |M| = j in 1..d, |E| = d+j.")
    print("   Notwendig: C(p,2) <= (d+j) * (max. Deckung je Punkt und Wert).")
    for p in (11, 13, 17):
        K = [(1, t, t * t % p) for t in range(p)]
        m, secs, Z = secant_data(K, p)
        maxcover = 0
        for e in itertools.product(range(p), repeat=3):
            if e[0] == 0 and e[1] == 0:
                continue
            vals = [0] * p
            for s, t in itertools.combinations(range(p), 2):
                vals[(s * t * e[0] - (s + t) * e[1] + e[2]) % p] += 1
            maxcover = max(maxcover, max(vals))
        for d in (2, 3):
            open_j = [j for j in range(1, d + 1) if (d + j) * maxcover >= p * (p - 1) // 2]
            res = {j: conic_search(p, d, j) for j in open_j}
            print(f"   p={p} d={d}: Z(K)={Z}, max. Deckung={maxcover}, durch Zaehlung offen: "
                  f"j={open_j or 'keines'}; Suche: {res or '-'}")
    print(f"   Positivkontrolle (ausserhalb Satz 6): p=5, d=3, j=1: {conic_search(5, 3, 1)} Loesungen")


def cubic_example():
    print("== (d) K = (1,t,t^3) ==")
    for p in (11, 13, 17, 19):
        K = [(1, t, pow(t, 3, p)) for t in range(p)]
        m, secs, Z = secant_data(K, p)
        slopes = [len({(s * s + s * t + t * t) % p for s in range(p) if s != t}) for t in range(p)]
        assert slopes == m
        print(f"   p={p}: m_k(t=0)={m[0]}, m_k(t!=0) in {sorted(set(m[1:]))}, "
              f"|Z(K)|={len(Z)}, Sekanten={len(secs)}")


if __name__ == "__main__":
    stats()
    gluing()
    conic_budget()
    cubic_example()
