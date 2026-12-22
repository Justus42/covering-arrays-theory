"""Ein Lauf: CNF erzeugen (r4_cnf.py), CaDiCaL mit LRAT-Beweis.
UNSAT: Beweis zweimal geprueft (lrat-check aus drat-trim; lrat-trim -S).
SAT:   Modell gegen die CNF geprueft, Zeuge (Zeilen der Kugel) mit dem unabhaengigen
       pruefe_zeuge.py geprueft und unter zeugen/ abgelegt.
Stdout: eine deterministische Ergebniszeile. Stderr: Laufzeiten.

Aufruf: python3 solve.py LAUF-ID q [Optionen von r4_cnf.py]
Umgebung: TOOLS  Verzeichnis mit cadical/, drat-trim/, lrat-trim/ (gebaut)
          OUT    Arbeitsablage fuer CNF und Beweis (Standard ./laeufe)
          KEEP   Beweise bis zu dieser Groesse (Bytes, gzip) unter zertifikate/ ablegen (3000000)
          TLIM   Zeitlimit fuer CaDiCaL in s (Standard 14400 = 4 h); Ueberschreitung: OFFEN, kein Befund
Hinweis: --sym erzwingt eine Symmetrie (nur fuer Zeugen, UNSAT dann ohne Aussage);
         --sb bricht Wertesymmetrie (UNSAT gilt fuer das volle Problem, Bericht §2).
"""
import gzip
import hashlib
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.environ.get("TOOLS", os.path.join(HERE, "tools"))
OUT = os.environ.get("OUT", os.path.join(HERE, "laeufe"))
KEEP = int(os.environ.get("KEEP", "3000000"))
TLIM = os.environ.get("TLIM", "14400")
CADICAL = os.path.join(TOOLS, "cadical/build/cadical")
LRATCHECK = os.path.join(TOOLS, "drat-trim/lrat-check")
LRATTRIM = os.path.join(TOOLS, "lrat-trim/lrat-trim")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def pruef_args(rest):
    """Optionen fuer pruefe_zeuge.py: ohne Brechung, --sym, --fix, --tmin (pruefe_zeuge kennt sie
    nicht; --tmin wird mit kennzahlen.py aus dem Zeugen gezaehlt). Teilraeume sind keine Lesart."""
    out, skip = [], False
    for i, a in enumerate(rest):
        if skip:
            skip = False
            continue
        if a in ("--sb", "--sb3", "--sbcol"):
            continue
        if a in ("--sym", "--fix", "--tmin", "--sbcol-from"):
            skip = True
            continue
        if a in ("--sub", "--slab", "--outer", "--core"):
            sys.exit(f"pruef_args: {a} ist eine Relaxierung, kein Zeugenlauf")
        out.append(a)
    if "--ball" not in out and "--stack" not in out and "--cubes" not in out:
        out += ["--stack", "0"]
    if "--radius" not in out:
        out += ["--radius", "4"]
    return out


def main():
    lauf, rest = sys.argv[1], sys.argv[2:]
    os.makedirs(OUT, exist_ok=True)
    cnf = os.path.join(OUT, lauf + ".cnf")
    t0 = time.time()
    with open(cnf, "w") as fh:
        subprocess.run([sys.executable, os.path.join(HERE, "r4_cnf.py")] + rest, stdout=fh, check=True)
    var, clauses, nv, ncl = {}, [], 0, 0
    with open(cnf) as fh:
        for line in fh:
            if line.startswith("c var "):
                _, _, v, p = line.split()
                var[int(v)] = p
            elif line.startswith("p cnf"):
                nv, ncl = map(int, line.split()[2:])
            elif not line.startswith("c"):
                clauses.append(list(map(int, line.split()[:-1])))
    proof = os.path.join(OUT, lauf + ".lrat")
    sol = os.path.join(OUT, lauf + ".sol")
    beweis = "--sym" not in rest  # mit erzwungener Symmetrie ist UNSAT ohne Aussage: kein Beweis
    cmd = [CADICAL, "-q", "-t", TLIM, "-w", sol] + (["--lrat=true", "--binary=false", cnf, proof] if beweis else [cnf])
    t1 = time.time()
    r = subprocess.run(cmd)
    t2 = time.time()
    res = {10: "SAT", 20: "UNSAT"}.get(r.returncode, f"OFFEN(rc {r.returncode})")
    info = f"{lauf} | {' '.join(rest)} | vars {nv} klauseln {ncl} sha256(cnf) {sha(cnf)} | {res}"
    if res == "UNSAT" and not beweis:
        info += " | erzwungene Symmetrie: keine Aussage"
    elif res == "UNSAT":
        c1 = subprocess.run([LRATCHECK, cnf, proof], capture_output=True, text=True)
        ok1 = "c VERIFIED" in c1.stdout
        c2 = subprocess.run([LRATTRIM, "-S", "-q", cnf, proof], capture_output=True, text=True)
        ok2 = c2.returncode == 20
        psz, psha = os.path.getsize(proof), sha(proof)
        ablage = "nicht abgelegt (neu erzeugbar)"
        gz = proof + ".gz"
        with open(proof, "rb") as fi, gzip.GzipFile(gz, "wb", mtime=0) as fo:
            shutil.copyfileobj(fi, fo)
        if os.path.getsize(gz) <= KEEP:
            os.makedirs(os.path.join(HERE, "zertifikate"), exist_ok=True)
            shutil.move(gz, os.path.join(HERE, "zertifikate", lauf + ".lrat.gz"))
            ablage = f"zertifikate/{lauf}.lrat.gz"
        else:
            os.remove(gz)
        info += (f" | LRAT {psz} B sha256 {psha} | lrat-check {'VERIFIED' if ok1 else 'FEHLER'}"
                 f" | lrat-trim {'VERIFIED' if ok2 else 'FEHLER rc ' + str(c2.returncode)} | {ablage}")
    elif res == "SAT":
        lits = set()
        with open(sol) as fh:
            for line in fh:
                if line.startswith("v"):
                    lits.update(int(x) for x in line.split()[1:] if x != "0")
        modell_ok = all(any(l in lits for l in c) for c in clauses)
        os.makedirs(os.path.join(HERE, "zeugen"), exist_ok=True)
        zeuge = os.path.join(HERE, "zeugen", lauf + ".txt")
        rows = sorted(p for v, p in var.items() if v in lits)
        with open(zeuge, "w") as fh:
            fh.write("\n".join(rows) + "\n")
        c = subprocess.run([sys.executable, os.path.join(HERE, "pruefe_zeuge.py"), rest[0], zeuge] + pruef_args(rest[1:]),
                           capture_output=True, text=True)
        info += (f" | Modell erfuellt CNF: {'ja' if modell_ok else 'NEIN'} | zeugen/{lauf}.txt {len(rows)} Zeilen"
                 f" sha256 {sha(zeuge)} | pruefe_zeuge: {c.stdout.strip().replace(chr(10), '; ')}")
    for p in (proof, sol, cnf):
        if os.path.exists(p):
            os.remove(p)
    t3 = time.time()
    print(info, flush=True)
    print(f"ZEIT {lauf}: erzeugen+lesen {t1 - t0:.1f} s, cadical {t2 - t1:.1f} s, pruefen {t3 - t2:.1f} s",
          file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
