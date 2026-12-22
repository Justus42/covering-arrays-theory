"""Stichprobe asymmetrischer Einzelfaerbungen (q = 11) fuer Schritt 3.

Runde 0: aus Startfaerbungen (Datei, 220 Objektfarben je Zeile) je ein Paar
ihrer 17er-Klassen fixieren und mit xcover (Klassenebene, Knotenlimit,
zufaellige Verzweigungsreihenfolge) ergaenzen. Runde r > 0: dasselbe mit den in
Runde r-1 gefundenen Faerbungen (je ein anderes 17er-Paar). Ausgabe: alle
gefundenen Faerbungen als Zeilen "FAERBUNG key c0..c219" (stdout).
Aufruf: sample.py XCOVER START JOBS0 JOBS_PRO_RUNDE RUNDEN KNOTEN WORKERS SEED"""
import random, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

xc, start, jobs0, jobs_r, rounds, nodes, workers, seed = sys.argv[1:9]
jobs0, jobs_r, rounds, workers, seed = int(jobs0), int(jobs_r), int(rounds), int(workers), int(seed)
rng = random.Random(seed)


def classes17(col):
    return [X for X in range(10) if sum(1 for o in range(55, 220) if col[o] == X) == 17]


def job(arg):
    key, col, pair, s = arg
    keep = {pair[0]: 0, pair[1]: 1}
    line = key + " " + " ".join(str(keep.get(c, -1)) for c in col) + "\n"
    r = subprocess.run([xc, "nodes", nodes, str(s)], input=line, capture_output=True, text=True, check=True)
    sols = [l for l in r.stderr.splitlines() if l.startswith("FAERBUNG")]
    return key, r.stdout.strip(), sols


pool = [list(map(int, l.split())) for l in open(start) if l.strip()]
found = []
for rnd in range(rounds + 1):
    n = jobs0 if rnd == 0 else jobs_r
    src = pool if rnd == 0 else [list(map(int, l.split()[2:])) for l in found_round]
    if not src:
        break
    args = []
    for j in range(n):
        col = src[rng.randrange(len(src))]
        c17 = classes17(col)
        pair = rng.sample(c17, 2)
        args.append((f"r{rnd}j{j}", col, pair, rng.randrange(1, 1 << 30)))
    found_round = []
    with ThreadPoolExecutor(workers) as ex:
        for key, info, sols in ex.map(job, args):
            print(f"# {info}", file=sys.stderr, flush=True)
            found_round += sols
    found += found_round
    print(f"# Runde {rnd}: {len(found_round)} Faerbungen", file=sys.stderr, flush=True)
for l in found:
    print(l)
