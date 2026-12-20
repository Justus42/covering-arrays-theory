#!/usr/bin/env python3
"""Startdatei fuer gsa unter G9 = F9-Translation auf Spalten 0..8 (q=9, k=11):
Bahnen des Arrays, Bahn mit r-t kleinstem Verlust (fehlende Tupel nach Streichen der ganzen Bahn) streichen,
deren Zeilen ausser der mit den wenigsten Alleintupeln als freie Zeilen behalten (f=8).
Aufruf: mkstart_orb.py array rang out"""
import sys, itertools, collections
q,k=9,11
def add(a,b): return ((a%3+b%3)%3)+3*((a//3+b//3)%3)
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]; rk=int(sys.argv[2])
S=set(rows); seen=set(); orbs=[]
for r in rows:
    if r in seen: continue
    o=sorted({tuple(add(r[c],l) if c<9 else r[c] for c in range(k)) for l in range(9)})
    assert all(x in S for x in o); seen|=set(o); orbs.append(o)
TR=list(itertools.combinations(range(k),3))
cnt=collections.Counter((T,tuple(r[c] for c in T)) for r in rows for T in TR)
def loss(o):
    c2=collections.Counter()
    for r in o:
        for T in TR: c2[(T,tuple(r[c] for c in T))]+=1
    return sum(1 for key,v in c2.items() if cnt[key]==v)
L=[(loss(o),i) for i,o in enumerate(orbs)]; L.sort()
print("Bahnen:",len(orbs),"Verluste (min..):",[x for x,_ in L[:12]])
d=L[rk][1]; o=orbs[d]
u=[sum(1 for T in TR if cnt[(T,tuple(r[c] for c in T))]==1) for r in o]
free=[r for j,r in enumerate(o) if j!=min(range(9),key=lambda j:u[j])]
reps=[orbs[i][0] for i in range(len(orbs)) if i!=d]
with open(sys.argv[3],'w') as fh:
    fh.write(f"{len(reps)} {len(free)} 0 9 {9*len(reps)+len(free)}\n")
    for r in reps+free: fh.write(' '.join(map(str,r))+'\n')
print(f"gestrichen Bahn {d} (Verlust {L[rk][0]}), Start: m={len(reps)}, f={len(free)}, N={9*len(reps)+len(free)}")
