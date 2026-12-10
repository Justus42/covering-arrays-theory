"""SDP-RESTMENGE-2: exakte Prüfung eines abgelegten Zertifikats ohne Löser (Claude Code, 10.12.2026).

Aufruf: python3 pruefe_zertifikat.py <zert.npz> --q 5 --lage FC [--frobenius]
zert.npz (aus zertifikat_exakt.py --speichern): lam_num (lambda_i = lam_num_i / 2^40), Lint_0 (M3),
ggf. Lint_1 (M4), s_0, s_1 (Y = L_int L_int^T / 4^s). Baut Modell und Label-Matrizen neu
(geom.py, model.py) und rechnet die Schranke exakt rational (zertifikat_exakt.certify_data).
"""
import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Geo  # noqa: E402
from model import Model  # noqa: E402
import zertifikat_exakt as ZE  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("zert")
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--lage", default="FC")
    ap.add_argument("--frobenius", action="store_true")
    a = ap.parse_args()
    d = np.load(a.zert)
    assert int(d["t_lambda"]) == ZE.T_LAM
    geo = Geo(a.q, a.lage)
    _, G = geo.stabilizer()
    P = geo.perms(G)
    if a.frobenius:
        F = geo.frobenius_perms()
        P = np.unique(np.concatenate([P[:, f] for f in F]), axis=0)
    mod = Model(geo, P)
    mats, Lints, ss = [mod.m3()], [d["Lint_0"]], [int(d["s_0"])]
    if "Lint_1" in d.files:
        mats.append(mod.m4()); Lints.append(d["Lint_1"]); ss.append(int(d["s_1"]))
    cert = ZE.certify_data(mod, mats, d["lam_num"], Lints, ss)
    print(json.dumps(dict(q=a.q, lage=a.lage, floor=cert["floor"], bound_float=cert["bound_float"],
                          bound_num=cert["bound_num"], bound_den=cert["bound_den"],
                          sha256_daten=cert["sha256_daten"])))


if __name__ == "__main__":
    main()
