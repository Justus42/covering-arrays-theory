#!/usr/bin/env python3
"""Je Spezies den billigsten ausschliessenden Streifen S(i,a) suchen (typfreie Paar-Ueberdeckung, strip_dlx --nolabel).
Aufruf: best_strip.py <strip_dlx-binary> <dir mit n06k2-XX.txt> <ids-Datei> <markierungen: all|a0> <jobs> > tsv
Fuer jede Spezies: alle Markierungen (i,a) (bzw. nur a = 0), Grenze = bisher bester Wert (abgebrochene Laeufe zaehlen
nicht). Ausgabe: id, bester (i,a), Knoten, Knoten an (0,0), Zahl geprufter Markierungen."""
import sys, subprocess, concurrent.futures as cf
binp, d, idsf, mode, jobs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
ids = open(idsf).read().split()
marks = [(i, a) for i in range(6) for a in (range(9) if mode == 'all' else [0])]
def run(cid, i, a, limit):
    out = subprocess.run([binp, str(i), str(a), '--nolabel', '--limit', str(limit)], stdin=open(f'{d}/{cid}.txt'),
                         capture_output=True, text=True).stdout
    kv = dict(x.split('=') for x in out.split() if '=' in x)
    return int(kv['ueberdeckungen']), int(kv['knoten']), 'ABGEBROCHEN' in out
def species(cid):
    best = None; n00 = None
    for (i, a) in marks:
        lim = best[1] if best else 10 ** 9
        cov, kn, abg = run(cid, i, a, lim)
        if (i, a) == (0, 0): n00 = kn if not abg else None
        if not abg and cov == 0 and (best is None or kn < best[1]): best = ((i, a), kn)
        if not abg and cov > 0: return (cid, None, None, n00, len(marks))
    return (cid, best[0], best[1], n00, len(marks))
with cf.ThreadPoolExecutor(jobs) as ex:
    for r in ex.map(species, ids):
        print('\t'.join(map(str, r)), flush=True)
