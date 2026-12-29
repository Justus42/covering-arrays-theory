"""Gegenlese §3 (sichere Geraden durch einen Punkt), unabhängig von Astras
RREF-Aufzählung: Für jeden sicheren Punkt P werden die übrigen sicheren
Punkte nach der Geraden durch P gruppiert; eine Gerade durch P ist sicher
genau dann, wenn ihre p übrigen Punkte alle sicher sind.
Zusätzlich die duale Probe: Büschel V^⊥ einer sicheren Geraden enthält nur
Kubiken mit höchstens einer verschiedenen Nullstelle in F_p.
"""
import sys
from itertools import combinations, product


def norm(v, p):
    i = next(j for j in range(4) if v[j] % p)
    s = pow(v[i], -1, p)
    return tuple(x * s % p for x in v)


def points(p):
    return [norm(v, p) for v in product(range(p), repeat=4)
            if any(v) and v[next(j for j in range(4) if v[j])] == 1]


def run(p):
    pts = points(p)
    assert len(pts) == p**3 + p**2 + p + 1
    cols = [(1, a, a*a % p, a**3 % p) for a in range(p)]
    S = set()
    for x, y in combinations(cols, 2):
        S.add(norm(y, p))
        for t in range(p):
            S.add(norm(tuple(a + t*b for a, b in zip(x, y)), p))
    safe = [P for P in pts if P not in S]
    through = {}
    for P in safe:
        i = next(j for j in range(4) if P[j])   # P[i] == 1
        groups = {}
        for Q in safe:
            if Q == P:
                continue
            d = norm(tuple((Q[j] - Q[i]*P[j]) % p for j in range(4)), p)
            groups[d] = groups.get(d, 0) + 1
        k = 0
        for d, c in groups.items():
            if c == p:
                k += 1
        through[P] = k
    nsafe = sum(through.values()) // (p + 1)
    mx = max(through.values()) if through else 0
    # Zahl der Punkte mit 3 sicheren Geraden
    n3 = sum(1 for v in through.values() if v >= 3)
    return len(safe), nsafe, mx, n3


def dual_check(p):
    """Zählt Büschel (2-dim Formenräume) mit nur 'freien' Kubiken.
    Liefert dieselbe Zahl sicherer Geraden über die Dualität."""
    def nroots(u):
        return sum(1 for t in range(p) if (u[0] + u[1]*t + u[2]*t*t + u[3]*t**3) % p == 0)
    forms = points(p)
    free = {u for u in forms if nroots(u) <= 1}
    cnt = 0
    seen = set()
    fl = sorted(free)
    idx = {u: i for i, u in enumerate(fl)}
    for a in fl:
        for b in fl:
            if idx[b] <= idx[a]:
                continue
            pen = frozenset([a, b] + [norm(tuple((x + t*y) % p for x, y in zip(a, b)), p) for t in range(1, p)])
            if pen in seen:
                continue
            if all(f in free for f in pen):
                seen.add(pen)
    return len(seen)


def plane_x0(p):
    """Nebenbefund zu Nachtrag 343, F1: sichere Geraden in der Ebene x0 = 0
    und ihre Verteilung auf Punkte (insbesondere P_inf = (0,0,0,1))."""
    pts = [P for P in points(p) if P[0] == 0]
    cols = [(1, a, a*a % p, a**3 % p) for a in range(p)]
    S = set()
    for x, y in combinations(cols, 2):
        S.add(norm(y, p))
        for t in range(p):
            S.add(norm(tuple(a + t*b for a, b in zip(x, y)), p))
    safe = {P for P in pts if P not in S}
    lines = set()
    for a, b in combinations(pts, 2):
        lines.add(frozenset([a] + [norm(tuple((x + t*y) % p for x, y in zip(b, a)), p)
                                   for t in range(p)]))
    sl = [L for L in lines if L <= safe]
    cnt = {}
    for L in sl:
        for P in L:
            cnt[P] = cnt.get(P, 0) + 1
    pinf = cnt.get((0, 0, 0, 1), 0)
    return len(sl), max(cnt.values()) if cnt else 0, pinf


if __name__ == "__main__":
    for p in map(int, sys.argv[1:] or ["13", "19"]):
        ns, nl, mx, n3 = run(p)
        extra = ""
        if p <= 13:
            extra = f" dual={dual_check(p)}"
        print(f"p={p} p%3={p % 3} sichere_Punkte={ns} sichere_Geraden={nl} "
              f"max_durch_Punkt={mx} Punkte_mit_>=3={n3}{extra}")
        if p == 11:
            nl0, mx0, pinf = plane_x0(p)
            print(f"p={p} Ebene x0=0: sichere_Geraden={nl0} max_durch_Punkt={mx0} durch_P_inf={pinf}")
