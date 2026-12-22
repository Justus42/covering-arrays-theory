"""Erzeugt ZERTIFIKATE.md aus output.txt: alle UNSAT-Laeufe mit SHA-256 von CNF und LRAT,
und alle SAT-Laeufe mit SHA-256 des Zeugen (Zeugenliste)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
uns, sat = [], []
for line in open(os.path.join(HERE, "output.txt")):
    f = [x.strip() for x in line.split("|")]
    if len(f) < 4:
        continue
    if f[3] == "UNSAT" and len(f) >= 8:
        cnf_sha = f[2].split("sha256(cnf) ")[1]
        size, lrat_sha = f[4].split(" B sha256 ")
        uns.append((f[0], f[1], cnf_sha, size.replace("LRAT ", ""), lrat_sha, f[5], f[6], f[7]))
    elif f[3] == "SAT":
        z = f[5].split()
        sat.append((f[0], f[1], z[0], z[1], z[4], f[6].split("; ")[-1].replace("pruefe_zeuge: ", "")))
out = ["# Zertifikatsliste", "",
       "Erzeugt von `zertifikate_liste.py` aus `output.txt`.", "",
       "## UNSAT (LRAT)", "",
       "Jeder Beweis wurde von `lrat-check` (drat-trim) und `lrat-trim -S` angenommen. Beweise ueber 3 MB "
       "(gzip) entstehen mit `run_all.sh` bytegleich neu (CaDiCaL 3.1.1, ein Thread).", "",
       "| Lauf | Aufruf | SHA-256 CNF | LRAT Bytes | SHA-256 LRAT | Pruefer 1 | Pruefer 2 | Ablage |",
       "|---|---|---|---:|---|---|---|---|"]
for r in uns:
    out.append("| " + " | ".join(f"`{x}`" if i in (1, 2, 4) else x for i, x in enumerate(r)) + " |")
out += ["", "## SAT (Zeugen)", "",
        "Jeder Zeuge erfuellt die CNF (Modellpruefung in `solve.py`) und wurde von `pruefe_zeuge.py` "
        "direkt aus den Definitionen geprueft.", "",
        "| Lauf | Aufruf | Datei | Zeilen | SHA-256 | pruefe_zeuge |", "|---|---|---|---:|---|---|"]
for r in sat:
    out.append("| " + " | ".join(f"`{x}`" if i in (1, 2, 4) else x for i, x in enumerate(r)) + " |")
open(os.path.join(HERE, "ZERTIFIKATE.md"), "w").write("\n".join(out) + "\n")
print(len(uns), "UNSAT,", len(sat), "SAT")
