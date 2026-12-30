"""Huerde A (Fall C) und Huerde B1 (Fall D'): Zaehlungleichungen fuer jedes ell.

Modell (Spalte c = 0, Projektion laengs k_0): Formen u in H_0 <-> g = (g0, g1, g2),
f_u(x) = x*g(x); Vektoren e in A = E/<k_0> mit u(e) = e.g; d_b = (b, b^2, b^3).
Frei: f_u(b) != 0 fuer alle b != 0 (projektiv f = 3 + p(p-1)/2 Formen).
N(g) = prod_{b != 0} f_u(b).  Defekt ell(g) = v.g mit v in A, v != 0.
Fuer jedes projektive v (Bahnvertreter unter x -> a x, Gegenprobe bei p = 13 voll):
  phi = #{g frei : v.g = 0}
  Z   = #{g frei : v.g != 0, grad(ell N)(g) = 0}  (Obermenge der Formen mit V(u) = 0)
  G   = max_e #{g frei : v.g != 0, ell(g) N(g) = +-e.g}
Ungleichungen (Dokument §2-§4); Widerspruch, wenn Rest > 0:
  C, tau=0: f - (G + 2p + 2 + 2Z + min(Z,4) + 4phi - 3)
  C, tau=1: f - (p + 1 + 2Z + 4phi - 6)
  C, tau=2: f - (Z + 2phi - 3)
  D', tau=0: f - (2p + 1 + 2Z + 4phi)
  D', tau=1: f - (p + 1 + 2Z + 4phi - 6)
Nur Standardbibliothek.
"""
from itertools import product


def proj_points(p):
    out = []
    for t in product(range(p), repeat=3):
        nz = [x for x in t if x]
        if nz and nz[0] == 1:
            out.append(t)
    return out


def setup(p):
    inv = lambda x: pow(x % p, p - 2, p)
    P = proj_points(p)
    free, N, Psi = [], {}, {}
    for g in P:
        vals = [(g[0]*b + g[1]*b*b + g[2]*b**3) % p for b in range(1, p)]
        if all(vals):
            free.append(g)
            n = 1
            for x in vals:
                n = n*x % p
            N[g] = n
            ps = [0, 0, 0]
            for b, x in zip(range(1, p), vals):
                ix = inv(x)
                for i in range(3):
                    ps[i] = (ps[i] + pow(b, i + 1, p)*ix) % p
            Psi[g] = tuple(ps)
    assert len(free) == 3 + p*(p - 1)//2
    return P, free, N, Psi


def normp(v, p):
    i = next(j for j in range(3) if v[j])
    s = pow(v[i], p - 2, p)
    return tuple(x*s % p for x in v)


def orbit_reps(P, p):
    seen, reps = set(), []
    for v in P:
        if v in seen:
            continue
        orb = set()
        for a in range(1, p):
            ia = pow(a, p - 2, p)
            orb.add(normp((v[0]*ia % p, v[1]*ia*ia % p, v[2]*pow(ia, 3, p) % p), p))
        seen |= orb
        reps.append((v, orb))
    return reps


def stats(v, p, free, N, Psi):
    phi = 0
    F1 = []
    for g in free:
        l = (v[0]*g[0] + v[1]*g[1] + v[2]*g[2]) % p
        if l == 0:
            phi += 1
        else:
            F1.append((g, l))
    Z = sum(1 for g, l in F1 if all((v[i] + l*Psi[g][i]) % p == 0 for i in range(3)))
    cnt = [0]*(p**3)
    pp = p*p
    for g, l in F1:
        r = l*N[g] % p
        j = next(i for i in range(3) if g[i])
        o = [i for i in range(3) if i != j]
        ig = pow(g[j], p - 2, p)
        w = [1, p, pp]
        for rr in (r, (-r) % p):
            for a in range(p):
                base = (rr - a*g[o[0]]) % p
                for b in range(p):
                    ej = (base - b*g[o[1]])*ig % p
                    cnt[a*w[o[0]] + b*w[o[1]] + ej*w[j]] += 1
    return phi, Z, max(cnt)


def slacks(p, f, phi, Z, G):
    return (f - (G + 2*p + 2 + 2*Z + min(Z, 4) + 4*phi - 3),
            f - (p + 1 + 2*Z + 4*phi - 6),
            f - (Z + 2*phi - 3),
            f - (2*p + 1 + 2*Z + 4*phi),
            f - (p + 1 + 2*Z + 4*phi - 6))


def run(p, full_check=False):
    P, free, N, Psi = setup(p)
    f = len(free)
    reps = orbit_reps(P, p)
    rows = []
    for v, orb in reps:
        phi, Z, G = stats(v, p, free, N, Psi)
        if full_check:
            for v2 in orb:
                assert stats(v2, p, free, N, Psi) == (phi, Z, G), "Bahninvarianz verletzt"
        rows.append((v, len(orb), phi, Z, G) + slacks(p, f, phi, Z, G))
    assert sum(r[1] for r in rows) == p*p + p + 1
    assert max(r[2] for r in rows) <= (p + 3)//2
    assert max(r[3] for r in rows) <= p + 2
    assert 2*max(r[4] for r in rows) <= 9*p - 7
    names = ["C/tau0", "C/tau1", "C/tau2", "D'/tau0", "D'/tau1"]
    mins = [min(r[5 + i] for r in rows) for i in range(5)]
    print(f"p={p}: f={f}, Bahnen von ell: {len(rows)}" + (" (Bahninvarianz voll geprueft)" if full_check else ""))
    print(f"   max phi = {max(r[2] for r in rows)} (Schranke (p+3)/2 = {(p+3)//2}), "
          f"max Z = {max(r[3] for r in rows)} (Schranke p+2 = {p+2}), "
          f"max G = {max(r[4] for r in rows)} (Schranke (9p-7)/2 = {(9*p-7)//2})")
    print("   kleinster Rest: " + ", ".join(f"{n} {m}" for n, m in zip(names, mins)))
    ok = all(m > 0 for m in mins)
    print(f"   Widerspruch fuer jedes ell in allen Faellen: {ok}")
    if not ok:
        for r in sorted(rows, key=lambda r: min(r[5:]))[:3]:
            print(f"     ell={r[0]} (Bahn {r[1]}): phi={r[2]} Z={r[3]} G={r[4]} Reste={r[5:]}")
    return ok


def hand_table():
    print("Handschranken (phi <= (p+3)/2, Z <= p+2, G <= (9p-7)/2): Rest je Fall")
    print("    p |   f | C/tau0 | C/tau1 | C/tau2 | D'/tau0 | D'/tau1")
    for p in [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 97]:
        f = 3 + p*(p - 1)//2
        phi, Z, G = (p + 3)//2, p + 2, (9*p - 7)//2
        s = slacks(p, f, phi, Z, G)
        print(f"  {p:3d} | {f:3d} | " + " | ".join(f"{x:6d}" for x in s))


if __name__ == "__main__":
    hand_table()
    run(13, full_check=True)
    for p in (17, 19, 23, 29):
        run(p)
