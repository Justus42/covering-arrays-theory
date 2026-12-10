"""SDP-RESTMENGE (Claude Code, 10.12.2026): Drei-Punkt-SDP (Schrijver-Typ) für M(Lambda).

Aufruf:
  python3 sdp_restmenge.py --q 5 --lage FC --stufe lp|sdp [--solver clarabel|scs] [--extra]
         [--zeuge] [--out laeufe.jsonl]
Stufe lp: nur g, [g(a-b)] PSD (Fourier, projektive Hyperebenen), 0 <= T <= g (T ohne Einfluss).
Stufe sdp: zusätzlich M3 (T über A PSD) und M4 ([g(a-b) - T(a,b)] über V PSD), blockreduziert.
--extra: zusätzlich g(a) + g(b) - T(a,b) <= 1 (Satz E im Bericht).
"""
import argparse
import json
import os
import platform
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Geo, ZEUGEN  # noqa: E402
from model import Model  # noqa: E402
import blockdiag as BD  # noqa: E402
import solve as S  # noqa: E402


def reduced_blocks(mod, P, X, mat, log):
    geo = mod.geo
    pos = -np.ones(geo.n, dtype=np.int64)
    pos[X] = np.arange(len(X))
    PX = pos[P[:, X]]
    assert (PX >= 0).all()
    t = time.time()
    if P.shape[0] > 64:  # große Gruppe: Orbitale über Erzeugende, Zufallselemente je Orbital
        gi = [int(np.where((P == g).all(1))[0][0]) for g in BD.generators(P)]
        ox, oy, ocnt, inv = BD.orbitals_gen(PX, gi)
        blks = BD.decompose(PX, olab=inv)
        err = BD.check_reduction(PX, blks, olab=inv)
    else:
        blks = BD.decompose(PX)
        err = BD.check_reduction(PX, blks)
        ox, oy, ocnt, inv = BD.orbitals(PX)
    # Label-Form auf Orbitalen (Invarianz prüfen)
    const = mat["const"]
    assert np.array_equal(const[ox, oy][inv], const)
    olist = []
    for L, cf in mat["L"]:
        cfm = np.broadcast_to(cf, L.shape)
        assert np.array_equal(L[ox, oy][inv], L)
        assert np.array_equal(cfm[ox, oy][inv], cfm)
        olist.append((L[ox, oy], cfm[ox, oy].astype(float)))
    out = []
    log.setdefault("_phis", []).append([(BD.phi_rows(b)[0][0], BD.phi_rows(b)[1]) for b in blks])
    for blk in blks:
        C, Wt = BD.reduce_matrix_family(blk, ox, oy, ocnt, const[ox, oy].astype(float), olist, mod.nv)
        out.append(S.block_from_dense(C, Wt))
        del Wt
    sizes = sorted([b[0] for b in out], reverse=True)
    log.update({f"red_err": max(log.get("red_err", 0.0), err)})
    return out, sizes, len(ox), time.time() - t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=5)
    ap.add_argument("--lage", default="FC")
    ap.add_argument("--stufe", default="sdp", choices=["lp", "sdp"])
    ap.add_argument("--solver", default="clarabel", choices=["clarabel", "scs"])
    ap.add_argument("--eps", type=float, default=None)
    ap.add_argument("--extra", action="store_true")
    ap.add_argument("--zeuge", action="store_true", help="Zeugenpunkt prüfen (Gate 0)")
    ap.add_argument("--nur-m3", action="store_true", help="Ablation: nur M3, ohne M4")
    ap.add_argument("--out", default=None)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--zertifikat", action="store_true", help="gerundetes duales Zertifikat prüfen")
    ap.add_argument("--npz", default=None, help="Primal- und Dualvektor speichern (für zertifikat.py)")
    ap.add_argument("--scs-ls", dest="indirect", default=None,
                    help="SCS linear_solver (qdldl, cpu_dense, cpu_indirect); Standard auto")
    ap.add_argument("--time-limit", type=float, default=1800)
    a = ap.parse_args()
    t0 = time.time()
    geo = Geo(a.q, a.lage)
    npg, G = geo.stabilizer()
    P = geo.perms(G)
    mod = Model(geo, P)
    log = dict(q=a.q, lage=a.lage, stufe=a.stufe, solver=a.solver, extra=a.extra, nur_m3=a.nur_m3,
               K=int(geo.inK.sum()), A=int(len(geo.A)), pstab=npg, G=len(G), ng=mod.ng, nT=mod.nT,
               host=platform.node(), cpus=os.cpu_count())
    print(f"q={a.q} {a.lage}: #K={log['K']} #A={log['A']} |PStab|={npg} |G|={len(G)} ng={mod.ng} nT={mod.nT}", flush=True)
    rows, h = mod.linear(lp_fourier=True, extra=a.extra)
    c = mod.objective()
    blocks = []
    if a.stufe == "sdp":
        mats = [("M3", geo.A, mod.m3())]
        if not a.nur_m3:
            mats.append(("M4", np.arange(1, geo.n), mod.m4()))
        log["blocks"] = {}
        for nm, X, mat in mats:
            bl, sizes, norb, dt = reduced_blocks(mod, P, X, mat, log)
            blocks += bl
            log["blocks"][nm] = dict(N=len(X), orbitals=norb, sizes=sizes, time=round(dt, 1))
            print(f"  {nm}: N={len(X)} Orbitale={norb} Blöcke={sizes} ({dt:.1f}s)", flush=True)
        print(f"  Reduktionsfehler (Eigenwerte) {log['red_err']:.2e}", flush=True)
    if a.zeuge:
        x, graw, hit = mod.witness_point(ZEUGEN[(a.q, a.lage)])
        res = dict(obj=float(1 - c @ x))
        res["lin_viol"] = float(max((vals * x[idx]).sum() - hh for (idx, vals), hh in zip(rows, h)))
        res["min_eig_blocks"] = min((float(np.linalg.eigvalsh(S.eval_block(b, x))[0]) for b in blocks), default=None)
        # roher (ungemittelter) Punkt direkt in den vollen Matrizen M3, M4
        Rs = np.array([geo.enc(r) for r in ZEUGEN[(a.q, a.lage)]])
        m = len(Rs)
        A = geo.A
        H = hit[:, A].astype(float)
        M3 = H.T @ H / m
        Vp = np.arange(1, geo.n)
        Hv = hit[:, Vp].astype(float)
        T_full = Hv.T @ Hv / m
        Dg = graw[geo.sub(Vp[:, None], Vp[None, :])]
        M4 = Dg - T_full
        Tmax = np.minimum(np.minimum(graw[Vp][:, None], graw[Vp][None, :]), Dg)
        res["raw"] = dict(sum_g=float(graw.sum()), minEigM3=float(np.linalg.eigvalsh(M3)[0]),
                          minEigM4=float(np.linalg.eigvalsh(M4)[0]),
                          T_le_g=bool((T_full <= Tmax + 1e-12).all()),
                          g_off_A=float(graw[geo.inK & (np.arange(geo.n) != 0)].max()))
        log["zeuge"] = res
        print("  Zeuge:", json.dumps(res), flush=True)
    eps = a.eps if a.eps is not None else (1e-9 if a.solver == "clarabel" else 1e-7)
    r = S.solve(blocks, rows, h, c, solver=a.solver, eps=eps, time_limit=a.time_limit, indirect=a.indirect,
                verbose=a.verbose)
    log['indirect'] = a.indirect
    log.update(value=r["value"], dual_value=r["dual_value"], status=r["status"], solve_time=round(r["time"], 2),
               lin_viol=r["lin_viol"], min_rel_eig=r["min_rel_eig"], eps=eps, total_time=round(time.time() - t0, 1))
    xs = r["x"]
    if a.stufe == "sdp" and a.nur_m3:
        # volle M4 am M3-Optimum auswerten: PSD => Punkt zulässig für die volle SDP, Werte gleich
        M4x = Model.evaluate(mod.m4(), xs)
        ev = np.linalg.eigvalsh(M4x)
        log["m4_at_opt"] = dict(min_eig=float(ev[0]), max_eig=float(ev[-1]))
        print(f"  M4 am M3-Optimum: kleinster Eigenwert {ev[0]:.3e} (größter {ev[-1]:.3e})", flush=True)
    log["g"] = [float(v) for v in xs[: mod.ng]]
    log["gsize"] = [int(v) for v in mod.gsize]
    print(f"  {a.stufe} {a.solver}: Wert {r['value']:.6f} (dual {r['dual_value']}) Status {r['status']} "
          f"t={r['time']:.1f}s lin_viol={r['lin_viol']:.1e} min_rel_eig={r['min_rel_eig']}", flush=True)
    if a.zertifikat and a.stufe == "sdp":
        import zertifikat as Z
        Yfulls, k = [], 1
        for (nm, X, mat), phis in zip(mats, log["_phis"]):
            Ys = []
            for (Phi, nrm) in phis:
                s_ = Phi.shape[1]
                Ys.append(Z.svec_to_mat(r["dual"][k], s_)); k += 1
            Yfulls.append(Z.dual_full(len(X), phis, Ys))
        cert = Z.certify(mod, rows, h, [m_ for _, _, m_ in mats], r["dual"][0], Yfulls)
        log["zertifikat"] = cert
        print("  Zertifikat:", json.dumps(cert), flush=True)
    log.pop("_phis", None)
    if a.npz:
        np.savez_compressed(a.npz, x=xs, lam=r["dual"][0], **{f"Y{i}": z for i, z in enumerate(r["dual"][1:])})
    if a.out:
        with open(a.out, "a") as f:
            f.write(json.dumps(log) + "\n")


if __name__ == "__main__":
    main()
