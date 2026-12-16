"""Familie 1: GF(4)-lineare 2-dim. U in GF(4)^6, alle Faelle bis auf Aequivalenz.
PGammaL(2,4) ~ S5 wirkt voll symmetrisch auf PG(1,4); ein Fall ist (z Nullspalten, Partition der
Multiplizitaeten). Rang 2 auf jeder Vierermenge <=> z + max(Mult.) <= 3.
Aufruf: python3 fam1_gf4.py <zeit_s> <seed> [fall-index ...]"""
import orbit, sys, json, time

PTS = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 1)]


def partitions(n, maxpart, maxlen):
    if n == 0:
        yield ()
        return
    if maxlen == 0:
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p, maxlen - 1):
            yield (p,) + rest


def cases():
    out = []
    for z in range(0, 7):
        for part in partitions(6 - z, 3 - z, 5) if 3 - z >= 1 else []:
            if len(part) < 2:
                continue
            out.append((z, part))
    return out


def cols_of(z, part):
    cols = []
    for d, mlt in enumerate(part):
        cols += [PTS[d]] * mlt
    cols += [(0, 0)] * z
    return cols


if __name__ == "__main__":
    tl = float(sys.argv[1]); seed = int(sys.argv[2])
    sel_idx = [int(a) for a in sys.argv[3:]]
    C = cases()
    for k, (z, part) in enumerate(C):
        if sel_idx and k not in sel_idx:
            continue
        U = orbit.gf4_subspace(cols_of(z, part))
        ps = orbit.proj_sizes(U)
        assert min(ps) == 16, ps
        M = orbit.Model(U)
        st, sel, wt = orbit.solve(M, 20, tl, seed=seed, workers=int(__import__("os").environ.get("WK", "2")))
        rec = dict(workers=int(__import__("os").environ.get("WK", "2")), case=k, zeros=z, part=part, status=st, wall=round(wt, 1), seed=seed, tl=tl)
        if sel:
            rows = M.expand(sel)
            rec["orbits"] = len(sel); rec["rows"] = len(rows); rec["missing"] = orbit.check_rows(rows)
            orbit.write_rows(rows, f"out/HIT_fam1_case{k}_{len(rows)}.txt")
        print(json.dumps(rec), flush=True)
