"""Ebenes Modell: Hilfsfunktionen (Richtungsmengen, PGL(2,p)-Bahnen,
Realisierbarkeit als D_K, Ueberdeckungszahl tau_W) und Uebersicht.

Umformulierung (p prim): Ist |D| >= (p+3)/2, so bestimmt eine konfliktfreie
p-Teilmenge von W nur Richtungen ausserhalb D, also hoechstens (p-1)/2
Richtungen; nach Rédei (Lovász-Schrijver) ist sie eine Gerade.  Also
    tau_W = d  <=>  W enthaelt eine volle affine Gerade mit Richtung nicht in D.
Fuer |D| > (p-1)/2 + d hat W u (l_inf ohne D) weniger als 3(p+1)/2 Punkte
und enthaelt nach Blokhuis eine Gerade; offen ist nur
(p+3)/2 <= |D| <= (p-1)/2 + d.  Python 3, Standardbibliothek."""
import itertools
import random

INF = None  # vertikale Richtung


def directions(p):
    return list(range(p)) + [INF]


def lines(p, s):
    """Alle p Geraden der Richtung s als Listen von Punktindizes x*p+y."""
    out = []
    for c in range(p):
        if s is INF:
            out.append([c * p + y for y in range(p)])
        else:
            out.append([x * p + (s * x + c) % p for x in range(p)])
    return out


def pgl_perms(p):
    """PGL(2,p) als Permutationen von P^1 = {0..p-1, p=inf}."""
    perms = set()
    for a, b, c, d in itertools.product(range(p), repeat=4):
        if (a * d - b * c) % p == 0:
            continue
        perm = []
        for z in range(p + 1):
            if z == p:
                num, den = a, c
            else:
                num, den = (a * z + b) % p, (c * z + d) % p
            perm.append(p if den == 0 else num * pow(den, -1, p) % p)
        perms.add(tuple(perm))
    return sorted(perms)


def orbit_reps(p, m, perms):
    seen = set()
    reps = []
    for sub in itertools.combinations(range(p + 1), m):
        mask = sum(1 << z for z in sub)
        if mask in seen:
            continue
        reps.append(sub)
        for g in perms:
            seen.add(sum(1 << g[z] for z in sub))
    return reps


def det_dirs(p, phi):
    return sorted({(phi[x] - phi[y]) * pow(x - y, -1, p) % p
                   for x in range(p) for y in range(p) if x != y})


def canon(p, D, perms):
    return min(tuple(sorted(g[z] for z in D)) for g in perms)


def tau(p, D, W):
    """Kleinste Knotenueberdeckung des Konfliktgraphen (brute force); D mit p = inf."""
    Dset = set(D)
    pts = [(i // p, i % p) for i in W]

    def dirkey(a, b):
        if a[0] == b[0]:
            return p
        return (b[1] - a[1]) * pow(b[0] - a[0], -1, p) % p
    E = [(i, j) for i, j in itertools.combinations(range(len(pts)), 2)
         if dirkey(pts[i], pts[j]) in Dset]
    for k in range(len(pts) + 1):
        for C in itertools.combinations(range(len(pts)), k):
            Cs = set(C)
            if all(i in Cs or j in Cs for i, j in E):
                return k


def realizable(p, D, perms):
    """Gibt es p Punkte in AG(2,p), die genau die Richtungen D bestimmen?
    Abbildung g mit einer Nicht-D-Richtung nach inf; dann ist K ein Graph,
    phi(0) = 0, Tiefensuche ueber phi(1), ..., phi(p-1)."""
    Dset = set(D)
    out = next(z for z in range(p + 1) if z not in Dset)
    g = next(g for g in perms if g[out] == p)
    Dm = {g[z] for z in D}
    phi = [0]

    def dfs():
        x = len(phi)
        if x == p:
            got = {(phi[a] - phi[b]) * pow(a - b, -1, p) % p
                   for a in range(p) for b in range(a)}
            return list(phi) if got == Dm else None
        for y in range(p):
            if all((y - phi[b]) * pow(x - b, -1, p) % p in Dm for b in range(x)):
                phi.append(y)
                r = dfs()
                if r:
                    return r
                phi.pop()
        return None
    return dfs()


def main():
    for p in (11, 13, 17):
        perms = pgl_perms(p)
        print(f"p={p}: |PGL(2,p)|={len(perms)}")
        for name, k in (("x^((p+1)/2)", (p + 1) // 2), ("x^3", 3), ("x^2", 2)):
            D = det_dirs(p, [pow(x, k, p) for x in range(p)])
            print(f"  K=Graph({name}): |D_K|={len(D)}")
        rng = random.Random(p)
        sizes = [len(det_dirs(p, [rng.randrange(p) for _ in range(p)])) for _ in range(200)]
        print(f"  200 zufaellige K=Graph(f): |D_K| min {min(sizes)}, max {max(sizes)}")
        for m in range((p + 3) // 2, (p + 5) // 2 + 1):
            reps = orbit_reps(p, m, perms)
            real = [D for D in reps if realizable(p, D, perms) is not None]
            print(f"  |D|={m}: {len(reps)} PGL-Bahnen, davon als D_K realisierbar: {len(real)}")
            if m == (p + 3) // 2:
                c = canon(p, det_dirs(p, [pow(x, (p + 1) // 2, p) for x in range(p)]), perms)
                assert len(real) == 1 and canon(p, real[0], perms) == c


if __name__ == "__main__":
    main()
