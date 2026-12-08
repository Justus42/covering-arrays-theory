#!/usr/bin/env python3
"""Treiber: CNF erzeugen, CaDiCaL (mit DRAT) bzw. Kissat laufen lassen, UNSAT mit drat-trim pruefen,
SAT-Belegung gegen das Modell unabhaengig nachpruefen (polychrom_check.py).

Aufruf: run_sat.py q k M [--enc A|B] [--sym vp|vpl|none] [--solver cadical|kissat] [--tl SEK] [--out DIR] [--noproof]
Ausgabe: eine Zeile  q k M enc sym solver | Ergebnis | Zeit | Pruefung
Binaries: Umgebungsvariablen CADICAL, KISSAT, DRATTRIM (Standard /tmp/cadical/build/cadical usw.).
"""
import hashlib
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CADICAL = os.environ.get("CADICAL", "/tmp/cadical/build/cadical")
KISSAT = os.environ.get("KISSAT", "/tmp/kissat/build/kissat")
DRATTRIM = os.environ.get("DRATTRIM", "/tmp/drat-trim/drat-trim")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    a = sys.argv[1:]
    q, k, M = map(int, a[:3])
    opt = lambda n, d: a[a.index(n) + 1] if n in a else d
    enc, sym, solver = opt("--enc", "A"), opt("--sym", "vp"), opt("--solver", "cadical")
    tl = int(opt("--tl", "1800"))
    out = opt("--out", "/tmp/claude-0/s/028171780149/scratchpad/sat")
    os.makedirs(out, exist_ok=True)
    tag = "q%d_k%d_M%d_%s_%s_%s" % (q, k, M, enc, sym, solver)
    cnf = os.path.join(out, tag + ".cnf")
    with open(cnf, "w") as f:
        subprocess.run([sys.executable, os.path.join(HERE, "polychrom_sat.py"), "cnf", str(q), str(k), str(M),
                        "--enc", enc, "--sym", sym], stdout=f, check=True)
    noproof = "--noproof" in a
    proof = os.path.join(out, tag + ".drat")
    t0 = time.time()
    if solver == "cadical":
        cmd = [CADICAL, "-q", "-t", str(tl), "--binary=false", cnf] + ([] if noproof else [proof])
    else:
        cmd = [KISSAT, "-q", "--time=%d" % tl, "--no-binary", cnf] + ([] if noproof else [proof])
    r = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.time() - t0
    status = {10: "SAT", 20: "UNSAT"}.get(r.returncode, "offen")
    check = "-"
    if status == "SAT":
        model = [int(x) for l in r.stdout.splitlines() if l.startswith("v") for x in l[1:].split()]
        mp = os.path.join(out, tag + ".model")
        with open(mp, "w") as f:
            f.write(" ".join(map(str, model)) + "\n")
        c = subprocess.run([sys.executable, os.path.join(HERE, "polychrom_check.py"), "model", str(q), str(k), str(M), enc, mp],
                           capture_output=True, text=True)
        check = c.stdout.strip()
    elif status == "UNSAT" and noproof:
        check = "ohne Zertifikat (--noproof), cnf sha256 %s" % sha(cnf)[:16]
    elif status == "UNSAT":
        t1 = time.time()
        c = subprocess.run([DRATTRIM, cnf, proof, "-t", "20000"], capture_output=True, text=True)
        ver = "VERIFIED" if "s VERIFIED" in c.stdout else "NICHT-VERIFIZIERT"
        check = "drat-trim %s (%.0f s), cnf sha256 %s, proof %d B sha256 %s" % (
            ver, time.time() - t1, sha(cnf)[:16], os.path.getsize(proof), sha(proof)[:16])
    if os.path.exists(proof) and status != "UNSAT":
        os.remove(proof)
    print("%d %d %d %s %s %s | %s | %.1f s | %s" % (q, k, M, enc, sym, solver, status, dt, check), flush=True)


if __name__ == "__main__":
    main()
