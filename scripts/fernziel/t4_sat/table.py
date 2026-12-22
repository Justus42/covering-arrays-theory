#!/usr/bin/env python3
"""Markdown table (model x q x case) from results/*/*.status."""

import glob
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "results")
rows = []
for st in sorted(glob.glob(os.path.join(root, "*", "*.status"))):
    txt = open(st).read()
    line = txt.splitlines()[0]
    m = re.match(r"(?:neg_)?(one|two|skel)(\d+)_s(\d)_c(\d+)\.cnf rc=(\d+) "
                 r"result=(\S+) check=(.*?) conflicts=(\S+) cpu=(\S+) "
                 r"wall=(\S+) lrat_sha256=(\S+) xz_bytes=(\S+)", line)
    if not m:
        continue
    model, q, sym, case, rc, res, chk, conf, cpu, wall, sha, xz = m.groups()
    drat = "drat-trim VERIFIED" if "drat-trim" in txt and "s VERIFIED" in \
        txt.split("drat-trim", 1)[1] else ""
    if res == "UNSATISFIABLE":
        res = "UNSAT"
        cert = "LRAT, cake_lsr: " + ("VERIFIED" if "VERIFIED" in chk
                                     else "nicht geprüft")
        if drat:
            cert += "; DRAT, " + drat
        cert += "; SHA `%s…`" % sha[:8]
        cert += "; Datei" if xz not in ("dropped", "32") else \
            "; Datei > 50 MiB (Befehl + SHA)"
    elif res == "UNKNOWN":
        res = "Budget erschöpft (%s s)" % wall
        cert = "—"
    else:
        cert = "Zeuge"
    rows.append((model, int(q), int(case), int(sym), res, int(conf)
                 if conf.isdigit() else conf, cpu, cert))
rows.sort(key=lambda r: ({"two": 0, "skel": 1, "one": 2}[r[0]], r[1], r[2]))
print("| Modell | q | sym | Fall | Ergebnis | Konflikte | CPU-s | Zertifikat |")
print("|---|---:|---:|---:|---|---:|---:|---|")
for model, q, case, sym, res, conf, cpu, cert in rows:
    print("| %s | %d | %d | %d | %s | %s | %s | %s |" % (
        model, q, sym, case, res,
        "{:,}".format(conf).replace(",", " ") if isinstance(conf, int)
        else conf, cpu, cert))
