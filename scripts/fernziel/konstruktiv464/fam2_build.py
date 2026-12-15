"""Familie 2: baut fuer jede Klasse (d=2,3 exakt, d=4 Profilklasse mit erstem Beispiel) den Unterraum U,
prueft injektive Viererprojektionen und schreibt Instanzen fuer quot_tabu.c sowie out/fam2_d<d>_U.json.
Aufruf: python3 fam2_build.py d instdir"""
import sys, json, orbit, export_inst


def U_from_R(R, d):
    """R: Liste von 6 Unterraeumen (Listen von Elementen von GF(2)^d). Koordinate i: u -> (r1.u, r2.u)."""
    basis = []
    for S in R:
        nz = [v for v in sorted(S) if v]
        r1 = nz[0] if nz else 0
        r2 = next((v for v in nz if v != r1), 0)
        basis.append((r1, r2))
    U = []
    for u in range(1 << d):
        x = 0
        for i, (r1, r2) in enumerate(basis):
            b0 = bin(r1 & u).count("1") & 1
            b1 = bin(r2 & u).count("1") & 1
            x |= (b0 | (b1 << 1)) << (2 * i)
        U.append(x)
    return sorted(set(U))


if __name__ == "__main__":
    d = int(sys.argv[1]); outdir = sys.argv[2]
    if d <= 3:
        kl = json.load(open(f"out/exakt_d{d}.json"))
        Rs = [k["R"] for k in kl]
    else:
        J = json.load(open("out/klassen_d4.json"))
        SUB = J["SUB"]
        Rs = [[[v for v in range(16) if SUB[i] >> v & 1] for i in k["beispiel"]] for k in J["klassen"]]
    recs = []
    for n, R in enumerate(Rs):
        U = orbit.U_check = U_from_R(R, d)
        assert len(U) == 1 << d
        ps = orbit.proj_sizes(U)
        assert min(ps) == (1 << d), (n, ps)
        M = orbit.Model(U)
        export_inst.export(M, f"{outdir}/f2_d{d}_{n}.txt")
        recs.append(dict(n=n, R=R, dimR=sorted(len(S).bit_length() - 1 for S in R), U=U))
    json.dump(recs, open(f"out/fam2_d{d}_U.json", "w"))
    print(d, len(recs))
