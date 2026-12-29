"""W-Schichten mit Ueberschuss 2 zur Normkurve bei p = 13, 17, 19. Nur Standardbibliothek.

Bau: sichere Flaeche x+V (V aus T_inf, imaginaerer Sehne, Achse) plus zwei
zulaessige Punkte q1, q2. Geprueft:
  (B) jede Nebenklasse jedes U_ab getroffen, (G) Geradeneinfachheit,
  Ueberschuss je U_ab = Bilder von q1, q2 (Satz Z2: z_i = q_i),
  Zahl der zulaessigen Zusatzpunkte = p^3 - p^2,
  Momente: Sum_W u(w)^n = u(q1)^n + u(q2)^n fuer 1 <= n <= p-2 (Stichprobe von Formen),
  Sigma m^2 in E/<k_a> (Budget von Lemma T2).
"""
import random
from itertools import product

SEED = 20261229


def kvec(a, p):
    return (1, a % p, a*a % p, a**3 % p)


def dot(u, w, p):
    return (u[0]*w[0] + u[1]*w[1] + u[2]*w[2] + u[3]*w[3]) % p


def add(x, y, p):
    return tuple((a + b) % p for a, b in zip(x, y))


def smul(s, x, p):
    return tuple(s*a % p for a in x)


def inv(x, p):
    return pow(x % p, p - 2, p)


def nullspace(rows, p, n=4):
    M = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(n):
        i0 = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if i0 is None:
            continue
        M[r], M[i0] = M[i0], M[r]
        iv = inv(M[r][c], p)
        M[r] = [x*iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f*y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    out = []
    for fc in [c for c in range(n) if c not in piv]:
        v = [0]*n
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i][fc]) % p
        out.append(tuple(v))
    return out


def nonsquare(p):
    return next(d for d in range(2, p) if pow(d, (p - 1)//2, p) == p - 1)


# F_{p^2} = F_p[s]/(s^2 - D): Elemente (a, b) = a + b s
def fmul(x, y, p, D):
    return ((x[0]*y[0] + D*x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0]) % p)


def fpow(x, e, p, D):
    r = (1, 0)
    while e:
        if e & 1:
            r = fmul(r, x, p, D)
        x = fmul(x, x, p, D)
        e >>= 1
    return r


def directions(p):
    D = nonsquare(p)
    out = {"T_inf": [(0, 0, 1, 0), (0, 0, 0, 1)],
           "imag. Sehne": [(1, 0, D, 0), (0, 1, 0, D)]}
    if p % 3 == 2:
        # reelle Achse O_0 cap O_1, O_a = (-a^3, 3a^2, -3a, 1)
        O = lambda a: ((-a**3) % p, 3*a*a % p, (-3*a) % p, 1)
        out["reelle Achse"] = nullspace([O(0), O(1)], p)
    else:
        # imaginaere Achse: Real- und Imaginaerteil von O_theta, theta = s
        th = (0, 1)
        t2 = fpow(th, 2, p, D)
        t3 = fpow(th, 3, p, D)
        Oth = [((-t3[0]) % p, (-t3[1]) % p), (3*t2[0] % p, 3*t2[1] % p),
               ((-3*th[0]) % p, (-3*th[1]) % p), (1, 0)]
        re = tuple(c[0] for c in Oth)
        im = tuple(c[1] for c in Oth)
        out["imag. Achse"] = nullspace([re, im], p)
    return out


def coset_key_fns(p):
    fns = {}
    for a in range(p):
        for b in range(a + 1, p):
            B = nullspace([kvec(a, p), kvec(b, p)], p)
            fns[(a, b)] = B
    return fns


def run(p, rng):
    K = [kvec(a, p) for a in range(p)]
    fns = coset_key_fns(p)
    pts = list(product(range(p), repeat=4))
    for name, V in directions(p).items():
        x0 = tuple(rng.randrange(p) for _ in range(4))
        flat = {add(x0, add(smul(s, V[0], p), smul(t, V[1], p), p), p)
                for s in range(p) for t in range(p)}
        assert len(flat) == p*p
        # zulaessige Zusatzpunkte: q nicht in flat + <k_a> fuer alle a
        bad = set()
        for f in flat:
            for k in K:
                for s in range(p):
                    bad.add(add(f, smul(s, k, p), p))
        adm = [q for q in pts if q not in bad]
        assert len(adm) == p**3 - p*p
        # q1, q2 mit q1 - q2 auf keiner Spaltenachse
        while True:
            q1, q2 = rng.sample(adm, 2)
            d = add(q1, smul(p - 1, q2, p), p)
            if all(any((d[i]*k[j] - d[j]*k[i]) % p for i in range(4) for j in range(4)) for k in K):
                break
        W = list(flat) + [q1, q2]
        # (G)
        for a, k in enumerate(K):
            seen = set()
            for w in W:
                # Normalform der Geraden w + <k>: Vertreter mit erster Koordinate 0 (k_0 = 1)
                rep = add(w, smul((-w[0]) % p, k, p), p)
                assert rep not in seen, "(G) verletzt"
                seen.add(rep)
        # (B) und Ueberschuss
        for (a, b), (u1, u2) in fns.items():
            cnt = {}
            for w in W:
                key = (dot(u1, w, p), dot(u2, w, p))
                cnt[key] = cnt.get(key, 0) + 1
            assert len(cnt) == p*p, "(B) verletzt"
            exc = sorted(k for k, c in cnt.items() for _ in range(c - 1))
            pred = sorted([(dot(u1, q1, p), dot(u2, q1, p)), (dot(u1, q2, p), dot(u2, q2, p))])
            assert exc == pred, "Ueberschuss != Bilder von q1, q2"
        # Momente auf Stichprobe
        forms = [tuple(rng.randrange(p) for _ in range(4)) for _ in range(300)]
        for u in forms:
            vals = [dot(u, w, p) for w in W]
            for n in range(1, p - 1):
                lhs = sum(pow(v, n, p) for v in vals) % p
                rhs = (pow(dot(u, q1, p), n, p) + pow(dot(u, q2, p), n, p)) % p
                assert lhs == rhs
        # Sigma m^2 je Spaltenprojektion
        sq = []
        for a, k in enumerate(K):
            m = {}
            for w in W:
                rep = add(w, smul((-w[0]) % p, k, p), p)
                m[rep] = m.get(rep, 0) + 1
            for q in (q1, q2):
                rep = add(q, smul((-q[0]) % p, k, p), p)
                m[rep] = m.get(rep, 0) - 1
            sq.append(sum(v*v for v in m.values()) - p*p)
        print(f"p={p} {name:13s}: |W|={len(W)}, (B),(G) ok, Ueberschuss = Bilder von q1,q2 in allen "
              f"{len(fns)} U_ab, Momente bis p-2 ok, zulaessige Zusatzpunkte {len(adm)}, "
              f"Sigma m^2 - p^2 je Spalte in {sorted(set(sq))}")


if __name__ == "__main__":
    rng = random.Random(SEED)
    for p in (13, 17, 19):
        run(p, rng)
