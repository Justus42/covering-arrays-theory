#!/usr/bin/env python3
"""Startdatei fuer gsa (m=0): Array ohne die Zeile mit dem r-t kleinsten Alleintupel-Wert.
Aufruf: mkstart.py array q rang out"""
import sys, itertools, collections
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]; q=int(sys.argv[2]); rk=int(sys.argv[3]); k=len(rows[0])
cnt=collections.Counter((T,tuple(r[c] for c in T)) for r in rows for T in itertools.combinations(range(k),3))
u=[sum(1 for T in itertools.combinations(range(k),3) if cnt[(T,tuple(r[c] for c in T))]==1) for r in rows]
order=sorted(range(len(rows)),key=lambda i:(u[i],i)); d=order[rk]
keep=[r for i,r in enumerate(rows) if i!=d]
with open(sys.argv[4],'w') as fh:
    fh.write(f"0 {len(keep)} 0 1 {len(keep)}\n")
    for r in keep: fh.write(' '.join(map(str,r))+'\n')
print(f"gestrichen Zeile {d} (Alleintupel {u[d]}), N={len(keep)}")
