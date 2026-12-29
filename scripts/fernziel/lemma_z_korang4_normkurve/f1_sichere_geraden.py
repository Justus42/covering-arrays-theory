"""F1: sichere Geraden der Normkurve (Satz A) und sichere Geraden je freier Ebene.

Aufruf: python3 f1_sichere_geraden.py p [p ...]
Zaehlt alle Geraden von PG(3,p), die keine Sekante und keinen Kurvenpunkt treffen, und ordnet sie
den Klassen zu: Tangente in P_inf = (0,0,0,1), imaginaere Sehnen, imaginaere Achsen (Schnitt der
Schmiegebenen in konjugierten Punkten), reelle Achsen (Schmiegebenen in zwei rationalen Punkten,
P_inf eingeschlossen), Rest ("sporadisch"). Danach fuer jede Bahn freier Ebenen (<= 1 Spalte) unter
t -> at + b: Zahl r der sicheren Geraden in der Ebene, |D| = |Ebene cap S|.
"""
import sys
import nklib as k


def classify(p):
    S = k.secant_set(p)
    F = k.Fp2(p)
    keys = {}
    keys[k.pencil_key((1, 0, 0, 0), (0, 1, 0, 0), p)] = "tangente_Pinf"
    for th in F.elems_nonrational():
        u1, u2 = k.chord_pencil(th, F)
        keys.setdefault(k.pencil_key(u1, u2, p), "imag_sehne")
        re, im = k.osculating_pencil(th, F)
        keys.setdefault(k.pencil_key(re, im, p), "imag_achse")
    C = [k.normalize(tuple((c * k.comb(3, j) * pow(-a, 3 - j, p)) % p for j, c in enumerate((1, 1, 1, 1))), p)
         for a in range(p)]
    C.append((1, 0, 0, 0))
    for i in range(len(C)):
        for j in range(i + 1, len(C)):
            keys.setdefault(k.pencil_key(C[i], C[j], p), "reelle_achse")
    safe = []
    for a, b in k.all_lines_rref(p):
        if not (k.line_points(a, b, p) & S):
            u1, u2 = k.annihilator([a, b], p)
            safe.append(k.pencil_key(u1, u2, p))
    cnt = {}
    for key in safe:
        c = keys.get(key, "sporadisch")
        cnt[c] = cnt.get(c, 0) + 1
    return S, safe, cnt


def main():
    for p in map(int, sys.argv[1:]):
        S, safe, cnt = classify(p)
        print("p=%d (p mod 3 = %d): sichere Geraden %d; Klassen %s" % (p, p % 3, len(safe), sorted(cnt.items())))
        if p % 3 == 1:
            soll = p * p - p + 1
            print("  Satz A (p = 1 mod 3): 1 + (p^2-p)/2 + (p^2-p)/2 = %d -> %s" % (soll, "gleich" if len(safe) == soll and "sporadisch" not in cnt else "ABWEICHUNG"))
        rmax = 0
        for u, ol in k.free_plane_orbits(p):
            un = k.normalize(u, p)
            r = sum(1 for key in safe if un in key)
            D = sum(1 for z in k.pg_points(p) if k.dot(u, z, p) == 0 and z in S)
            rmax = max(rmax, r)
            print("  Ebene u=%s Grad %d Nullstellen %s Bahn %d: r=%d |D|=%d" % (u, k.degree(u), k.roots(u, p), ol, r, D))
        print("  max r = %d" % rmax)


if __name__ == "__main__":
    main()
