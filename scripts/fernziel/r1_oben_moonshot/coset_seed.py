#!/usr/bin/env python3
"""Phase-6A-Coset-Lift fuer q prim, k=q+2 (R1_OBEN.md §2.3): Vertreter (c,d,a,b), Zeile
((z+cx+dx^2)_{x in F_q}, a, b), z in F_q. Schreibt Gruppe Gq (z-Translation auf Spalten 0..q-1)
und Startdatei fuer gsa (m=|R| Bahnen, f=0). Aufruf: coset_seed.py q grpout startout"""
import sys, itertools
q=int(sys.argv[1]); k=q+2
R=[(c,d,d,min(c,d)) for c in range(q) for d in range(q)]+[(c,d,c,d) for c in range(q) for d in range(q) if c<d]
reps=[[ (c*x+d*x*x)%q for x in range(q)]+[a,b] for (c,d,a,b) in R]
rows={tuple([(z+v)%q for v in r[:q]]+r[q:]) for r in reps for z in range(q)}
miss=0
for T in itertools.combinations(range(k),3):
    miss+=q**3-len({tuple(r[c] for c in T) for r in rows})
print(f"q={q}: |R|={len(R)}, N={len(rows)}, fehlend={miss}")
gen=[(c*q+((s+1)%q)) if c<q else c*q+s for c in range(k) for s in range(q)]
open(sys.argv[2],'w').write("1\n"+' '.join(map(str,gen))+'\n')
with open(sys.argv[3],'w') as fh:
    fh.write(f"{len(reps)} 0 0 {q} {len(rows)}\n")
    for r in reps: fh.write(' '.join(map(str,r))+'\n')
