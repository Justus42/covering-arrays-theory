#!/usr/bin/env python3
"""Alleintupel je Zeile eines CA(N;3,k,q): Verteilung und Minimum. Aufruf: uniq.py datei q"""
import sys, itertools, collections
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]; q=int(sys.argv[2]); k=len(rows[0])
cnt=collections.Counter(); 
for r in rows:
    for T in itertools.combinations(range(k),3): cnt[(T,tuple(r[c] for c in T))]+=1
miss=len(list(itertools.combinations(range(k),3)))*q**3-len(cnt)
u=[sum(1 for T in itertools.combinations(range(k),3) if cnt[(T,tuple(r[c] for c in T))]==1) for r in rows]
print(f"N={len(rows)} k={k} fehlend={miss} Alleintupel: min={min(u)} max={max(u)} Verteilung={sorted(collections.Counter(u).items())[:12]}")
print("dupl. Zeilen:",len(rows)-len(set(rows)))
