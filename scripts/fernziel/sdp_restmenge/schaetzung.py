"""SDP-RESTMENGE-2: Speicherschätzung vor einem Lauf (Claude Code, 10.12.2026).

Aufruf: python3 schaetzung.py --q 9 --lage FC [--voll]
Größen: #K, #A, |G|; ohne --voll nur Zählung (für große q): Paare (a, b) mit a, b, a-b in A',
a != b (T-Einträge), daraus untere Schätzungen nT >= Paare/(6|G|) und Orbitale(A x A) >= #A^2/|G|.
Mit --voll: exaktes ng, nT (Model) und Orbitalzahl von G auf A x A.
Speichermodell (geeicht an SDP-RESTMENGE und diesem Lauf): die Kegelmatrix A ist praktisch dicht in den
PSD-Zeilen, nnz(A) ~ nv * sum_Blöcke s(s+1)/2, sum s(s+1)/2 ~ (Orbitale + #A)/2 (Kommutante);
SCS (cpu_dense) etwa 75 Byte je Nichtnull (q = 7: 1,0e8 nnz, 7,5 GB).
"""
import argparse
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Geo  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--lage", default="FC")
    ap.add_argument("--voll", action="store_true")
    a = ap.parse_args()
    t0 = time.time()
    geo = Geo(a.q, a.lage)
    npg, G = geo.stabilizer()
    nG = len(G)
    A = geo.A
    Ap = A[A != 0]
    N = len(A)
    print(f"q={a.q} {a.lage}: #K={int(geo.inK.sum())} #A={N} |PStab|={npg} |G|={nG} ({time.time()-t0:.0f}s)", flush=True)
    pairs = 0
    for i0 in range(0, len(Ap), 512):
        D = geo.sub(Ap[i0:i0 + 512, None], Ap[None, :])
        pairs += int((geo.inA[D] & (D != 0)).sum())
    nT_lo = pairs / (6 * nG)
    orb_lo = N * N / nG
    print(f"  T-Paare {pairs}; nT >= {nT_lo:.0f}; Orbitale(AxA) >= {orb_lo:.0f}", flush=True)
    if a.voll:
        from model import Model
        import blockdiag as BD
        P = geo.perms(G)
        mod = Model(geo, P)
        pos = -np.ones(geo.n, dtype=np.int64)
        pos[A] = np.arange(N)
        PX = pos[P[:, A]]
        gi = [int(np.where((P == g).all(1))[0][0]) for g in BD.generators(P)] if nG > 64 else list(range(nG))
        ox, oy, ocnt, inv = BD.orbitals_gen(PX, gi)
        norb = len(ox)
        nv = mod.ng + mod.nT
        svec = (norb + N) / 2
        nnz = nv * svec
        print(f"  ng={mod.ng} nT={mod.nT} nv={nv} Orbitale={norb} sum svec ~ {svec:.0f} nnz(A) ~ {nnz:.3g} "
              f"SCS ~ {75 * nnz / 2**30:.1f} GiB", flush=True)
    else:
        nv = nT_lo
        svec = (orb_lo + N) / 2
        nnz = nv * svec
        print(f"  untere Schätzung: nnz(A) >= {nnz:.3g}, SCS >= {75 * nnz / 2**30:.1f} GiB "
              f"(dichte Wt je Block allein >= {8 * nnz / 2**30:.1f} GiB)", flush=True)


if __name__ == "__main__":
    main()
