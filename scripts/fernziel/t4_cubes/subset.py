#!/usr/bin/env python3
"""Completeness link (T4_CUBES_OPUS.md, 3.3): the clauses of the bare
skeleton (encode.py skel Q --sym 0) are literally contained in every old
case CNF (encode.py skel Q --sym 4 --case K) and in rim case 0.

  python3 subset.py Q RIMS
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "..", "t4_sat", "encode.py")


def clauses(path):
    out = set()
    for line in open(path):
        if line[0] in "cp":
            continue
        out.add(tuple(sorted(map(int, line.split()[:-1]))))
    return out


def main():
    q, rims = sys.argv[1], sys.argv[2]
    d = tempfile.mkdtemp()
    base = os.path.join(d, "base.cnf")
    subprocess.run([sys.executable, ENC, "skel", q, "--sym", "0", "--out",
                    base], check=True, stdout=subprocess.DEVNULL)
    b = clauses(base)
    ok = True
    ncase = sum(1 for line in subprocess.run(
        [sys.executable, ENC, "--list-cases", q], check=True,
        capture_output=True, text=True).stdout.splitlines()
        if line.startswith("skel "))
    for c in range(ncase):
        p = os.path.join(d, "old%d.cnf" % c)
        subprocess.run([sys.executable, ENC, "skel", q, "--sym", "4",
                        "--case", str(c), "--out", p], check=True,
                       stdout=subprocess.DEVNULL)
        s = b <= clauses(p)
        ok &= s
        print("skel%s_s4_c%d contains bare skeleton (%d clauses): %s"
              % (q, c, len(b), s))
        os.remove(p)
    p = os.path.join(d, "rim0.cnf")
    subprocess.run([sys.executable, os.path.join(HERE, "rimcases.py"), "skel",
                    q, rims, "0", p, "--n4", "min"], check=True)
    s = b <= clauses(p)
    ok &= s
    print("rim case 0 contains bare skeleton: %s" % s)
    os.remove(p)
    os.remove(base)
    os.rmdir(d)
    print("SUBSET %s" % ("OK" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
