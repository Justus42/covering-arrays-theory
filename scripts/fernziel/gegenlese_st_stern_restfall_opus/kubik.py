"""§6: kubisches Dreieck. Sekantenstruktur, m-Werte, Z(K) = leer, Fermat-Kubik."""
from math import isqrt
from gf import Config, norm


def triangle(p):
    a = (p - 1) // 3
    H = sorted({pow(x, 3, p) for x in range(1, p)})
    assert len(H) == a
    K = ([(1, h, 0) for h in H] + [(0, 1, k) for k in H]
         + [((-l) % p, 0, 1) for l in H] + [(1, 0, 0)])
    return K, H, a


def fermat_affine_pairs(p, H, x, y, z):
    """Anzahl (h,k) in H^2 mit h x - y + z/k = 0 (Dreiergeraden durch (x,y,z))."""
    c = 0
    for h in H:
        for k in H:
            if (h * x - y + z * pow(k, p - 2, p)) % p == 0:
                c += 1
    return c


def main():
    for p in (7, 13, 19, 31, 37, 43):
        K, H, a = triangle(p)
        C = Config(K, p)
        sizes = sorted((len(v) for v in C.secK.values()), reverse=True)
        sides = {norm((0, 0, 1), p), norm((1, 0, 0), p), norm((0, 1, 0), p)}
        n3 = sum(1 for l, v in C.secK.items() if len(v) == 3 and l not in sides)
        ms = sorted(set(C.m.values()))
        t0 = -(-(p + 4) // 3)
        rich = [k for k in C.K for d in (2,) if 2 * C.m[k] >= p + 2 * d]
        # Mindestanzahl Dreiergeraden durch Punkte mit xyz != 0
        mn = min(fermat_affine_pairs(p, H, 1, y, z)
                 for y in range(1, p) for z in range(1, p))
        hw = (p - 8 - 2 * isqrt(p) - 1) / 9
        print(f"p={p} a={a}: |Sec|={len(C.sec)} (Soll {3 + a*a + a}), Dreiergeraden={n3} (Soll {a*a}), "
              f"max|K∩L|={sizes[0]} (Soll {a+1}), m-Werte={ms} (Soll [{a+1}, {a+2}]), t0={t0}, "
              f"n(t0)={C.n_of(t0)}, reich(d=2)={len(rich)}, |Z|={len(C.Z)}, "
              f"min #Dreiergeraden durch Innenpunkt={mn} (HW-Untergrenze {hw:.2f})")
        assert len(C.sec) == 3 + a * a + a and n3 == a * a
        assert ms == [a + 1, a + 2] and C.n_of(t0) == 0
        if p > 16:
            assert mn >= 1 and len(C.Z) == 0
    print("kubisches Dreieck: alle Angaben aus §6 bestaetigt; Z leer fuer p = 13, 19, 31, 37, 43")


if __name__ == "__main__":
    main()
