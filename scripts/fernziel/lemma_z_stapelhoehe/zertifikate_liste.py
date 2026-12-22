"""Erzeugt ZERTIFIKATE.md aus output.txt (alle UNSAT-Ergebnisse mit SHA-256)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for line in open(os.path.join(HERE, "output.txt")):
    if "| UNSAT |" not in line:
        continue
    f = [x.strip() for x in line.split("|")]
    if f[0].startswith("zentrum"):
        lauf, args = f[0], "zentrum_cnf.py " + f[0].split("=")[1]
        cnf, lrat, c1, c2, ablage = f[1], f[3], f[4], f[5], f[6]
    else:
        lauf, args, cnf, lrat, c1, c2, ablage = f[0], f[1], f[2], f[4], f[5], f[6], f[7]
    cnf_sha = cnf.split("sha256(cnf) ")[1]
    size, lrat_sha = lrat.split(" B sha256 ")
    rows.append((lauf, args, cnf_sha, size.replace("LRAT ", ""), lrat_sha, c1, c2, ablage))
out = ["# Zertifikatsliste (UNSAT, LRAT)", "",
       "Erzeugt von `zertifikate_liste.py` aus `output.txt`. Jeder Beweis wurde von `lrat-check` "
       "(drat-trim) und `lrat-trim -S` angenommen. Nicht abgelegte Beweise entstehen mit `run_all.sh` "
       "bytegleich neu (CaDiCaL 3.1.1, ein Thread); die SHA-256 hier identifizieren sie.", "",
       "| Lauf | Aufruf | SHA-256 CNF | LRAT Bytes | SHA-256 LRAT | Prüfer 1 | Prüfer 2 | Ablage |",
       "|---|---|---|---:|---|---|---|---|"]
for r in rows:
    out.append("| " + " | ".join(f"`{x}`" if i in (1, 2, 4) else x for i, x in enumerate(r)) + " |")
open(os.path.join(HERE, "ZERTIFIKATE.md"), "w").write("\n".join(out) + "\n")
print(len(rows), "Zertifikate")
