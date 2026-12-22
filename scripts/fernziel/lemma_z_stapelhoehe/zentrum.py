"""Zentrumslemma: kleine Wuerfel-CNF (zentrum_cnf.py) fuer q = 3, 5, 7 loesen,
LRAT doppelt pruefen, Beweise unter zertifikate/ ablegen; Negativkontrolle der
beiden LRAT-Pruefer an beschaedigten Beweisen (q = 3).
"""
import gzip
import hashlib
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.environ.get("TOOLS", os.path.join(HERE, "tools"))
OUT = os.environ.get("OUT", os.path.join(HERE, "laeufe"))
CADICAL = os.path.join(TOOLS, "cadical/build/cadical")
LRATCHECK = os.path.join(TOOLS, "drat-trim/lrat-check")
LRATTRIM = os.path.join(TOOLS, "lrat-trim/lrat-trim")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def checks(cnf, proof):
    a = "c VERIFIED" in subprocess.run([LRATCHECK, cnf, proof], capture_output=True, text=True).stdout
    b = subprocess.run([LRATTRIM, "-S", "-q", cnf, proof], capture_output=True, text=True).returncode == 20
    return a, b


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(os.path.join(HERE, "zertifikate"), exist_ok=True)
    for q in (3, 5, 7):
        cnf = os.path.join(OUT, f"zentrum{q}.cnf")
        proof = os.path.join(OUT, f"zentrum{q}.lrat")
        with open(cnf, "w") as fh:
            subprocess.run([sys.executable, os.path.join(HERE, "zentrum_cnf.py"), str(q)], stdout=fh, check=True)
        rc = subprocess.run([CADICAL, "-q", "-n", "--lrat=true", "--binary=false", cnf, proof], stdout=subprocess.DEVNULL).returncode
        a, b = checks(cnf, proof)
        nv, ncl = open(cnf).read().split("\n")[1].split()[2:]
        print(f"zentrum q={q} | vars {nv} klauseln {ncl} sha256(cnf) {sha(cnf)} | "
              f"{'UNSAT' if rc == 20 else rc} | LRAT {os.path.getsize(proof)} B sha256 {sha(proof)} | "
              f"lrat-check {'VERIFIED' if a else 'FEHLER'} | lrat-trim {'VERIFIED' if b else 'FEHLER'} | "
              f"zertifikate/zentrum{q}.lrat.gz")
        with open(proof, "rb") as fi, gzip.GzipFile(os.path.join(HERE, "zertifikate", f"zentrum{q}.lrat.gz"),
                                                    "wb", mtime=0) as fo:
            shutil.copyfileobj(fi, fo)
        if q == 3:
            L = open(proof).read().split("\n")
            add = [i for i, l in enumerate(L) if l and " d " not in l]
            # (1) Literal einer mittleren Klausel umdrehen
            bad = list(L)
            p = bad[add[len(add) // 2]].split()
            p[1] = str(-int(p[1]))
            bad[add[len(add) // 2]] = " ".join(p)
            # (2) ersten Hinweis der Leerklausel streichen
            bad2 = list(L)
            p = bad2[add[-1]].split()
            z = p.index("0")
            del p[z + 1]
            bad2[add[-1]] = " ".join(p)
            for name, content in (("Literal umgedreht", bad), ("Hinweis der Leerklausel gestrichen", bad2)):
                bp = proof + ".bad"
                open(bp, "w").write("\n".join(content))
                a2, b2 = checks(cnf, bp)
                print(f"  Negativkontrolle q=3, {name}: lrat-check {'VERIFIED' if a2 else 'abgelehnt'}, "
                      f"lrat-trim -S {'VERIFIED' if b2 else 'abgelehnt'}")
                os.remove(bp)
        os.remove(cnf)
        os.remove(proof)


if __name__ == "__main__":
    main()
